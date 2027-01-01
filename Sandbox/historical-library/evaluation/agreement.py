"""How often two judges agree. Second-judge replies sit in DIR/judge/out2 under the same names.

python evaluation/agreement.py --work DIR
"""
import argparse
import json
from pathlib import Path

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
a = ap.parse_args()
m = np.zeros((4, 4), int)
sheets = 0
for f in sorted((a.work / "judge" / "out2").glob("*.json")):
    one, two = json.loads((a.work / "judge" / "out" / f.name).read_text()), json.loads(f.read_text())
    sheets += 1
    for k in two:
        if k in one:
            m[one[k]["g"], two[k]["g"]] += 1
n = m.sum()
far = np.array([[(i - j) ** 2 for j in range(4)] for i in range(4)])
chance = np.outer(m.sum(1), m.sum(0)) / n
print(sheets, "sheets;", n, "passages graded twice\nrows: first judge 0-3, columns: second judge\n", m)
print(f"same grade {np.trace(m) / n:.0%}; within one grade {m[far <= 1].sum() / n:.0%}; weighted kappa {1 - (far * m).sum() / (far * chance).sum():.2f}")
print(f"agree on useful (2-3) or not: {(m[:2, :2].sum() + m[2:, 2:].sum()) / n:.0%}; "
      f"first judge's 3s the second also calls 3: {m[3, 3]} of {m[3].sum()}, calls useful: {m[3, 2:].sum()} of {m[3].sum()}")
