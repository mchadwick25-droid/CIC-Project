"""Write the whole Library as plain files that any computer can check, read and search without our software.

python -m hl.package --db FULL.db --inventory files.csv --entries entries.jsonl [--witnesses witnesses.jsonl] [--also NAME=FOLDER ...] --out DIR
The layout follows BagIt (RFC 8493). Originals are copied byte for byte and never changed.
"""
import argparse
import csv
import gzip
import json
import shutil
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .bag import Incomplete, digest, making, stop_if
from .store import TEXTS

HOME = Path(__file__).resolve().parents[1]
FIELDS = ["edition_id", "file", "bytes", "sha256", "format", "title", "author", "written", "printed", "languages", "scan", "rights", "source_url"]


def write(db: Path, inventory: Path, entries: Path, witnesses: Path | None, out: Path, also: dict[str, Path] = {}) -> dict:
    for p in (db, inventory, entries, *([witnesses] if witnesses else []), *also.values()):
        if not p.exists():
            raise Incomplete(f"FAILED: {p} is not there")
    with making(out) as part:
        done = fill(part / "data", db, inventory, entries, witnesses, also)
    done["bytes"] = sum(p.stat().st_size for p in (out / "data").rglob("*") if p.is_file())
    return done


def fill(data: Path, db: Path, inventory: Path, entries: Path, witnesses: Path | None, also: dict[str, Path]) -> dict:
    (data / "originals").mkdir()
    con = sqlite3.connect(db)
    files = con.execute("SELECT fid,name,sha256,format FROM files ORDER BY name").fetchall()
    inv = {Path(r["path"]).name: r for r in csv.DictReader(inventory.open())}
    cards = {e["file"]: e for e in map(json.loads, entries.open())}
    stop_if([] if files else [str(db)], "an index with no files in it")
    names, ids = {f[1] for f in files}, {Path(f[1]).stem for f in files}
    stop_if(sorted(names - {p.name for p in TEXTS.iterdir()}), "originals that are not there")
    stop_if(sorted(inv.keys() - names), "files on the inventory that are not in the index")
    stop_if(sorted(cards.keys() - names), "catalogue entries with no file")
    told = [json.loads(x) for x in witnesses.open()] if witnesses else []
    stop_if([w["address"] for w in told if w["book"] not in ids], "witnesses with no file")
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda f: shutil.copyfile(TEXTS / f[1], data / "originals" / f[1]), files))
        same = list(pool.map(lambda f: digest(data / "originals" / f[1]) == f[2], files))
    stop_if([f[1] for f, ok in zip(files, same) if not ok], "originals that have changed since they were indexed")
    with (data / "editions.csv").open("w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, FIELDS)
        w.writeheader()
        for _, name, sha, fmt in files:
            e, r = cards.get(name, {}), inv.get(name, {})
            w.writerow({"edition_id": Path(name).stem, "file": name, "bytes": (TEXTS / name).stat().st_size, "sha256": sha, "format": fmt,
                        "title": e.get("title") or r.get("title", ""), **{k: e.get(k, "") for k in ("author", "written", "printed", "scan", "rights", "source_url")},
                        "languages": e.get("languages") or r.get("languages", "")})
    with gzip.open(data / "passages.csv.gz", "wt", newline="", encoding="utf-8", compresslevel=5) as h:
        w = csv.writer(h)
        w.writerow(["edition_id", "start", "end", "heading"])
        for fid, name, _, _ in files:
            w.writerows((Path(name).stem, *r) for r in con.execute('SELECT start,"end",path FROM passages WHERE fid=? ORDER BY pid', (fid,)))
    shutil.copyfile(entries, data / "catalogue.jsonl")
    if witnesses:
        shutil.copyfile(witnesses, data / "witnesses.jsonl")
    for name, folder in also.items():
        shutil.copytree(folder, data / name, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "entries.jsonl", "witnesses.jsonl"))
    shutil.copyfile(HOME / "portable" / "LIBRARY.md", data / "LIBRARY.md")
    shutil.copyfile(HOME / "portable" / "library.py", data / "library.py")
    return {"files": len(files), "catalogued": len(cards), "witnesses": len(told)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for name in ("db", "inventory", "entries", "out"):
        ap.add_argument(f"--{name}", type=Path, required=True)
    ap.add_argument("--witnesses", type=Path)
    ap.add_argument("--also", nargs="*", default=[], metavar="NAME=FOLDER", help="folders to carry along, such as the documents and the code")
    a = ap.parse_args()
    print(json.dumps(write(a.db, a.inventory, a.entries, a.witnesses, a.out, {n: Path(p) for n, p in (x.split("=", 1) for x in a.also)})))
