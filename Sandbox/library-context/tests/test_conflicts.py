import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import conflicts


def library(tmp_path, monkeypatch, **texts):
    held = tmp_path / "texts"
    held.mkdir()
    for name, text in texts.items():
        (held / f"{name}.txt").write_text(text, encoding="utf-8")
    monkeypatch.setattr(conflicts, "TEXTS", held)
    conflicts._raw.cache_clear()
    folded = tmp_path / "folded"
    folded.mkdir()
    for path in held.iterdir():
        conflicts._fold_file((path, folded / path.name))
    return folded


def test_fold_joins_spellings():
    assert conflicts.fold("Sævus Jūlius,  vita") == " saeuus iulius uita"


def test_a_rival_view_in_another_language_is_found_across_a_line_break(tmp_path, monkeypatch):
    folded = library(tmp_path, monkeypatch, own_1900="x\n" * 9 + "The fourth Oration of Athanasius.\n",
                     study_1924="a\n" * 30 + "daß die vierte\nRede nicht von Athanasius\nstammt\n" + "b\n" * 30)
    search = {"who": ["Athanas"], "point": ["vierte Rede"], "rival": ["nicht von"]}
    _, found = conflicts._search((folded, "c1", [search], {"study_1924.txt": "scholarship"}))
    hit = found[0]
    assert (hit["file"], hit["relation"]) == ("study_1924.txt", "scholarship")
    assert "31: daß die vierte" in conflicts.window(hit["file"], hit["lines"][0] - 1, hit["lines"][1] + 1)


def test_relations_use_the_map_and_never_guess():
    row = lambda i, author, work, role, entry: {"id": i, "author": author, "work": work, "role": role, "entry": entry}
    rows = {"own.xml": [row("r1", "optatus", "Against the Donatists", "tradition", "africa")],
            "optatus_latin-donatists_1893.txt": [row("r2", "optatus", "Contra Donatists", "tradition", "africa")],
            "study.txt": [row("r3", "monceaux", "Histoire", "context", "africa")],
            "peer.txt": [row("r4", "augustine", "Letters", "tradition", "africa")]}
    claim = {"file": "own.xml", "title": "Against the Donatists", "row_ids": ["r1"]}
    assert conflicts.relations(claim, rows, [*rows, "unmapped.txt"]) == {
        "own.xml": "same volume", "optatus_latin-donatists_1893.txt": "other edition",
        "study.txt": "scholarship", "peer.txt": "same tradition"}


def test_a_finding_without_its_quote_in_the_text_is_dropped(tmp_path, monkeypatch, capsys):
    library(tmp_path, monkeypatch, own_1900="one two three four five six\n" * 5)
    claim = {"id": "c1", "title": "T", "file": "own_1900.txt", "claim": {
        "field": "date", "confidence": "Documented", "statement": "S", "anchors": [{"line": 2, "words": "one two three"}]}}
    finding = {"id": "c1", "verdict": "conflict", "point": "P", "other_side": "O",
               "quotes": [{"file": "own_1900.txt", "line": 3, "words": "words that are nowhere in it"}]}
    (tmp_path / "c.json").write_text(json.dumps([claim]))
    (tmp_path / "f.json").write_text(json.dumps([finding]))
    conflicts.main(["mends", str(tmp_path / "c.json"), str(tmp_path / "f.json"), str(tmp_path / "o.txt")])
    assert "1 dropped" in capsys.readouterr().out
    assert "CLAIM c1" not in (tmp_path / "o.txt").read_text()


def test_no_finding_is_never_called_agreement():
    assert "none_found" in conflicts.ASK and "never\nmeans that scholars agree" in conflicts.ASK
