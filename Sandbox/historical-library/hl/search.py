"""The search routes. Each takes a query and returns passage ids, best first."""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

import numpy as np

from .store import STOP


def words(q: str) -> list[str]:
    return [w for w in re.findall(r"\w+", q.lower()) if w not in STOP]


def rrf(lists: list[list[int]], k: int = 60, weights: list[float] | None = None) -> list[int]:
    """Reciprocal-rank fusion: a passage gains 1/(k+rank) from every list it is on."""
    score: dict[int, float] = {}
    for i, l in enumerate(lists):
        for r, pid in enumerate(l, 1):
            score[pid] = score.get(pid, 0) + (weights[i] if weights else 1) / (k + r)
    return sorted(score, key=lambda p: -score[p])


class Library:
    def __init__(self, db: Path, vectors: dict[str, Path] | None = None):
        self.con = sqlite3.connect(db)
        self.meta = {r[0]: r[1:] for r in self.con.execute(
            "SELECT pid,file_id,seq,layer,year_from,year_to,lang,stance FROM passages")}
        self.by_seq = {(m[0], m[1]): p for p, m in self.meta.items()}
        self.vec = {}
        for name, path in (vectors or {}).items():
            z = np.load(path / "all.npz")
            self.vec[name] = (z["pid"], z["v"].astype(np.float32))
        if not self.con.execute("SELECT 1 FROM sqlite_master WHERE name='stem'").fetchone():
            self.con.execute("CREATE VIRTUAL TABLE stem USING fts5(text, head, content='', tokenize='porter unicode61 remove_diacritics 2')")
            self.con.execute("""INSERT INTO stem(rowid,text,head) SELECT p.pid,p.text,p.author||' '||s.path FROM passages p
                                JOIN sections s ON s.file_id=p.file_id AND s.n=p.section""")
            self.con.commit()

    def keep(self, pid: int, limits: dict | None, source_only: bool) -> bool:
        _, _, layer, lo, hi, _, stance = self.meta[pid]
        if source_only and layer != "text":
            return False
        if limits:
            if limits.get("from") is not None and hi < limits["from"]:
                return False
            if limits.get("to") is not None and lo > limits["to"]:
                return False
            if limits.get("voices") == "insiders" and stance != "insider":
                return False
            if limits.get("voices") == "outsiders" and stance == "insider":
                return False
        return True

    def bm25(self, q: str, n=100, table="stem", head=0.3, limits=None, source_only=False) -> list[int]:
        w = words(q)
        if not w:
            return []
        rows = self.con.execute(f"SELECT rowid FROM {table} WHERE {table} MATCH ? ORDER BY bm25({table},1.0,{head}) LIMIT ?",
                                (" OR ".join(f'"{x}"' for x in dict.fromkeys(w)), n * 5))
        return [p for (p,) in rows if self.keep(p, limits, source_only)][:n]

    def dense(self, qv: np.ndarray, view: str, n=100, limits=None, source_only=False, langs=None) -> list[int]:
        pid, v = self.vec[view]
        s = v @ qv
        out = []
        for i in np.argsort(-s)[:n * 20]:
            p = int(pid[i])
            if self.keep(p, limits, source_only) and (not langs or self.meta[p][5] in langs):
                out.append(p)
                if len(out) == n:
                    break
        return out

    def row(self, pid: int) -> dict:
        r = self.con.execute("""SELECT p.file_id,p.seq,p.start,p."end",p.text,p.author,p.year_from,p.year_to,p.place,p.lang,
            p.stance,s.path,p.layer FROM passages p JOIN sections s ON s.file_id=p.file_id AND s.n=p.section WHERE pid=?""", (pid,)).fetchone()
        return dict(zip("file_id seq start end text author year_from year_to place lang stance section layer".split(), r))

    def around(self, pid: int, before=1, after=1) -> list[int]:
        f, s = self.meta[pid][:2]
        return [self.by_seq[(f, x)] for x in range(s - before, s + after + 1) if (f, x) in self.by_seq]
