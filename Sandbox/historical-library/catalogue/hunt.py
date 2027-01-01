"""Look for passages nobody has picked out, straight from the original texts, for a list of questions about ordinary life.

python catalogue/hunt.py search --questions quests.txt --home DIR --db FULL.db --meaning DIR --entries entries.jsonl [--known witnesses.jsonl] [--part 0 --parts 4]
python catalogue/hunt.py gather --questions quests.txt --home DIR --entries entries.jsonl
restated/*.json holds each question, by its line number, in the words and languages of the sources.
A reader follows hunt.md: sheets/<n>.txt -> picks/<n>.json. `gather` writes DIR/round/, ready for witnesses.py.
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["search", "gather"])
ap.add_argument("--questions", type=Path, required=True)
ap.add_argument("--home", type=Path, required=True)
ap.add_argument("--entries", type=Path, required=True)
ap.add_argument("--db", type=Path)
ap.add_argument("--meaning", type=Path)
ap.add_argument("--known", type=Path)
ap.add_argument("--part", type=int, default=0)
ap.add_argument("--parts", type=int, default=1)
ap.add_argument("--show", type=int, default=36)
a = ap.parse_args()
questions = [x.strip() for x in a.questions.read_text().splitlines() if x.strip()]
entries = {e["id"]: e for e in map(json.loads, a.entries.open())}
for d in ("sheets", "picks", "round/chosen"):
    (a.home / d).mkdir(parents=True, exist_ok=True)


def span(address):
    stem, s = address.rsplit(":", 1)
    return stem, *map(int, s.split("-"))


if a.cmd == "search":
    from hl.reach import Library  # noqa: E402
    lib = Library(a.db, None, a.meaning)
    restated = {k: v for f in (a.home / "restated").glob("*.json") for k, v in json.loads(f.read_text()).items()}
    known = [span(w["address"]) for w in map(json.loads, a.known.open())] if a.known else []
    known += [span(f["address"]) for e in entries.values() for f in e.get("finds", [])]
    taken = {}
    for stem, lo, hi in known:
        taken.setdefault(stem, []).append((lo, hi))
    mine = list(enumerate(questions))[a.part::a.parts]
    lib.prepare([(q, restated[str(n)]) for n, q in mine])
    for n, q in mine:
        ways = lib.every_way(q, restated[str(n)], 100)
        order = [p for pair in zip(ways["and with word endings"], ways["words and meaning"]) for p in pair]
        hits, books, english = {}, Counter(), 0
        for p in dict.fromkeys(order):
            h = lib.show(p)
            stem, lo, hi = span(h["ref"])
            e = entries.get(stem)
            if not e or books[stem] == 2 or any(x < hi and y > lo for x, y in taken.get(stem, [])):
                continue
            if e["languages"].startswith("eng"):
                if english >= a.show // 2:
                    continue
                english += 1
            books[stem] += 1
            hits[h["ref"]] = h
            if len(hits) == a.show:
                break
        (a.home / "sheets" / f"{n}.json").write_text(json.dumps(list(hits)))
        (a.home / "sheets" / f"{n}.txt").write_text("\n".join([f"QUESTION: {q}", ""] + [
            f"[{i}] {h['title'][:110]} | {entries[span(r)[0]].get('written') or ', '.join(entries[span(r)[0]]['era'])} | {h['section'][-90:]}\n{h['text'][:1400]}\n"
            for i, (r, h) in enumerate(hits.items(), 1)]))
    print(len(mine), "sheets")
else:
    finds, counts = {}, {}
    for n, q in enumerate(questions):
        p = a.home / "picks" / f"{n}.json"
        refs, got = json.loads((a.home / "sheets" / f"{n}.json").read_text()), json.loads(p.read_text()) if p.exists() else []
        counts[q] = len(got)
        for x in got:
            finds.setdefault(refs[x["n"] - 1], {"address": refs[x["n"] - 1], "what": x["what"], "why": q})
    out = {}
    for r, f in finds.items():
        out.setdefault(span(r)[0], []).append(f)
    (a.home / "round" / "entries.jsonl").write_text("".join(json.dumps({**entries[s], "finds": f}, ensure_ascii=False) + "\n" for s, f in out.items()))
    (a.home / "round" / "keys.json").write_text(json.dumps(list(finds)))
    (a.home / "round" / "chosen" / "0.json").write_text(json.dumps(list(range(len(finds)))))
    print(len(finds), "passages from", len(out), "books;", sum(not entries[s]["languages"].startswith("eng") for s in out), "books not in English")
    print("nothing found for:", [q for q, c in counts.items() if not c])
