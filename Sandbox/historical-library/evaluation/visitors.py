"""Visitor questions written by others, asked of every file in the Library.

python evaluation/visitors.py choose --work DIR --repository FOLDER [--n 50]   writes visitors/questions.json and restate_in.json
python evaluation/visitors.py search --work DIR                                 reads visitors/restated.json, writes the reader's sheets
python evaluation/visitors.py judge  --work DIR                                 blind sheets: both methods' first five, shuffled together
python evaluation/visitors.py score  --work DIR --inventory files.csv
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
from hl.search import rrf  # noqa: E402
from hl.whole import search  # noqa: E402

SETTING = "The person is talking with the Christians of Roman North Africa, about AD 180 to 430. 'You' and 'your people' mean them."

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["choose", "search", "judge", "score"])
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--repository", type=Path)
ap.add_argument("--inventory", type=Path)
ap.add_argument("--addresses", type=Path, help="score: record_addresses.csv, to see which passages a record already cites")
ap.add_argument("--out", type=Path, help="score: save every grade to this csv")
ap.add_argument("--n", type=int, default=50)
a = ap.parse_args()
home = a.work / "visitors"
for d in ("in", "out", "judge_in", "judge_out"):
    (home / d).mkdir(parents=True, exist_ok=True)

if a.cmd == "choose":
    failures = yaml.safe_load((Path(__file__).parent / "past_failures.yaml").read_text())
    known = {f["question"].lower() for f in failures}
    pool = [q for f in sorted(a.repository.glob("0[1-4]-*.yaml")) for q in yaml.safe_load(f.read_text())["questions"]
            if q["s"] in ("REAL", "PREDICTED", "RESEARCH") and not q.get("f") and q["t"].lower() not in known]
    picked = random.Random(2027).sample(pool, a.n)
    qs = [{"id": f"past-{n}", "question": f["question"]} for n, f in enumerate(failures, 1)]
    qs += [{"id": q["id"], "question": q["t"], "origin": q["s"]} for q in picked]
    (home / "questions.json").write_text(json.dumps(qs, ensure_ascii=False, indent=1))
    (home / "restate_in.json").write_text(json.dumps(
        [{"id": q["id"], "earlier_turns": [SETTING], "question": q["question"]} for q in qs], ensure_ascii=False, indent=1))
    print(len(pool), "eligible;", len(qs), "questions", Counter(q.get("origin", "PAST") for q in qs))
    sys.exit()

qs = json.loads((home / "questions.json").read_text())


def sheet(q, hits, width):
    lines = [f"SETTING: {SETTING}", f"QUESTION: {q['question']}", ""]
    for n, h in enumerate(hits, 1):
        lines += [f"[{n}] {h['title']} | {h['section'][-120:]}", h["text"][:width], ""]
    return "\n".join(lines)


if a.cmd == "search":
    restated = json.loads((home / "restated.json").read_text())
    found = {}
    for q in qs:
        i, seen = restated[q["id"]], {}

        def ask(texts):
            lists = []
            for t in texts:
                hits = list(search(a.work / "full.db", t, 40))
                seen.update({h["ref"]: h for h in hits})
                lists.append([h["ref"] for h in hits])
            return rrf(lists)

        own = ask([q["question"]])[:25]
        many = ask([q["question"], i["standalone"], i["passage"], *i["phrasings"]])[:25]
        found[q["id"]] = {"own": own, "restated": many, "hits": {r: seen[r] for r in {*own, *many}}}
        shown = many[:]
        random.Random("reader" + q["id"]).shuffle(shown)
        found[q["id"]]["shown"] = shown
        (home / "in" / f"{q['id']}.txt").write_text(sheet(q, [seen[r] for r in shown], 1500))
    (home / "found.json").write_text(json.dumps(found, ensure_ascii=False))
    print(len(found), "searched")

found = json.loads((home / "found.json").read_text()) if a.cmd in ("judge", "score") else {}


def routes(q):
    f = found[q["id"]]
    reply = json.loads((home / "out" / f"{q['id']}.json").read_text())
    first = [f["shown"][n - 1] for n in reply["order"]]
    return {"own words": f["own"][:5], "restated": f["restated"][:5],
            "restated + reader": (first + [r for r in f["restated"] if r not in first])[:5],
            "kept by the reader": first[:5]}, reply["verdict"]


def pooled(q):
    refs = sorted({r for l in routes(q)[0].values() for r in l})
    random.Random("judge" + q["id"]).shuffle(refs)
    return refs


if a.cmd == "judge":
    for q in qs:
        (home / "judge_in" / f"{q['id']}.txt").write_text(sheet(q, [found[q["id"]]["hits"][r] for r in pooled(q)], 2200))
    print(sum(len(pooled(q)) for q in qs), "passages to judge")

if a.cmd == "score":
    inv = {Path(r["path"]).stem: r for r in csv.DictReader(a.inventory.open())}
    per, verdicts, files, flags, kept = {}, Counter(), Counter(), Counter(), Counter()
    unused, rows, cited = 0, [], {}
    for r in csv.DictReader(a.addresses.open()) if a.addresses else []:
        if r["address"]:
            stem, span = r["address"].rsplit(":", 1)
            cited.setdefault(stem, []).append(tuple(map(int, span.split("-"))))

    def known(r):
        stem, span = r.rsplit(":", 1)
        lo, hi = map(int, span.split("-"))
        return any(x < hi and y > lo for x, y in cited.get(stem, []))

    fresh = 0
    for q in qs:
        got = json.loads((home / "judge_out" / f"{q['id']}.json").read_text())
        grade = {r: got[str(n)] for n, r in enumerate(pooled(q), 1)}
        lists, verdict = routes(q)
        best = max((grade[r]["g"] for r in lists["restated + reader"]), default=0)
        verdicts[(verdict, best)] += 1
        per[q["id"]] = {k: max((grade[r]["g"] for r in l), default=0) for k, l in lists.items()}
        per[q["id"]]["verdict"] = verdict
        kept.update(grade[r]["g"] for r in lists["kept by the reader"])
        for r in lists["restated + reader"]:
            flags[grade[r].get("w")] += 1
            if grade[r]["g"] == 3:
                stem = r.rsplit(":", 1)[0]
                files[stem] += 1
                unused += inv[stem]["records_citing"] == "0"
                fresh += not known(r)
        for r in pooled(q):
            by = [k for k, l in lists.items() if r in l]
            rows.append([q["id"], q["question"], r, grade[r]["g"], grade[r].get("w", ""), "; ".join(by)])
    (home / "score.json").write_text(json.dumps(per, indent=1))
    rng = np.random.default_rng(7)
    for name, group in (("past failures", [q for q in qs if q["id"].startswith("past")]),
                        ("visitor questions", [q for q in qs if not q["id"].startswith("past")])):
        ids = [q["id"] for q in group]
        print(f"\n{name}: {len(ids)}")
        for k in ("own words", "restated", "restated + reader"):
            print(f"  {k:20} direct {sum(per[i][k] == 3 for i in ids)}  useful {sum(per[i][k] >= 2 for i in ids)}")
        d = np.array([(per[i]["restated + reader"] == 3) - (per[i]["own words"] == 3) for i in ids], float)
        b = [rng.choice(d, len(d)).mean() for _ in range(5000)]
        print(f"  gain {d.mean():+.2f}  95% range {np.quantile(b, .025):+.2f} to {np.quantile(b, .975):+.2f}; better {int((d > 0).sum())}, worse {int((d < 0).sum())}")
    print("\nverdict against best grade in the first five:", dict(verdicts))
    print("grades of what the reader kept:", dict(kept))
    print("flags in the first five:", dict(flags))
    print("direct passages:", sum(files.values()), "in", len(files), "files;", unused, "in files no record cites;", fresh, "cited by no record;", files.most_common(8))
    if a.out:
        with a.out.open("w", newline="") as f:
            csv.writer(f).writerows([["id", "question", "passage", "grade", "historical_flag", "found_by"], *rows])
