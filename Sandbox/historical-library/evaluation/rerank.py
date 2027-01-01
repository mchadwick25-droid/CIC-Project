"""Second look at the best candidates with a small local model (bge-reranker-v2-m3).

python evaluation/rerank.py --work DIR --route "Q2 interpreted, several searches" --depth 40 [--query raw|standalone]
"""
import argparse
import json
import logging
import sys
import time
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import questions  # noqa: E402
from hl.search import Library  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--route", required=True)
ap.add_argument("--name", required=True)
ap.add_argument("--depth", type=int, default=40)
ap.add_argument("--query", default="standalone")
a = ap.parse_args()
logging.disable(50)
torch.set_num_threads(3)
from sentence_transformers import CrossEncoder  # noqa: E402

model = CrossEncoder("BAAI/bge-reranker-v2-m3", device="cpu", max_length=512, model_kwargs={"dtype": torch.bfloat16})
lib = Library(a.work / "lib.db")
runs = json.loads((a.work / "runs.json").read_text())[a.route]
interp = json.loads((a.work / "interpretations.json").read_text())
cache_file = a.work / "rerank_cache.json"
cache = json.loads(cache_file.read_text()) if cache_file.exists() else {}
out, t0 = {}, time.time()
for n, q in enumerate(questions()):
    text = q["question"] if a.query == "raw" else interp[q["id"]]["standalone"]
    head, rest = runs[q["id"]][:a.depth], runs[q["id"]][a.depth:]
    todo = [p for p in head if f"{text}|{p}" not in cache]
    if todo:
        for p, s in zip(todo, model.predict([(text, lib.row(p)["text"]) for p in todo], batch_size=8)):
            cache[f"{text}|{p}"] = float(s)
    out[q["id"]] = sorted(head, key=lambda p: -cache[f"{text}|{p}"]) + rest
    if n % 10 == 0:
        cache_file.write_text(json.dumps(cache))
        print(n, round(time.time() - t0), "s", flush=True)
cache_file.write_text(json.dumps(cache))
f = a.work / f"rerank_{a.name.split()[0]}.json"
f.write_text(json.dumps({a.name: out}))
print("seconds per question", round((time.time() - t0) / len(out), 1))
