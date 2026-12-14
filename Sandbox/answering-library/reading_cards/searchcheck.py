"""The small search check: do the card column and the text together find the
gate's passages from a visitor's own words, where plain text did not?

Two indexes of the world's shelf, built by index.store from the same
segmenter output: "plain" (context column empty) and "cards" (the context
column holds the card text of every card with no fact fault (status "ok" or
  "form"); never
source text). Queries are the visitor wordings of the topic's sub-questions,
as the repository holds them, scored with the bench's own ranking
(index.bench.ranked).

Two gold sets, scored separately:
- gate: for a sub-question, the cited passages the verify reader said bear on
  it (the reader never saw a card; the card writer never saw the wordings or
  the sub-questions);
- records: the passages the curated records in the world's coverage cells
  cite, the bench's own gold, for the topic's cells only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from index import bench, catalog, generate

from . import cards, gather, verify

DEPTHS = (5, 10, 20)


def write_card_contexts(out_dir: Path, ctx_dir: Path) -> int:
    """Context records for build-index, one file per source file."""
    from index.store import CONTEXT_OK
    rows = [c for c in cards.read_cards(out_dir) if c["status"] != "flagged"]
    by_file: dict[str, list[dict]] = {}
    hashes = {}
    for c in rows:
        file = c["where"]["file"].removeprefix("cic/texts/")
        if file not in hashes:
            hashes[file] = {p.passage_id: generate.text_hash(p.text)
                            for p in (generate.contract.read_file_passages(out_dir, file) or [])}
        by_file.setdefault(file, []).append({"passage_id": c["passage_id"], "text_hash": hashes[file][c["passage_id"]],
                                             "prompt_version": "reading-card-gate", "context": cards.card_text(c),
                                             "status": CONTEXT_OK, "reasons": [],
                                             "model_id": "claude-code-session:sonnet", "usage": None, "live_test": None})
    target = generate.context_dir(ctx_dir)
    target.mkdir(parents=True, exist_ok=True)
    for file, records in by_file.items():
        with open(generate.context_path(ctx_dir, file), "w", encoding="utf-8") as handle:
            for r in records:
                handle.write(json.dumps(r, ensure_ascii=False) + "\n")
    link = ctx_dir / "passages"
    if not link.exists():
        os.symlink((out_dir / "passages").resolve(), link)
    return len(rows)


def topic_wordings(cluster: str = verify.TOPIC_CLUSTER) -> dict[str, list[tuple[str, str]]]:
    subs = bench.load_subquestions()
    questions = bench.load_questions()
    out = {}
    for sid, sub in subs.items():
        if sid.startswith(cluster + "."):
            out[sid] = [(w, questions[w]) for w in sub["ids"] if w in questions]
    return out


def gate_gold(out_dir: Path) -> dict[str, set[str]]:
    gold: dict[str, set[str]] = {}
    selection = json.loads((gather.work_dir(out_dir) / "cards" / "selection.json").read_text(encoding="utf-8"))
    for pid, entry in selection.items():
        if entry["role"] == "cited":
            for sid in entry["bears_on"]:
                gold.setdefault(sid, set()).add(pid)
    return gold


def score(db: Path, world: str, wordings: dict[str, list[tuple[str, str]]], gold: dict[str, set[str]]) -> list[dict]:
    cases = []
    for sid, items in wordings.items():
        targets = gold.get(sid) or set()
        if not targets:
            continue
        for wid, text in items:
            ranked = bench.ranked(db, text, world, depth=100)
            ranks = [i + 1 for i, pid in enumerate(ranked) if pid in targets]
            cases.append({"sub_question": sid, "wording_id": wid, "wording": text, "gold": len(targets),
                          "best_rank": min(ranks) if ranks else None,
                          "found_top20": sum(1 for r in ranks if r <= 20),
                          "top5_gold": sum(1 for r in ranks if r <= 5)})
    return cases


def recall(cases: list[dict], k: int) -> float:
    return sum(1 for c in cases if c["best_rank"] is not None and c["best_rank"] <= k) / len(cases) if cases else 0.0


def record_gold(db: Path, world: str, cluster: str = verify.TOPIC_CLUSTER) -> dict[str, set[str]]:
    evidence = bench.load_record_evidence(catalog.REPO_ROOT / "records" / world)
    cells = bench.load_cells(world)
    gold: dict[str, set[str]] = {}
    for cell, record_ids in cells.items():
        if not cell.startswith(cluster + "."):
            continue
        for rid in record_ids:
            if rid in evidence:
                gold.setdefault(cell, set()).update(bench.gold_passages(db, evidence[rid]))
    return gold


def run(out_dir: Path, plain_db: Path, cards_db: Path, world: str = "lpc") -> dict:
    wordings = topic_wordings()
    result = {}
    for name, gold_fn in (("gate", lambda db: gate_gold(out_dir)), ("records", lambda db: record_gold(db, world))):
        per = {}
        for label, db in (("plain", plain_db), ("cards", cards_db)):
            cases = score(db, world, wordings, gold_fn(db))
            per[label] = {"cases": len(cases), **{f"at{k}": round(recall(cases, k), 3) for k in DEPTHS},
                          "items": cases}
        result[name] = per
    return result
