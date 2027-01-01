"""Save the judgments and results in a form that does not depend on this database.

python evaluation/publish.py --work DIR --out FOLDER
Writes judgments.csv, results.json, descriptions.jsonl and a blind sheet for a human judge with its key.
"""
import argparse
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import questions  # noqa: E402
from hl.search import Library  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--out", type=Path, required=True)
ap.add_argument("--skip-descriptions", type=int, nargs="*", default=[], help="passages whose description failed its check")
a = ap.parse_args()
a.out.mkdir(parents=True, exist_ok=True)
lib = Library(a.work / "lib.db")
judged = json.loads((a.work / "judged.json").read_text())
runs = json.loads((a.work / "runs.json").read_text())


def address(pid):
    r = lib.row(int(pid))
    return f"{r['file_id']}:{r['start']}-{r['end']}"


with (a.out / "judgments.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["question", "passage", "grade", "historical_flag"])
    for q in questions():
        for pid, v in sorted(judged.get(q["id"], {}).items(), key=lambda x: (-x[1]["g"], int(x[0]))):
            w.writerow([q["id"], address(pid), v["g"], v.get("w", "")])

out = {}
for split in ("dev", "heldout"):
    t = json.loads((a.work / f"score_{split}.json").read_text())
    out[split] = {k: {m: round(x, 3) for m, x in v.items() if m != "per"} for k, v in t.items()}
out["first_ten"] = {k: {q: [address(p) for p in ps[:10]] for q, ps in v.items()} for k, v in runs.items()
                    if k.split()[0] in ("H1", "Q1", "Q2", "Q4", "Q2C", "Q4C", "Q8", "Q8C", "L1C")}
(a.out / "results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))

with (a.out / "descriptions.jsonl").open("w", encoding="utf-8") as f:
    for s in sorted((a.work / "enrich" / "out").glob("*.json")):
        for pid, v in json.loads(s.read_text()).items():
            if int(pid) not in a.skip_descriptions:
                f.write(json.dumps({"passage": address(pid), **v}, ensure_ascii=False) + "\n")

rng = random.Random(2027)
pick = rng.sample([q for q in questions() if q["split"] == "heldout" and q["answerable"] == "yes"], 10)
arms = {n: next(k for k in runs if k.split()[0] == n) for n in ("Q8", "Q8C")}
sheet, key = ["# Blind check for a human reader", "",
              "For each passage, write 3 (directly answers), 2 (helps in part), 1 (same topic, does not answer) or 0 (unrelated).",
              "You are not told how any passage was found. The key is in `human_check_key.json`; please do not open it first.", ""], {}
for n, q in enumerate(pick, 1):
    pids = list({p for k in arms.values() for p in runs[k][q["id"]][:3]})
    rng.shuffle(pids)
    sheet += [f"## {n}. {q['question']}", ""]
    if q.get("context"):
        sheet += ["*Earlier in the conversation:* " + " / ".join(map(str, q["context"])), ""]
    for m, p in enumerate(pids, 1):
        r = lib.row(p)
        label = f"{n}.{m}"
        sheet += [f"**{label}** Grade: ____  ({r['author']}, {r['year_from']}-{r['year_to']}, {r['place']})", "", "> " + " ".join(r["text"].split()), ""]
        key[label] = {"question": q["id"], "passage": address(p), "model_grade": judged[q["id"]].get(str(p), {}).get("g"),
                      **{k: runs[v][q["id"]].index(p) + 1 for k, v in arms.items() if p in runs[v][q["id"]][:3]}}
(a.out / "human_check.md").write_text("\n".join(sheet))
(a.out / "human_check_key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False))
print(sum(len(v) for v in judged.values()), "judgments;", len(key), "passages for the human check")
