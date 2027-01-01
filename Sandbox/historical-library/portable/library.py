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


MADE_HERE = {"data/library.db", "data/library.common.json"}


def unlisted(lines):
    """What the list leaves out: an edition with no original on it, or a file nobody listed."""
    listed = {name: s for s, name in (x.split("  ", 1) for x in lines)}
    there = {p.relative_to(DATA.parent).as_posix() for p in DATA.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    lost = [f"data/originals/{r['file']}" for r in editions().values() if listed.get(f"data/originals/{r['file']}") != r["sha256"]]
    return sorted({*lost, *(there - listed.keys() - MADE_HERE)})


def check():
    known = editions()
    lines = (DATA.parent / "manifest-sha256.txt").read_text(encoding="utf-8").splitlines()
    if not lines or not known:
        print("FAILED: the list of files is empty")
        return False
    with Pool() as pool:
        bad = [x for x in pool.imap_unordered(fingerprint, lines, 8) if x]
        bad += [x for x in unlisted(lines) if x not in bad]
        wanted = {}
        for e in map(json.loads, (DATA / "catalogue.jsonl").open(encoding="utf-8")):
            wanted.setdefault(e["id"], []).extend((f["address"], f["text"]) for f in e.get("finds", []))
        extra = DATA / "witnesses.jsonl"
        for w in map(json.loads, extra.open(encoding="utf-8")) if extra.exists() else []:
            wanted.setdefault(w["book"], []).append((w["address"], w["original"]))
        lost = [k for k in wanted if k not in known]
        broken = [x for r in pool.imap_unordered(quotes, ((known[k], v) for k, v in wanted.items() if k in known and (DATA / "originals" / known[k]["file"]).is_file()), 4) for x in r]
    print(f"{len(known)} files, {sum(map(len, wanted.values()))} quoted passages checked")
    print(f"{len(bad)} files changed, missing or not listed, {len(lost)} descriptions without a file, {len(broken)} quotations that do not match")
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


def common(con):
    """Words in so many passages that they do not help to tell them apart."""
    kept = DATA / "library.common.json"
    if not kept.exists():
        con.execute("CREATE VIRTUAL TABLE temp.seen USING fts5vocab(main, words, row)")
        kept.write_text(json.dumps([r[0] for r in con.execute("SELECT term FROM temp.seen WHERE doc>=120000")]))
    return set(json.loads(kept.read_text()))


def ranked(con, text, endings, usual, k=100):
    got = [w for w in dict.fromkeys(re.findall(r"\w+", text.lower())) if w not in STOP and len(w) > 1 and bare(w) not in usual]
    terms = [f'"{w[:-2]}"*' if endings and len(w) > 7 else f'"{w}"' for w in got]
    return [r[0] for r in con.execute("SELECT rowid FROM words WHERE words MATCH ? ORDER BY bm25(words,1.0,0.3) LIMIT ?", (" OR ".join(terms), k))] if terms else []


def bare(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))


def together(lists):
    score = {}
    for got in lists:
        for place, n in enumerate(got):
            score[n] = score.get(n, 0) + 1 / (10 + place)
    return sorted(score, key=lambda n: -score[n])


def find(ways, k=8):
    """Each way is the question again: in other words, or in Latin, Greek, French, German and so on. The answers are put together."""
    con, known = sqlite3.connect(DATA / "library.db"), editions()
    usual = common(con)
    lists = [ranked(con, ways[0], False, usual)] + [together([ranked(con, w, False, usual), ranked(con, w, True, usual)]) for w in ways[1:]]
    for n in together(lists)[:k]:
        e, a, b, h = con.execute('SELECT edition,start,"end",heading FROM passages WHERE n=?', (n,)).fetchone()
        print(f"{known[e]['title'][:100]}\n{e}:{a}-{b}\n{clean(read(known[e])[a:b], known[e]['format'] != 'plain')[:400]}\n")


def show(address, around=600):
    """One passage, with what stands before and after it."""
    edition, span = address.rsplit(":", 1)
    a, b = map(int, span.split("-"))
    row = editions()[edition]
    raw = read(row)
    for name, text in (("before", raw[max(0, a - around):a]), ("PASSAGE", raw[a:b]), ("after", raw[b:b + around])):
        print(f"[{name}] {clean(text, row['format'] != 'plain')}\n")


def about(name):
    """Everything in every collection that is linked to a person, church, council, story, film or work."""
    place = next(p for p in (DATA / "collections", DATA) if (p / "relationships.jsonl").exists())
    get = lambda f: [json.loads(x) for x in (place / (f + ".jsonl")).open(encoding="utf-8")]
    label, hits, want = {}, [], bare(name)
    for f in ("tree", "people", "works", "films", "research", "recordings", "pictures"):
        for r in get(f):
            label[r["id"]] = r.get("name") or r.get("title") or r.get("caption") or r.get("path")
            if f in ("tree", "people", "works", "films") and want in bare(" ".join([str(label[r["id"]]), r.get("original_title") or ""])):
                hits.append(r["id"])
    near, links = {}, get("relationships")
    sure = {"is the same person as", "is about", "wrote or issued", "is a copy of", "contains"}
    wide = set(hits)
    for r in links:
        if r["link"] in sure and r["to"] in hits and r["from"].startswith(("person:", "film:")):
            wide.add(r["from"])
        if r["link"] in sure and r["from"] in hits and r["to"].startswith(("tree:", "work:")):
            wide.add(r["to"])
    for r in links:
        for one, other in ((r["from"], r["to"]), (r["to"], r["from"])):
            if one in wide:
                near.setdefault(other.split(":")[0], {}).setdefault(other, (r["link"], r["state"]))
    print(f"{name}: " + "; ".join(str(label.get(h, h)) for h in sorted(wide)) + "\n")
    for kind, found in sorted(near.items()):
        print(f"{kind} ({len(found)})")
        for key, (how, state) in sorted(found.items(), key=lambda x: x[1][1] != "recorded")[:12]:
            print(f"  {str(label.get(key, key))[:110]}  [{how}, {state}]  {key}")


if __name__ == "__main__":
    what, rest = (sys.argv + ["check"])[1], sys.argv[2:]
    if what == "check":
        sys.exit(not check())
    {"build": build, "find": lambda: find(rest), "show": lambda: show(rest[0]), "about": lambda: about(" ".join(rest))}[what]()
