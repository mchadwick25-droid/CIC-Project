import dataclasses

import numpy as np
import pytest

from library_search import catalog, models, store
from library_search.catalog import Row
from library_search.search import Lens, Searcher, Settings, confidence

from conftest import FakeEmbedder


@pytest.fixture
def searcher(shelf, monkeypatch):
    index, _, _ = shelf
    embedder = FakeEmbedder()
    monkeypatch.setitem(models.SPECS, "fake", embedder.spec)
    index.embed(embedder)
    made = Searcher(index, None, Settings(embedder="fake", embedder_by_language={}, other_embedder="fake", reranker=""))
    made._models["fake"] = embedder
    return made


def ids(index, file):
    return {r[0] for r in index.db.execute("SELECT passage_id FROM passages p JOIN files f ON f.id = p.file_id WHERE file = ?", (file,))}


def test_a_hit_carries_its_source_and_neighbours(searcher):
    hit = searcher.search("Did people fast when they were sorry?")["eng"].hits[0]
    assert "Fasting and tears" in hit.text
    assert (hit.file, hit.line_start, hit.line_end, hit.division) == ("lapsed_en.txt", 3, 3, "s1")
    assert hit.citation == 'Cyprian, On the Lapsed, "Section 1" [lapsed_en.txt, line 3, division s1]'
    assert hit.before.text.startswith("The bishop warns") and hit.after.text.startswith("The faithful bury")
    assert not hit.found_through_machine_translation


def test_an_english_question_reaches_latin_through_the_leads(searcher):
    result = searcher.search("Did people fast?", languages=("lat",))["lat"]
    assert result.hits[0].text.startswith("Ieiunium") and "words" in result.hits[0].found_by


def test_the_lens_shuts_out_other_languages_entries_and_unbound_divisions(searcher):
    assert len(searcher.lens_ids(Lens("eng"))) == 3
    assert len(searcher.lens_ids(Lens("lat", ("carthage",)))) == 1
    assert len(searcher.lens_ids(Lens("eng", ("elsewhere",)))) == 0
    assert searcher.search("fasting", entries=("elsewhere",))["eng"].hits == ()


def test_an_unchanged_build_does_nothing(shelf):
    index, rows, texts = shelf
    report = index.build(sorted(rows), rows, texts)
    assert (report.unchanged, report.added, report.changed, report.passages) == (2, [], [], 0)


def test_only_the_changed_file_is_cut_and_embedded_again(shelf):
    index, rows, texts = shelf
    embedder = FakeEmbedder()
    index.embed(embedder)
    old = ids(index, "lapsed_en.txt")
    path = texts / "lapsed_en.txt"
    path.write_text("A new opening line.\n\n" + path.read_text(encoding="utf-8").replace("common cost", "church's cost"), encoding="utf-8")
    report = index.build(sorted(rows), rows, texts)
    assert (report.changed, report.unchanged) == (["lapsed_en.txt"], 1)
    before = embedder.texts
    assert index.embed(embedder)["groups"] == 1 and embedder.texts - before == 4
    assert index.status()["stale_layers"] == 0
    assert len(old) == 3 and len(old & ids(index, "lapsed_en.txt")) == 0


def test_a_passage_keeps_its_id_when_its_words_and_division_stay():
    record = {"division_locus": "ch1", "text": "Peace is not given in haste."}
    moved = {**record, "text": "Peace is  not given in haste"}
    assert store.stable_ids("f.txt", [record]) == store.stable_ids("f.txt", [{"division_locus": "ch0", "text": "x"}, moved])[1:]
    assert store.stable_ids("f.txt", [record, record])[1].endswith(".2")
    assert store.stable_ids("f.txt", [record]) != store.stable_ids("f.txt", [{**record, "text": "Peace is given."}])


def test_new_map_rows_refresh_the_binding_without_a_new_cut(shelf):
    index, rows, texts = shelf
    rows = {**rows, "lapsed_en.txt": [Row("rome", "r9", "novatian", "On the Lapsed", "context", "", ())]}
    report = index.build(sorted(rows), rows, texts)
    assert report.rows_refreshed == ["lapsed_en.txt"] and report.changed == []
    assert index.db.execute("SELECT count(*) FROM bindings b JOIN map_rows m ON m.id = b.map_row WHERE m.entry = 'rome'").fetchone()[0] == 3


def test_layers_are_stamped_and_drop_one_at_a_time(searcher):
    index = searcher.index
    layer = store.vector_layer("text", FakeEmbedder.spec.key)
    stamps = {r[0]: r[1:] for r in index.db.execute("SELECT layer, producer, source_sha256 = (SELECT sha256 FROM files WHERE id = file_id) FROM layers")}
    assert set(stamps) == {"source", "words", "context", layer} and all(s[1] for s in stamps.values())
    index.drop_layer("context")
    assert index.db.execute("SELECT count(*) FROM context").fetchone()[0] == 0
    assert index.db.execute("SELECT count(*) FROM passages").fetchone()[0] == 5
    assert searcher.search("fasting")["eng"].hits
    index.drop_layer(layer)
    assert index.db.execute("SELECT count(*) FROM vectors").fetchone()[0] == 0


def test_a_machine_translation_is_a_marked_search_key_and_never_shown(searcher):
    index = searcher.index
    pid = next(p for p in ids(index, "lapsed-lat_x.txt") if "#s1#" in p)
    index.add_translations("lapsed-lat_x.txt", {pid: "The overseer admonishes turncoats"}, "test translator", "1")
    searcher.settings = dataclasses.replace(searcher.settings, other_weights={"translation_words": 1.0})
    hit = searcher.search("turncoats", languages=("lat",))["lat"].hits[0]
    assert hit.found_through_machine_translation and hit.text.startswith("Episcopus") and "turncoats" not in repr(hit)


def test_removed_files_leave_nothing_behind(shelf):
    index, rows, texts = shelf
    index.build(["lapsed_en.txt"], rows, texts, prune=True)
    assert index.db.execute("SELECT count(*) FROM fts_folded").fetchone()[0] == 0
    assert [r[0] for r in index.db.execute("SELECT file FROM files")] == ["lapsed_en.txt"]


def test_vectors_survive_storage():
    vectors = np.random.default_rng(0).normal(size=(50, 64)).astype(np.float32)
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
    assert (np.sum(vectors * store.restore(store.quantise(vectors)), axis=1) > 0.999).all()


def test_windows_hold_every_word_once():
    text = " ".join(str(n) for n in range(500))
    parts = store.windows(text, 220)
    assert " ".join(parts) == text and max(len(p.split()) for p in parts) <= 220 and len(parts) == 3


def test_confidence_words():
    assert [confidence(x) for x in (None, 9.0, -1.0, -9.0)] == ["not scored", "strong", "possible", "weak"]


def test_a_whole_file_row_does_not_name_the_author_in_a_volume_of_several():
    whole, exact = Row("a", "1", "origen", "On First Principles", "context", "", ()), Row("b", "2", "commodian", "Instructions", "tradition", "", ("s1",))
    assert catalog.named([whole], 2) is None and catalog.named([whole], 1) is whole
    assert catalog.named([whole, exact], 2) is exact
    assert store.context_line([whole], "To Visit the Sick", 2) == "To Visit the Sick"


def test_an_old_id_still_finds_its_passage_after_the_file_is_renamed(shelf):
    index, rows, texts = shelf
    old = next(p for p in ids(index, "lapsed_en.txt") if "#s1#" in p)
    (texts / "lapsed_en.txt").rename(texts / "cyprian_lapsed.txt")
    index.build(["cyprian_lapsed.txt"], {"cyprian_lapsed.txt": rows["lapsed_en.txt"]}, texts, prune=True)
    assert index.resolve(old) == [old.replace("lapsed_en.txt", "cyprian_lapsed.txt")]
    assert index.resolve("gone.txt#s9#000000000000") == []


def test_words_outweigh_meaning_only_when_a_lead_matched(searcher):
    settings, lens = searcher.settings, Lens("eng")
    assert searcher.weights(lens, "Did you fast?") == settings.weights
    assert searcher.weights(lens, "zebra") == settings.weights_without_leads
    assert searcher.weights(Lens("lat"), "Did you fast?") == settings.other_weights
