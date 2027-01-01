"""Does an open meaning model, used only at the moment of asking, put the right passage nearer the top? It needs no index.

python evaluation/reorder.py --work REACH_DIR --db FULL.db --model intfloat/multilingual-e5-small [--pool 200] [--every 1]
Uses the questions and passages of reach.py. The word search supplies a pool; the model orders it; both orders are also merged.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hl.embed import PREFIX, load  # noqa: E402
from hl.reach import Library  # noqa: E402
from hl.search import rrf  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--db", type=Path, required=True)
ap.add_argument("--model", required=True)
ap.add_argument("--pool", type=int, default=200)
ap.add_argument("--every", type=int, default=1, help="use every nth question")
ap.add_argument("--threads", type=int, default=4)
a = ap.parse_args()
read = lambda d: {k: v for f in (a.work / d).glob("*.json") for k, v in json.loads(f.read_text()).items()}  # noqa: E731
asked, restated, picked = read("asked"), read("restated"), json.loads((a.work / "picked.json").read_text())
ks = sorted((k for k in restated if asked[k].get("question")), key=int)[::a.every]
pools = a.work / f"pools{a.pool}.json"
if pools.exists():
    pool = json.loads(pools.read_text())
else:
    lib = Library(a.db)
    pool = {k: lib.every_way(asked[k]["question"], restated[k], a.pool)["and with word endings"][:a.pool] for k in ks}
    pools.write_text(json.dumps(pool))
lib, model = Library(a.db), load(a.model, a.threads)
pq, pp = PREFIX.get(a.model, ("", ""))
rows, t = {}, time.time()
for n, k in enumerate(ks, 1):
    want, r = picked["passages"][int(k)]["pid"], restated[k]
    q = model.encode([pq + x for x in (asked[k]["question"], r["standalone"], r["passage"])], normalize_embeddings=True)
    p = model.encode([pp + lib.show(x)["text"][:2500] for x in pool[k]], batch_size=16, normalize_embeddings=True)
    sims = np.asarray(p, np.float32) @ np.asarray(q, np.float32).T
    by = lambda s: [pool[k][i] for i in np.argsort(-s)]  # noqa: E731
    orders = {"words": pool[k], "model": by(sims.mean(1)), "merged": rrf([pool[k], by(sims.mean(1))], k=10)}
    rows[k] = {name: next((i for i, x in enumerate(o, 1) if abs(x - want) <= 1), None) for name, o in orders.items()}
    if n % 20 == 0 or n == len(ks):
        print(n, f"{(time.time() - t) / n:.1f}s each", {name: {d: sum((v[name] or 999) <= d for v in rows.values()) for d in (5, 10, 25, 50, a.pool)} for name in orders}, flush=True)
(a.work / f"reorder_{a.model.split('/')[-1]}.json").write_text(json.dumps(rows))
