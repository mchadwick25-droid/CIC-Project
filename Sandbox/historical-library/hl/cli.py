"""python -m hl.cli build|verify --db PATH"""
import argparse
import json
import time
from pathlib import Path

from . import store

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["build", "verify"])
ap.add_argument("--db", type=Path, required=True)
ap.add_argument("--sample", type=Path, default=Path(__file__).resolve().parents[1] / "sample.yaml")
a = ap.parse_args()
t = time.time()
out = store.build(a.db, a.sample) if a.cmd == "build" else store.verify(a.db)
print(json.dumps({**out, "seconds": round(time.time() - t, 1)}))
