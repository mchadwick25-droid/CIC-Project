"""One declared registry of every record field that ever reaches a
participant or the model that speaks to them, replacing seven
independently-maintained lists that did not all agree with each other:
`engine/m2/builders.py` `build_prompt()`'s own direct field reads and
`_chunk_text()`'s separate ones, `engine/m4/evidence.py` `_head_text()`,
`engine/m4/citation_cards.py` `_LABEL_FIELDS`, `engine/m1/gates.py`
`_PERSPECTIVE_FIELDS` and `_ATTRIBUTION_FIELDS`, and
`engine/m1/cross_world.py` `_PARTICIPANT_FIELDS`.

That disagreement is not hypothetical: `story.tellable_as` and
`voice_craft.identity`/`guard`/`flavor_notes[].note`/
`characteristic_concerns[]` are both on several of these lists and were,
for a real stretch of this project's history, missing from
`gate_readability`'s own checks (`engine/m1/gates.py`) despite being
compiled into every single turn's prompt — the exact hole the
`tellable_as`/voice_craft readability drift slipped through. Reconciling
gate coverage against this registry is a separate, later decision (it
needs a ruling on whether some of these fields should ever be
readability-gated at all, not just added to a check) — this module only
makes the field list itself a single, checkable source of truth so a
gap like that can't happen silently again.

Each field's `role` names the surface it reaches a participant through,
because the same field can reach different surfaces differently:

- "instruction": standing guidance compiled above the ground line
  (`build_prompt()`'s `instruct()`, never `emit()`) — reaches the model as
  guidance on how to speak, never quoted back as the model's own claim
  about the world, and deliberately exempt from the leak-scan patterns in
  `gate_no_build_attribution` that would otherwise flag a real church-
  history sentence that happens to contain a date.
- "voice-diet": compiled into the model's own prompt as ground the voice
  may say back, verbatim or paraphrased — either in `build_prompt()`'s
  cached prefix, or in `_chunk_text()`'s retrieval-chunk files
  (`compiled/chunks/{lexicon,story,ambient,doctrinal_witness}/`).
- "evidence-head": the field `engine/m4/evidence.py`'s per-turn evidence
  block heads a record's entry with when retrieved live — a different,
  dynamic surface from the two above (see that module's own docstring
  for why the split exists).
- "participant-label": text a citation card, mark, or index entry shows
  directly (e.g. a Level-2 hover headline), independent of whether the
  voice itself ever says the words. Several of these are *derived* from
  more than one field (a figure's label picks between two entries in its
  `names` list; a quote's label joins its speaker to its source's `work`)
  — those derivations stay in `engine/m4/citation_cards.py`'s own helper
  functions (`_figure_label`, `_quote_label`), not reimplemented here;
  this registry only declares which fields feed them, so a future field
  those helpers start reading has to be declared too.
- "card-page": full sentences a card's click page shows that the voice never
  sees (a term's senses). No voice-facing consumer reads them: they stay out
  of the evidence block, the absence rule and the support check.
- "facilitator-spoken": composed, multi-sentence prose the Facilitator's
  own apparatus (not the world's Representative voice) puts in front of
  a participant, whether spoken verbatim in a turn
  (`engine/m4/facilitator_turns.py` `bridge_turn()`) or read on an
  expanded citation card. A different speaker/surface from every role
  above (all four of those reach the participant, if at all, through the
  world's own voice), so it is its own role rather than folded into
  "participant-label" — a label is a short display string by design (a
  term's `world_word` is defined to BE one word; a card's headline is
  one line); this is full composed sentences a real person reads or
  hears, and grading it for reading level is exactly the job
  `gate_readability` already does for every other spoken-prose role.

A field carrying more than one role is deliberate, not an error — most
fields reach a participant through more than one surface at once.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class SpokenField:
    role: str  # "instruction" | "voice-diet" | "evidence-head" | "participant-label" | "card-page" | "facilitator-spoken"
    note: str = ""


# record_type -> field_name -> SpokenField. Field order within a type
# follows first appearance in build_prompt()/engine.shape.build_shape(), so a
# diff against those functions reads in the same order.
SPOKEN_FIELDS: dict[str, dict[str, SpokenField]] = {
    "fleet_voice": {
        "register_statements": SpokenField("instruction", "list of {number, statement}"),
        "register_hold": SpokenField("instruction"),
        "pronoun_rule": SpokenField("instruction"),
        "citation_contract": SpokenField("instruction"),
        "story_quote_reach": SpokenField("instruction"),
        "limit_discipline": SpokenField("instruction"),
    },
    "voice_craft": {
        "identity": SpokenField("instruction"),
        "guard": SpokenField("instruction"),
        "characteristic_concerns": SpokenField("instruction", "list[str]"),
        "source_anchor": SpokenField("instruction", "present only when the world carries an approved-source anchoring paragraph"),
        "flavor_notes": SpokenField("instruction", "list of {segment, note}; .note is the spoken text"),
        "voice_and_stance": SpokenField("instruction", "present only when the world carries a voice-and-stance passage; compiled last above the ground line"),
    },
    "world_core": {
        "horizon": SpokenField("voice-diet"),
        "formation_logic": SpokenField("voice-diet"),
        "thinness": SpokenField("voice-diet"),
        "cautions": SpokenField("voice-diet"),
        "living_traditions": SpokenField("facilitator-spoken", "present only when Article 29 is CONFIRMED for this world; the Facilitator's present-day turn speaks it verbatim (facilitator_turns.present_day_turn), carried in compiled/frame.json, and it is never in the voice prompt"),
    },
    "term": {
        "plain_meaning": SpokenField("voice-diet", "build_prompt + _chunk_text + evidence-head"),
        "quick_meaning": SpokenField("voice-diet"),
        "world_word": SpokenField("participant-label", "prompt section header + citation-card label + _chunk_text"),
        "senses.translational": SpokenField("card-page", "shown on the term's card page under 'In this world' for a term not yet split into heard_today and meant_here"),
        "senses.heard_today": SpokenField("card-page", "shown on the term's card page as 'How we hear it today'"),
        "senses.meant_here": SpokenField("card-page", "shown on the term's card page as 'In this world'"),
    },
    "gravity": {
        "name": SpokenField("participant-label", "build_prompt's Gravities list + citation-card label fallback"),
        "description": SpokenField("evidence-head", "also citation-card label fallback"),
    },
    "quote": {
        "modern_rendering": SpokenField("evidence-head"),
        "text": SpokenField("evidence-head", "verbatim source wording: never voiced; shown on the quote card as the edition's words; kept on this role so the gates still scan it, never readability-graded by design"),
        "speaker_or_author": SpokenField("participant-label", "feeds _quote_label via _quote_speaker_label"),
        "sources": SpokenField("participant-label", "list of {source_id, locus}; feeds _quote_label"),
    },
    "story": {
        "tellable_as": SpokenField("voice-diet", "build_prompt + _chunk_text + evidence-head + citation-card label"),
        "text": SpokenField("voice-diet", "source wording, never voiced or shown; kept on this role so the gates still scan it, never readability-graded by design"),
        "telling": SpokenField("evidence-head", "the world's own reviewed telling, placed word for word into a turn by code; readability-graded"),
        "telling_short": SpokenField("evidence-head", "a shorter reviewed telling, placed word for word like telling; readability-graded"),
        "telling_medium": SpokenField("evidence-head", "a fuller reviewed telling, placed word for word like telling; readability-graded"),
        "telling_long": SpokenField("evidence-head", "the long reviewed telling in modern English, shown on the story's card page and read aloud in two to four minutes; never placed in an answer; readability-graded"),
        "heart": SpokenField("evidence-head", "what the story is about, carried as data for the voice's choice of telling; readability-graded"),
    },
    "demonstration": {
        "exchange": SpokenField("voice-diet", "list of {speaker, text}"),
    },
    "doctrinal_witness": {
        "text": SpokenField("voice-diet", "build_prompt + _chunk_text + evidence-head + citation-card label (first sentence)"),
        "positions": SpokenField("evidence-head", "_head_text fallback when text is absent"),
    },
    "honest_limit": {
        "statement": SpokenField("voice-diet", "citation-card label uses first sentence"),
    },
    "passage": {
        "text": SpokenField("evidence-head", "a leaf passage of a vendored edition, offered live beside the records; the voice restates it in the author's name and never types it, and the sentence it supports is read against it"),
    },
    "force": {
        "name": SpokenField("participant-label"),
        "description": SpokenField("evidence-head", "also citation-card label fallback"),
    },
    "contested_claim": {
        "claim": SpokenField("evidence-head", "also citation-card label"),
    },
    "figure": {
        "names": SpokenField("participant-label", "list of {tag, name}; feeds _figure_label's in-world/scholarly pick"),
        "bridge_line": SpokenField("evidence-head", "compiled into figures.json; read live by engine/m4/name_bridge.py"),
    },
    "source": {
        "work": SpokenField("participant-label", "feeds _quote_label via the cited quote's sources[].source_id"),
        "citation": SpokenField("participant-label", "the source line on a citation card (citation_cards.resolve_source_card) and the site's read-first list"),
    },
    "ambient": {
        "detail": SpokenField("voice-diet", "_chunk_text only"),
    },
    "modern_term": {
        "display_terms": SpokenField("participant-label", "citation-card label (comma-joined) via citation_cards._LABEL_FIELDS"),
        "modern_sense": SpokenField("facilitator-spoken", "spoken verbatim by the Facilitator's own composed bridge_turn text, never the world's voice; also carried on the citation card"),
        "underlying_subject": SpokenField("voice-diet", "the term-free message facilitator_turns.bridge_turn hands the voice as its own ground; the Facilitator's composed text also speaks it verbatim to the participant"),
        "distinguishing_claim": SpokenField("facilitator-spoken", "multi-sentence citation-card prose via citation_cards.resolve_source_card - real composed prose, not a short label, so it is graded the same way modern_sense is"),
    },
}


# Fields any record type may carry, nested under a parent field and named by
# their dotted path. A record's use note gives the meaning the voice is
# offered with the record: engine/m4/evidence.py writes it on the record's
# line in the evidence block ("| means: ..."). Only gate_horizon reads this
# table; whether the other gates should read it is not decided here.
SHARED_SPOKEN_FIELDS: dict[str, SpokenField] = {
    "use_note.means": SpokenField("evidence-head", "every record type; the '| means:' rider on its evidence-block line"),
}


def shared_fields_with_role(*roles: str) -> list[str]:
    """SHARED_SPOKEN_FIELDS' dotted paths carrying any of the given roles."""
    return [name for name, sf in SHARED_SPOKEN_FIELDS.items() if not roles or sf.role in roles]


def field_texts(record: dict, field: str) -> list[str]:
    """The strings a record holds at a field name or dotted path: the value
    itself when it is a string, its string items when it is a list."""
    value = record
    for part in field.split("."):
        value = value.get(part) if isinstance(value, dict) else None
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [v for v in value if isinstance(v, str)]
    return []


def voiced_fields(record_type: str) -> list[str]:
    """Every declared field for a type except the card-page ones, which the
    voice never sees."""
    return [name for name, sf in SPOKEN_FIELDS.get(record_type, {}).items() if sf.role != "card-page"]


def fields_with_role(record_type: str, *roles: str) -> list[str]:
    """Field names for a record type carrying any of the given roles, in
    registry declaration order. Passing no roles returns every declared
    field for the type."""
    entries = SPOKEN_FIELDS.get(record_type, {})
    if not roles:
        return list(entries)
    return [name for name, sf in entries.items() if sf.role in roles]


# ---- Relocated consumer lists ---------------------------------------------
# These three are genuinely the same shape as this registry (record_type ->
# list[str] of plain field names, read by a simple isinstance/get loop).
# engine/m1/tests/test_spoken_fields.py pins their exact values, so any
# change to what a gate scans is a deliberate, tested edit.
#
# Deliberately NOT auto-derived from SPOKEN_FIELDS's roles: doing that would
# have been a real, silent behavior change. fields_with_role("fleet_voice",
# "instruction") includes register_statements/register_hold/
# story_quote_reach, none of which ATTRIBUTION_FIELDS has ever scanned - a
# fresh gap found while writing this registry, not fixed here, because
# fixing it changes what gate_no_build_attribution actually checks, which
# is exactly the kind of change this registry-only PR is not scoped to make
# silently. Filed for Stage 2c (register-profile work) to decide.
#
# `engine/m4/citation_cards.py`'s `_LABEL_FIELDS` is NOT relocated here: it
# maps record_type to a *function* (several doing real cross-record lookups
# - `_figure_label`, `_quote_label`), not a field-name list, so it isn't the
# same shape as this table. Its own fields (figure.names, quote.
# speaker_or_author, quote.sources, source.work, ...) are still declared
# above in SPOKEN_FIELDS and checked for declaration by
# `engine/m1/tests/test_spoken_fields.py`; the label functions' own
# derivation logic is untouched.

# engine/m1/gates.py gate_no_build_attribution's own field scan.
ATTRIBUTION_FIELDS: dict[str, list[str]] = {
    "voice_craft": ["identity", "guard", "voice_and_stance"],
    "world_core": ["horizon", "formation_logic", "thinness", "cautions", "living_traditions"],
    "term": ["plain_meaning", "quick_meaning", "world_word"],
    "doctrinal_witness": ["text"],
    "honest_limit": ["statement"],
    "story": ["tellable_as", "text", "telling", "telling_short", "telling_medium", "telling_long", "heart"],
    "fleet_voice": ["pronoun_rule", "citation_contract", "limit_discipline"],
}

# engine/m1/gates.py gate_perspective_leak's own field scan (voice-reproduced
# fields only).
PERSPECTIVE_FIELDS: dict[str, list[str]] = {
    "term": ["plain_meaning", "quick_meaning"],
    "story": ["tellable_as", "text", "telling", "telling_short", "telling_medium", "telling_long", "heart"],
    "ambient": ["detail"],
    "doctrinal_witness": ["text"],
    "honest_limit": ["statement"],
}

# engine/m1/cross_world.py check_participant_field_leaks's own field scan.
PARTICIPANT_FIELDS: dict[str, list[str]] = {
    "figure": ["bridge_line"],
    "term": ["world_word"],
    "story": ["tellable_as", "telling", "telling_short", "telling_medium", "telling_long"],
    "gravity": ["name"],
    "force": ["name"],
    "contested_claim": ["claim"],
}
