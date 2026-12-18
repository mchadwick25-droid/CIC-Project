"""The paragraph repair, as a trial arm: where the engine sets an answer aside
because its redraft still has a paragraph with no verified citation, keep the
paragraphs that carry one and ship those; with none left, ship the world's own
answer record; with no answer record, the set-aside stands.

The decision point is the one in engine.m4.turn where the redraft's hard
offenses are found. The trial applies it to the redraft the engine set aside,
with the engine's own net, checks and fallback.
"""
from __future__ import annotations

from engine.m4 import turn as m4_turn
from engine.m4.uncited_claims import find_uncited_paragraphs


def _net(text: str, records: dict, **kw):
    return m4_turn.apply_net(text, repository_records=records, thin_topics=None, **kw)


def repair(raw_text: str, records: dict, offered_ids: dict | None) -> dict:
    """{"how": "paragraphs" | "answer_record" | "none", "text", "citations", "kept", "dropped", "record_id"}."""
    paragraphs = [p for p in (raw_text or "").split("\n\n") if p.strip()]
    kept = [p for p in paragraphs if _net(p, records)[1]]
    if kept:
        joined = "\n\n".join(kept)
        text, citations, net = _net(joined, records)
        hard = [o for o in find_uncited_paragraphs(net) if o["class"] == "wholly_uncited_paragraph"]
        if citations and not hard:
            return {"how": "paragraphs", "text": text, "citations": citations, "kept": len(kept),
                    "dropped": len(paragraphs) - len(kept), "record_id": None}
    record_id = m4_turn._answer_record_fallback(raw_text, offered_ids or {}, records)
    if record_id:
        text, citations, _ = _net(m4_turn._record_reply(records[record_id]), records, answer_record=record_id)
        if text.strip():
            return {"how": "answer_record", "text": text, "citations": citations, "kept": 0,
                    "dropped": len(paragraphs), "record_id": record_id}
    return {"how": "none", "text": "", "citations": [], "kept": 0, "dropped": len(paragraphs), "record_id": None}
