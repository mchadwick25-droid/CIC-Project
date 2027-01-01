"""Search that also uses the catalogue: what each book is, and the passages a reader has already described in English.

python -m hl.cards build --entries entries.jsonl --db CARDS.db
The catalogue only adds ways in. Every file stays searchable without it, and what comes back is always a passage of the original.
"""
import argparse
import json
import re
import sqlite3
from pathlib import Path

from .ingest import clean
from .store import STOP, TEXTS, ref

SCHEMA = """CREATE TABLE books(n INTEGER PRIMARY KEY, file TEXT);
CREATE TABLE described(n INTEGER PRIMARY KEY, address TEXT);
CREATE VIRTUAL TABLE book_words USING fts5(title, inside, about, content='', tokenize="porter unicode61 remove_diacritics 2");
CREATE VIRTUAL TABLE passage_words USING fts5(what, english, book, content='', tokenize="porter unicode61 remove_diacritics 2");"""


def build(entries: Path, db: Path) -> tuple[int, int]:
    db.unlink(missing_ok=True)
    con, k = sqlite3.connect(db), 0
    con.executescript(SCHEMA)
    for n, e in enumerate(map(json.loads, entries.open()), 1):
        works = " ".join(f"{w.get('title', '')} {w.get('author', '')}" for w in e.get("works", []))
        inside = " ".join([*e.get("subjects", []), *e.get("people", []), *e.get("places", []), works])
        place = " ".join([*e["era"], *e["region"], *e["tradition"], e["kind"]])
        con.execute("INSERT INTO books VALUES(?,?)", (n, e["file"]))
        con.execute("INSERT INTO book_words(rowid,title,inside,about) VALUES(?,?,?,?)",
                    (n, f"{e['title']} {e.get('author', '')}", inside, f"{e['summary']} {e.get('good_for', '')} {place}"))
        for f in e.get("finds", []):
            k += 1
            con.execute("INSERT INTO described VALUES(?,?)", (k, f["address"]))
            con.execute("INSERT INTO passage_words(rowid,what,english,book) VALUES(?,?,?,?)",
                        (k, f"{f['what']} {f['why']}", f.get("english") or f["text"], f"{e['title']} {e.get('author', '')} {place}"))
    con.commit()
    return n, k


def query(q: str) -> str:
    return " OR ".join(f'"{w}"' for w in re.findall(r"\w+", q.lower()) if w not in STOP)


def described(cards: Path, q: str, k: int) -> list[str]:
    """Addresses of passages whose description or translation matches."""
    con = sqlite3.connect(cards)
    return [r[0] for r in con.execute("""SELECT d.address FROM (SELECT rowid r, bm25(passage_words,2.0,1.0,0.5) s FROM passage_words
        WHERE passage_words MATCH ? ORDER BY s LIMIT ?) JOIN described d ON d.n=r ORDER BY s""", (query(q), k))]


def inside(cards: Path, db: Path, about: str, q: str, books: int = 12, each: int = 3) -> list[str]:
    """The best passages inside the books whose entries match, taken book by book in turn."""
    names = [r[0] for r in sqlite3.connect(cards).execute("""SELECT b.file FROM (SELECT rowid r, bm25(book_words,2.0,1.5,1.0) s FROM book_words
        WHERE book_words MATCH ? ORDER BY s LIMIT ?) JOIN books b ON b.n=r ORDER BY s""", (query(about), books))]
    con, rows = sqlite3.connect(db), []
    for name in names:
        fid = con.execute("SELECT fid FROM files WHERE name=?", (name,)).fetchone()[0]
        lo, hi = con.execute("SELECT min(pid),max(pid) FROM passages WHERE fid=?", (fid,)).fetchone()
        hits = con.execute("SELECT rowid FROM fts WHERE fts MATCH ? AND rowid BETWEEN ? AND ? ORDER BY bm25(fts,1.0,0.3) LIMIT ?",
                           (query(q), lo, hi, each)).fetchall()
        rows.append([ref(Path(name).stem, *con.execute('SELECT start,"end" FROM passages WHERE pid=?', h).fetchone()) for h in hits])
    return [r[i] for i in range(each) for r in rows if i < len(r)]


def show(db: Path, address: str) -> dict:
    """The words at an address, in the same form `hl.whole.search` returns."""
    stem, span = address.rsplit(":", 1)
    a, b = map(int, span.split("-"))
    con = sqlite3.connect(db)
    fid, name, fmt, title = con.execute("SELECT fid,name,format,title FROM files WHERE name IN (?,?)", (stem + ".txt", stem + ".xml")).fetchone()
    path = con.execute("SELECT path FROM passages WHERE fid=? AND start=?", (fid, a)).fetchone()[0]
    raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
    return {"ref": address, "title": title, "section": path, "text": clean(raw[a:b], fmt != "plain")}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build"])
    ap.add_argument("--entries", type=Path, required=True)
    ap.add_argument("--db", type=Path, required=True)
    a = ap.parse_args()
    print("%d books, %d described passages" % build(a.entries, a.db))
