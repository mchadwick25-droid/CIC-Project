"""Search every held text at once, in any language, for passages that speak to one point.

python Sandbox/library-conflicts/across.py build <index folder>
python Sandbox/library-conflicts/across.py find <index folder> "dionys* alexandr* bishop|episcop*|eveque|bischof" [...more queries]
python Sandbox/library-conflicts/across.py read <text file name> <first line> <last line>

In a query every word group must be present in one window of text. `|` separates alternatives, `*` ends a stem.
Accents, case, u/v and i/j do not matter. The index is words only: no model, no network, rebuilt in minutes.
"""
import argparse
import multiprocessing
import pathlib
import re
import sqlite3
import unicodedata

TEXTS = pathlib.Path(__file__).resolve().parents[2] / "cic" / "texts"
SHARDS, SIZE, STEP = 16, 1600, 1200
TAG = re.compile(r"<[^>]{0,400}>")
LETTERS = str.maketrans({"v": "u", "j": "i", "ſ": "s", "ß": "ss", "æ": "ae", "œ": "oe", "ς": "σ", "ϑ": "θ", "­": None})


MARKS = re.compile("[\u0300-\u036f\u0483-\u0487\u0591-\u05c7\u064b-\u065f\u0670\u0711\u0730-\u074a]+")


def fold(text):
    text = text.lower()
    if text.isascii():
        return text.replace("v", "u").replace("j", "i")
    return MARKS.sub("", unicodedata.normalize("NFKD", text.translate(LETTERS)))


def windows(path):
    """(first line, last line, text) for overlapping windows; long lines are cut, tags dropped, split words joined."""
    pieces = []
    with path.open(encoding="utf-8", errors="replace") as handle:
        for number, line in enumerate(handle, 1):
            if path.suffix == ".xml":
                line = TAG.sub(" ", line)
            line = line.strip()
            pieces += [(number, line[i:i + STEP]) for i in range(0, len(line), STEP)]
    start = 0
    while start < len(pieces):
        end, length = start, 0
        while end < len(pieces) and length < SIZE:
            length += len(pieces[end][1]) + 1
            end += 1
        text = "\n".join(p[1] for p in pieces[start:end])
        yield pieces[start][0], pieces[end - 1][0], re.sub(r"[-¬]\n", "", text)
        if end >= len(pieces):
            return
        step = 0
        while start < end - 1 and step < STEP:
            step += len(pieces[start][1]) + 1
            start += 1
        if not step:
            start = end


def build_shard(job):
    target, names = job
    target.unlink(missing_ok=True)
    db = sqlite3.connect(target)
    db.executescript("PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; PRAGMA cache_size=-400000;"
                     "CREATE TABLE place(id INTEGER PRIMARY KEY, file TEXT, first INT, last INT);"
                     "CREATE VIRTUAL TABLE words USING fts5(t, content='', tokenize='unicode61');")
    ident = 0
    for name in names:
        for first, last, text in windows(TEXTS / name):
            ident += 1
            db.execute("INSERT INTO place VALUES(?,?,?,?)", (ident, name, first, last))
            db.execute("INSERT INTO words(rowid, t) VALUES(?,?)", (ident, fold(text)))
        db.commit()
    db.close()
    return ident


def build(folder):
    folder.mkdir(parents=True, exist_ok=True)
    held = sorted((p for p in TEXTS.iterdir() if p.suffix in (".txt", ".xml")), key=lambda p: -p.stat().st_size)
    jobs = [(folder / f"words{n}.db", [p.name for p in held[n::SHARDS]]) for n in range(SHARDS)]
    with multiprocessing.Pool() as pool:
        print(len(held), "texts,", sum(pool.map(build_shard, jobs, chunksize=1)), "windows")


def expression(query):
    groups = []
    for group in query.split():
        words = []
        for word in group.split("|"):
            stem = fold(word.rstrip("*"))
            stem = re.sub(r"[^\w]+", " ", stem).strip()
            if stem:
                words.append(f'"{stem}"' + ("*" if word.endswith("*") else ""))
        if words:
            groups.append("(" + " OR ".join(words) + ")")
    return " AND ".join(groups)


def find(folder, query, limit=12, per_file=2, only=None, without=None):
    rows = []
    match = expression(query)
    for shard in sorted(folder.glob("words*.db")):
        db = sqlite3.connect(f"file:{shard}?mode=ro", uri=True)
        rows += db.execute("SELECT rank, file, first, last FROM words JOIN place ON place.id = words.rowid "
                           "WHERE words MATCH ? ORDER BY rank LIMIT 3000", (match,)).fetchall()
        db.close()
    rows.sort()
    kept, count = [], {}
    for _, name, first, last in rows:
        if (only and only not in name) or (without and without in name) or count.get(name, 0) >= per_file:
            continue
        if any(n == name and f <= last and first <= l for n, f, l in kept):
            continue
        count[name] = count.get(name, 0) + 1
        kept.append((name, first, last))
        if len(kept) == limit:
            break
    return kept, len({r[1] for r in rows})


def lines(name, first, last):
    with (TEXTS / pathlib.Path(name).name).open(encoding="utf-8", errors="replace") as handle:
        for number, line in enumerate(handle, 1):
            if number > last:
                return
            if number >= first:
                yield number, line.strip()


def glimpse(name, first, last, query, width=420):
    """The stretch of the window that holds most of the query's words."""
    stems = [[fold(w.rstrip("*")) for w in g.split("|") if w.strip("*")] for g in query.split()]
    text = [(n, re.sub(r"\s+", " ", TAG.sub(" ", t))) for n, t in lines(name, first, last) if t]
    flat, starts = "", []
    for number, line in text:
        starts.append((len(flat), number))
        flat += line + " "
    folded = "".join(fold(c)[:1] or c for c in flat)
    best = max(range(0, max(1, len(flat) - width + 60), 60),
               key=lambda i: sum(any(s in folded[i:i + width] for s in g) for g in stems))
    number = max((s for s in starts if s[0] <= best), default=(0, first))[1]
    return number, flat[best:best + width].strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="do", required=True)
    sub.add_parser("build").add_argument("index", type=pathlib.Path)
    f = sub.add_parser("find")
    f.add_argument("index", type=pathlib.Path)
    f.add_argument("query", nargs="+")
    f.add_argument("--limit", type=int, default=10)
    f.add_argument("--per-file", type=int, default=2)
    f.add_argument("--only", help="part of a text's file name")
    f.add_argument("--without", help="part of a text's file name")
    r = sub.add_parser("read")
    r.add_argument("text")
    r.add_argument("first", type=int)
    r.add_argument("last", type=int)
    args = parser.parse_args()
    if args.do == "build":
        build(args.index)
    elif args.do == "read":
        for number, line in lines(args.text, args.first, min(args.last, args.first + 150)):
            if line:
                print(f"{number}: {line[:3000]}")
    else:
        for query in args.query:
            kept, texts = find(args.index, query, args.limit, args.per_file, args.only, args.without)
            print(f"== {query}  [{texts} texts]")
            for name, first, last in kept:
                number, words = glimpse(name, first, last, query)
                print(f"{name}:{number}  {words}")


if __name__ == "__main__":
    main()
