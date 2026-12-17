"""The premise catalogue: the world's own statements the reader may cite
when a question takes for granted something they contradict.

A false-premise flag is only as good as its ground, so the reader never
names a premise on its own judgement alone. It is handed this catalogue,
one line per record, and must cite one id from it; code keeps the flag
only when that id is here (engine.m5.routing.vetted_premise). Each line is
the record's own `use_note.means`.

Two kinds of record are listed:
- voiced contested claims, honest limits and doctrinal witnesses, from the
  compiled repository. The voice is handed the record and corrects the
  premise from it.
- analytic contested claims and honest limits, from the package's frozen
  record copy. The voice never sees these. The Facilitator states the
  correction before the voice speaks (engine.m4.facilitator_turns.
  premise_correction_turn), and the voice answers from its own records
  without granting the premise.

An analytic record is listed only when its correction can be spoken: the
statement meets the reading bar on its own, says nothing past the world's
window, and a contested claim names at least one position held against
it. A record that fails is left out, so the reader cannot cite it.
"""
from engine.m1.horizon import horizon_breaches
from engine.m7.turn_readability import score_turn

PREMISE_RECORD_TYPES = ("contested_claim", "honest_limit", "doctrinal_witness")
ANALYTIC_PREMISE_TYPES = ("contested_claim", "honest_limit")


def _means(record: dict) -> str:
    return " ".join(((record.get("use_note") or {}).get("means") or "").split())


def is_analytic_premise(record: dict) -> bool:
    return record.get("voice") == "analytic" and record.get("record_type") in ANALYTIC_PREMISE_TYPES


def correction_statement(record: dict) -> str:
    """The record's own sentence the Facilitator speaks in a correction."""
    return _means(record)


def correction_problems(record: dict, window_end: int | None) -> list[str]:
    """Why an analytic record's correction cannot be spoken; empty when it can."""
    statement = correction_statement(record)
    if not statement:
        return ["no use_note.means"]
    problems = []
    if record.get("record_type") == "contested_claim" and not record.get("held_against"):
        problems.append("a contested claim with nothing held against it")
    score = score_turn(statement)
    if score.scored:
        problems.extend(score.failures)
    # The Facilitator speaks the correction, from outside every tradition: it
    # may name a modern scholar, and record-talk is not a breach there.
    if breaches := horizon_breaches(statement, window_end, speaker="facilitator"):
        problems.append("horizon breach: " + ", ".join(sorted({b["label"] for b in breaches})))
    return problems


def speakable_analytic(analytic_records: dict[str, dict], window_end: int | None) -> dict[str, dict]:
    """The analytic premise records whose correction can be spoken."""
    return {
        rid: record for rid, record in analytic_records.items()
        if is_analytic_premise(record) and not correction_problems(record, window_end)
    }


def catalogue_entries(
    repository_records: dict[str, dict], analytic_records: dict[str, dict] | None = None, window_end: int | None = None,
) -> dict[str, str]:
    """{record id: its use_note.means}, in id order, for every voiced
    premise-type record that has one and every speakable analytic one."""
    candidates = {rid: r for rid, r in repository_records.items() if r.get("record_type") in PREMISE_RECORD_TYPES}
    candidates.update(speakable_analytic(analytic_records or {}, window_end))
    return {rid: means for rid in sorted(candidates) if (means := _means(candidates[rid]))}


def reader_catalogue(entries: dict[str, str]) -> str:
    """The catalogue as the reader's prompt lists it: "id: statement"."""
    return "\n".join(f"{rid}: {means}" for rid, means in entries.items())
