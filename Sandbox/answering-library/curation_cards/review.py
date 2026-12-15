"""The checks after the script: an independent re-read of a random tenth of
the cards, and a comparison with the curated records that cover the same
passages.

Re-read: a seeded random sample, a tenth of the cards and never fewer than
REREAD_MIN, read by a separate reader against the passage and its window,
using the V7 error tiers:
  tier 1: a false or added fact, or the wrong speaker;
  tier 2: the wrong place in the argument, or a misuse the card does not name.

Comparison: a curated lpc record covers a carded passage when one of its
sources cites lines of the same vendored file that overlap the passage. The
reader sets the card beside the record's use_note (means, not_for) and claim
guards and says whether they disagree. The record wins; a disagreement is
logged, never written into either.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

import yaml

from index.bench import parse_citations
from index.catalog import REPO_ROOT

from . import cards, claimcheck, gather

REREAD_MIN = 10
TIERS = (0, 1, 2)
COMPARE = ("agree", "card_misses_guard", "card_contradicts", "different_focus")

REREAD_INSTRUCTION = """You are an independent reader checking passage reading cards against the primary text. A card is a project-written description of one passage (Latin or English) of an early Christian source; it must never add anything the passage and its window do not support.

For each CARD below, read the PASSAGE and its WINDOW, then judge the card's own lines (speaker, claims, doing, not_for, questions). Ignore the "where" line (written by code) and the perspective lines (a scholar's framing, kept apart).

Error tiers:
- tier 1: a false or added fact (anything not in the passage or window), or the wrong speaker.
- tier 2: the wrong place in the argument (what the passage is doing is misread), or a misuse the passage invites that the card fails to name in not_for.
List every error you find with its tier, the field, and a short reason. A card with no error gets [].
Also give "visitor_questions_fit": "yes" | "partly" | "no": do the questions really bear on this passage?

Reply with one JSON object and nothing else, written to the reply path you were given:
{"reads": [{"passage_id": "...", "errors": [{"tier": 1, "field": "says", "reason": "..."}], "visitor_questions_fit": "yes", "note": ""}]}
Every card below must appear exactly once.
"""

COMPARE_INSTRUCTION = """You compare passage reading cards with the project's curated records that cover the same passage. The record is the reviewed authority. For each PAIR, decide:
- "agree": the card says nothing that conflicts with the record's meaning, guards or not_for list.
- "card_misses_guard": the card is compatible but leaves out a misuse the record guards against (name it).
- "card_contradicts": the card says or allows something the record rules out (say what).
- "different_focus": the record covers a different point of a long passage; no conflict.
Reply with one JSON object and nothing else, written to the reply path you were given:
{"pairs": [{"pair_id": "...", "verdict": "agree", "note": "..."}]}
Every pair below must appear exactly once.
"""


def sample(card_rows: list[dict], seed: int = 20261214) -> list[dict]:
    n = max(REREAD_MIN, math.ceil(len(card_rows) / 10))
    return random.Random(seed).sample(card_rows, min(n, len(card_rows)))


def _card_block(card: dict) -> str:
    shown = {"passage_id": card.get("passage_id"), "speaker": (card.get("speaker") or {}).get("name", ""),
             "claims": [c.get("text") for c in card.get("claims") or []],
             "doing": {k: (card.get("doing") or {}).get(k, "") for k in ("mode", "toward")},
             "not_for": card.get("not_for"), "questions": card.get("questions")}
    return json.dumps(shown, ensure_ascii=False, indent=1)


def export_reread(out_dir: Path) -> Path:
    """A random tenth of the final, indexed cards: the cards a later stage would use."""
    rows = [c for c in claimcheck.read_final(out_dir) if c["indexed"]]
    chosen = sample(rows)
    selection = json.loads((gather.work_dir(out_dir) / "cards" / "selection.json").read_text(encoding="utf-8"))
    parts = [REREAD_INSTRUCTION]
    for card in chosen:
        text = cards.supplied(out_dir, card["passage_id"], selection[card["passage_id"]])
        parts.append(f"\n## CARD {card['passage_id']}\nWork: {text['header']}")
        if text["opening"]:
            parts.append(f"Opening of this letter: {text['opening']}")
        parts.append(f"WINDOW BEFORE: {text['before'] or '(none)'}\nPASSAGE: {text['passage']}\nWINDOW AFTER: {text['after'] or '(none)'}")
        parts.append("Card:\n" + _card_block(card))
    directory = gather.work_dir(out_dir) / "reread"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "sample.json").write_text(json.dumps([c["passage_id"] for c in chosen], indent=1), encoding="utf-8")
    packet = directory / "reread.in.md"
    packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return packet


def import_reread(out_dir: Path) -> dict:
    directory = gather.work_dir(out_dir) / "reread"
    expected = json.loads((directory / "sample.json").read_text(encoding="utf-8"))
    reads = json.loads((directory / "reread.out.json").read_text(encoding="utf-8"))["reads"]
    got = [r["passage_id"] for r in reads]
    if sorted(got) != sorted(expected):
        raise ValueError(f"re-read reply covers {sorted(set(got) ^ set(expected))} wrongly")
    for r in reads:
        for e in r["errors"]:
            if e.get("tier") not in (1, 2):
                raise ValueError(f"{r['passage_id']}: tier {e.get('tier')}")
    n = len(reads)
    tier1 = sum(1 for r in reads if any(e["tier"] == 1 for e in r["errors"]))
    tier12 = sum(1 for r in reads if r["errors"])
    return {"read": n, "free_of_tier1_2": n - tier12, "with_tier1": tier1, "with_tier2_only": tier12 - tier1,
            "reads": reads}


def _front(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return yaml.safe_load(text.split("---", 2)[1]) if text.startswith("---") else {}


def covering_records(card_rows: list[dict], world: str = "lpc") -> list[dict]:
    """(card, record) pairs where the record cites lines overlapping the card's passage."""
    spans = {}
    for card in card_rows:
        file = card["where"]["file"].removeprefix("cic/texts/")
        spans.setdefault(file, []).append((card["where"]["lines"][0], card["where"]["lines"][1], card))
    pairs = []
    for path in sorted((REPO_ROOT / "records" / world).glob("*/*.md")):
        front = _front(path)
        if not front.get("id"):
            continue
        for source in front.get("sources") or []:
            for c in parse_citations(str(source.get("locus") or "")):
                for first, last, card in spans.get(c.file, []):
                    if c.start <= last and c.end >= first:
                        pairs.append({"pair_id": f"{card['passage_id']}|{front['id']}", "card": card, "record": front})
    seen, unique = set(), []
    for p in pairs:
        if p["pair_id"] not in seen:
            seen.add(p["pair_id"])
            unique.append(p)
    return unique


def _answered(directory: Path) -> dict[str, dict]:
    """Pair verdicts from every reply file; a pair answered twice keeps the first."""
    items: dict[str, dict] = {}
    for reply in sorted(directory.glob("compare*.out.json")):
        for item in json.loads(reply.read_text(encoding="utf-8"))["pairs"]:
            items.setdefault(item["pair_id"], item)
    return items


def export_compare(out_dir: Path) -> tuple[Path | None, int]:
    """Writes a packet for every covered pair that no reply file answers yet
    (a reply that skipped a pair is answered by a second packet). Final,
    indexed cards only."""
    pairs = covering_records([c for c in claimcheck.read_final(out_dir) if c["indexed"]])
    directory = gather.work_dir(out_dir) / "compare"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "pairs.json").write_text(json.dumps([p["pair_id"] for p in pairs], indent=1), encoding="utf-8")
    done = _answered(directory)
    pairs = [p for p in pairs if p["pair_id"] not in done]
    if not pairs:
        return None, 0
    parts = [COMPARE_INSTRUCTION]
    for p in pairs:
        r = p["record"]
        record_view = {"id": r["id"], "use_note": r.get("use_note"), "claim_guards": r.get("claim_guards"),
                       "text": r.get("text")}
        parts.append(f"\n## PAIR {p['pair_id']}\nCARD:\n{_card_block(p['card'])}\nRECORD:\n"
                     + json.dumps(record_view, ensure_ascii=False, indent=1, default=str))
    packet = directory / f"compare{len(list(directory.glob('compare*.in.md'))) + 1:02d}.in.md"
    packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return packet, len(pairs)


def import_compare(out_dir: Path) -> dict:
    directory = gather.work_dir(out_dir) / "compare"
    expected = json.loads((directory / "pairs.json").read_text(encoding="utf-8"))
    if not expected:
        return {"pairs": 0, "verdicts": {}, "items": []}
    answered = _answered(directory)
    items = [answered[p] for p in expected if p in answered]
    if len(items) != len(expected):
        raise ValueError("comparison reply does not cover the pairs exactly")
    verdicts: dict[str, int] = {}
    for i in items:
        if i["verdict"] not in COMPARE:
            raise ValueError(f"verdict {i['verdict']}")
        verdicts[i["verdict"]] = verdicts.get(i["verdict"], 0) + 1
    return {"pairs": len(items), "verdicts": verdicts, "items": items}
