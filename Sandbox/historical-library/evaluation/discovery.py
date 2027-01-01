"""What turns up when the interpreted searches run over every file, researched or not?

python evaluation/discovery.py --work DIR --inventory files.csv --ids ids.json   judging sheets of the top 8
python evaluation/discovery.py ... --folder whole_read --top 25 --reader         sheets for a reader, who sees only the question
python evaluation/discovery.py ... --folder whole_read --keep 5                  judging sheets of what the reader put first
Writes DIR/<folder>/in/*.txt and DIR/<folder>.json.
"""
import argparse
import csv
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import questions  # noqa: E402
from hl.search import rrf  # noqa: E402
from hl.whole import search  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--inventory", type=Path, required=True)
ap.add_argument("--ids", type=Path, required=True)
ap.add_argument("--top", type=int, default=8)
ap.add_argument("--folder", default="whole")
ap.add_argument("--reader", action="store_true")
ap.add_argument("--keep", type=int, help="second pass: judge the first KEEP passages in the reader's order")
a = ap.parse_args()
inv = {Path(r["path"]).stem: r for r in csv.DictReader(a.inventory.open())}
interp = json.loads((a.work / "interpretations.json").read_text())
ids = json.loads(a.ids.read_text())
out = a.work / a.folder
sheets = out / ("judge_in" if a.keep else "in")
sheets.mkdir(parents=True, exist_ok=True)
(out / "judge_out").mkdir(exist_ok=True)
before = json.loads((a.work / f"{a.folder}.json").read_text()) if a.keep else {}
(out / "in").mkdir(parents=True, exist_ok=True)
(out / "out").mkdir(exist_ok=True)
result = {}
for q in [q for q in questions() if q["id"] in ids]:
    i, t, seen = interp[q["id"]], time.time(), {}
    lists = []
    for text in [i["standalone"], i["passage"], *i["phrasings"]]:
        hits = list(search(a.work / "full.db", text, 40))
        seen.update({h["ref"]: h for h in hits})
        lists.append([h["ref"] for h in hits])
    top = rrf(lists)[:a.top]
    if a.keep:
        reply = json.loads((out / "out" / f"{q['id']}.json").read_text())
        first = [before[q["id"]]["refs"][n - 1] for n in reply["order"]]
        top = (first + [r for r in before[q["id"]]["refs"] if r not in first])[:a.keep]
    lines = [f"QUESTION: {q['question']}"]
    if q.get("context"):
        lines.append("EARLIER IN THE CONVERSATION: " + " / ".join(map(str, q["context"])))
    if not a.reader:
        lines += [f"WHAT THE PERSON WANTS: {q['seeking']}", f"WHAT COUNTS AS AN ANSWER: {q['responsive_answer']}",
                  f"LIMITS SET BY THE QUESTION: {json.dumps(q.get('limits') or {}, ensure_ascii=False)}"]
    lines.append("")
    for n, r in enumerate(top, 1):
        lines += [f"[{n}] {seen[r]['title']} | {seen[r]['section'][-120:]}", seen[r]["text"][:1500 if a.reader else 2200], ""]
    (sheets / f"{q['id']}.txt").write_text("\n".join(lines))
    rows = [inv[r.rsplit(":", 1)[0]] for r in top]
    result[q["id"]] = {"refs": top, "records": [int(x["records_citing"]) for x in rows], "tree": [int(x["tree_pages"]) for x in rows],
                       "shelves": [int(x["map_rows"]) for x in rows], "seconds": round(time.time() - t, 1)}
    print(q["id"], result[q["id"]]["seconds"], "s", flush=True)
(a.work / (f"{a.folder}_kept.json" if a.keep else f"{a.folder}.json")).write_text(json.dumps(result))
