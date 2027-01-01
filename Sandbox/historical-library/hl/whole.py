"""Full-text search over every file in the Library, with no shelf, record or label needed.

The index keeps only addresses; passage text is cut from the original file when shown.
python -m hl.whole build --db FULL.db [--workers 2]
python -m hl.whole search --db FULL.db "captives ransom" [-k 10]
"""
import argparse
import json
import re
import sqlite3
import time
from multiprocessing import Pool
from pathlib import Path

from .ingest import clean, parse, word_count
from .store import STOP, TEXTS, ref

LANG = re.compile(r"-([a-z]{3}(?:-[a-z]{3})*)_")


def one(path: Path):
    try:
        p = parse(path)
    except Exception as e:  # reported, never skipped silently
        return path.name, str(e)[:200], None, None, None, []
    rows = [(x.start, x.end, p.sections[x.section].path[-200:], word_count(x.text), x.text) for x in p.passages]
    return path.name, None, p.sha256, p.fmt, p.meta.get("title", "")[:300], rows


def build(db: Path, workers: int) -> dict:
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.executescript("""PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
      CREATE TABLE files(fid INTEGER PRIMARY KEY, name TEXT, sha256 TEXT, format TEXT, title TEXT, error TEXT, lang TEXT);
      CREATE TABLE passages(pid INTEGER PRIMARY KEY, fid INT, start INT, "end" INT, words INT, path TEXT);
      CREATE VIRTUAL TABLE fts USING fts5(text, head, content='', tokenize="unicode61 remove_diacritics 2");""")
    files = sorted((p for p in TEXTS.iterdir() if p.suffix in (".txt", ".xml")), key=lambda p: -p.stat().st_size)
    t0, pid, chars = time.time(), 0, 0
    with Pool(workers) as pool:
        for n, (name, err, sha, fmt, title, rows) in enumerate(pool.imap_unordered(one, files), 1):
            m = LANG.search(name)
            con.execute("INSERT INTO files VALUES(?,?,?,?,?,?,?)", (n, name, sha, fmt, title, err, m.group(1) if m else "eng?"))
            for a, b, path, w, text in rows:
                pid += 1
                chars += len(text)
                con.execute("INSERT INTO passages VALUES(?,?,?,?,?,?)", (pid, n, a, b, w, path))
                con.execute("INSERT INTO fts(rowid,text,head) VALUES(?,?,?)", (pid, text, f"{title} {path}"))
            if n % 100 == 0:
                con.commit()
                print(n, len(files), pid, round(time.time() - t0), "s", flush=True)
    con.execute("CREATE INDEX place ON passages(fid, start)")
    con.commit()
    out = {"files": len(files), "errors": con.execute("SELECT count(*) FROM files WHERE error IS NOT NULL").fetchone()[0],
           "passages": pid, "clean_chars": chars, "words": con.execute("SELECT sum(words) FROM passages").fetchone()[0],
           "seconds": round(time.time() - t0), "db_bytes": db.stat().st_size}
    return out


def search(db: Path, q: str, k: int):
    con = sqlite3.connect(db)
    words = [w for w in re.findall(r"\w+", q.lower()) if w not in STOP]
    sql = """SELECT f.name,f.format,f.title,p.start,p."end",p.path FROM
             (SELECT rowid,bm25(fts,1.0,0.3) s FROM fts WHERE fts MATCH ? ORDER BY s LIMIT ?) r
             JOIN passages p ON p.pid=r.rowid JOIN files f ON f.fid=p.fid ORDER BY r.s"""
    for name, fmt, title, a, b, path in con.execute(sql, (" OR ".join(f'"{w}"' for w in words), k)):
        raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
        yield {"ref": ref(Path(name).stem, a, b), "title": title, "section": path, "text": clean(raw[a:b], fmt != "plain")}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "search"])
    ap.add_argument("query", nargs="?")
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("-k", type=int, default=10)
    a = ap.parse_args()
    if a.cmd == "build":
        print(json.dumps(build(a.db, a.workers)))
    else:
        t = time.time()
        for r in search(a.db, a.query, a.k):
            print(f"{r['ref']}\n  {r['title'][:90]} | {r['section'][-80:]}\n  {r['text'][:280]}\n")
        print(round(time.time() - t, 2), "s")
