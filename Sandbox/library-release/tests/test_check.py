import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check
import store
import words


@pytest.fixture
def library(tmp_path, monkeypatch):
    held = tmp_path / "texts"
    held.mkdir()
    monkeypatch.setattr(store, "TEXTS", held)
    store.lines.cache_clear()

    def put(**texts):
        for name, text in texts.items():
            (held / f"{name}.txt").write_text(text, encoding="utf-8")
        folded = tmp_path / "folded"
        folded.mkdir(exist_ok=True)
        for name in store.names():
            words._fold_file((name, folded / name))
        return folded
    return put


def test_fold_joins_spellings():
    assert words.fold("Sævus Jūlius,  vita") == " saeuus iulius uita"


@pytest.mark.parametrize("asked, printed", [("Eranistes", "Eranistem"), ("Papias", "Papia"), ("Cyrillus", "Cyrillum")])
def test_a_stem_finds_other_endings(asked, printed):
    assert words.fold(printed).startswith(check.stem(words.fold(asked)))


def test_a_view_in_another_language_is_found_across_a_line_break(library):
    folded = library(study_1924="a\n" * 30 + "daß die vierte\nRede nicht von Athanasius\nstammt\n" + "b\n" * 30)
    found = check.find(folded, {"who": ["Athanasius"], "point": ["vierte Rede"], "rival": ["nicht von"]}, {})
    assert found[0]["file"] == "study_1924.txt"
    assert "31: daß die vierte" in check.window(found[0]["file"], found[0]["lines"][0] - 1, found[0]["lines"][1] + 1)


def test_a_linked_book_need_not_repeat_the_name(library):
    folded = library(book_1930="x\n" * 20 + "signed by five princes and two cities\n" + "y\n" * 20)
    search = {"who": ["Augsburg Confession"], "point": ["signed", "princes"], "rival": []}
    assert not check.find(folded, search, {})
    assert check.find(folded, search, {"book_1930.txt": 3.0})


def test_searches_take_turns():
    a = [{"file": "a", "lines": [n * 100, n * 100]} for n in range(1, 4)]
    b = [{"file": "b", "lines": [5, 5]}]
    assert [p["file"] for p in check.merge([a, b])] == ["a", "b", "a", "a"]


def test_opening_a_record_card_prints_every_side_it_cites(library):
    library(own_1900="one\n" * 9, east_1901="in the year 391\n" * 9, west_1902="in the year 400\n" * 9)
    claim = {"id": "c", "title": "T", "file": "own_1900.txt", "claim": {"field": "date", "confidence": "Documented", "statement": "S",
                                                                          "anchors": [{"line": 2}]}}
    cards = [{"file": "east_1901.txt", "lines": [3, 3], "card": "R they differ", "also": [{"file": "west_1902.txt", "lines": [4, 4]}]}]
    text = check.opened(claim, cards, [1, 99, "x"], [])
    assert "year 391" in text and "year 400" in text


def test_a_silent_claim_is_noticed(tmp_path):
    (tmp_path / "a.json").write_text(json.dumps([{"id": "c1"}]))
    (tmp_path / "b.json").write_text(json.dumps({"c2": {"open": []}}))
    assert check.unanswered([{"id": "c1"}, {"id": "c2"}, {"id": "c3"}], str(tmp_path)) == ["c3"]


def test_a_quote_must_stand_in_the_text(library):
    library(own_1900="alpha beta gamma delta epsilon\n" * 3)
    assert check.quote_problem("own_1900.txt", 2, "beta gamma delta") is None
    assert check.quote_problem("own_1900.txt", 2, "words that are not there")


def test_no_finding_is_never_called_agreement():
    assert "none_found" in check.ASK and "never\nmeans that scholars agree" in check.ASK
