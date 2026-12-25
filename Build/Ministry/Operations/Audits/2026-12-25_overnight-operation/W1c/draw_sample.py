"""Draw 12 records a world at random from the screened claim records whose source W1c never opened. Seed and order are fixed.
Run from the repository root: python3 <this folder>/draw_sample.py. Uses findings.jsonl and examined-correct.jsonl as they stood at 1714166c."""
import csv
import json
import pathlib
import random
import re
import subprocess

HERE = pathlib.Path(__file__).parent
REL = HERE.resolve().relative_to(pathlib.Path.cwd().resolve())
SEED = 20261225
rx = re.compile(r"\b(?:ijc|hal|pahc|rzg|witt)\.[a-z0-9_]+\.[a-z0-9-]+")


def then(name):
    raw = subprocess.run(["git", "show", f"1714166c:{REL}/{name}"], check=True, capture_output=True, text=True).stdout
    return [json.loads(x) for x in raw.split("\n") if x]


opened = {r["record_id"] for r in then("findings.jsonl")} | {rx.findall(r["item"])[0] for r in then("examined-correct.jsonl") if rx.findall(r["item"])}
rows = [r["record_id"] for r in csv.DictReader(open(HERE / "screening.csv", encoding="utf-8"))]
rng = random.Random(SEED)
out = {"seed": SEED, "frame": "records in screening.csv whose source W1c had not opened at 1714166c", "worlds": {}}
for w in ("ijc", "hal", "pahc", "rzg", "witt"):
    pool = sorted(r for r in rows if r.startswith(w + ".") and r not in opened)
    out["worlds"][w] = {"pool": len(pool), "sample": sorted(rng.sample(pool, 12))}
(HERE / "random-sample.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out, indent=0))
