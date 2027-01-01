"""Check the whole Library, build its search, and search it. Python 3 only, nothing to install."""
import csv
import gzip
import hashlib
import html
import itertools
import json
import re
import sqlite3
import sys
import unicodedata
from multiprocessing import Pool
from pathlib import Path

DATA = Path(__file__).resolve().parent
STOP = set("""a about am an and any are as at be been but by can could did do does for from had has have he her him his how i if
in into is it its just like me my not of on or our she should so some than that the their them then there these
they this those to too was we were what when where which who whom why will with would you your""".split())
csv.field_size_limit(10**9)


def clean(raw, markup):
    if markup:
        raw = re.sub(r"<note\b.*?</note\s*>", " ", raw, flags=re.S | re.I)
        raw = html.unescape(re.sub(r"<[^>]*>", " ", raw, flags=re.S))
    raw = re.sub(r"(\w)[-\u00ad\u00ac]\s*\n\s*(\w)", r"\1\2", raw)
    raw = re.sub(r"\s+", " ", unicodedata.normalize("NFC", raw)).strip()
    return re.sub(r"\s+([,;:.!?])", r"\1", raw) if markup else raw


def editions():
    return {r["edition_id"]: r for r in csv.DictReader((DATA / "editions.csv").open(encoding="utf-8"))}


def read(row):
    return (DATA / "originals" / row["file"]).read_bytes().decode("utf-8", errors="replace")


def fingerprint(line):
    digest, name = line.split("  ", 1)
    p = DATA.parent / name
    return None if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == digest else name


def quotes(job):
    row, wanted = job
    raw, bad = read(row), []
    for address, text in wanted:
        a, b = map(int, address.rsplit(":", 1)[1].split("-"))
        if text not in clean(raw[a:b], row["format"] != "plain"):
            bad.append(address)
    return bad


def check():
    known = editions()
    with Pool() as pool:
        bad = [x for x in pool.imap_unordered(fingerprint, (DATA.parent / "manifest-sha256.txt").read_text().splitlines(), 8) if x]
        wanted = {}
        for e in map(json.loads, (DATA / "catalogue.jsonl").open(encoding="utf-8")):
            wanted.setdefault(e["id"], []).extend((f["address"], f["text"]) for f in e.get("finds", []))
        extra = DATA / "witnesses.jsonl"
        for w in map(json.loads, extra.open(encoding="utf-8")) if extra.exists() else []:
            wanted.setdefault(w["book"], []).append((w["address"], w["original"]))
        lost = [k for k in wanted if k not in known]
        broken = [x for r in pool.imap_unordered(quotes, ((known[k], v) for k, v in wanted.items() if k in known), 4) for x in r]
    print(f"{len(known)} files, {sum(map(len, wanted.values()))} quoted passages checked")
    print(f"{len(bad)} files changed or missing, {len(lost)} descriptions without a file, {len(broken)} quotations that do not match")
    for x in [*bad, *lost, *broken][:20]:
        print("  ", x)
    return not (bad or lost or broken)


def cut(job):
    row, spans = job
    raw = read(row)
    return row["edition_id"], [(int(a), int(b), h, clean(raw[int(a):int(b)], row["format"] != "plain")) for a, b, h in spans]


def build():
    db, known, n = DATA / "library.db", editions(), 0
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.executescript("""PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
        CREATE TABLE passages(n INTEGER PRIMARY KEY, edition TEXT, start INT, "end" INT, heading TEXT);
        CREATE VIRTUAL TABLE words USING fts5(text, heading, content='', tokenize='unicode61 remove_diacritics 2');""")
    with gzip.open(DATA / "passages.csv.gz", "rt", newline="", encoding="utf-8") as h:
        rows = csv.reader(h)
        next(rows)
        jobs = ((known[k], [r[1:] for r in g]) for k, g in itertools.groupby(rows, key=lambda r: r[0]))
        with Pool() as pool:
            # a few books at a time, so that a small computer can do it
            for k, got in (r for some in iter(lambda: list(itertools.islice(jobs, 24)), []) for r in pool.imap(cut, some)):
                for a, b, head, text in got:
                    n += 1
                    con.execute("INSERT INTO passages VALUES(?,?,?,?,?)", (n, k, a, b, head))
                    con.execute("INSERT INTO words(rowid,text,heading) VALUES(?,?,?)", (n, text, f"{known[k]['title']} {head}"))
    con.commit()
    print(f"{n} passages ready to search")


def find(query, k=8):
    known = editions()
    q = " OR ".join(f'"{w}"' for w in re.findall(r"\w+", query.lower()) if w not in STOP)
    for e, a, b, h in sqlite3.connect(DATA / "library.db").execute("""SELECT edition,start,"end",heading FROM
            (SELECT rowid r, bm25(words,1.0,0.3) s FROM words WHERE words MATCH ? ORDER BY s LIMIT ?) JOIN passages ON n=r ORDER BY s""", (q, k)):
        print(f"{known[e]['title'][:100]}\n{e}:{a}-{b}\n{clean(read(known[e])[a:b], known[e]['format'] != 'plain')[:400]}\n")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "check"
    if what == "check":
        sys.exit(not check())
    build() if what == "build" else find(" ".join(sys.argv[2:]))
