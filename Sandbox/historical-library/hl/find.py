"""Keyword search and reading, for a person or a program, with no model and no vectors.

python -m hl.find --db LIB.db search "words" ["more words" ...] [--n 12] [--from 200] [--to 350] [--voices insiders|outsiders]
python -m hl.find --db LIB.db read PID [PID ...] [--around 1]
"""
import argparse
from pathlib import Path

from .search import Library, rrf

ap = argparse.ArgumentParser()
ap.add_argument("--db", type=Path, required=True)
ap.add_argument("cmd", choices=["search", "read"])
ap.add_argument("what", nargs="+")
ap.add_argument("--n", type=int, default=12)
ap.add_argument("--from", dest="lo", type=int)
ap.add_argument("--to", type=int)
ap.add_argument("--voices")
ap.add_argument("--around", type=int, default=0)
ap.add_argument("--width", type=int, default=420)
a = ap.parse_args()
lib = Library(a.db)
if a.cmd == "search":
    limits = {"from": a.lo, "to": a.to, "voices": a.voices}
    pids = rrf([lib.bm25(q, limits=limits) for q in a.what])[:a.n]
else:
    pids = [p for w in a.what for p in lib.around(int(w), a.around, a.around)]
for pid in pids:
    r = lib.row(pid)
    print(f"[{pid}] {r['author']}, {r['year_from']}-{r['year_to']}, {r['place']} ({r['stance']}, {r['lang']}) | {r['section'][-90:]}")
    print(r["text"][:a.width] + ("..." if len(r["text"]) > a.width else "") if a.cmd == "search" else r["text"], "\n")
