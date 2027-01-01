"""Meaning vectors for every passage in the Library, small enough for one computer and quick enough to rebuild.

python -m hl.meaning build --db FULL.db --out DIR [--workers 4]
One signed byte per dimension, in passage order: row n belongs to passage n+1.
"""
import argparse
import json
import sqlite3
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from .ingest import clean
from .store import TEXTS

MODEL = "minishlab/potion-multilingual-128M"
_model = None


def model():
    global _model
    if _model is None:
        from model2vec import StaticModel
        _model = StaticModel.from_pretrained(MODEL)
    return _model


def unit(v: np.ndarray) -> np.ndarray:
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)


def small(v: np.ndarray) -> np.ndarray:
    return np.clip(np.round(unit(v) * 400), -127, 127).astype(np.int8)


def one(job) -> int:
    path, total, db, fid, name, fmt = job
    rows = sqlite3.connect(db).execute('SELECT pid,start,"end" FROM passages WHERE fid=? ORDER BY pid', (fid,)).fetchall()
    if not rows:
        return 0
    raw = (TEXTS / name).read_text(encoding="utf-8", errors="replace", newline="")
    v = small(model().encode([clean(raw[a:b], fmt != "plain") for _, a, b in rows]))
    out = np.load(path, mmap_mode="r+")
    out[rows[0][0] - 1:rows[-1][0]] = v
    out.flush()
    return len(rows)


def build(db: Path, out: Path, workers: int):
    out.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(db)
    total = con.execute("SELECT max(pid) FROM passages").fetchone()[0]
    path = out / "vectors.npy"
    np.lib.format.open_memmap(path, mode="w+", dtype=np.int8, shape=(total, model().dim)).flush()
    jobs = [(path, total, db, *r) for r in con.execute("SELECT fid,name,format FROM files ORDER BY fid")]
    done, t = 0, time.time()
    with Pool(workers) as pool:
        for n, k in enumerate(pool.imap_unordered(one, jobs), 1):
            done += k
            if n % 100 == 0:
                print(n, done, round(time.time() - t), "s", flush=True)
    (out / "about.json").write_text(json.dumps({"model": MODEL, "passages": total, "dimensions": model().dim}))
    print(done, "passages")


class Meaning:
    def __init__(self, home: Path):
        self.v = np.load(home / "vectors.npy", mmap_mode="r")

    def search(self, texts: list[str], k: int) -> list[list[int]]:
        q = unit(model().encode(texts)).astype(np.float32).T
        ids, best = np.zeros((0, len(texts)), np.int64), np.zeros((0, len(texts)), np.float32)
        for i in range(0, len(self.v), 20_000):
            c = self.v[i:i + 20_000].astype(np.float32) @ q
            top = np.argpartition(-c, min(k, len(c) - 1), axis=0)[:k]
            ids, best = np.concatenate([ids, top + i + 1]), np.concatenate([best, np.take_along_axis(c, top, 0)])
            keep = np.argsort(-best, axis=0)[:k]
            ids, best = np.take_along_axis(ids, keep, 0), np.take_along_axis(best, keep, 0)
        return [[int(x) for x in col] for col in ids.T]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build"])
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    build(a.db, a.out, a.workers)
