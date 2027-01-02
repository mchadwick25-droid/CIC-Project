"""A story session gets the Library whole or not at all, and can only read it."""
import csv
import gzip
import hashlib
import json
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "portable")]
from hl import archive, bag, ready_search  # noqa: E402

BOOKS = {"sickness": "The brethren visited the sick without fear of the danger.\n\nThey washed the dead and buried them with care.\n",
         "latin": "Fratres aegrotos sine timore visitabant.\n\nMortuos lavabant et sepeliebant.\n"}


@pytest.fixture
def store(tmp_path):
    """A small Library with its search, packed the way the real one is."""
    lib = tmp_path / "library"
    (lib / "data/originals").mkdir(parents=True)
    shutil.copy(ROOT / "portable/library.py", lib / "data")
    fields = "edition_id file bytes sha256 format title author written printed languages scan rights source_url".split()
    with (lib / "data/editions.csv").open("w", newline="") as f, gzip.open(lib / "data/passages.csv.gz", "wt", newline="") as g, (lib / "data/catalogue.jsonl").open("w") as c:
        sheet, cuts = csv.DictWriter(f, fields), csv.writer(g)
        sheet.writeheader(), cuts.writerow(["edition", "start", "end", "heading"])
        for name, text in BOOKS.items():
            (lib / f"data/originals/{name}.txt").write_text(text)
            sheet.writerow({"edition_id": name, "file": f"{name}.txt", "sha256": hashlib.sha256(text.encode()).hexdigest(), "format": "plain", "title": name})
            cut = text.index("\n\n") + 2
            cuts.writerows([[name, 0, cut, ""], [name, cut, len(text), ""]])
            c.write(json.dumps({"id": name, "file": f"{name}.txt", "title": name, "summary": "A letter."}) + "\n")
    bag.seal(lib)
    there = tmp_path / "store"
    archive.pack({"library": lib}, there / "v1", "v1", {})
    subprocess.run([sys.executable, lib / "data/library.py", "build"], check=True, capture_output=True)
    (lib / "data/library.common.json").write_text("[]")
    ready_search.main(lib, there / "search-v1")
    return there


@pytest.fixture
def ask(store, tmp_path, monkeypatch):
    import ask
    import recover
    home = tmp_path / "home"
    monkeypatch.setattr(ask, "HOME", home)
    monkeypatch.setattr(ask, "DATA", home / "library/data")
    monkeypatch.setattr(ask, "LOG", home / "questions.jsonl")
    monkeypatch.delitem(sys.modules, "library", raising=False)
    ask.bring = lambda: ask.ready(lambda folder: recover.Folder(store / folder))
    yield ask
    sys.path[:] = [p for p in sys.path if p != str(ask.DATA)]
    sys.modules.pop("library", None)


def test_a_question_gets_the_original_words_and_is_noted(ask, capsys):
    ask.bring()
    got = ask.find(["who visited the sick", "aegrotos visitabant"])
    assert {g["address"].split(":")[0] for g in got[:2]} == {"sickness", "latin"}
    place, span = got[0]["address"].split(":")
    a, b = map(int, span.split("-"))
    assert BOOKS[place][a:b].strip() == got[0]["text"]
    ask.main("find", ["who visited the sick"])
    ask.main("helped", ["1", "yes"])
    assert [json.loads(x)["n"] for x in ask.LOG.read_text().splitlines()] == [1, 1]
    capsys.readouterr()
    ask.main("show", [got[0]["address"]])
    ask.main("book", [got[0]["address"]])
    said = capsys.readouterr().out
    assert got[0]["text"] in said and "summary: A letter." in said


def test_the_library_cannot_be_written(ask):
    ask.bring()
    assert all(not p.stat().st_mode & stat.S_IWUSR for p in ask.DATA.rglob("*") if p.is_file())
    with pytest.raises(SystemExit):
        ask.main("build", [])


@pytest.mark.parametrize("folder", ["v1", "search-v1"])
def test_a_damaged_piece_leaves_nothing_behind(ask, store, folder):
    one = next(p for p in sorted((store / folder).iterdir()) if p.name != "index.json")
    data = bytearray(one.read_bytes())
    data[-9] ^= 1
    one.write_bytes(data)
    with pytest.raises(SystemExit):
        ask.bring()
    assert not ask.DATA.exists()
    with pytest.raises(SystemExit, match="go on without it"):
        ask.find(["anything"])
