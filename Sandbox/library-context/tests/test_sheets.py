import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sheets

TEXT = "\n".join(["Preface", "The editor dates this letter to the year 250.", "", "To the brothers in Rome, greet-",
                  "ing. I write because the fathers have fallen.", "End"])


@pytest.fixture
def record(tmp_path, monkeypatch):
    (tmp_path / "a.txt").write_text(TEXT, encoding="utf-8")
    monkeypatch.setattr(sheets, "TEXTS", tmp_path)
    monkeypatch.setattr(sheets, "question_ids", lambda: frozenset({"C1.S1"}))
    sheets.lines_of.cache_clear()
    anchor = {"line": 2, "words": "The editor dates this letter"}
    return {"schema_version": 1, "work_key": "a/letter", "file": "a.txt", "title": "A letter", "row_ids": [],
            "work_lines": [1, 6], "in_brief": "A letter to Rome.",
            "claims": [{"id": "c1", "field": "date", "statement": "The editor dates it to 250.", "basis": "editor",
                        "confidence": "Contested", "anchors": [anchor]}],
            "gaps": [{"field": f, "looked_in": "lines 1-6"} for f in sheets.REQUIRED if f != "date"],
            "passages": [{"id": "p1", "label": "Why he writes", "ref": "", "lines": [4, 5],
                          "anchor": {"line": 4, "words": "greeting. I write because"}, "speaker": "The letter's writer",
                          "questions": ["C1.S1"], "establishes": "He writes over a fall.", "limit": "One man's letter."}]}


def test_a_sound_record_passes_across_a_hyphen_at_a_line_end(record):
    assert sheets.problems(record) == []


@pytest.mark.parametrize("change, word", [
    (lambda r: r["claims"][0]["anchors"][0].update(words="The editor dates this gospel"), "not found"),
    (lambda r: r["claims"][0]["anchors"][0].update(line=99), "outside"),
    (lambda r: r["claims"][0].update(anchors=[]), "no anchor"),
    (lambda r: r["claims"][0].update(basis="inference", confidence="Documented"), "cannot be Documented"),
    (lambda r: r["claims"][0].update(statement="word " * 36), "limit"),
    (lambda r: r["gaps"].pop(), "neither a claim nor a gap"),
    (lambda r: r["passages"][0].update(questions=["C99.S1"]), "unknown questions"),
    (lambda r: r["passages"][0]["anchor"].update(line=2, words="The editor dates this"), "outside the passage"),
])
def test_a_faulty_record_is_named(record, change, word):
    broken = copy.deepcopy(record)
    change(broken)
    assert any(word in p for p in sheets.problems(broken))


def test_the_sheet_carries_every_claim_and_passage(record):
    text = sheets.sheet(record)
    assert "The editor dates it to 250." in text and "a.txt:2" in text and "Why he writes" in text


def test_crisis_statements_are_never_linked_to_a_passage():
    sheets.question_ids.cache_clear()
    assert "C14.S1" in sheets.question_ids() and not sheets.FACILITATOR_ONLY & sheets.question_ids()
