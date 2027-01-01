import json
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hl import export, ingest, store, trace  # noqa: E402
from hl.search import rrf  # noqa: E402

PLAIN = """Title: A Test Book
Creator: Nobody
Rights: Public Domain

---

CHAPTER I

The first para-
graph has a broken word. It goes on for a little while.

It has a second paragraph.

CHAPTER II

Another chapter begins here, with its own words.
"""
THML = """<ThML><ThML.head><DC.Title>Letters</DC.Title></ThML.head><ThML.body>
<div1 title="Letters" id="i"><div2 title="To a Widow" id="i.ii"><p id="p1">Give what you have<note n="1"><p>An editor's
remark.</p></note> and keep nothing back.</p></div2></div1></ThML.body></ThML>"""


def write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return p


def test_plain_text_keeps_chapters_apart_and_mends_hyphens(tmp_path):
    p = ingest.parse(write(tmp_path, "a.txt", PLAIN))
    assert p.meta["title"] == "A Test Book"
    assert [p.sections[x.section].title for x in p.passages] == ["CHAPTER I", "CHAPTER II"]
    assert "paragraph has" in p.passages[0].text


def test_markup_keeps_sections_and_leaves_editors_notes_out(tmp_path):
    p = ingest.parse(write(tmp_path, "b.xml", THML))
    assert [x.text for x in p.passages] == ["Give what you have and keep nothing back."]
    assert p.sections[p.passages[0].section].path == "Letters > To a Widow"


@pytest.mark.parametrize("name,text", [("a.txt", PLAIN), ("b.xml", THML)])
def test_every_passage_can_be_cut_again_from_the_file(tmp_path, name, text):
    p = ingest.parse(write(tmp_path, name, text))
    for x in p.passages:
        assert ingest.clean(text[x.start:x.end], p.fmt != "plain") == x.text


def test_long_paragraph_is_cut_at_sentences_and_loses_nothing(tmp_path):
    body = " ".join(f"Sentence number {i} says a small thing." for i in range(200))
    p = ingest.parse(write(tmp_path, "c.txt", body))
    assert len(p.passages) > 3
    assert " ".join(x.text for x in p.passages) == body
    assert all(x.text.endswith(".") for x in p.passages)


def test_fusion_prefers_what_several_lists_agree_on():
    assert rrf([[1, 2, 3], [4, 2, 5]])[0] == 2


@pytest.fixture
def package(tmp_path, monkeypatch):
    texts = tmp_path / "texts"
    texts.mkdir()
    write(texts, "a.txt", PLAIN)
    monkeypatch.setattr(store, "TEXTS", texts)
    monkeypatch.setattr(export, "TEXTS", texts)
    monkeypatch.setattr(store, "read_shelves", lambda names: {})
    monkeypatch.setattr(export, "load_records", lambda con: [])
    sample = write(tmp_path, "s.yaml", json.dumps({"editorial_pattern": "zzz", "files": [
        {"file": "a.txt", "lang": "eng", "works": [{"at": "", "author": "Nobody", "composed": [1, 2], "place": "x"}]}]}))
    db = tmp_path / "lib.db"
    store.build(db, sample)
    export.export(db, tmp_path / "bag", ["a"], {"1": "A description."})
    return shutil.copytree(tmp_path / "bag", tmp_path / "moved")


def rebuild(bag):
    return subprocess.run([sys.executable, str(bag / "data" / "rebuild.py"), "broken"], capture_output=True, text=True)


def test_package_rebuilds_away_from_home(package):
    r = rebuild(package)
    assert r.returncode == 0 and "0 problems" in r.stdout and "broken word" in r.stdout


def test_package_notices_a_changed_original(package):
    f = package / "data" / "originals" / "a.txt"
    f.write_text(f.read_text().replace("second", "third"))
    r = rebuild(package)
    assert r.returncode == 1 and "file changed" in r.stdout and "passage does not match" in r.stdout


def test_a_citation_becomes_an_address_and_its_words_are_checked(tmp_path, monkeypatch):
    texts = tmp_path / "texts"
    texts.mkdir()
    write(texts, "a.txt", PLAIN)
    monkeypatch.setattr(trace, "TEXTS", texts)
    con = sqlite3.connect(":memory:")
    con.executescript('CREATE TABLE files(fid,name,format,sha256); CREATE TABLE passages(fid,start,"end");')
    p = ingest.parse(texts / "a.txt")
    con.execute("INSERT INTO files VALUES(1,'a.txt',?,?)", (p.fmt, p.sha256))
    con.executemany("INSERT INTO passages VALUES(1,?,?)", [(x.start, x.end) for x in p.passages])
    line = 1 + PLAIN[:PLAIN.index("Another chapter")].count("\n")
    record = {"id": "r", "record_type": "quote", "text": "Another chapter begins here",
              "sources": [{"locus": f"ch. 2 (cic/texts/a.txt, line {line})"}]}
    got, = trace.addresses(con, record, {})
    assert (got["state"], got["words"], got["start"]) == ("addressed", "exact", p.passages[1].start)
    got, = trace.addresses(con, {**record, "text": "These words are nowhere in it"}, {})
    assert got["words"] == "no"


def test_catalogue_search_finds_a_book_by_what_it_is(tmp_path, monkeypatch):
    from hl import cards, whole
    monkeypatch.setattr(whole, "TEXTS", tmp_path)
    monkeypatch.setattr(cards, "TEXTS", tmp_path)
    write(tmp_path, "nobody_test-book_1900.txt", PLAIN)
    db, card = tmp_path / "full.db", tmp_path / "cards.db"
    whole.build(db, 1)
    found = next(whole.search(db, "broken word", 1))
    entry = {"file": "nobody_test-book_1900.txt", "title": "A Test Book", "author": "", "summary": "Advice for shepherds.", "kind": "letters",
             "era": ["before 325"], "region": ["Egypt"], "tradition": ["early church"],
             "finds": [{"what": "A shepherd loses a lamb.", "why": "Rare.", "address": found["ref"], "text": found["text"]}]}
    (tmp_path / "entries.jsonl").write_text(json.dumps(entry) + "\n")
    assert cards.build(tmp_path / "entries.jsonl", card) == (1, 1)
    assert cards.described(card, "lost lambs", 5) == [found["ref"]]
    assert cards.show(db, found["ref"])["text"] == found["text"]
    assert found["ref"] in cards.inside(card, db, "shepherds", "broken word")


def test_whole_package_checks_itself_and_notices_a_change(tmp_path, monkeypatch):
    from hl import package, whole
    texts = tmp_path / "texts"
    texts.mkdir()
    monkeypatch.setattr(whole, "TEXTS", texts)
    monkeypatch.setattr(package, "TEXTS", texts)
    write(texts, "nobody_test-book_1900.txt", PLAIN)
    db = tmp_path / "full.db"
    whole.build(db, 1)
    found = next(whole.search(db, "broken word", 1))
    (tmp_path / "files.csv").write_text("path,title,languages\nnobody_test-book_1900.txt,A Test Book,eng\n")
    (tmp_path / "entries.jsonl").write_text(json.dumps({"id": "nobody_test-book_1900", "file": "nobody_test-book_1900.txt", "title": "A Test Book",
                                                        "finds": [{"address": found["ref"], "text": found["text"]}]}) + "\n")
    out = tmp_path / "bag"
    package.write(db, tmp_path / "files.csv", tmp_path / "entries.jsonl", None, out)
    run = lambda *w: subprocess.run([sys.executable, str(out / "data" / "library.py"), *w], capture_output=True, text=True)
    assert run("check").returncode == 0
    assert "ready to search" in run("build").stdout
    assert found["ref"] in run("find", "broken word").stdout
    original = out / "data" / "originals" / "nobody_test-book_1900.txt"
    original.write_text(PLAIN.replace("broken", "mended"))
    assert run("check").returncode == 1
