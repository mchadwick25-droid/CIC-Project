"""Scoring search against passages known to answer a question: the passages the records cite, and hand-checked known items.

The sub-questions are cut into a tuning half and a held-out half by a fixed seed. A sub-question's wordings stay together.
"""
import hashlib
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Sequence

import yaml

from . import catalog, normalize, paths, store
from .search import Lens

SEED = "library-search-2026-12-25"
DEPTHS = (5, 10, 20)


@dataclass(frozen=True)
class Query:
    query_id: str
    text: str
    lens: Lens
    gold: frozenset
    split: str
    group: str = ""


def split_of(group: str, seed: str = SEED) -> str:
    return "tuning" if hashlib.sha256(f"{seed}:{group}".encode()).digest()[0] % 2 else "held-out"


def _plain(text: str) -> str:
    return " ".join(re.findall(r"[^\W_]+", normalize.fold(text)))


def cited_passages(index: store.Index, evidence, folded: dict[str, list[tuple[int, str]]]) -> set[int]:
    """The passages that hold the record's cited lines, or the opening ten words of its quote. `folded` keeps read files."""
    found: set[int] = set()
    for c in evidence.citations:
        found.update(r[0] for r in index.db.execute(
            "SELECT p.id FROM passages p JOIN files f ON f.id = p.file_id WHERE f.file = ? AND p.line_start <= ? AND p.line_end >= ?",
            (c.file, c.end, c.start)))
    probe = " ".join(_plain(evidence.quote or "").split()[:10])
    for file in sorted({c.file for c in evidence.citations}) if probe else ():
        if file not in folded:
            folded[file] = [(pid, _plain(text)) for pid, text in index.db.execute(
                "SELECT p.id, p.text FROM passages p JOIN files f ON f.id = p.file_id WHERE f.file = ?", (file,))]
        found.update(pid for pid, text in folded[file] if probe in text)
    return found


def record_queries(index: store.Index, world: str, lens_ids: Callable[[Lens], Sequence[int]]) -> list[Query]:
    """One query for each sub-question and visitor wording that a record of the world answers from a cited passage."""
    from index import bench as records

    lens = Lens("eng", (catalog.entry_id(world),))
    inside = set(int(i) for i in lens_ids(lens))
    folded: dict = {}
    gold = {rid: cited_passages(index, ev, folded) for rid, ev in records.load_record_evidence(paths.REPO_ROOT / "records" / world).items()}
    questions, subquestions = records.load_questions(), records.load_subquestions()
    out = []
    for cell, record_ids in records.load_cells(world).items():
        wanted = set().union(*(gold.get(r, set()) for r in record_ids)) if record_ids else set()
        for wording in subquestions.get(cell, {}).get("ids", ()):
            if wanted and questions.get(wording):
                out.append(Query(f"{world}:{cell}:{wording}", questions[wording], lens, frozenset(wanted & inside), split_of(cell), cell))
    return out


def known_items(index: store.Index, path: Path, within_work: bool = False) -> list[Query]:
    """Hand-checked items: an English question and the division of a source-language work that answers it."""
    out = []
    for item in yaml.safe_load(path.read_text(encoding="utf-8"))["items"]:
        gold = {r[0] for r in index.db.execute(
            "SELECT p.id FROM passages p JOIN files f ON f.id = p.file_id WHERE f.file = ? AND p.apparatus = 0 AND p.language = ? "
            "AND (p.division = ? OR p.division LIKE ? || '.%')", (item["file"], item["language"], item["division"], item["division"]))}
        lens = Lens(item["language"], files=(item["file"],) if within_work else ())
        out.append(Query(item["id"], item["question"], lens, frozenset(gold), split_of(item["id"]), item["id"]))
    return out


def best_rank(ranking: Sequence[int], gold: frozenset) -> int | None:
    return next((n for n, item in enumerate(ranking, 1) if item in gold), None)


def sign_test(wins: int, losses: int) -> float:
    """Two-sided exact p for wins against losses; ties are left out."""
    n = wins + losses
    if not n:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(wins, losses) + 1)) / 2 ** n)


def hits(ranks: Sequence[int | None], k: int) -> int:
    return sum(1 for r in ranks if r is not None and r <= k)


def paired(a: Sequence[int | None], b: Sequence[int | None], k: int) -> dict:
    inside = lambda r: r is not None and r <= k
    wins = sum(1 for x, y in zip(a, b) if inside(x) and not inside(y))
    losses = sum(1 for x, y in zip(a, b) if inside(y) and not inside(x))
    return {"wins": wins, "losses": losses, "p": round(sign_test(wins, losses), 4)}


def paired_groups(groups: Sequence[str], a: Sequence[int | None], b: Sequence[int | None], k: int) -> dict:
    """The same test with one count for each sub-question: the wordings of one sub-question share their cited passages, so
    they are not separate evidence."""
    lead: dict[str, int] = {}
    for group, x, y in zip(groups, a, b):
        lead[group] = lead.get(group, 0) + (x is not None and x <= k) - (y is not None and y <= k)
    wins, losses = sum(1 for v in lead.values() if v > 0), sum(1 for v in lead.values() if v < 0)
    return {"wins": wins, "losses": losses, "p": round(sign_test(wins, losses), 4)}


def score(queries: Sequence[Query], methods: dict[str, Callable[[Query], Sequence[int]]], against: str) -> dict:
    ranks = {name: [best_rank(method(q), q.gold) for q in queries] for name, method in methods.items()}
    return compare(queries, ranks, against)


def compare(queries: Sequence[Query], ranks: dict[str, list[int | None]], against: str) -> dict:
    groups = [q.group for q in queries]
    others = {n: r for n, r in ranks.items() if n != against}
    return {"queries": len(queries), "sub_questions": len(set(groups)), "with_answer_in_reach": sum(1 for q in queries if q.gold),
            "hits": {n: {k: hits(r, k) for k in DEPTHS} for n, r in ranks.items()},
            "sub_questions_reached": {n: {k: len({g for g, x in zip(groups, r) if x is not None and x <= k}) for k in DEPTHS} for n, r in ranks.items()},
            "paired_by_query": {f"{n} against {against}": {k: paired(r, ranks[against], k) for k in DEPTHS} for n, r in others.items()},
            "paired_by_sub_question": {f"{n} against {against}": {k: paired_groups(groups, r, ranks[against], k) for k in DEPTHS}
                                       for n, r in others.items()},
            "ranks": {n: dict(zip((q.query_id for q in queries), r)) for n, r in ranks.items()}}


def methods(searcher) -> dict[str, Callable[[Query], Sequence[int]]]:
    """Keyword search alone, meaning search alone, and the full search as it is set."""
    from .search import terms

    depth = max(DEPTHS)
    return {
        "keyword only": lambda q: searcher.words(q.lens, terms(q.text), depth),
        "meaning only": lambda q: searcher.meaning(q.lens, q.text, depth),
        "full search": lambda q: [i for i, _ in searcher.rank(q.lens, q.text)[0][:depth]],
    }
