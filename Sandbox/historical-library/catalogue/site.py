"""Data files for the browsing site, from the catalogue entries.

python catalogue/site.py --entries entries.jsonl --out DIR
books.json has one short record per file, for the shelves, the filters and the search. d/<n>.json has the full entries,
120 to a file. finds.json has one short record per chosen passage. witnesses.json lists the passages translated in full,
w/<n>.json holds them, 60 to a file, and collections.json groups them.
"""
import argparse
import json
import shutil
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--entries", type=Path, required=True)
ap.add_argument("--witnesses", type=Path)
ap.add_argument("--collections", type=Path)
ap.add_argument("--out", type=Path, required=True)
a = ap.parse_args()
PER, EACH = 120, 60
entries = [json.loads(x) for x in a.entries.open()]
(a.out / "d").mkdir(parents=True, exist_ok=True)
lines = lambda rows: "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows) + "\n]"
books, finds = [], []
for n, e in enumerate(entries):
    books.append({"t": e["title"], "a": e.get("author", ""), "w": e.get("written", ""), "k": e["kind"], "e": e["era"], "r": e["region"],
                  "f": e["tradition"], "v": e["voice"], "l": e["languages"], "n": e["words"], "s": e["scan"], "u": e["used_in_records"],
                  "m": e["summary"], "q": " ".join([e.get("editor", ""), e.get("good_for", ""), *e.get("subjects", []), *e.get("people", []),
                                                   *e.get("places", []), *(w.get("title", "") + " " + w.get("author", "") for w in e.get("works", []))])})
    finds += [{"b": n, "n": k, "w": f["what"], "y": f["why"]} for k, f in enumerate(e.get("finds", []))]
(a.out / "books.json").write_text(lines(books))
(a.out / "finds.json").write_text(lines(finds))
for i in range(0, len(entries), PER):
    (a.out / "d" / f"{i // PER}.json").write_text(lines(entries[i:i + PER]))
place = {e["id"]: n for n, e in enumerate(entries)}
told = [w for w in map(json.loads, a.witnesses.open()) if w["book"] in place] if a.witnesses else []
number = {w["address"]: n for n, w in enumerate(told)}
(a.out / "w").mkdir(exist_ok=True)
(a.out / "witnesses.json").write_text(lines([{"b": place[w["book"]], "h": w["headline"], "s": w["setting"], "i": w["when"], "p": w["where"],
                                              "q": " ".join([w["who"], *w["themes"]]), "g": w["english"]} for w in told]))
for i in range(0, len(told), EACH):
    (a.out / "w" / f"{i // EACH}.json").write_text(lines(told[i:i + EACH]))
groups = json.loads(a.collections.read_text()) if a.collections else []
(a.out / "collections.json").write_text(json.dumps([{**g, "passages": [number[x] for x in g["passages"] if x in number]} for g in groups], ensure_ascii=False))
shutil.copy(Path(__file__).parent / "site" / "index.html", a.out / "index.html")
print(len(books), "books,", len(finds), "finds,", len(told), "witnesses")
