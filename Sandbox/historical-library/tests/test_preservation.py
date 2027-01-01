"""A package with anything missing, changed or left out must fail, and must never take the place of a good one."""
import csv
import hashlib
import json
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hl import bag, package  # noqa: E402

LISTS = ("pictures", "recordings", "research", "site_images")


def git(repo, *what, data=None):
    return subprocess.run(["git", "-C", repo, *what], input=data, capture_output=True, check=True).stdout.decode().strip()


@pytest.fixture
def lists(tmp_path):
    """A small repository, and lists that name one file of each kind in it."""
    repo, place = tmp_path / "repo", tmp_path / "lists"
    repo.mkdir(), place.mkdir()
    git(repo, "init", "-q")
    blob = {n: git(repo, "hash-object", "-w", "--stdin", data=n.encode()) for n in (*LISTS, "films")}
    for n in LISTS:
        (place / f"{n}.jsonl").write_text(json.dumps({"git": blob[n], "id": n, "path": n + ".bin", "branch": "main"}) + "\n")
    (place / "films.jsonl").write_text(json.dumps({"id": "film", "path": "film", "branch": "main", "parts": {"words.json": blob["films"]}}) + "\n")
    return repo, place, tmp_path / "out"


def carry(repo, place, out):
    return subprocess.run([sys.executable, ROOT / "collections/carry.py", "--collections", place, "--git", repo, "--to", out], capture_output=True, text=True)


def test_a_whole_collection_is_carried_and_checks_out(lists):
    repo, place, out = lists
    done = carry(*lists)
    assert done.returncode == 0, done.stderr
    assert bag.problems(out) == []
    assert len(list(csv.DictReader((place / "assets.csv").open()))) == 5


def test_a_missing_asset_fails_and_leaves_no_package(lists):
    repo, place, out = lists
    (place / "assets.csv").write_text("the last good list")
    (place / "pictures.jsonl").write_text(json.dumps({"git": "0" * 40, "id": "lost", "path": "lost.jpg", "branch": "main"}) + "\n")
    done = carry(*lists)
    assert done.returncode != 0 and "lost.jpg" in done.stderr
    assert not out.exists()
    assert (place / "assets.csv").read_text() == "the last good list"


def test_every_asset_missing_fails(lists, tmp_path):
    repo, place, out = lists
    empty = tmp_path / "empty"
    empty.mkdir()
    git(empty, "init", "-q")
    assert carry(empty, place, out).returncode != 0 and not out.exists()
    assert carry(tmp_path / "nowhere", place, tmp_path / "out2").returncode != 0


@pytest.mark.parametrize("how", ["empty", "gone"])
def test_an_incomplete_collection_fails(lists, how):
    repo, place, out = lists
    (place / "recordings.jsonl").write_text("") if how == "empty" else (place / "recordings.jsonl").unlink()
    assert carry(*lists).returncode != 0 and not out.exists()


def test_an_incomplete_package_cannot_replace_a_good_one(lists):
    repo, place, out = lists
    assert carry(*lists).returncode == 0
    before = (out / "manifest-sha256.txt").read_text()
    (place / "pictures.jsonl").write_text(json.dumps({"git": "0" * 40, "id": "lost", "path": "lost.jpg", "branch": "main"}) + "\n")
    assert carry(*lists).returncode != 0
    assert (out / "manifest-sha256.txt").read_text() == before and bag.problems(out) == []


def spoil(folder, how):
    one = next(p for p in sorted((folder / "data").rglob("*")) if p.is_file())
    sheet = folder / "manifest-sha256.txt"
    if how == "changed":
        one.write_bytes(one.read_bytes() + b".")
    elif how == "missing":
        one.unlink()
    elif how == "not listed":
        (folder / "data/extra.txt").write_text("x")
    elif how == "empty list":
        sheet.write_text("")
    elif how == "no list":
        sheet.unlink()


SPOILED = ["changed", "missing", "not listed", "empty list", "no list"]


@pytest.mark.parametrize("how", SPOILED)
def test_a_spoiled_folder_is_noticed(tmp_path, how):
    with bag.making(tmp_path / "good") as part:
        (part / "data/a.txt").write_text("a")
        (part / "data/b.txt").write_text("b")
    assert bag.problems(tmp_path / "good") == []
    spoil(tmp_path / "good", how)
    assert bag.problems(tmp_path / "good")
    assert subprocess.run([sys.executable, "-m", "hl.bag", tmp_path / "good"], cwd=ROOT, capture_output=True).returncode != 0


@pytest.fixture
def library(tmp_path, monkeypatch):
    """A Library of two small books, with its index, inventory and catalogue."""
    texts = tmp_path / "texts"
    texts.mkdir()
    monkeypatch.setattr(package, "TEXTS", texts)
    db = sqlite3.connect(tmp_path / "full.db")
    db.executescript('CREATE TABLE files(fid,name,sha256,format); CREATE TABLE passages(pid INTEGER PRIMARY KEY,fid,start,"end",path);')
    for n, text in enumerate(("One small book.", "Another small book.")):
        (texts / f"book{n}.txt").write_text(text)
        db.execute("INSERT INTO files VALUES(?,?,?,'plain')", (n, f"book{n}.txt", hashlib.sha256(text.encode()).hexdigest()))
        db.execute("INSERT INTO passages VALUES(NULL,?,0,?,'')", (n, len(text)))
    db.commit()
    (tmp_path / "files.csv").write_text("path,title,languages\nbook0.txt,One,eng\nbook1.txt,Two,eng\n")
    (tmp_path / "entries.jsonl").write_text(json.dumps({"id": "book0", "file": "book0.txt", "title": "One", "finds": [{"address": "book0:0-15", "text": "One small book."}]}) + "\n")
    (tmp_path / "witnesses.jsonl").write_text(json.dumps({"book": "book1", "address": "book1:0-19", "original": "Another small book."}) + "\n")
    return lambda out="pack": package.write(tmp_path / "full.db", tmp_path / "files.csv", tmp_path / "entries.jsonl", tmp_path / "witnesses.jsonl", tmp_path / out)


def test_the_whole_library_package_is_made_and_checks_itself(library, tmp_path):
    assert library()["files"] == 2
    done = subprocess.run([sys.executable, tmp_path / "pack/data/library.py", "check"], capture_output=True, text=True)
    assert done.returncode == 0 and "2 files, 2 quoted passages" in done.stdout


@pytest.mark.parametrize("how", ["original gone", "original changed", "witness without a book", "entry without a book"])
def test_a_library_with_something_wrong_is_not_packaged(library, tmp_path, how):
    if how == "original gone":
        (tmp_path / "texts/book1.txt").unlink()
    elif how == "original changed":
        (tmp_path / "texts/book1.txt").write_text("Another book.")
    elif how == "witness without a book":
        (tmp_path / "witnesses.jsonl").write_text(json.dumps({"book": "gone", "address": "gone:0-1", "original": "A"}))
    else:
        (tmp_path / "entries.jsonl").write_text(json.dumps({"id": "gone", "file": "gone.txt"}))
    with pytest.raises(SystemExit) as stop:
        library()
    assert stop.value.code and not (tmp_path / "pack").exists()


@pytest.mark.parametrize("how", SPOILED)
def test_the_library_notices_when_it_is_spoiled(library, tmp_path, how):
    library()
    spoil(tmp_path / "pack", how)
    assert subprocess.run([sys.executable, tmp_path / "pack/data/library.py", "check"], capture_output=True).returncode != 0


def test_a_missing_original_is_named(library, tmp_path):
    library()
    (tmp_path / "pack/data/originals/book0.txt").unlink()
    done = subprocess.run([sys.executable, tmp_path / "pack/data/library.py", "check"], capture_output=True, text=True)
    assert done.returncode == 1 and "data/originals/book0.txt" in done.stdout and not done.stderr


def test_archives_come_back_the_same_and_damage_is_noticed(library, tmp_path):
    sys.path.insert(0, str(ROOT / "portable"))
    import recover
    from hl import archive
    library()
    store = tmp_path / "store"
    archive.pack({"library": tmp_path / "pack"}, store, "v1", {"commit": "x"})
    recover.fetch(recover.Folder(store), tmp_path / "back")
    assert bag.problems(tmp_path / "back/library") == []
    with pytest.raises(SystemExit):
        archive.pack({"library": tmp_path / "pack"}, store, "v1", {})
    one = next(store.glob("*.tar.gz"))
    whole = one.read_bytes()
    one.write_bytes(whole[:-9] + b"123456789")
    with pytest.raises(SystemExit):
        recover.fetch(recover.Folder(store), tmp_path / "back2")
    one.unlink()
    with pytest.raises(SystemExit):
        recover.fetch(recover.Folder(store), tmp_path / "back3")
    shutil.rmtree(tmp_path / "pack")
