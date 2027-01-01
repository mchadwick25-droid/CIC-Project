"""Does the catalogue help the search? Fresh visitor questions, asked of every tradition, with and without it.

python evaluation/with_catalogue.py choose --work DIR --repository FOLDER --used questions.json ... [--n 50]   writes restate_in.json
python evaluation/with_catalogue.py search --work DIR --db FULL.db --cards CARDS.db [--part 0 --parts 3]       restated.json -> a/ and b/ sheets
python evaluation/with_catalogue.py judge  --work DIR                                                          blind sheets of both first fives
python evaluation/with_catalogue.py score  --work DIR --inventory files.csv
One reader sees sheets a/, another b/, each with 25 passages. The judge sees both choices shuffled together, unlabelled.
"""
import argparse
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hl.cards import described, inside, show  # noqa: E402
from hl.search import rrf  # noqa: E402
from hl.whole import search  # noqa: E402

SETTING = "Asked of Christians of every time, place and tradition in the Library. 'You' and 'your people' mean any of them."
ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["choose", "search", "judge", "score"])
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--repository", type=Path)
ap.add_argument("--used", type=Path, nargs="*", default=[])
ap.add_argument("--db", type=Path)
ap.add_argument("--cards", type=Path)
ap.add_argument("--inventory", type=Path)
ap.add_argument("--n", type=int, default=50)
ap.add_argument("--part", type=int, default=0)
ap.add_argument("--parts", type=int, default=1)
a = ap.parse_args()
for d in ("a", "b", "a_out", "b_out", "judge_in", "judge_out"):
    (a.work / d).mkdir(parents=True, exist_ok=True)
load = lambda p: json.loads((a.work / p).read_text())


def sheet(q, hits, width):
    return "\n".join([f"SETTING: {SETTING}", f"QUESTION: {q['question']}", "", *(
        f"[{n}] {h['title']} | {h['section'][-120:]}\n{h['text'][:width]}\n" for n, h in enumerate(hits, 1))])


if a.cmd == "choose":
    used = {q["question"].lower() for p in a.used for q in json.loads(p.read_text())}
    pool = [q for f in sorted(a.repository.glob("*.yaml")) for q in (yaml.safe_load(f.read_text()) or {}).get("questions", [])
            if q.get("s") in ("REAL", "PREDICTED", "RESEARCH") and not q.get("f") and q["t"].lower() not in used]
    qs = [{"id": q["id"], "question": q["t"]} for q in random.Random(411).sample(pool, a.n)]
    (a.work / "questions.json").write_text(json.dumps(qs, ensure_ascii=False, indent=1))
    (a.work / "restate_in.json").write_text(json.dumps([{"id": q["id"], "earlier_turns": [SETTING], "question": q["question"]} for q in qs],
                                                       ensure_ascii=False, indent=1))
    print(len(pool), "eligible")
    sys.exit()

qs = load("questions.json")
if a.cmd == "search":
    restated, found = load("restated.json"), {}
    for q in qs[a.part::a.parts]:
        i = restated[q["id"]]
        texts = [q["question"], i["standalone"], i["passage"], *i["phrasings"]]
        seen, words = {}, []
        for t in texts:
            hits = list(search(a.db, t, 40))
            seen.update({h["ref"]: h for h in hits})
            words.append([h["ref"] for h in hits])
        ways = [described(a.cards, t, 40) for t in texts[1:]]
        ways += [inside(a.cards, a.db, i["standalone"], i["standalone"]), inside(a.cards, a.db, " ".join(i["phrasings"]), i["passage"])]
        arms = {"a": rrf(words)[:25], "b": rrf(words + ways)[:25]}
        for k, refs in arms.items():
            random.Random(k + q["id"]).shuffle(refs)
            (a.work / k / f"{q['id']}.txt").write_text(sheet(q, [seen.get(r) or seen.setdefault(r, show(a.db, r)) for r in refs], 1500))
        found[q["id"]] = {**arms, "hits": {r: seen[r] for r in {*arms["a"], *arms["b"]}}}
    (a.work / f"found{a.part}.json").write_text(json.dumps(found, ensure_ascii=False))
    print(len(found), "searched")
    sys.exit()

found = {k: v for p in a.work.glob("found*.json") for k, v in json.loads(p.read_text()).items()}


def first(q, arm):
    reply = load(f"{arm}_out/{q['id']}.json")
    return [found[q["id"]][arm][n - 1] for n in reply["order"]][:5]


def pooled(q):
    refs = sorted({*first(q, "a"), *first(q, "b")})
    random.Random("judge" + q["id"]).shuffle(refs)
    return refs


if a.cmd == "judge":
    for q in qs:
        (a.work / "judge_in" / f"{q['id']}.txt").write_text(sheet(q, [found[q["id"]]["hits"][r] for r in pooled(q)], 2200))
    print(sum(len(pooled(q)) for q in qs), "passages to judge")
else:
    inv = {Path(r["path"]).stem: r for r in csv.DictReader(a.inventory.open())}
    per, other, files = {}, Counter(), {"a": set(), "b": set()}
    for q in qs:
        got = load(f"judge_out/{q['id']}.json")
        grade = {r: got[str(n)]["g"] for n, r in enumerate(pooled(q), 1)}
        per[q["id"]] = {k: [grade[r] for r in first(q, k)] for k in "ab"}
        for k in "ab":
            for r in first(q, k):
                if grade[r] == 3:
                    stem = r.rsplit(":", 1)[0]
                    files[k].add(stem)
                    other[k] += not inv[stem]["languages"].startswith("eng")
    rng = np.random.default_rng(7)
    for k, name in (("a", "without the catalogue"), ("b", "with the catalogue")):
        print(f"{name:24} direct {sum(3 in p[k] for p in per.values())}  useful {sum(max(p[k], default=0) >= 2 for p in per.values())}  "
              f"direct passages {sum(p[k].count(3) for p in per.values())} in {len(files[k])} books, {other[k]} not in English")
    for name, f in (("questions with a direct passage", lambda g: float(3 in g)), ("direct passages in the first five", lambda g: float(g.count(3)))):
        d = np.array([f(p["b"]) - f(p["a"]) for p in per.values()])
        b = [rng.choice(d, len(d)).mean() for _ in range(5000)]
        print(f"{name}: change {d.mean():+.2f} per question, 95% range {np.quantile(b, .025):+.2f} to {np.quantile(b, .975):+.2f}; better {int((d > 0).sum())}, worse {int((d < 0).sum())}")
    (a.work / "score.json").write_text(json.dumps(per, indent=1))
