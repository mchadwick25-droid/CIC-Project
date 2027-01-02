"""Ask the Library a question. Python 3.12 or later, nothing to install. Nothing here can change the Library.

python3 ask.py ready                                  once per session: brings the texts and the ready-made search from storage
python3 ask.py find "the question" "other words" ...  the passages that fit best; each extra wording can be in another language
python3 ask.py show ADDRESS                           one passage, with what stands before and after it
python3 ask.py book NAME                              what a book is, who speaks in it, when, and its rights
python3 ask.py helped NUMBER yes|partly|no            notes whether a question was helped

`ready` needs R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY and R2_ACCOUNT_ID. The texts go in the folder library-search,
beside this file, or where LIBRARY_HOME says. Every question is kept there in questions.jsonl.
"""
import gzip
import json
import os
import shutil
import sqlite3
import sys
import tarfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

HOME = Path(os.environ.get("LIBRARY_HOME") or Path(__file__).resolve().parent / "library-search")
DATA, LOG = HOME / "library/data", HOME / "questions.jsonl"
BUCKET, TEXTS, SEARCH = "historical-library", "v1", "search-v1"


def texts(job):
    from recover import digest
    path, want, to = job
    if digest(path) != want:
        return path.name
    with tarfile.open(path) as tar:
        tar.extractall(to, filter="data")
    path.unlink()


def piece(job):
    from recover import digest
    path, want, db, start = job
    if digest(path) != want:
        return path.name
    with gzip.open(path) as part, open(db, "r+b") as out:
        out.seek(start)
        shutil.copyfileobj(part, out, 1 << 22)
    path.unlink()


def ready(store):
    """Everything is brought into an unfinished folder first, so a broken download is never mistaken for the Library."""
    if DATA.exists():
        return print("The Library is ready.")
    new = HOME.with_name(HOME.name + ".unfinished")
    shutil.rmtree(new, ignore_errors=True)
    new.mkdir(parents=True)
    lists = {}
    for folder in (TEXTS, SEARCH):
        store(folder).get("index.json", new / "list.json")
        lists[folder] = json.loads((new / "list.json").read_text())
    (new / "list.json").unlink()
    books = [a for a in lists[TEXTS]["archives"] if a["name"].startswith("library-")]
    found = lists[SEARCH]
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(lambda x: store(x[0]).get(x[1]["name"], new / x[1]["name"]), [(TEXTS, a) for a in books] + [(SEARCH, a) for a in found["archives"]]))
    db = new / "library.db"
    with open(db, "wb") as out:
        out.truncate(found["bytes"])
    with ProcessPoolExecutor() as pool:
        bad = [*pool.map(texts, [(new / a["name"], a["sha256"], new) for a in books]), *pool.map(piece, [(new / a["name"], a["sha256"], db, a["start"]) for a in found["archives"]])]
    from recover import digest
    data = new / "library/data"
    if any(bad) or digest(new / "library/manifest-sha256.txt") != found["texts"] or digest(db) != found["sha256"]:
        sys.exit("FAILED: part of the Library came back damaged: " + ", ".join(filter(None, bad)))
    db.rename(data / "library.db")
    (data / "library.common.json").write_text(json.dumps(found["common"]))
    for p in data.rglob("*"):
        if p.is_file():
            p.chmod(0o444)
    HOME.mkdir(exist_ok=True)
    (new / "library").rename(HOME / "library")
    shutil.rmtree(new)
    print("The Library is ready.")


def library():
    if not DATA.exists():
        sys.exit("The Library is not here. Run `python3 ask.py ready`, or go on without it.")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(DATA))
    import library as lib
    return lib


def entry(lib, name):
    with open(DATA / "catalogue.jsonl", encoding="utf-8") as f:
        for line in f:
            if name in line[:400] and name in ((e := json.loads(line))["id"], e["file"]):
                return e
    return {}


def find(ways, k=8):
    lib = library()
    con, known = sqlite3.connect(f"file:{DATA / 'library.db'}?mode=ro", uri=True), lib.editions()
    usual = lib.common(con)
    lists = [lib.ranked(con, ways[0], False, usual)]
    lists += [lib.together([lib.ranked(con, w, False, usual), lib.ranked(con, w, True, usual)]) for w in ways[1:]]
    got = []
    for n in lib.together(lists)[:k]:
        name, a, b, head = con.execute('SELECT edition,start,"end",heading FROM passages WHERE n=?', (n,)).fetchone()
        got.append({"address": f"{name}:{a}-{b}", "heading": head, "text": lib.clean(lib.read(known[name])[a:b], known[name]["format"] != "plain"), **{x: known[name][x] for x in ("title", "author", "written", "printed", "scan")}})
    return got


def note(line):
    HOME.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")


def asked():
    return sum('"ways"' in x for x in LOG.open(encoding="utf-8")) if LOG.exists() else 0


def main(what, rest):
    if what == "ready":
        from recover import Bucket
        account = os.environ.get("R2_ACCOUNT_ID") or sys.exit("FAILED: set R2_ACCOUNT_ID first. Go on without the search.")
        ready(lambda folder: Bucket(account, BUCKET, folder))
    elif what == "find" and rest:
        got = find(rest)
        note({"n": asked() + 1, "ways": rest, "found": [g["address"] for g in got]})
        print(f"Question {asked()}" + ("" if got else ": nothing found") + "\n")
        for g in got:
            when = f"{g['author'] or 'author not named'}; written {g['written'] or 'date not recorded'}; printed {g['printed'] or 'date not recorded'}"
            print(f"{g['address']}\n  {g['title'][:140]}\n  {when}{'; poor scan' if g['scan'] == 'poor' else ''}\n  {g['heading'][:140]}\n  {g['text'][:500]}\n")
    elif what == "show" and len(rest) == 1:
        try:
            library().show(rest[0])
        except (KeyError, ValueError):
            sys.exit(f"No passage has the address {rest[0]}")
    elif what == "book" and len(rest) == 1:
        e = entry(library(), rest[0].rsplit(":", 1)[0]) or sys.exit(f"No book is called {rest[0]}")
        for x in ("title", "author", "editor", "written", "printed", "languages", "voice", "summary", "good_for", "rights", "source_url"):
            print(f"{x.replace('_', ' ')}: {e.get(x) or 'not recorded'}")
    elif what == "helped" and len(rest) == 2 and rest[0].isdigit() and rest[1] in ("yes", "partly", "no"):
        note({"n": int(rest[0]), "helped": rest[1]})
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main((sys.argv + [""])[1], sys.argv[2:])
