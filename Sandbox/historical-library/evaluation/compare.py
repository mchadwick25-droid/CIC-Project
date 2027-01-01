"""Compare ways of searching the whole Library on questions none of them has seen.

python evaluation/compare.py search --work DIR --db FULL.db [--cards CARDS.db] [--meaning DIR] --ways "A" "B" ... [--part 0 --parts 4]
python evaluation/compare.py judge  --work DIR
python evaluation/compare.py score  --work DIR --inventory files.csv --chosen entries.jsonl [--out grades.csv]
questions.json holds {id, question, earlier_turns, kind, needs}; restated/ holds the same questions as search material.
Each way fills a sheet of 25 passages for its own reader (sheets/<way>/<id>.txt -> read/<way>/<id>.json, following trial/read.md).
One judge then grades every reader's first five together, shuffled and unlabelled (judge_in/ -> judge_out/, following trial/judge.md).
"""
import argparse
import csv
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["search", "judge", "score"])
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--db", type=Path)
ap.add_argument("--cards", type=Path)
ap.add_argument("--meaning", type=Path)
ap.add_argument("--ways", nargs="*", default=[])
ap.add_argument("--inventory", type=Path)
ap.add_argument("--chosen", type=Path, help="catalogue entries, to see which passages had already been picked out")
ap.add_argument("--out", type=Path)
ap.add_argument("--part", type=int, default=0)
ap.add_argument("--parts", type=int, default=1)
a = ap.parse_args()
qs = json.loads((a.work / "questions.json").read_text())


def sheet(q, hits, width, needs=False):
    lines = [*(f"EARLIER IN THE TALK: {t}" for t in q.get("earlier_turns", [])), f"QUESTION: {q['question']}"]
    if needs and q.get("needs"):
        lines.append(f"WHAT WOULD ANSWER IT: {q['needs']}")
    return "\n".join([*lines, "", *(f"[{n}] {h['title']} | {h['section'][-120:]}\n{h['text'][:width]}\n" for n, h in enumerate(hits, 1))])


if a.cmd == "search":
    from hl.reach import Library  # noqa: E402
    lib, found = Library(a.db, a.cards, a.meaning), {}
    restated = {k: v for f in (a.work / "restated").glob("*.json") for k, v in json.loads(f.read_text()).items()}
    for n, w in enumerate(a.ways):
        for d in ("sheets", "read"):
            (a.work / d / str(n)).mkdir(parents=True, exist_ok=True)
    lib.prepare([(q["question"], restated[q["id"]]) for q in qs[a.part::a.parts]])
    for q in qs[a.part::a.parts]:
        every, seen, f = lib.every_way(q["question"], restated[q["id"]], 100), {}, {}
        for n, w in enumerate(a.ways):
            pids = every[w][:25]
            random.Random(f"{n}{q['id']}").shuffle(pids)
            hits = [seen.get(p) or seen.setdefault(p, lib.show(p)) for p in pids]
            (a.work / "sheets" / str(n) / f"{q['id']}.txt").write_text(sheet(q, hits, 1500))
            f[w] = [h["ref"] for h in hits]
        found[q["id"]] = {"ways": f, "hits": {h["ref"]: h for h in seen.values()}}
    (a.work / f"found{a.part}.json").write_text(json.dumps(found, ensure_ascii=False))
    print(len(found), "searched")
    sys.exit()

found = {k: v for p in a.work.glob("found*.json") for k, v in json.loads(p.read_text()).items()}
ways = list(next(iter(found.values()))["ways"])


def first(q, n):
    reply = json.loads((a.work / "read" / str(n) / f"{q['id']}.json").read_text())
    return [found[q["id"]]["ways"][ways[n]][i - 1] for i in reply["order"]][:5], reply["verdict"]


def pooled(q):
    refs = sorted({r for n in range(len(ways)) for r in first(q, n)[0]})
    random.Random("judge" + q["id"]).shuffle(refs)
    return refs


if a.cmd == "judge":
    (a.work / "judge_in").mkdir(exist_ok=True)
    (a.work / "judge_out").mkdir(exist_ok=True)
    for q in qs:
        (a.work / "judge_in" / f"{q['id']}.txt").write_text(sheet(q, [found[q["id"]]["hits"][r] for r in pooled(q)], 2200, True))
    print(sum(len(pooled(q)) for q in qs), "passages to judge")
    sys.exit()

inv = {Path(r["path"]).stem: r for r in csv.DictReader(a.inventory.open())}
picked = defaultdict(list)
for e in map(json.loads, a.chosen.open()):
    for f in e.get("finds", []):
        picked[e["id"]].append(tuple(map(int, f["address"].rsplit(":", 1)[1].split("-"))))
best, direct, rows, calls, flags = defaultdict(dict), defaultdict(list), [], defaultdict(Counter), defaultdict(Counter)
for q in qs:
    got = json.loads((a.work / "judge_out" / f"{q['id']}.json").read_text())
    grade = {r: got[str(n)] for n, r in enumerate(pooled(q), 1)}
    for n, w in enumerate(ways):
        refs, verdict = first(q, n)
        g = [grade[r]["g"] for r in refs]
        best[w][q["id"]] = max(g, default=0)
        calls[w][(verdict, best[w][q["id"]])] += 1
        flags[w].update(grade[r].get("w", "related only" if grade[r]["g"] == 1 else "ok") for r in refs)
        direct[w] += [(q["id"], r) for r in refs if grade[r]["g"] == 3]
    rows += [[q["id"], q["kind"], q["question"], r, grade[r]["g"], grade[r].get("w", ""), "; ".join(w for n, w in enumerate(ways) if r in first(q, n)[0])] for r in pooled(q)]


def fresh(r):
    stem, span = r.rsplit(":", 1)
    lo, hi = map(int, span.split("-"))
    return not any(x < hi and y > lo for x, y in picked[stem])


kinds = sorted({q["kind"] for q in qs})
print(f"{'questions with direct evidence':36}" + "".join(f"{k + ' ' + str(sum(q['kind'] == k for q in qs)):>18}" for k in kinds) + f"{'all ' + str(len(qs)):>10}")
for w in ways:
    print(f"{w:36}" + "".join(f"{sum(best[w][q['id']] == 3 for q in qs if q['kind'] == k):>18}" for k in kinds) + f"{sum(v == 3 for v in best[w].values()):>10}")
for w in ways:
    d = direct[w]
    stems = [r.rsplit(":", 1)[0] for _, r in d]
    print(f"\n{w}: {len(d)} direct passages from {len(set(stems))} books; {sum(not inv[s]['languages'].startswith('eng') for s in stems)} not in English; "
          f"{sum(fresh(r) for _, r in d)} never picked out by the catalogue")
    print("   reader's verdict and the judge's best grade:", dict(calls[w]))
    print("   what the reader kept:", dict(flags[w]))
rng = np.random.default_rng(7)
for w in ways[1:]:
    d = np.array([(best[w][q["id"]] == 3) - (best[ways[0]][q["id"]] == 3) for q in qs], float)
    b = [rng.choice(d, len(d)).mean() for _ in range(5000)]
    print(f"\n{w} against {ways[0]}: {d.mean():+.2f}, 95% range {np.quantile(b, .025):+.2f} to {np.quantile(b, .975):+.2f}; better on {int((d > 0).sum())}, worse on {int((d < 0).sum())}")
if a.out:
    with a.out.open("w", newline="") as f:
        csv.writer(f).writerows([["id", "kind", "question", "passage", "grade", "flag", "found_by"], *rows])
