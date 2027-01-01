"""One SQLite file: files, sections, passages and a full-text index."""
from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path

import yaml

from .ingest import clean, parse, word_count

ROOT = Path(__file__).resolve().parents[3]
TEXTS = ROOT / "cic" / "texts"
SCHEMA = """
CREATE TABLE files(file_id TEXT PRIMARY KEY, name TEXT, sha256 TEXT, format TEXT, lang TEXT, title TEXT,
  creator TEXT, rights TEXT, source TEXT, published TEXT, meta TEXT);
CREATE TABLE sections(file_id TEXT, n INT, label TEXT, path TEXT, title TEXT, start INT, PRIMARY KEY(file_id,n));
CREATE TABLE passages(pid INTEGER PRIMARY KEY, file_id TEXT, seq INT, start INT, "end" INT, section INT, text TEXT,
  words INT, layer TEXT, author TEXT, year_from INT, year_to INT, place TEXT, lang TEXT, stance TEXT);
CREATE INDEX p_file ON passages(file_id, seq);
CREATE TABLE shelves(file_id TEXT, shelf TEXT, role TEXT);
CREATE VIRTUAL TABLE fts USING fts5(text, head, content='', tokenize="unicode61 remove_diacritics 2");
"""
STOP = set("""a an and are as at be been but by can could did do does for from had has have he her him his how i if in
into is it its me my not of on or our she should so some than that the their them then there these they this those to
too was we were what when where which who whom why will with would you your about any am just like""".split())


def ref(file_id: str, start: int, end: int) -> str:
    return f"{file_id}:{start}-{end}"


def build(db: Path, sample: Path) -> dict:
    cfg = yaml.safe_load(sample.read_text())
    editorial = re.compile(cfg["editorial_pattern"])
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.executescript(SCHEMA)
    shelf_rows = read_shelves({f["file"] for f in cfg["files"]})
    for f in cfg["files"]:
        p = parse(TEXTS / f["file"])
        m = p.meta
        con.execute("INSERT INTO files VALUES(?,?,?,?,?,?,?,?,?,?,?)", (
            p.file_id, f["file"], p.sha256, p.fmt, f["lang"], m.get("title", ""), m.get("creator") or m.get("creator(s)", ""),
            m.get("rights", ""), m.get("source", ""), m.get("publication date") or m.get("date", ""),
            json.dumps(m, ensure_ascii=False)))
        con.executemany("INSERT INTO sections VALUES(?,?,?,?,?,?)",
                        [(p.file_id, i, s.label, s.path, s.title, s.start) for i, s in enumerate(p.sections)])
        con.executemany("INSERT INTO shelves VALUES(?,?,?)", [(p.file_id, s, r) for s, r in shelf_rows.get(f["file"], [])])
        for i, x in enumerate(p.passages):
            path = p.sections[x.section].path
            work = next(w for w in f["works"] if re.search(w["at"], path))
            layer = "editorial" if p.fmt == "thml" and editorial.search(path) else "text"
            lo, hi = work["composed"]
            cur = con.execute("INSERT INTO passages VALUES(NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                p.file_id, i, x.start, x.end, x.section, x.text, word_count(x.text), layer, work["author"],
                lo, hi, work["place"], f["lang"], work.get("stance", "insider")))
            con.execute("INSERT INTO fts(rowid,text,head) VALUES(?,?,?)", (cur.lastrowid, x.text, f"{work['author']} {path}"))
    con.commit()
    counts = {t: con.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in ("files", "sections", "passages", "shelves")}
    con.close()
    return counts


def read_shelves(names: set[str]) -> dict[str, list[tuple[str, str]]]:
    out: dict[str, set] = {}
    for y in sorted((ROOT / "cic" / "corpus-map").glob("*.yaml")):
        shelf = role = name = None
        for line in y.read_text().splitlines():
            if line.startswith("atlas_id:"):
                shelf = line.split(":", 1)[1].strip()
            elif line.startswith("- row_id:"):
                role = name = None
            elif line.startswith("  role:"):
                role = line.split(":", 1)[1].strip()
            elif line.startswith("  source_file:"):
                name = line.split(":", 1)[1].strip()
            if shelf and role and name in names:
                out.setdefault(name, set()).add((shelf, role))
                name = None
    return {k: sorted(v) for k, v in out.items()}


def verify(db: Path) -> dict:
    """Cut every passage again from the original file and compare."""
    import hashlib
    con = sqlite3.connect(db)
    bad = checked = changed = 0
    for fid, name, sha, fmt in con.execute("SELECT file_id,name,sha256,format FROM files").fetchall():
        data = (TEXTS / name).read_bytes()
        changed += hashlib.sha256(data).hexdigest() != sha
        raw = data.decode("utf-8", errors="replace")
        for a, b, t in con.execute('SELECT start,"end",text FROM passages WHERE file_id=?', (fid,)):
            checked += 1
            bad += clean(raw[a:b], fmt != "plain") != t
    return {"passages_checked": checked, "passages_that_do_not_match": bad, "files_changed": changed}
