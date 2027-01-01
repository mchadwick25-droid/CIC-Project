"""Check this package and rebuild a searchable library from it. Standard library only."""
import csv
import hashlib
import html
import json
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def clean(raw, markup):
    if markup:
        raw = re.sub(r"<note\b.*?</note\s*>", " ", raw, flags=re.S | re.I)
        raw = html.unescape(re.sub(r"<[^>]*>", " ", raw, flags=re.S))
    raw = re.sub(r"(\w)[-\u00ad\u00ac]\s*\n\s*(\w)", r"\1\2", raw)
    raw = re.sub(r"\s+", " ", unicodedata.normalize("NFC", raw)).strip()
    return re.sub(r"\s+([,;:.!?])", r"\1", raw) if markup else raw


def rows(name):
    return [json.loads(x) for x in (DATA / name).read_text(encoding="utf-8").splitlines()]


def main(query):
    problems = []
    for line in (DATA.parent / "manifest-sha256.txt").read_text().splitlines():
        digest, name = line.split("  ", 1)
        p = DATA.parent / name
        if not p.exists() or sha(p.read_bytes()) != digest:
            problems.append(f"file changed or missing: {name}")
    editions = {r["edition_id"]: r for r in csv.DictReader((DATA / "editions.csv").open(encoding="utf-8"))}
    raw = {k: (DATA / "originals" / e["file"]).read_bytes() for k, e in editions.items()}
    problems += [f"original does not match its record: {k}" for k, e in editions.items() if sha(raw[k]) != e["sha256"]]
    raw = {k: v.decode("utf-8", errors="replace") for k, v in raw.items()}
    sections = {(s["edition_id"], s["n"]): s for s in rows("sections.jsonl")}
    db = sqlite3.connect(":memory:")
    db.execute("CREATE VIRTUAL TABLE p USING fts5(id UNINDEXED, head, text, tokenize='porter unicode61 remove_diacritics 2')")
    ids = set()
    for r in rows("passages.jsonl"):
        text = clean(raw[r["edition_id"]][r["start"]:r["end"]], editions[r["edition_id"]]["format"] != "plain")
        if sha(text.encode()) != r["text_sha256"]:
            problems.append(f"passage does not match: {r['id']}")
        if (r["edition_id"], r["section"]) not in sections:
            problems.append(f"passage has no section: {r['id']}")
        ids.add(r["id"])
        db.execute("INSERT INTO p VALUES(?,?,?)", (r["id"], sections[(r["edition_id"], r["section"])]["path"], text))
    links = [("record " + e["record_id"], p) for e in rows("evidence.jsonl") for p in e["passages"]]
    links += [("annotation", a["target"]) for a in rows("annotations.jsonl")]
    problems += [f"{a} points to a missing passage: {b}" for a, b in links if b not in ids]
    print(f"{len(editions)} editions, {len(ids)} passages, {len(links)} links checked; {len(problems)} problems")
    for p in problems[:20]:
        print("  ", p)
    if query:
        q = " OR ".join(f'"{w}"' for w in re.findall(r"\w+", query))
        for i, h, t in db.execute("SELECT id,head,text FROM p WHERE p MATCH ? ORDER BY bm25(p,0,0.3,1) LIMIT 5", (q,)):
            print(f"\n{i}\n  {h[-100:]}\n  {t[:300]}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(" ".join(sys.argv[1:])))
