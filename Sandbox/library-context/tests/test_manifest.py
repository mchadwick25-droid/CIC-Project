import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import manifest
import sheets
from test_sheets import TEXT, record  # noqa: F401


def test_anchors_follow_their_words_when_lines_move(record, tmp_path):  # noqa: F811
    (tmp_path / "a.txt").write_text("New line\nAnother\n" + TEXT, encoding="utf-8")
    sheets.lines_of.cache_clear()
    moved, lost = manifest.refind(record)
    assert lost == [] and sheets.problems(moved) == []
    assert moved["claims"][0]["anchors"][0]["line"] == 4 and moved["passages"][0]["lines"] == [6, 7]


def test_changed_words_are_reported_not_guessed(record, tmp_path):  # noqa: F811
    (tmp_path / "a.txt").write_text(TEXT.replace("this letter", "that letter"), encoding="utf-8")
    sheets.lines_of.cache_clear()
    assert manifest.refind(record)[1] == ["c1: words found in 0 places"]


def test_the_ledger_tells_a_check_from_an_audit(tmp_path, monkeypatch):
    monkeypatch.setattr(manifest, "LEDGER", tmp_path / "ledger.json")
    lines = [{"type": "result", "result": {"works": [{"key": "a/b", "claims": 3, "passages": 1, "passed_check": True}]}},
             {"type": "result", "result": {"works": [{"key": "a/c", "items_opened": 9, "unusable": False}]}},
             {"type": "result", "result": {"works": [{"key": "a/c", "items_read": 9, "errors": []}]}}]
    journal = tmp_path / "journal.jsonl"
    journal.write_text("\n".join(map(json.dumps, lines)), encoding="utf-8")
    held = manifest.collect([journal])
    assert manifest.state(held.get("a/b"), True) == "draft, automatic check only"
    assert manifest.state(held["a/c"], True) == "checked and audited"
