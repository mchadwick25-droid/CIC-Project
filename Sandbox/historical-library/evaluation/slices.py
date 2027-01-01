"""Where does each route succeed or fail? Run after `evaluate.py score`.

python evaluation/slices.py --work DIR --split dev --routes H1 Q2 Q2C
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import questions  # noqa: E402
from hl.records import load as load_records  # noqa: E402
from hl.search import Library  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--split", required=True)
ap.add_argument("--routes", nargs="+", required=True)
a = ap.parse_args()
runs = json.loads((a.work / "runs.json").read_text())
score = json.loads((a.work / f"score_{a.split}.json").read_text())
judged = json.loads((a.work / "judged.json").read_text())
gold = json.loads((a.work / "gold.json").read_text())
interp = json.loads((a.work / "interpretations.json").read_text())
lib = Library(a.work / "lib.db")
cited = {p for r in load_records(lib.con) for p in r["pids"]}
qs = {q["id"]: q for q in questions() if q["split"] == a.split}
names = [next(k for k in sorted(score) if k.split()[0] == r) for r in a.routes]


def grams(s, n=5):
    t = re.findall(r"\w+", s.lower())
    return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}


def groups(q):
    out = ["ALL", *q["kind"]]
    i = interp[q["id"]]
    said = grams(" ".join([i["standalone"], i["passage"], *i["phrasings"]]))
    echo = any(grams(e["quote"]) & said for e in q.get("evidence") or [])
    out.append("zz restatement echoes the evidence" if echo else "zz restatement does not echo the evidence")
    best = [p for p, v in judged.get(q["id"], {}).items() if v["g"] == 3]
    if best and not any(lib.meta[int(p)][5] == "eng" for p in best):
        out.append("zz no direct passage in English")
    return out


members = {}
for i, q in qs.items():
    if i in score[names[0]]["per"]:
        for g in groups(q):
            members.setdefault(g, []).append(i)
print("direct answer in the first five".ljust(44), *[n.split()[0].rjust(6) for n in names], "   n")
for g, ids in sorted(members.items(), key=lambda x: (x[0] != "ALL", x[0])):
    cells = []
    for n in names:
        have = [i for i in ids if i in score[n]["per"]]
        cells.append(f"{sum(score[n]['per'][i]['direct_top5'] for i in have) / len(have):6.2f}" if have else "     -")
    print(g.ljust(44), *cells, f"{len(ids):4d}")

print("\nfirst five results over all questions")
for n in names:
    c, wrong, direct, beyond, fresh, langs = Counter(), Counter(), 0, 0, 0, Counter()
    for i in qs:
        own = {p for e in gold.get(i, {}).get("evidence", []) for p in e["pids"]}
        for p in runs[n].get(i, [])[:5]:
            v = judged.get(i, {}).get(str(p))
            if v is None:
                c["unjudged"] += 1
                continue
            c[v["g"]] += 1
            wrong[v.get("w")] += 1
            if v["g"] == 3:
                direct += 1
                beyond += p not in cited
                fresh += p not in own
                langs[lib.meta[p][5]] += 1
    wrong.pop(None, None)
    total = sum(c.values())
    print(f"{n[:38]:38s} direct {c[3] / total:.0%}, partial {c[2] / total:.0%}, same topic only {c[1] / total:.0%}, unrelated {c[0] / total:.0%}"
          f" | wrong period/voice/editor {sum(wrong.values()) / total:.0%} {dict(wrong)}"
          f" | direct passages {direct}: {beyond} no record cites, {fresh} the authors had not listed | {dict(langs)}")
