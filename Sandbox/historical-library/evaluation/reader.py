"""A capable reader looks over the best candidates, orders them, and says whether they answer the question.

python evaluation/reader.py sheets  --work DIR --route "Q2 ..." --split dev     DIR/<home>/in/<id>.txt
python evaluation/reader.py collect --work DIR --route "Q2 ..." --name "Q2C ..."

The sheet shows only what an application would have: the question, earlier turns, and the passages.
A reply is {"order": [best first, only those that help], "verdict": "answered" | "partly" | "not answered"}.
"""
import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import questions  # noqa: E402
from hl.search import Library  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["sheets", "collect"])
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--route", required=True)
ap.add_argument("--name", default="Q2C interpreted + reader")
ap.add_argument("--split")
ap.add_argument("--home", default="reader", help="folder for the sheets and replies")
ap.add_argument("--depth", type=int, default=25)
a = ap.parse_args()
runs = json.loads((a.work / "runs.json").read_text())[a.route]
lib = Library(a.work / "lib.db")
home = a.work / a.home
qs = [q for q in questions() if q["id"] in runs and (not a.split or q["split"] == a.split)]


def shown(qid):
    """The candidates in an order that gives nothing away about their rank."""
    pids = runs[qid][:a.depth]
    random.Random("reader" + qid).shuffle(pids)
    return pids


if a.cmd == "sheets":
    (home / "in").mkdir(parents=True, exist_ok=True)
    (home / "out").mkdir(exist_ok=True)
    for q in qs:
        lines = []
        if q.get("context"):
            lines.append("EARLIER IN THE CONVERSATION: " + " / ".join(map(str, q["context"])))
        lines += [f"QUESTION: {q['question']}", ""]
        for n, pid in enumerate(shown(q["id"]), 1):
            r = lib.row(pid)
            lines += [f"[{n}] {r['author']}, {r['year_from']}-{r['year_to']}, {r['place']} ({r['stance']}; {r['lang']}) {r['section'][-120:]}"
                      + (" (under a heading that may be an editor's)" if r["layer"] != "text" else ""),
                      r["text"][:1500], ""]
        (home / "in" / f"{q['id']}.txt").write_text("\n".join(lines))
    print(len(qs), "sheets")
else:
    out, verdicts = {}, {}
    for q in qs:
        f = home / "out" / f"{q['id']}.json"
        if not f.exists():
            continue
        g, pids = json.loads(f.read_text()), shown(q["id"])
        first = [pids[int(n) - 1] for n in dict.fromkeys(g["order"]) if 1 <= int(n) <= len(pids)]
        out[q["id"]] = first + [p for p in runs[q["id"]] if p not in first]
        verdicts[q["id"]] = {"verdict": g["verdict"], "helpful": len(first), "authors_say": q["answerable"]}
    f = a.work / f"rerank_{a.name.split()[0]}.json"
    before = json.loads(f.read_text())[a.name] if f.exists() else {}
    f.write_text(json.dumps({a.name: {**before, **out}}))
    (home / "verdicts.json").write_text(json.dumps(verdicts))
    print(len(out), "collected", Counter((v["authors_say"], v["verdict"]) for v in verdicts.values()))
