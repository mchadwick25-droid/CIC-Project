import json
import pathlib
import subprocess
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import across
import cases
import score


@pytest.fixture
def library(tmp_path, monkeypatch):
    texts = tmp_path / "texts"
    texts.mkdir()
    (texts / "a-german.txt").write_text("Vorrede\n" * 5 + "Dionysius war Bischof von Alexan-\ndrien v. J. 247 bis 265.\n")
    (texts / "b-greek.txt").write_text("ὁ Διονύσιος ὁ τῆς Ἀλεξανδρείας ἐπίσκοπος\n")
    (texts / "c-tagged.xml").write_text("<p>Dionysius, <i>Bishop</i> of Alexandria 233-265</p>\n")
    (texts / "d-long.txt").write_text("word " * 2000 + "Iouinianus\n")
    monkeypatch.setattr(across, "TEXTS", texts)
    monkeypatch.setattr(across, "SHARDS", 2)
    for n in range(2):
        names = sorted(p.name for p in texts.iterdir())[n::2]
        (tmp_path / "index").mkdir(exist_ok=True)
        across.build_shard((tmp_path / "index" / f"words{n}.db", names))
    return tmp_path / "index"


def names(library, query, **more):
    return {k[0] for k in across.find(library, query, **more)[0]}


def test_one_query_reaches_two_languages_and_a_split_word(library):
    assert names(library, "dionys* alexandr* bishop*|bischof*") == {"a-german.txt", "c-tagged.xml"}


def test_greek_accents_do_not_matter(library):
    assert names(library, "διονυσιος επισκοπ*") == {"b-greek.txt"}


def test_u_and_v_are_one_letter_and_long_lines_are_whole(library):
    assert names(library, "jovinian*") == {"d-long.txt"}


def test_every_group_must_be_present(library):
    assert names(library, "dionys* 1999") == set()


def test_file_filters(library):
    assert names(library, "dionys*", without="german") == {"c-tagged.xml"}
    assert names(library, "dionys*", only="german") == {"a-german.txt"}


def test_a_quotation_must_stand_at_its_line(library):
    good = {"text": "a-german.txt", "line": 6, "words": "Dionysius war Bischof von Alexandrien v. J. 247"}
    assert score.quoted(good)
    assert not score.quoted({**good, "words": "Dionysius was never bishop of any city at all"})
    assert not score.quoted({**good, "text": "missing.txt"})


def test_split_keeps_each_text_on_one_side():
    sides = {s: json.loads((cases.OUT / f"{s}.json").read_text()) for s in ("development", "held_back")}
    texts = {s: {c["record"].split("/")[0] for c in found} for s, found in sides.items()}
    assert not texts["development"] & texts["held_back"]


def test_split_is_the_frozen_one():
    try:
        cases.git("cat-file", "-e", cases.UNTOLD)
    except subprocess.CalledProcessError:
        pytest.skip("the production run's own commits are not in this clone")
    built = cases.build()
    for side, found in built.items():
        assert json.loads((cases.OUT / f"{side}.json").read_text()) == json.loads(json.dumps(found))
