"""The wide net: for each question on the world's fixed list, word search and meaning search over the world's own shelf,
merged, top twenty.

The net searches only tradition rows whose dated window, where the row has one, overlaps the world's window. Scholarship
and other context rows are never searched. Every wording of a question is a ranking of its own, by words and by meaning,
and the rankings are merged by reciprocal rank fusion. The net only proposes; a strict reader chooses.
"""
import hashlib
import json
from pathlib import Path

from .search import fuse

NET_SIZE = 20
DEPTH = 100


def window_rows(rows: dict, window: dict) -> list[str]:
    """Row ids the net may search: tradition rows inside or overlapping the world's window, or with no dated window."""
    out = []
    for file_rows in rows.values():
        for row in file_rows:
            if row.get("role") != "tradition":
                continue
            dated = row.get("date") or {}
            start, end = dated.get("start"), dated.get("end")
            if isinstance(start, int) and isinstance(end, int) and (end < window["start"] or start > window["end"]):
                continue
            out.append(row["row_id"])
    return sorted(out)


def load_questions(path: Path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for q in data["questions"]:
        if not q.get("id") or not q.get("wordings"):
            raise ValueError(f"question {q!r} needs an id and at least one wording")
    return data


def questions_digest(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def cast(search, question: dict, size: int = NET_SIZE) -> list[int]:
    rankings = []
    for wording in question["wordings"]:
        rankings.append(search.keyword(wording, DEPTH))
        rankings.append(search.meaning(wording, DEPTH))
    return fuse.reciprocal_rank_fusion(rankings)[:size]
