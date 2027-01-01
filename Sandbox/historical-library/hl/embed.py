"""Embed passages with an open model on the CPU. Restartable: finished blocks are kept.

python -m hl.embed --db LIB.db --out DIR --model BAAI/bge-m3 --view raw|head|context
"""
import argparse
import json
import logging
import sqlite3
import time
from pathlib import Path

import numpy as np

BLOCK = 512
PREFIX = {"intfloat/multilingual-e5-small": ("query: ", "passage: ")}


def rows(db: Path, view: str, extra: dict[int, str] | None = None) -> list[tuple[int, str]]:
    """raw = the passage alone; head = author, date and section title in front of it."""
    con = sqlite3.connect(db)
    q = """SELECT p.pid,p.text,p.author,p.year_from,p.year_to,p.place,s.path FROM passages p
           JOIN sections s ON s.file_id=p.file_id AND s.n=p.section ORDER BY p.pid"""
    out = []
    for pid, text, author, lo, hi, place, path in con.execute(q):
        if view == "head":
            text = f"{author}, {place}, {lo}-{hi}. {path[-160:]}\n{text}"
        elif view == "context":
            if pid not in extra:
                continue
            text = f"{extra[pid]}\n{text}"
        out.append((pid, text))
    return out


def load(model: str, threads: int):
    import torch
    from sentence_transformers import SentenceTransformer
    logging.disable(50)
    torch.set_num_threads(threads)
    m = SentenceTransformer(model, device="cpu", model_kwargs={"dtype": torch.bfloat16})
    m.max_seq_length = 512
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--model", default="BAAI/bge-m3")
    ap.add_argument("--view", default="raw")
    ap.add_argument("--extra", type=Path)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    extra = {int(k): v for k, v in json.loads(a.extra.read_text()).items()} if a.extra else None
    data = sorted(rows(a.db, a.view, extra), key=lambda r: len(r[1]))
    a.out.mkdir(parents=True, exist_ok=True)
    m = load(a.model, a.threads)
    pre = PREFIX.get(a.model, ("", ""))[1]
    t0, done = time.time(), 0
    for b in range(0, len(data), BLOCK):
        f = a.out / f"b{b:07d}.npz"
        part = data[b:b + BLOCK]
        if not f.exists():
            v = m.encode([pre + t for _, t in part], batch_size=8, normalize_embeddings=True)
            tmp = f.with_suffix(".tmp.npz")
            np.savez(tmp, pid=np.array([p for p, _ in part]), v=v.astype(np.float16))
            tmp.rename(f)
            done += len(part)
            print(b + len(part), len(data), round(done / (time.time() - t0), 1), "passages/s", flush=True)
    vs = [np.load(f) for f in sorted(a.out.glob("b*.npz"))]
    pid = np.concatenate([x["pid"] for x in vs])
    o = np.argsort(pid)
    np.savez(a.out / "all.npz", pid=pid[o], v=np.concatenate([x["v"] for x in vs])[o])
    (a.out / "info.json").write_text(json.dumps({"model": a.model, "view": a.view, "n": len(pid)}))


if __name__ == "__main__":
    main()
