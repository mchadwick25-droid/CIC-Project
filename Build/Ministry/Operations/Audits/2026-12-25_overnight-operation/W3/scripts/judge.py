"""Turns sheet judgments into one row per (question, record). Usage: judge.py latin|others"""
import csv, json, os, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parents[1]
name = sys.argv[1]
marks = yaml.safe_load((HERE / f"inputs/{name}_judgments.yaml").read_text())
rows, seen = [], set()
for key, n, rid in json.loads((Path(os.environ["W3_SCRATCH"]) / f"key_{name}.json").read_text()):
    code = next((c for c, ns in (marks.get(key) or {}).items() if n in ns), "I")
    seen.add((key, n))
    rows.append([key, rid, code])
bad = [(k, n) for k, m in marks.items() for ns in m.values() for n in ns if (k, n) not in seen]
assert not bad and {r[0] for r in rows} == set(marks), (bad, {r[0] for r in rows} ^ set(marks))
with open(HERE / f"results/{name}_judgments.csv", "w", newline="") as f:
    csv.writer(f).writerows([["question", "record_id", "judgment"], *rows])
print(name, len(rows), {c: sum(r[2] == c for r in rows) for c in "DCLI"})
