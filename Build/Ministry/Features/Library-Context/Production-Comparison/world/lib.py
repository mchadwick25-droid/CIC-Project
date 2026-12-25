"""The connected Library, for finding leads. Every answer points to a held text: open the lines there before you use anything.

  python3 lib.py records "words" [--file part-of-a-text-name]    statements our records make, best match first
  python3 lib.py links <text-file-name> <line> "words"           books and statements linked to that passage
  python3 lib.py map <text-file-name> [--line N | --find "word"] the text's sections, with their lines
  python3 lib.py meaning "a question in plain English" [--lang eng|lat]   passages by meaning, in English or Latin
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = "/home/user/CIC-Project/Sandbox/"
sys.path[:0] = [SRC + "library-release", SRC + "library-search"]
def log(kind, args, places):
    with open(HERE / "out" / "use.jsonl", "a") as f:
        f.write(json.dumps({"t": time.time(), "worker": os.environ.get("WORKER", "?"), "kind": kind, "args": args, "places": places}) + "\n")
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="c", required=True)
    a = s.add_parser("records"); a.add_argument("words"); a.add_argument("--file", default="")
    a = s.add_parser("links"); a.add_argument("file"); a.add_argument("line", type=int); a.add_argument("words", nargs="?", default="")
    a = s.add_parser("map"); a.add_argument("file"); a.add_argument("--line", type=int); a.add_argument("--find", default="")
    a = s.add_parser("meaning"); a.add_argument("question"); a.add_argument("--lang", default="eng", choices=["eng", "lat"])
    g = p.parse_args(); places = []
    if g.c in ("records", "links"):
        import links
        held = links.Links(HERE / "library" / "release.sqlite")
        if g.c == "records":
            mine = links.keys(g.words); hits = []
            for t, (k, said, voice) in held.said.items():
                n = sum(held.rarity[w] for w in mine & k)
                if n and any(g.file in held.file[e] for e, _, _ in held.cited.get(t, [])): hits.append((n, t, said, voice))
            hits.sort(key=lambda h: (-h[0], h[1])); show = [(t, said, voice) for _, t, said, voice in hits[:8]]
        else:
            rows = [r[0].removeprefix("MR:") for r in held.shelves[g.file]]
            books = held.books(g.file, [(g.file, g.line)], rows)
            for e, (w, why) in sorted(books.items(), key=lambda b: (-b[1][0], b[0]))[:10]: print(f"{held.file[e]} ({why})")
            show = [(x["thing"], x["says"], x["voice"]) for x in held.signposts(g.words or g.file, books, top=6)]
        for t, said, voice in show:
            at = [(held.file[e], a) for e, a, _ in held.cited[t]][:4]; places += at
            print(f"\n[{voice}] {said}\n   " + "; ".join(f"{f}:{a}" for f, a in at))
    elif g.c == "map":
        f = HERE / "library" / "section-maps" / f"{g.file}.json"
        if not f.exists(): print("no section map for this text")
        else:
            rows = json.loads(f.read_text())["sections"]
            if g.line: rows = [r for r in rows if r[3] <= g.line <= r[4]]
            if g.find: rows = [r for r in rows if g.find.lower() in f"{r[0]} {r[2]}".lower()]
            for r in rows[:45]: print(f"{r[3]}-{r[4]}  {r[0]}  {r[2][:90]}")
            if len(rows) > 45: print(f"... {len(rows) - 45} more; use --find or --line")
            places = [(g.file, r[3]) for r in rows[:45]]
    else:
        M = "/tmp/claude-0/s/345617649276/scratchpad/ms/"
        run = subprocess.run([sys.executable, "-m", "library_search.cli", "--index", M + "don.sqlite", "--models", M + "models", "search", g.question, "--lang", g.lang, "--entry", "don", "--limit", "8", "--json"], cwd=SRC + "library-search", capture_output=True, text=True)
        try: found = json.loads(run.stdout)
        except ValueError: print("search failed", run.stderr[-300:]); return
        items = found if isinstance(found, list) else found.get("results") or found.get("hits") or []
        for h in items:
            f, a, b = h.get("file"), h.get("line_start") or h.get("start_line") or h.get("lines", [0, 0])[0], h.get("line_end") or h.get("end_line") or h.get("lines", [0, 0])[-1]
            places.append((f, a)); print(f"\n{f}:{a}-{b}\n   {' '.join(str(h.get('text') or h.get('snippet') or '').split())[:420]}")
    log(g.c, vars(g), places)
main()
