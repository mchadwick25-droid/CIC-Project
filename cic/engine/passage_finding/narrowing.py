"""One narrowing pass for a proposal the gate dropped over its claim or setting.

The writer may only remove or weaken: it cuts the claim and the setting back to what the passage holds, or answers
"nothing left". Code holds it to that: every content word of the narrowed claim and setting must already be in the old
claim and setting, or be one of a few weakening words. A fresh blind reader then re-checks the narrowed proposal with the
same brief. A second failure is final. A speaker failure is never narrowed.
"""
import re
from dataclasses import replace
from pathlib import Path

from . import texts
from .gate import SETTING_FIELDS, Proposal

BRIEF = Path(__file__).resolve().parent / "briefs" / "narrowing.txt"
NOTHING_LEFT = "nothing left"
WEAKENERS = frozenset("""some certain one several many may might can could perhaps reported reports reportedly says said
    describes described tells told speaks spoke writes wrote names named mentions mentioned only least part partly at
    people person men women others something things seems appears according passage text he she they it his her their its them him this that these those who whom
    which what when where how does do did is are was were be been being has have had not no a an the of to in on at by for
    with as from and or but also""".split())
_WORD = re.compile(r"[a-z0-9]+")


def _words(text: str) -> set[str]:
    return set(_WORD.findall((text or "").casefold().replace("’", "'").replace("'", "")))


def request(p: Proposal, db: Path, note: str, unsupported: str) -> dict:
    passage = texts.get(db, p.passage_id)
    return {
        "item_id": p.proposal_id,
        "work": p.work,
        **texts.setting_of(db, passage),
        "proposal": {"setting": {k: v for k, v in (p.setting or {}).items() if v}, "claim": p.claim},
        "checker_said": {"unsupported_part": unsupported, "note": note},
        "reply_format": {"item_id": "copy", "claim": f"the narrowed claim, or {NOTHING_LEFT}",
                         "setting": {f: "kept, cut back, or empty" for f in SETTING_FIELDS}},
    }


def only_removes(old: Proposal, claim: str, setting: dict) -> list[str]:
    """Words the narrowed claim or setting adds; empty when it only removes or weakens."""
    allowed = _words(old.claim) | {w for v in (old.setting or {}).values() for w in _words(v)} | WEAKENERS
    added = _words(claim) - allowed
    for name in SETTING_FIELDS:
        new_value = (setting or {}).get(name) or ""
        if new_value and not (old.setting or {}).get(name):
            added |= {f"{name}:new"}
        added |= _words(new_value) - allowed
    return sorted(added)


def apply(old: Proposal, reply: dict) -> tuple[Proposal | None, str]:
    """The narrowed proposal and an empty reason, or None and why it is dropped."""
    claim = str(reply.get("claim", "")).strip()
    if not claim or claim.casefold().rstrip(".") == NOTHING_LEFT:
        return None, "nothing left"
    setting = {k: str(v).strip() for k, v in (reply.get("setting") or {}).items() if k in SETTING_FIELDS and str(v).strip()}
    if (old.setting or {}).get("said_by") and setting.get("said_by") != old.setting.get("said_by"):
        return None, "narrowing changed who speaks"
    added = only_removes(old, claim, setting)
    if added:
        return None, f"narrowing added words: {', '.join(added)}"
    return replace(old, proposal_id=f"{old.proposal_id}.n", claim=claim, setting=setting), ""
