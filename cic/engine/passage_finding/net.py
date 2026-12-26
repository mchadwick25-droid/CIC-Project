"""The wide net: for each question on the world's fixed list, word search and meaning search over the world's own shelf,
merged, top twenty.

The net searches every row of the shelf, whatever its role and whatever its date. A row's role and the date of the book
go forward as labels and never decide what is searched. Every wording of a question is a ranking of its own, by words and by meaning,
and the rankings are merged by reciprocal rank fusion. The net only proposes; a strict reader chooses.
"""
import hashlib
import json
from pathlib import Path

from . import gate
from .search import fuse

NET_SIZE = 20
DEPTH = 100


def row_labels(rows: dict) -> dict[str, dict]:
    """Every row of the shelf, with the role and the carrier's date a later step will want."""
    return {row["row_id"]: {"role": row.get("role"), "carrier_date": gate.carrier_date(row) or gate.UNDATED}
            for file_rows in rows.values() for row in file_rows if row.get("row_id")}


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
