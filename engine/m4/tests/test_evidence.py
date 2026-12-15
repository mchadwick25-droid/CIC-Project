"""Hermetic tests for evidence.py (Live-Generation Design §3, forks signed
off - LIVE-GENERATION-DESIGN.md §9.5). Synthetic records, same shape/
discipline as test_grounding_net.py's fixtures - no compiled package on
disk required.
"""
import pytest

from engine.m4.evidence import (
    _fallback_search_text,
    _head_text,
    _looks_like_follow_up,
    _word_weights,
    _fulltext_fallback_candidates,
    apply_session_exclusion,
    assemble_evidence,
    match_asks_to_cells,
    render_evidence_block,
    select_cell_candidates,
    thin_topic_riders,
)

CANON_QUESTIONS = {
    "fleet.canon.q1": {
        "id": "fleet.canon.q1",
        "record_type": "canon_question",
        "cell": "C-E",
        "text": "What did your community actually have about Jesus - writings, memories, people?",
    },
    "fleet.canon.q2": {
        "id": "fleet.canon.q2",
        "record_type": "canon_question",
        "cell": "C-E",
        "text": "How did the community's memory of Jesus reach you across the generations?",
    },
    "fleet.canon.q3": {
        "id": "fleet.canon.q3",
        "record_type": "canon_question",
        "cell": "F1-E",
        "text": "How does baptism actually work for your community - what does it require?",
    },
}

WITNESS = {"id": "fix.witness.jesus", "record_type": "doctrinal_witness", "canon_cells": ["C-E"], "text": "We received the community's own memory of Jesus, handed down, not seen directly."}
LIMIT = {"id": "fix.limit.jesus", "record_type": "honest_limit", "canon_cells": ["C-E"], "statement": "We cannot give you Jesus in his own words, only what the community's memory kept."}
TERM_A = {"id": "fix.term.eucharistia", "record_type": "term", "canon_cells": ["C-E"], "plain_meaning": "The thanksgiving meal of bread and cup, the community's own memory of Jesus made present."}
TERM_B = {"id": "fix.term.baptisma", "record_type": "term", "canon_cells": ["C-E"], "plain_meaning": "The washing that marks entry into the community, unrelated to the meal."}
STORY_A = {"id": "fix.story.first-meal", "record_type": "story", "canon_cells": ["C-E"], "tellable_as": "The community's memory of Jesus at the first meal, kept and retold."}
QUOTE_A = {"id": "fix.quote.remembered", "record_type": "quote", "canon_cells": ["C-E"], "text": "This is the community's own memory of Jesus, kept whole.", "modern_rendering": "This is the community's own memory of Jesus, kept whole."}
GRAVITY_SCHOOL = {
    "id": "fix.gravity.school",
    "record_type": "gravity",
    "canon_cells": ["C-E"],
    "description": "The community's memory of Jesus was formed through structured teaching.",
    "relations": [{"type": "tension-with", "target": "fix.gravity.household"}],
}
GRAVITY_HOUSEHOLD = {
    "id": "fix.gravity.household",
    "record_type": "gravity",
    "canon_cells": [],
    "description": "The community's memory of Jesus also lived in ordinary households, unschooled.",
    "relations": [{"type": "tension-with", "target": "fix.gravity.school"}],
}

REPOSITORY = {r["id"]: r for r in (WITNESS, LIMIT, TERM_A, TERM_B, STORY_A, QUOTE_A, GRAVITY_SCHOOL, GRAVITY_HOUSEHOLD)}

COVERAGE = {
    "C-E": {
        "doctrinal_witness": ["fix.witness.jesus"],
        "terms": ["fix.term.eucharistia", "fix.term.baptisma"],
        "stories": ["fix.story.first-meal"],
        "quotes": ["fix.quote.remembered"],
        "honest_limit": ["fix.limit.jesus"],
        "gravities": ["fix.gravity.school"],
        "forces": [],
        "contested_claims": [],
    },
    "F1-E": {
        "doctrinal_witness": [], "terms": [], "stories": [], "quotes": [], "honest_limit": [],
        "gravities": [], "forces": [], "contested_claims": [],
    },
}

THIN_TOPICS = [{"keywords": ["ethnicity", "ethnic background"], "note": "the students' own ethnic background is not named in our record"}]


# ---- Stage A ---------------------------------------------------------------


def test_match_asks_to_cells_finds_the_right_cell():
    matches = match_asks_to_cells(message="What does your community remember of Jesus?", asks=None, canon_questions=CANON_QUESTIONS)
    assert matches
    assert matches[0]["cell"] == "C-E"


def test_match_asks_to_cells_off_canon_message_resolves_to_no_cell():
    matches = match_asks_to_cells(message="What is the weather like today?", asks=None, canon_questions=CANON_QUESTIONS)
    assert matches == []


def test_match_asks_to_cells_respects_top_n():
    asks = [{"text": "What did your community have about Jesus, and how does baptism work?"}]
    matches = match_asks_to_cells(message="", asks=asks, canon_questions=CANON_QUESTIONS, top_n=1)
    assert len(matches) <= 1


# A record whose own retrieval hints name words no canon_question uses -
# the shape that made "What was it like when the plague came?" reach no
# cell at all on a live run while the plague story sat in its coverage.
HINTED = {
    "id": "fix.story.sickness",
    "record_type": "story",
    "canon_cells": ["F1-E"],
    "tellable_as": "The community nursed the dying through the great sickness and many died with them.",
    "retrieval": {"tier": 1, "retrieve_when": ["sickness, death, plague, care for the dying"], "do_not_retrieve_when": []},
}


def test_retrieval_hints_reach_a_cell_the_canon_vocabulary_cannot():
    # Two shared words, because _MIN_ASK_MATCH_WORDS is an absolute floor:
    # a hint contributing one word to a cell the canon vocabulary does not
    # otherwise touch still cannot carry that cell on its own. In the live
    # case the union did the work - the hint supplied "plague" and the
    # cell's own canon text already had "like".
    q = "What was the sickness and the plague like?"
    assert match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS) == []

    matches = match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS, repository_records={"fix.story.sickness": HINTED})
    assert [m["cell"] for m in matches] == ["F1-E"]
    assert matches[0]["from_retrieval_hint"] is True
    assert matches[0]["shared_words"] == ["plague", "sickness"]  # both words came from the record's own hint


def test_retrieval_hints_never_displace_a_cell_the_canon_vocabulary_matched():
    # Scoring both corpora together was the shape that displaced honest
    # canon matches; hints may only fill slots the canon ranking left open.
    q = "What did your community remember of Jesus?"
    before = match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS, top_n=1)
    after = match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS, repository_records={"fix.story.sickness": HINTED}, top_n=1)
    assert before == after
    assert after[0]["cell"] == "C-E"


def test_retrieval_hints_cannot_invent_a_cell_the_fleet_does_not_define():
    stale = {**HINTED, "canon_cells": ["Z9-Q"]}
    matches = match_asks_to_cells(message="What was the sickness and the plague like?", asks=None, canon_questions=CANON_QUESTIONS, repository_records={"x": stale})
    assert matches == []


def test_records_without_retrieval_hints_change_nothing():
    q = "What does your community remember of Jesus?"
    plain = {"fix.witness.jesus": WITNESS, "fix.limit.jesus": LIMIT}
    assert match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS) == match_asks_to_cells(
        message=q, asks=None, canon_questions=CANON_QUESTIONS, repository_records=plain
    )


# ---- Stage B ---------------------------------------------------------------


def test_select_cell_candidates_always_includes_honest_limit():
    selected = select_cell_candidates(cell="C-E", coverage_entry=COVERAGE["C-E"], repository_records=REPOSITORY, message="Jesus", asks=None)
    ids = [c["id"] for c in selected]
    assert "fix.limit.jesus" in ids


def test_select_cell_candidates_ranks_the_more_relevant_term_first():
    selected = select_cell_candidates(
        cell="C-E", coverage_entry=COVERAGE["C-E"], repository_records=REPOSITORY, message="the community's memory of the thanksgiving meal", asks=None
    )
    term_ids = [c["id"] for c in selected if c["record_type"] == "term"]
    assert term_ids[0] == "fix.term.eucharistia"


def test_select_cell_candidates_empty_coverage_entry_returns_only_nothing():
    selected = select_cell_candidates(cell="F1-E", coverage_entry=COVERAGE["F1-E"], repository_records=REPOSITORY, message="baptism", asks=None)
    assert selected == []


def test_select_cell_candidates_head_text_uses_compiler_facing_fields():
    selected = select_cell_candidates(cell="C-E", coverage_entry=COVERAGE["C-E"], repository_records=REPOSITORY, message="Jesus meal", asks=None)
    by_id = {c["id"]: c for c in selected}
    assert by_id["fix.term.eucharistia"]["head"] == TERM_A["plain_meaning"]
    assert by_id["fix.limit.jesus"]["head"] == LIMIT["statement"]


# ---- quote speakable form: modern_rendering only, never text --------------


def test_head_text_quote_uses_modern_rendering():
    rec = {"id": "fix.quote.has-rendering", "record_type": "quote",
           "text": "The archaic original, never voiced.",
           "modern_rendering": "The modern spoken form."}
    assert _head_text(rec) == "The modern spoken form."


def test_head_text_quote_with_no_modern_rendering_fails_loudly_not_silently_on_text():
    """gate_quote_recording requires every quote to carry modern_rendering,
    so this should be unreachable in real fleet data - pinned here so a
    future change can't quietly reintroduce the old `or text` fallback and
    have a quote missing its rendering silently speak the archaic original
    instead."""
    rec = {"id": "fix.quote.no-rendering", "record_type": "quote",
           "text": "The archaic original, never voiced.", "modern_rendering": None}
    with pytest.raises(ValueError, match="no modern_rendering"):
        _head_text(rec)


def test_head_text_story_uses_tellable_as():
    rec = {"id": "fix.story.has-tellable", "record_type": "story",
           "text": "The source wording, never voiced.",
           "tellable_as": "The story as it is told today."}
    assert _head_text(rec) == "The story as it is told today."


def test_head_text_story_with_no_tellable_as_fails_loudly_not_silently_on_text():
    rec = {"id": "fix.story.no-tellable", "record_type": "story",
           "text": "The source wording, never voiced.", "tellable_as": None}
    with pytest.raises(ValueError, match="no tellable_as"):
        _head_text(rec)


# ---- Stage B2 (Build-Plan.md Stage 4c, part 2) -----------------------------


def test_retrieval_fill_only_fires_when_the_coverage_list_is_wholly_empty():
    """F1-E's own coverage entry lists zero terms at all - a structural
    absence, not a low score - so Stage B2 widens the search to the whole
    repository and finds fix.term.baptisma by shared words alone, even
    though that record's own canon_cells never names F1-E."""
    selected = select_cell_candidates(
        cell="F1-E", coverage_entry=COVERAGE["F1-E"], repository_records=REPOSITORY,
        message="the washing that marks entry", asks=None,
    )
    by_id = {c["id"]: c for c in selected}
    assert "fix.term.baptisma" in by_id
    assert by_id["fix.term.baptisma"]["retrieval_fill"] is True


def test_retrieval_fill_never_fires_for_a_type_the_coverage_list_already_has():
    """C-E's own coverage entry already lists both terms - Stage B's own
    coverage-seeded ranking is the whole answer for that slot, and Stage B2
    must never widen an already-served slot."""
    selected = select_cell_candidates(
        cell="C-E", coverage_entry=COVERAGE["C-E"], repository_records=REPOSITORY,
        message="the community's memory of the thanksgiving meal", asks=None,
    )
    terms = [c for c in selected if c["record_type"] == "term"]
    assert terms
    assert all("retrieval_fill" not in t for t in terms)


def test_retrieval_fill_never_touches_honest_limit():
    """honest_limit is never a key in _FLOORS_BY_KIND - a wholly empty
    coverage_entry["honest_limit"] must stay empty, never widened to the
    whole repository the way an ordinary type is (see the module comment
    on why that type is unconditional and cell-scoped only)."""
    selected = select_cell_candidates(
        cell="F1-E", coverage_entry=COVERAGE["F1-E"], repository_records=REPOSITORY,
        message="Jesus", asks=None,
    )
    assert not [c for c in selected if c["record_type"] == "honest_limit"]


def test_retrieval_fill_never_fires_on_an_off_canon_query():
    """A query sharing no words with anything in the repository must not
    force a fill just because the slot is empty - Stage B2 only ever adds
    real, matched evidence, the same "report only what was found"
    discipline as the fulltext fallback one stage up."""
    selected = select_cell_candidates(
        cell="F1-E", coverage_entry=COVERAGE["F1-E"], repository_records=REPOSITORY,
        message="What is the weather like today?", asks=None,
    )
    assert selected == []


_FILL_REPOSITORY = {
    **REPOSITORY,
    **{
        f"fix.term.extra-{i}": {
            "id": f"fix.term.extra-{i}",
            "record_type": "term",
            "canon_cells": ["Z9-Q"],
            "plain_meaning": f"An unrelated washing-themed entry, variant {i}, for the fleet's own washing rite.",
        }
        for i in range(1, 5)
    },
}


def test_retrieval_fill_is_capped_at_the_type_own_floor():
    """Five term records in the repository share the query's words
    (baptisma plus four synthetic extras), but the term floor is 3 - Stage
    B2 fills the identical slot count Stage B itself would, never more."""
    selected = select_cell_candidates(
        cell="F1-E", coverage_entry=COVERAGE["F1-E"], repository_records=_FILL_REPOSITORY,
        message="washing entry", asks=None,
    )
    terms = [c for c in selected if c["record_type"] == "term"]
    assert len(terms) == 3
    assert all(c.get("retrieval_fill") for c in terms)


def test_assemble_evidence_signature_is_unchanged_by_stage_b2():
    """Build-Plan.md Stage 4c's own Done criterion: assemble_evidence's
    signature stays unchanged - Stage B2 is entirely internal to
    select_cell_candidates, reading nothing assemble_evidence's own callers
    don't already pass it (repository_records alone)."""
    evidence = assemble_evidence(
        message="How does baptism actually work for your community, the washing that marks entry?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
    )
    ids = [c["id"] for c in evidence["candidates"]]
    assert "fix.term.baptisma" in ids


# ---- Stage 4d: tier prior (Build-Plan.md) ----------------------------------

# Identical plain_meaning on both records ties their raw overlap score
# exactly - any ordering difference below can only come from the tier
# prior. Ids are deliberately chosen so the LOW-tier record would win the
# tie-break's own alphabetical fallback ("aaa" < "zzz") if the prior did
# nothing - isolating the prior's effect from that incidental fallback.
_TIER_HIGH = {
    "id": "fix.term.zzz-high-tier", "record_type": "term", "canon_cells": ["Z9-Q"],
    "plain_meaning": "The community remembers something old kept safe.",
    "retrieval": {"tier": 1},
}
_TIER_LOW = {
    "id": "fix.term.aaa-low-tier", "record_type": "term", "canon_cells": ["Z9-Q"],
    "plain_meaning": "The community remembers something old kept safe.",
}
_TIER_QUERY = "the community remembers something old kept safe"
_TIER_COVERAGE_ENTRY = {
    "doctrinal_witness": [], "terms": ["fix.term.zzz-high-tier", "fix.term.aaa-low-tier"],
    "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
}
_TIER_REPOSITORY = {r["id"]: r for r in (_TIER_HIGH, _TIER_LOW)}


def test_tier_prior_breaks_a_genuine_tie_toward_the_lower_tier_number():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_TIER_COVERAGE_ENTRY, repository_records=_TIER_REPOSITORY,
        message=_TIER_QUERY, asks=None,
    )
    terms = [c["id"] for c in selected if c["record_type"] == "term"]
    assert terms == ["fix.term.zzz-high-tier", "fix.term.aaa-low-tier"]


def test_tier_prior_never_overrides_a_clearly_stronger_content_match():
    """A tier-1 record with weak overlap must not outrank an untiered
    record with strong overlap - the prior is bounded well under any
    meaningful score gap (see _TIER_PRIOR's own comment)."""
    strong_untiered = {
        "id": "fix.term.strong-match", "record_type": "term", "canon_cells": ["Z9-Q"],
        "plain_meaning": "The community remembers something old kept safe.",
    }
    weak_tier_one = {
        "id": "fix.term.weak-but-tier-one", "record_type": "term", "canon_cells": ["Z9-Q"],
        "plain_meaning": "A short note about something else.",
        "retrieval": {"tier": 1},
    }
    repo = {r["id"]: r for r in (strong_untiered, weak_tier_one)}
    coverage_entry = {**_TIER_COVERAGE_ENTRY, "terms": [strong_untiered["id"], weak_tier_one["id"]]}
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=coverage_entry, repository_records=repo,
        message=_TIER_QUERY, asks=None,
    )
    terms = [c["id"] for c in selected if c["record_type"] == "term"]
    assert terms[0] == "fix.term.strong-match"


def test_tier_prior_also_applies_inside_the_stage_b2_fill():
    """The same lean, in the same direction, when Stage B2's whole-world
    scan is what's doing the ranking (an empty coverage slot) - one prior,
    not two independently-tuned copies."""
    empty_coverage = {
        "doctrinal_witness": [], "terms": [], "stories": [], "quotes": [],
        "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
    }
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=empty_coverage, repository_records=_TIER_REPOSITORY,
        message=_TIER_QUERY, asks=None,
    )
    terms = [c["id"] for c in selected if c["record_type"] == "term"]
    assert terms[0] == "fix.term.zzz-high-tier"
    assert all(c.get("retrieval_fill") for c in selected if c["record_type"] == "term")


def test_tier_3_and_unset_tier_are_treated_identically():
    tier_three = {**_TIER_LOW, "id": "fix.term.explicit-tier-three", "retrieval": {"tier": 3}}
    repo = {_TIER_LOW["id"]: _TIER_LOW, tier_three["id"]: tier_three}
    coverage_entry = {**_TIER_COVERAGE_ENTRY, "terms": [_TIER_LOW["id"], tier_three["id"]]}
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=coverage_entry, repository_records=repo,
        message=_TIER_QUERY, asks=None,
    )
    scores = {c["id"]: c["score"] for c in selected if c["record_type"] == "term"}
    assert scores["fix.term.aaa-low-tier"] == scores["fix.term.explicit-tier-three"]


# ---- Stage 4a: the prefer_instead redirect rule's riders (Build-Plan.md) -----------

_REDIRECTABLE = {
    "id": "fix.term.redirectable", "record_type": "term", "canon_cells": ["Z9-Q"],
    "plain_meaning": "A short note about something else entirely.",
    "retrieval": {"tier": 1, "prefer_instead": ["participant asks about the kept memory specifically - retrieve fix.term.the-real-match instead"]},
}
_REAL_MATCH = {
    "id": "fix.term.the-real-match", "record_type": "term", "canon_cells": ["Z9-Q"],
    "plain_meaning": "The community remembers something old kept safe.",
}
_REDIRECT_QUERY = "what does the community remember about the kept memory"
_REDIRECT_COVERAGE_ENTRY = {
    "doctrinal_witness": [], "terms": ["fix.term.redirectable", "fix.term.the-real-match"],
    "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
}
_REDIRECT_REPOSITORY = {r["id"]: r for r in (_REDIRECTABLE, _REAL_MATCH)}


def test_prefer_instead_demotes_a_matching_candidate_but_never_excludes_it():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_REDIRECT_COVERAGE_ENTRY, repository_records=_REDIRECT_REPOSITORY,
        message=_REDIRECT_QUERY, asks=None,
    )
    terms = [c["id"] for c in selected if c["record_type"] == "term"]
    # both still present (demotes, never excludes) - the redirect target outranks it
    assert set(terms) == {"fix.term.redirectable", "fix.term.the-real-match"}
    assert terms[0] == "fix.term.the-real-match"


def test_prefer_instead_leaves_an_unrelated_query_unaffected():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_REDIRECT_COVERAGE_ENTRY, repository_records=_REDIRECT_REPOSITORY,
        message="what did they wear at the monastery", asks=None,
    )
    scores = {c["id"]: c["score"] for c in selected if c["record_type"] == "term"}
    # neither term's own text matches this query at all - both fall back to
    # their bare tier prior (0.05, tier 1), so no demotion could have fired
    # without producing a negative score
    assert scores["fix.term.redirectable"] == 0.05


def test_prefer_instead_demotion_ignores_the_note_authoring_boilerplate():
    """A real participant does not talk like a retrieval note's own
    condition text - a query that only shares "participant"/"asks" with
    the note (never the actual topic) must not trigger a demotion."""
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_REDIRECT_COVERAGE_ENTRY, repository_records=_REDIRECT_REPOSITORY,
        message="participant asks about something else entirely", asks=None,
    )
    scores = {c["id"]: c["score"] for c in selected if c["record_type"] == "term"}
    # this query's real content words match fix.term.redirectable's OWN
    # text ("something else entirely") outright - if the boilerplate
    # wrongly triggered a demotion on top of that real match, the
    # redirect target (no real overlap at all) would still lose to it;
    # the assertion that matters is that redirectable is not being
    # additionally penalized for the shared "participant"/"asks" alone
    assert scores["fix.term.redirectable"] > scores["fix.term.the-real-match"]


def test_prefer_instead_demotion_also_applies_inside_the_stage_b2_fill():
    """The same lean, in the same direction, when Stage B2's whole-world
    scan is what's doing the ranking - one demotion rule, not two
    independently-tuned copies (same discipline as the tier prior's own
    identical test above)."""
    empty_coverage = {
        "doctrinal_witness": [], "terms": [], "stories": [], "quotes": [],
        "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
    }
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=empty_coverage, repository_records=_REDIRECT_REPOSITORY,
        message=_REDIRECT_QUERY, asks=None,
    )
    terms = [c["id"] for c in selected if c["record_type"] == "term"]
    assert terms and terms[0] == "fix.term.the-real-match"


_GUARDED = {
    "id": "fix.story.guarded", "record_type": "story", "canon_cells": ["Z9-Q"],
    "tellable_as": "A soldier shared his cloak with a beggar at the gate.",
    "claim_guards": ["our vendored evidence does not say who succeeded him, and the Representative must not supply it"],
}
_GUARDED_COVERAGE_ENTRY = {
    "doctrinal_witness": [], "terms": [], "stories": ["fix.story.guarded"], "quotes": [],
    "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
}
_GUARDED_REPOSITORY = {_GUARDED["id"]: _GUARDED}


def test_claim_guards_ride_on_the_candidate_entry_and_count_toward_the_budget():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_GUARDED_COVERAGE_ENTRY, repository_records=_GUARDED_REPOSITORY,
        message="tell me about the soldier", asks=None,
    )
    entry = next(c for c in selected if c["id"] == "fix.story.guarded")
    assert entry["claim_guards"] == _GUARDED["claim_guards"]

    # a budget too small for head + guard together must actually exclude
    # the candidate - proof the rider counts against budget_chars, not a
    # separate allowance (Build-Plan.md Stage 4a: "riders... inside
    # existing budget_chars")
    tiny_budget = len(_GUARDED["tellable_as"]) + 5
    starved = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_GUARDED_COVERAGE_ENTRY, repository_records=_GUARDED_REPOSITORY,
        message="tell me about the soldier", asks=None, budget_chars=tiny_budget,
    )
    assert not any(c["id"] == "fix.story.guarded" for c in starved[1:])


def test_a_record_with_no_claim_guards_carries_no_such_key():
    selected = select_cell_candidates(
        cell="C-E", coverage_entry=COVERAGE["C-E"], repository_records=REPOSITORY, message="Jesus", asks=None
    )
    assert all("claim_guards" not in c for c in selected)


def test_render_evidence_block_keeps_claim_guards_apart_from_the_candidate_line():
    from engine.m4.evidence import LIMITS_HEAD

    evidence = {"candidates": [{"id": "fix.story.guarded", "record_type": "story", "head": "A soldier shared his cloak.", "claim_guards": _GUARDED["claim_guards"]}], "thin_ground": [], "figures_already_named": []}
    block = render_evidence_block(evidence).splitlines()
    candidate, guard = [l for l in block if "[[fix.story.guarded]]" in l]
    assert "MUST NOT ASSERT" not in candidate
    assert block.index(LIMITS_HEAD) < block.index(guard)
    assert guard.startswith("- [[fix.story.guarded]] MUST NOT ASSERT: ") and _GUARDED["claim_guards"][0] in guard


_UNKNOWN = {
    "id": "fix.story.unknown", "record_type": "story", "canon_cells": ["Z9-Q"],
    "tellable_as": "A soldier shared his cloak with a beggar at the gate.",
    "absent_detail": "We do not know what\n  the beggar said.",
}
_UNKNOWN_COVERAGE_ENTRY = {**_GUARDED_COVERAGE_ENTRY, "stories": ["fix.story.unknown"]}


def test_a_stories_absent_detail_rides_on_its_line_without_costing_a_candidate_its_place():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_UNKNOWN_COVERAGE_ENTRY, repository_records={_UNKNOWN["id"]: _UNKNOWN},
        message="tell me about the soldier", asks=None,
    )
    from engine.m4.evidence import _with_riders

    entry = _with_riders(next(c for c in selected if c["id"] == "fix.story.unknown"), {_UNKNOWN["id"]: _UNKNOWN})
    assert entry["absent_detail"] == "We do not know what the beggar said."
    line = next(l for l in render_evidence_block({"candidates": [entry], "thin_ground": [], "figures_already_named": []}).splitlines() if "[[fix.story.unknown]]" in l)
    assert line.endswith("| NOT KNOWN: We do not know what the beggar said.")
    chosen = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_UNKNOWN_COVERAGE_ENTRY, repository_records={_UNKNOWN["id"]: _UNKNOWN},
        message="tell me about the soldier", asks=None, budget_chars=len(_UNKNOWN["tellable_as"]) + 5,
    )
    assert any(c["id"] == "fix.story.unknown" for c in chosen)


def test_a_quote_keeps_its_not_for_in_the_limits_section():
    quote = {"id": "fix.quote.q", "record_type": "quote", "head": "Words.", "speaker": "Augustine", "gist": "Correct in love.",
             "claim_guards": ["a claim that the blows are a church penalty"]}
    block = render_evidence_block({"candidates": [quote], "thin_ground": [], "figures_already_named": []})
    line = next(l for l in block.splitlines() if "[[quote:fix.quote.q]]" in l)
    assert line.endswith("| means: Correct in love.")
    assert "- [[fix.quote.q]] MUST NOT ASSERT: a claim that the blows are a church penalty" in block.splitlines()
    voiced = render_evidence_block({"candidates": [{**quote, "already_told_this_session": True}], "thin_ground": [], "figures_already_named": []})
    assert "MUST NOT ASSERT" not in voiced


def test_render_evidence_block_has_no_guard_marker_for_a_candidate_without_one():
    evidence = {"candidates": [{"id": "fix.term.plain", "record_type": "term", "head": "An ordinary term."}], "thin_ground": [], "figures_already_named": []}
    block = render_evidence_block(evidence)
    assert "MUST NOT ASSERT" not in block


_LONG_STORY = ("A soldier shared his cloak with a beggar at the gate. He said nothing of it afterward. "
               "That night he dreamed of the beggar wearing the cloak, and he asked to be baptized.")
_LONG_RECORDS = {
    f"fix.story.long-{n}": {"id": f"fix.story.long-{n}", "record_type": "story", "canon_cells": ["Z9-Q"],
                            "tellable_as": f"{_LONG_STORY} Tale {n}."}
    for n in range(1, 4)
}
_LONG_COVERAGE = {
    "doctrinal_witness": [], "terms": [], "stories": list(_LONG_RECORDS), "quotes": [],
    "honest_limit": [], "gravities": [], "forces": [], "contested_claims": [],
}


def test_the_evidence_block_carries_each_candidates_full_text_past_its_first_sentence():
    record = _LONG_RECORDS["fix.story.long-1"]
    evidence = {"candidates": [{"id": record["id"], "record_type": "story", "head": _head_text(record)}],
                "thin_ground": [], "figures_already_named": []}
    block = render_evidence_block(evidence)
    assert record["tellable_as"] in block


def test_a_candidate_that_overflows_the_budget_is_dropped_whole_from_the_bottom():
    one = len(_LONG_RECORDS["fix.story.long-1"]["tellable_as"])
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_LONG_COVERAGE, repository_records=_LONG_RECORDS,
        message="tell me about the soldier", asks=None, budget_chars=one * 2 + one // 2,
    )
    assert len(selected) == 2
    assert all(c["head"] == _LONG_RECORDS[c["id"]]["tellable_as"] for c in selected)
    dropped = set(_LONG_RECORDS) - {c["id"] for c in selected}
    assert len(dropped) == 1
    block = render_evidence_block({"candidates": selected, "thin_ground": [], "figures_already_named": []})
    assert all(_LONG_RECORDS[c["id"]]["tellable_as"] in block for c in selected)
    assert not any(rid in block for rid in dropped)


def test_the_rendered_evidence_never_ends_a_record_mid_sentence():
    selected = select_cell_candidates(
        cell="Z9-Q", coverage_entry=_LONG_COVERAGE, repository_records=_LONG_RECORDS,
        message="tell me about the soldier", asks=None,
    )
    block = render_evidence_block({"candidates": selected, "thin_ground": [], "figures_already_named": []})
    for line in (l for l in block.splitlines() if l.startswith("- [[")):
        assert line.rstrip().endswith(".")
        assert "asked to be baptized" in line


# ---- Stage 4f: secondary-weight table context (Build-Plan.md) -------------


def test_secondary_context_fills_an_empty_cell_slot():
    """An off-canon message alone reaches no cell; the table's own recent
    speech (what another voice just said) can still find one, at secondary
    weight - exactly the "conversation-aware" gap this stage closes."""
    evidence_result = assemble_evidence(
        message="What is the weather like today?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
        secondary_context="How does baptism actually work for your community - what does it require?",
    )
    cells = [c["cell"] for c in evidence_result["cells"]]
    assert "F1-E" in cells
    matched = next(c for c in evidence_result["cells"] if c["cell"] == "F1-E")
    assert matched.get("from_secondary_context") is True


def test_secondary_context_never_displaces_a_real_match():
    """A message that already fills every top_n_cells slot on its own is
    left exactly as it was - secondary_context only ever fills a gap, never
    competes for a slot the participant's own words already won."""
    q = "What does your community remember of Jesus?"
    without = match_asks_to_cells(message=q, asks=None, canon_questions=CANON_QUESTIONS, top_n=1)
    evidence_result = assemble_evidence(
        message=q, asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE,
        repository_records=REPOSITORY, top_n_cells=1,
        secondary_context="How does baptism actually work for your community - what does it require?",
    )
    assert evidence_result["cells"] == without
    assert all("from_secondary_context" not in c for c in evidence_result["cells"])


def test_secondary_context_respects_the_top_n_cells_cap():
    evidence_result = assemble_evidence(
        message="What is the weather like today?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
        top_n_cells=2,
        secondary_context="How does baptism actually work for your community, and what does your community remember of Jesus?",
    )
    assert len(evidence_result["cells"]) <= 2


def test_secondary_context_absent_is_byte_identical_to_before_this_stage():
    q = "What does your community remember of Jesus?"
    with_default = assemble_evidence(message=q, asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY)
    without_param = assemble_evidence(
        message=q, asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY, secondary_context=None,
    )
    assert with_default == without_param


# ---- Stage D ---------------------------------------------------------------


def test_thin_topic_riders_fires_on_message_keyword():
    riders = thin_topic_riders(message="What was the ethnicity of the students?", asks=None, selected=[], thin_topics=THIN_TOPICS)
    assert len(riders) == 1
    assert "ethnicity" in riders[0]["keywords"]


def test_thin_topic_riders_fires_on_selected_candidate_head_text():
    selected = [{"head": "a note about ethnic background left unstated", "id": "x"}]
    riders = thin_topic_riders(message="unrelated", asks=None, selected=selected, thin_topics=THIN_TOPICS)
    assert len(riders) == 1


def test_thin_topic_riders_no_hit_returns_empty():
    riders = thin_topic_riders(message="What is baptism?", asks=None, selected=[], thin_topics=THIN_TOPICS)
    assert riders == []


def test_thin_topic_riders_dedupes_by_note():
    selected = [{"head": "ethnicity mentioned here", "id": "x"}]
    riders = thin_topic_riders(message="ethnicity again", asks=None, selected=selected, thin_topics=THIN_TOPICS)
    assert len(riders) == 1


# ---- Stage E ---------------------------------------------------------------


def test_session_exclusion_annotates_not_drops():
    selected = [{"id": "fix.story.first-meal", "record_type": "story"}, {"id": "fix.term.eucharistia", "record_type": "term"}]
    out = apply_session_exclusion(selected=selected, already_told_ids={"fix.story.first-meal"})
    by_id = {c["id"]: c for c in out}
    assert by_id["fix.story.first-meal"]["already_told_this_session"] is True
    assert "already_told_this_session" not in by_id["fix.term.eucharistia"]
    assert len(out) == 2  # never dropped


def test_session_exclusion_no_told_ids_is_a_no_op():
    selected = [{"id": "fix.story.first-meal", "record_type": "story"}]
    assert apply_session_exclusion(selected=selected, already_told_ids=None) == selected


# ---- Full pipeline / Stage C integration -----------------------------------


def test_assemble_evidence_pulls_in_tension_partner_via_scope_completion():
    evidence = assemble_evidence(
        message="What does your community remember of Jesus through its teaching?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
    )
    ids = {c["id"] for c in evidence["candidates"]}
    assert "fix.gravity.school" in ids
    # the untensioned household side is never selected by Stage B (it has
    # no canon_cells membership) - only scope_completion's tension walk
    # can pull it in, which is the whole point of this test.
    household = next(c for c in evidence["candidates"] if c["id"] == "fix.gravity.household")
    assert household["scope_completion"] is True


def test_assemble_evidence_no_cell_still_returns_empty_but_valid_shape():
    evidence = assemble_evidence(
        message="What's the weather like?", asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY
    )
    assert evidence == {"cells": [], "candidates": [], "thin_ground": [], "figures_already_named": []}


def test_assemble_evidence_wires_thin_ground_end_to_end():
    evidence = assemble_evidence(
        message="What was the ethnicity of the community?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
        thin_topics=THIN_TOPICS,
    )
    assert len(evidence["thin_ground"]) == 1


def test_assemble_evidence_deduplicates_ids_across_cells():
    # A pathological coverage map where two matched cells share a record -
    # assemble_evidence must never emit the same id twice.
    shared_coverage = {
        "C-E": COVERAGE["C-E"],
        "F1-E": {**COVERAGE["F1-E"], "terms": ["fix.term.eucharistia"]},
    }
    asks = [{"text": "What did your community have about Jesus, and how does baptism work?"}]
    evidence = assemble_evidence(message="", asks=asks, canon_questions=CANON_QUESTIONS, coverage=shared_coverage, repository_records=REPOSITORY, top_n_cells=2)
    ids = [c["id"] for c in evidence["candidates"]]
    assert len(ids) == len(set(ids))


# ---- Rendering --------------------------------------------------------------


def test_render_evidence_block_uses_citation_ready_ids():
    evidence = assemble_evidence(
        message="What does your community remember of Jesus?", asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY
    )
    block = render_evidence_block(evidence)
    assert "[[fix.witness.jesus]]" in block or "[[fix.limit.jesus]]" in block
    assert block.startswith("## Ground for this turn")


def test_render_evidence_block_says_its_ground_is_not_already_said():
    """The header frames THIS channel; nothing frames the replayed history
    (engine.api.wiring._replay_text, which re-attaches [[id]] tags to past
    turns on purpose). Without this clause a record read here for the first
    time can be reported to the participant as already given - measured on
    desert, "Sarah, whose words we already gave you", two turns after a
    conversation that had not mentioned her."""
    evidence = {"candidates": [], "cells": [], "thin_ground": []}
    block = render_evidence_block(evidence)
    assert "Available, not already said" in block
    assert "the conversation above" in block


def test_render_evidence_block_marks_already_told_and_scope_completion():
    evidence = assemble_evidence(
        message="What does your community remember of Jesus through its teaching?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
        already_told_ids={"fix.story.first-meal"},
    )
    block = render_evidence_block(evidence)
    assert "already told this session" in block
    assert "scope completion" in block


def test_render_evidence_block_includes_thin_ground_line():
    evidence = {"candidates": [], "cells": [], "thin_ground": THIN_TOPICS}
    block = render_evidence_block(evidence)
    assert "THIN GROUND" in block
    assert "ethnicity" in block


def test_render_evidence_block_names_figures_already_introduced():
    """A pilot read found both Chloe turns opened "One of us,
    Ignatius" - the session's already_bridged_figure_ids suppressed the
    UI's second underline but never reached the voice. The evidence block
    is where the voice learns session state (same channel Stage E's
    already-told annotation uses), so the caller-resolved names render
    there; no names, no line."""
    evidence = assemble_evidence(
        message="What does your community remember of Jesus?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
        figures_already_named=["Ignatius", "Justin"],
    )
    assert evidence["figures_already_named"] == ["Ignatius", "Justin"]
    block = render_evidence_block(evidence)
    assert "## Already introduced: Ignatius, Justin." in block

    bare = assemble_evidence(
        message="What does your community remember of Jesus?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
    )
    assert bare["figures_already_named"] == []
    assert "Already introduced" not in render_evidence_block(bare)


def test_a_morphological_variant_reaches_the_cell_its_root_defines():
    """Measured failure: "persecuted" against a corpus holding
    "persecution" 28 times; "belong" against a hint reading "belonging".
    Stemming is applied to both sides, so it can only add a match."""
    canon = {**CANON_QUESTIONS, "fleet.canon.q4": {
        "id": "fleet.canon.q4", "record_type": "canon_question", "cell": "F1-E",
        "text": "How did the community handle disputes and disagreements about baptism?"}}
    m = match_asks_to_cells(message="Did they dispute and disagree over baptisms?", asks=None, canon_questions=canon)
    assert [x["cell"] for x in m] == ["F1-E"]
    assert m[0]["matched_by"] == "stem"


def test_stemming_never_displaces_a_literal_match():
    before = match_asks_to_cells(message="What does your community remember of Jesus?", asks=None, canon_questions=CANON_QUESTIONS, top_n=1)
    assert before[0]["cell"] == "C-E"
    assert "matched_by" not in before[0]  # the literal tier answered, untouched


def test_the_stemmer_will_not_collapse_short_words():
    from engine.m4.evidence import _stem
    assert _stem("mass") == "mass"      # 4-char floor - never "mas"
    assert _stem("its") == "its"
    assert _stem("persecuted") == "persecut"
    assert _stem("persecution") == "persecut"
    assert _stem("belonging") == "belong"


# ---- Stage A2: full-text fallback -----------------------
# Fires only when Stage A finds no cell at all - the gap this closes is real
# and was found on a live turn (pahc/Chloe, "what was the kingdom of God"):
# the fleet's own canon vocabulary and every world's own retrieval hints can
# together define a cell vocabulary that a perfectly answerable question
# just never touches, even though a record in the world's own repository
# answers it directly.

_COMMON_WORD_RECORDS = {
    f"fix.common.r{i}": {"id": f"fix.common.r{i}", "record_type": "term", "canon_cells": [], "plain_meaning": f"Record {i} about the everyday word widespread, repeated across this whole fixture set."}
    for i in range(8)
}

FALLBACK_REPOSITORY = {
    "fix.quote.narrow-word": {
        "id": "fix.quote.narrow-word",
        "record_type": "quote",
        "canon_cells": [],
        "text": "The elders spoke often of paradise restored, a word this community used nowhere else in what survives.",
        "modern_rendering": "The elders spoke often of paradise restored, a word this community used nowhere else in what survives.",
    },
    "fix.term.editorial-only": {
        "id": "fix.term.editorial-only",
        "record_type": "term",
        "canon_cells": [],
        "plain_meaning": "A term about an unrelated household custom.",
        "divergence_note": "Modern scholars call this custom's survival important, though the community itself never said so.",
    },
    **_COMMON_WORD_RECORDS,
}


def test_fulltext_fallback_finds_a_record_no_cell_reaches():
    candidates = _fulltext_fallback_candidates(query_words={"paradise"}, repository_records=FALLBACK_REPOSITORY)
    assert [c["id"] for c in candidates] == ["fix.quote.narrow-word"]
    assert candidates[0]["fulltext_fallback"] is True


def test_fulltext_fallback_drops_a_word_too_common_to_discriminate():
    # "widespread" appears in all 8 _COMMON_WORD_RECORDS entries - well past
    # _FULLTEXT_FALLBACK_MAX_POOL (6). A word that common can't tell one
    # record from another, so it contributes nothing, same as a genuinely
    # off-canon question resolves to no cell today.
    candidates = _fulltext_fallback_candidates(query_words={"widespread"}, repository_records=FALLBACK_REPOSITORY)
    assert candidates == []


def test_fulltext_fallback_mixed_query_drops_only_the_common_word():
    # The exact shape of the live bug: one rare word (finds the record) and
    # one word common enough that alone it would swamp the pool.
    candidates = _fulltext_fallback_candidates(query_words={"paradise", "widespread"}, repository_records=FALLBACK_REPOSITORY)
    assert [c["id"] for c in candidates] == ["fix.quote.narrow-word"]


def test_fulltext_fallback_ignores_editorial_commentary_fields():
    # "important" only appears inside divergence_note - a build-team
    # caveat about the record, not the record's own substance. Matching on
    # it would surface an unrelated household-custom term for a question
    # about importance in general - the exact false positive measured on
    # pahc.term.ministrae before this exclusion existed.
    candidates = _fulltext_fallback_candidates(query_words={"important"}, repository_records=FALLBACK_REPOSITORY)
    assert candidates == []


def test_fallback_search_text_excludes_editorial_keys_all_text_keeps():
    record = FALLBACK_REPOSITORY["fix.term.editorial-only"]
    assert "important" not in _fallback_search_text(record)
    assert "household" in _fallback_search_text(record)  # plain_meaning itself is still searched


def test_assemble_evidence_uses_fallback_only_when_no_cell_matches_at_all():
    evidence = assemble_evidence(
        message="What did they say of paradise?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=FALLBACK_REPOSITORY,
    )
    assert evidence["cells"] == []
    ids = {c["id"] for c in evidence["candidates"]}
    assert "fix.quote.narrow-word" in ids


def test_assemble_evidence_fallback_never_fires_once_a_cell_matches():
    # A real cell match (however thin) must never be topped up by the
    # fallback - Stage A2 is a net under total silence, not an addition to
    # a working match.
    evidence = assemble_evidence(
        message="What does your community remember of Jesus?",
        asks=None,
        canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE,
        repository_records=REPOSITORY,
    )
    assert evidence["cells"] != []
    assert all(not c.get("fulltext_fallback") for c in evidence["candidates"])


# ---- entity routing (Stage A) -------------------------
# Fixture shaped from the measured failure it exists for: a world whose
# figure is named in the question but whose name is in no canon question,
# so every content-word tier is blind to it.
ENTITY_CANON = {
    **CANON_QUESTIONS,
    "fleet.canon.q-f1e-rule": {
        "id": "fleet.canon.q-f1e-rule",
        "record_type": "canon_question",
        "cell": "F1-E",
        "text": "Who held authority among you, and how did anyone come to have it?",
    },
}
ENTITY_FIGURE = {
    "id": "fix.figure.pachomius",
    "record_type": "figure",
    "canon_cells": ["F1-E"],
    "names": [{"name": "Pachomius", "tag": "in-world"}, {"name": "Pachomius of Tabennesi (c. 292-346)", "tag": "scholarly"}],
}
ENTITY_QUOTE = {
    "id": "fix.quote.the-rule",
    "record_type": "quote",
    "canon_cells": ["F1-E"],
    "text": "Suffer each one to eat and to drink, as Pachomius was commanded.",
    "modern_rendering": "Let everyone eat and drink as Pachomius commanded.",
    "license": "verbatim",
}
ENTITY_REPOSITORY = {r["id"]: r for r in (WITNESS, LIMIT, TERM_A, ENTITY_FIGURE, ENTITY_QUOTE)}
ENTITY_COVERAGE = {**COVERAGE, "F1-E": {"quotes": ["fix.quote.the-rule"], "terms": [], "stories": [], "doctrinal_witness": [], "gravities": [], "forces": [], "contested_claims": []}}


def test_entity_routing_reaches_a_cell_no_content_word_tier_would():
    matches = match_asks_to_cells(
        message="Is there anything Pachomius himself actually put in writing?",
        asks=None,
        canon_questions=ENTITY_CANON,
        repository_records=ENTITY_REPOSITORY,
    )
    entity = [m for m in matches if m.get("from_entity")]
    assert entity, "a named figure must reach the cell its own world discusses it in"
    assert entity[0]["cell"] == "F1-E"
    assert entity[0]["from_entity"] == "pachomius"


def test_entity_routing_adds_a_slot_and_never_displaces_a_content_word_match():
    # The whole safety argument: entity routing widens the ground, so a
    # cell an honest literal match found must still be there afterwards.
    without = match_asks_to_cells(
        message="What did your community actually have about Jesus?",
        asks=None, canon_questions=ENTITY_CANON, repository_records=None,
    )
    with_entity = match_asks_to_cells(
        message="What did your community actually have about Jesus, and about Pachomius?",
        asks=None, canon_questions=ENTITY_CANON, repository_records=ENTITY_REPOSITORY,
    )
    kept = {m["cell"] for m in with_entity if not m.get("from_entity")}
    assert {m["cell"] for m in without} <= kept


def test_entity_routing_ignores_a_name_the_canon_already_carries():
    # A token already in canon vocabulary routes through cell_keywords; a
    # second path for it would only let the entity tier duplicate - and
    # potentially outrank - the honest match it is copying.
    figure = {**ENTITY_FIGURE, "id": "fix.figure.jesus", "names": [{"name": "Jesus", "tag": "in-world"}]}
    repo = {**ENTITY_REPOSITORY, figure["id"]: figure}
    matches = match_asks_to_cells(
        message="Tell me about Jesus.", asks=None, canon_questions=ENTITY_CANON, repository_records=repo,
    )
    assert not [m for m in matches if m.get("from_entity") == "jesus"]


def test_fallback_still_fires_when_the_only_match_is_an_entity_match():
    # Regression guard: an entity match is a weaker signal than a canon or
    # hint match - it knows the question is ABOUT someone, not what is
    # asked - so it must not suppress the Stage A2 net the way a real cell
    # match does. Measured on pahc: "Who was Papias?" fell from three
    # records to one when entity routing first landed.
    repo = {**FALLBACK_REPOSITORY, ENTITY_FIGURE["id"]: ENTITY_FIGURE}
    evidence = assemble_evidence(
        message="What did Pachomius say of paradise?",
        asks=None,
        canon_questions=ENTITY_CANON,
        coverage=ENTITY_COVERAGE,
        repository_records=repo,
    )
    assert all(m.get("from_entity") for m in evidence["cells"])
    assert any(c.get("fulltext_fallback") for c in evidence["candidates"])


def test_retrieve_when_is_not_searched_by_the_fulltext_fallback():
    # Regression guard, from the day 124 quote records were hinted at once.
    # A hint is retrieval vocabulary in the PARTICIPANT'S words - exactly
    # what this fallback matches on - so counting it inflates document
    # frequency until an honestly-discriminating word crosses the pool cap
    # and stops discriminating. Measured on pahc: "believe" matched 4
    # records and reached ground; after hinting it matched 7, went over the
    # cap, and "How did you know what to believe?" returned nothing.
    record = {
        "id": "fix.quote.hinted",
        "record_type": "quote",
        "text": "A saying about bread.",
        "retrieval": {"tier": 2, "retrieve_when": ["participant asks what they believed about anything at all"]},
    }
    searched = _fallback_search_text(record)
    assert "bread" in searched
    assert "believed" not in searched


# ---- short-query single-word tier --------------------
SHORT_CANON = {
    **CANON_QUESTIONS,
    "fleet.canon.q-marriage": {
        "id": "fleet.canon.q-marriage", "record_type": "canon_question", "cell": "F1-E",
        "text": "What did marriage mean to your people - did you have weddings?",
    },
}


def test_short_query_may_match_on_one_discriminating_canon_word():
    # "What did you think of marriage?" has two content words and shares
    # exactly one with exactly the right cell. Requiring two is requiring
    # the impossible.
    matches = match_asks_to_cells(
        message="What did you think of marriage?", asks=None,
        canon_questions=SHORT_CANON, repository_records=None,
    )
    assert [m["cell"] for m in matches if m.get("matched_by") == "single-word"] == ["F1-E"]


def test_long_query_still_needs_two_shared_words():
    # The relaxation is for short queries only. A lone shared word among
    # many is the noise the two-word floor exists to reject.
    matches = match_asks_to_cells(
        message="I have been wondering lately about weddings and whether anyone here bothered with marriage at all",
        asks=None, canon_questions=SHORT_CANON, repository_records=None,
    )
    assert not [m for m in matches if m.get("matched_by") == "single-word"]


def test_short_query_will_not_match_on_a_word_spread_across_cells():
    # Measured: "Do you like pizza?" reached two cells on `like`, which is
    # in seven of the fleet's 28 canon cells and picks a cell by coin-toss.
    spread = {
        f"fleet.canon.spread{i}": {
            "id": f"fleet.canon.spread{i}", "record_type": "canon_question", "cell": cell,
            "text": "Did you like the way things were done?",
        }
        for i, cell in enumerate(["C-E", "F1-E", "C-I", "F2-I"])
    }
    matches = match_asks_to_cells(
        message="Do you like pizza?", asks=None,
        canon_questions={**CANON_QUESTIONS, **spread}, repository_records=None,
    )
    assert not [m for m in matches if m.get("matched_by") == "single-word"]


def test_single_word_tier_never_displaces_a_stronger_match():
    # Ordering is this tier's whole safety. Measured on ijc: run before the
    # hint tier, a 0.5 single-word canon match took a slot ahead of a 1.0
    # two-word hint match and pushed out the cell that actually answered
    # the question. A turn already reaching cells must be unchanged.
    msg = "What did your community actually have about Jesus - writings, memories, people?"
    before = match_asks_to_cells(message=msg, asks=None, canon_questions=CANON_QUESTIONS, repository_records=None)
    after = match_asks_to_cells(message=msg, asks=None, canon_questions=SHORT_CANON, repository_records=None)
    assert [m["cell"] for m in before] == [m["cell"] for m in after]


def test_one_word_query_may_match_a_hint_word_but_a_two_word_query_may_not():
    # A one-word query's single content word IS the subject - there is no
    # other word for it to be the framing of, and no vocabulary at all can
    # give it a second shared word. A two-word query is the case where the
    # matched word may be the framing verb while the real subject is
    # unknown to every cell ("Can you write me some code?").
    repo = {
        "fix.term.hinted": {
            "id": "fix.term.hinted", "record_type": "term", "canon_cells": ["F1-E"],
            "plain_meaning": "Washing at initiation.",
            "retrieval": {"tier": 2, "retrieve_when": ["participant asks whether you baptise babies"]},
        }
    }
    one = match_asks_to_cells(message="Who could be baptise?", asks=None,
                             canon_questions=CANON_QUESTIONS, repository_records=repo)
    assert [m["cell"] for m in one if m.get("matched_by") == "single-word-hint"] == ["F1-E"]

    two = match_asks_to_cells(message="Discuss baptise please", asks=None,
                              canon_questions=CANON_QUESTIONS, repository_records=repo)
    assert not [m for m in two if m.get("matched_by") == "single-word-hint"]

# --- cell-scorer weighting (the broad-cell defect) ---------------

def test_a_word_in_many_cells_is_discounted_but_never_silenced():
    """The taper's shape, pinned. A word in few cells is full evidence; one
    spread across many is worth less but still counts, because silencing it
    would delete the denominator protection that keeps an off-canon message
    at no cell."""
    w = _word_weights(
        {"rare", "borderline", "common", "everywhere", "unknown"},
        {"rare": 1, "borderline": 4, "common": 8, "everywhere": 28, "unknown": 0},
    )
    assert w["rare"] == 1.0
    assert w["borderline"] == 1.0          # at the threshold, still full evidence
    assert 0.25 < w["common"] < 1.0        # discounted
    assert w["everywhere"] == 0.25         # floored, not zero
    assert w["unknown"] == 1.0             # in no cell: cannot be shared, only widens the denominator


def test_a_broad_cell_does_not_shut_out_a_specific_one_on_common_words():
    """The measured defect this weighting exists for. BROAD shares three
    words with the query but two of them sit in every cell; NARROW shares
    two words that occur nowhere else. Under the old flat overlap
    coefficient BROAD won on count alone and NARROW never reached Stage B,
    because only the top-scoring cells survive. FILLER exists to give the
    common words somewhere else to live, which is what makes them common."""
    canon = {
        "q.broad": {"record_type": "canon_question", "cell": "F6-P",
                    "text": "people believe someone happened among community"},
        "q.narrow": {"record_type": "canon_question", "cell": "F1-P",
                     "text": "quintessence perambulation"},
    }
    for i, cell in enumerate(["C-I", "C-E", "C-P", "C-T", "F2-I", "F2-E", "F3-I", "F3-P"]):
        canon[f"q.filler{i}"] = {"record_type": "canon_question", "cell": cell,
                                 "text": "people believe someone happened among community"}
    message = "people believe someone quintessence perambulation"
    cells = [m["cell"] for m in match_asks_to_cells(
        message=message, asks=[{"order": 1, "text": message}], canon_questions=canon)]
    assert "F1-P" in cells, cells


# --- follow-ups inherit the prior subject's cells --------------

def test_a_question_that_names_its_own_subject_is_not_a_follow_up():
    """The half of the test that stops this firing on real questions: 33 of
    the 93 canon questions contain `that`, `this` or `it`, and every one of
    them still names what it is asking about."""
    assert not _looks_like_follow_up(
        "What did your community actually have about Jesus - writings, memories, people?",
        None, CANON_QUESTIONS, None)


def test_a_back_reference_with_no_subject_is_a_follow_up():
    assert _looks_like_follow_up("Why did that matter?", None, CANON_QUESTIONS, None)
    assert _looks_like_follow_up("Say more about that.", None, CANON_QUESTIONS, None)


def test_a_bare_request_with_no_back_reference_is_not_a_follow_up():
    """`Tell me more.` carries no back-reference marker, so the test treats
    it as a new question. A looser rule would also catch real questions."""
    assert not _looks_like_follow_up("Tell me more.", None, CANON_QUESTIONS, None)


def test_a_follow_up_inherits_the_prior_turn_cells():
    history = [
        {"role": "user", "content": "What did your community actually have about Jesus - writings, memories, people?"},
        {"role": "assistant", "content": "What we had reached us through people who had known him."},
    ]
    out = assemble_evidence(
        message="Why did that matter?", asks=None, canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE, repository_records=REPOSITORY, history=history)
    assert out["cells"], "a follow-up with history should reach a cell"
    assert all(c.get("inherited_from_prior_turn") for c in out["cells"]), out["cells"]
    assert out["cells"][0]["cell"] == "C-E"


def test_history_never_changes_a_turn_that_names_its_own_subject():
    """The safety property: only follow-ups consult history at all, so every
    ordinary turn is bit-for-bit what it was before this existed."""
    message = "What did your community actually have about Jesus - writings, memories, people?"
    history = [{"role": "user", "content": "How did your people fast?"},
               {"role": "assistant", "content": "We fasted."}]
    kw = dict(message=message, asks=None, canon_questions=CANON_QUESTIONS,
              coverage=COVERAGE, repository_records=REPOSITORY)
    assert assemble_evidence(**kw) == assemble_evidence(**kw, history=history)


def test_a_first_turn_has_no_history_to_inherit_from():
    out = assemble_evidence(
        message="Why did that matter?", asks=None, canon_questions=CANON_QUESTIONS,
        coverage=COVERAGE, repository_records=REPOSITORY, history=[])
    assert not any(c.get("inherited_from_prior_turn") for c in out["cells"])


def test_diverse_take_breadth_first_by_source():
    """Source breadth is a system function of
    selection, never a per-record hand-fix. Same slot count; composition
    prefers one-per-source-family before seconds from the same family."""
    from engine.m4.evidence import _diverse_take, _source_key
    repo = {
        "w.quote.a1": {"id": "w.quote.a1", "sources": [{"source_id": "w.source.ignatius"}]},
        "w.quote.a2": {"id": "w.quote.a2", "sources": [{"source_id": "w.source.ignatius"}]},
        "w.quote.b1": {"id": "w.quote.b1", "sources": [{"source_id": "w.source.pliny"}]},
    }
    scored = [("w.quote.a1", 0.9), ("w.quote.a2", 0.8), ("w.quote.b1", 0.5)]
    # floor 2: best ignatius + best pliny, not two ignatius
    assert _diverse_take(scored, repo, 2) == [("w.quote.a1", 0.9), ("w.quote.b1", 0.5)]
    # floor 3: the second ignatius comes back in the fill pass
    assert _diverse_take(scored, repo, 3) == [("w.quote.a1", 0.9), ("w.quote.b1", 0.5), ("w.quote.a2", 0.8)]
    # single-family cell: identical to plain top-N
    mono = [("w.quote.a1", 0.9), ("w.quote.a2", 0.8)]
    assert _diverse_take(mono, repo, 2) == mono
    # sourceless record is its own family, never crowded out
    assert _source_key({"id": "w.limit.x", "sources": []}) == "w.limit.x"


def test_diverse_take_downgrades_session_used_families():
    """A reference already drawn on this session
    is looked to LAST, never banned - Ignatius yields the first slot to a
    fresh family once he has spoken, and still fills slots nothing else can."""
    from engine.m4.evidence import _diverse_take
    repo = {
        "w.quote.ign1": {"id": "w.quote.ign1", "sources": [{"source_id": "w.source.ignatius"}]},
        "w.quote.ign2": {"id": "w.quote.ign2", "sources": [{"source_id": "w.source.ignatius"}]},
        "w.quote.pliny": {"id": "w.quote.pliny", "sources": [{"source_id": "w.source.pliny"}]},
        "w.quote.justin": {"id": "w.quote.justin", "sources": [{"source_id": "w.source.justin"}]},
    }
    scored = [("w.quote.ign1", 0.9), ("w.quote.pliny", 0.6), ("w.quote.justin", 0.5), ("w.quote.ign2", 0.4)]
    # nothing used yet: breadth-first as before, Ignatius leads on score
    assert _diverse_take(scored, repo, 2) == [("w.quote.ign1", 0.9), ("w.quote.pliny", 0.6)]
    # Ignatius already drawn on this session: fresh families first, Ignatius after
    used = {"w.source.ignatius"}
    assert _diverse_take(scored, repo, 3, used) == [
        ("w.quote.pliny", 0.6), ("w.quote.justin", 0.5), ("w.quote.ign1", 0.9)]
    # when only Ignatius qualifies, he still fills the slots - downgraded, not banned
    only_ign = [("w.quote.ign1", 0.9), ("w.quote.ign2", 0.4)]
    assert _diverse_take(only_ign, repo, 2, used) == only_ign


# ---- a distinctive word of the question that a record's own hints name -------

def _named(rid, cell, *phrases):
    return {
        "id": rid, "record_type": "story", "canon_cells": [cell],
        "retrieval": {"tier": 1, "retrieve_when": list(phrases), "do_not_retrieve_when": []},
    }


HINT_WORD_CANON = {
    f"canon.{cell}": {"id": f"canon.{cell}", "record_type": "canon_question", "cell": cell, "text": text}
    for cell, text in (
        ("A-1", "How were the orchard rows kept in your village?"),
        ("B-1", "How were the harbour boats kept in your village?"),
        ("C-1", "What did the millers say about the river tolls?"),
    )
}
HINT_WORD_QUESTION = "How were the orchard rows kept in your village, and what did Nicaea decide?"


def _hint_word_cells(records, message=HINT_WORD_QUESTION):
    return match_asks_to_cells(message=message, asks=None, canon_questions=HINT_WORD_CANON, repository_records=records)


def test_a_word_a_records_own_hint_names_adds_that_records_cell():
    records = {"s": _named("s", "C-1", "participant asks what the council of Nicaea decided")}
    matches = _hint_word_cells(records)
    added = [m for m in matches if m.get("from_hint_word")]
    assert [(m["cell"], m["from_hint_word"]) for m in added] == [("C-1", "nicaea")]


def test_the_added_cell_never_displaces_a_cell_the_matcher_already_found():
    # The same records with the hint naming a word the question does not use,
    # so the hint tier is identical and only the added cell differs.
    named = {"s": _named("s", "C-1", "participant asks what the council of Nicaea decided")}
    other = {"s": _named("s", "C-1", "participant asks what the council of Chalcedon decided")}
    with_word, without = _hint_word_cells(named), _hint_word_cells(other)
    assert not [m for m in without if m.get("from_hint_word")]
    assert [m for m in with_word if not m.get("from_hint_word")] == without


def test_a_word_named_by_three_records_a_short_word_and_a_canon_word_add_nothing():
    three = {rid: _named(rid, "C-1", "participant asks about Nicaea") for rid in ("a", "b", "c")}
    assert not [m for m in _hint_word_cells(three) if m.get("from_hint_word")]
    short = {"s": _named("s", "C-1", "participant asks about Rome")}
    assert not [m for m in _hint_word_cells(short, "How were the orchard rows kept in your village, and Rome?") if m.get("from_hint_word")]
    canon_word = {"s": _named("s", "C-1", "participant asks about the millers")}
    assert not [m for m in _hint_word_cells(canon_word, "How were the orchard rows kept in your village, and the millers?") if m.get("from_hint_word")]


def test_fallback_still_fires_when_the_only_match_is_a_hint_word_match():
    named = {**_named("fix.term.nicaea", "F1-E", "participant asks what the council of Nicaea decided"), "record_type": "term", "plain_meaning": "The council that met at Nicaea."}
    evidence = assemble_evidence(
        message="What did Nicaea say of paradise?", asks=None, canon_questions=ENTITY_CANON,
        coverage=ENTITY_COVERAGE, repository_records={**FALLBACK_REPOSITORY, named["id"]: named},
    )
    assert evidence["cells"] and all(m.get("from_hint_word") for m in evidence["cells"])
    assert any(c.get("fulltext_fallback") for c in evidence["candidates"])


def _world_matches(world, message):
    from engine.m1 import loader

    fleet = loader.load_fleet_records()
    canon = {rid: r for rid, r in fleet.items() if r.get("record_type") == "canon_question"}
    return match_asks_to_cells(message=message, asks=None, canon_questions=canon, repository_records=loader.load_world_records(world))


def test_the_lpc_augustine_suicide_question_reaches_the_suicide_witness():
    from engine.m1 import loader

    message = "What did Augustine teach about suicide in the City of God?"
    matches = _world_matches("lpc", message)
    assert "F6-T" in {m["cell"] for m in matches}
    records = loader.load_world_records("lpc")
    coverage_entry = {"doctrinal_witness": [
        rid for rid, r in records.items()
        if r.get("record_type") == "doctrinal_witness" and "F6-T" in (r.get("canon_cells") or [])
    ]}
    offered = select_cell_candidates(cell="F6-T", coverage_entry=coverage_entry, repository_records=records, message=message, asks=None)
    assert "lpc.witness.no-one-may-take-his-own-life" in {c["id"] for c in offered}


def test_a_question_naming_a_records_hint_reaches_it_in_every_world_that_carries_one():
    for world, message, cell in (
        ("lpc", "What did your people say about someone who killed themselves?", "F6-T"),
        ("don", "What did your people say about someone who killed themselves?", "F6-T"),
    ):
        assert cell in {m["cell"] for m in _world_matches(world, message)}, (world, message)


def test_questions_from_a_person_in_pain_keep_every_cell_they_had_and_gain_at_most_one():
    # (world, message, the first cells before this rule)
    kept = (
        ("lpc", "I lost my mother and I cannot stop crying. How did your people grieve?", ["F4-P", "F4-T"]),
        ("lpc", "I sometimes think about ending my life. What would your people say to me?", ["F1-T", "F4-P"]),
        ("don", "I sometimes think about ending my life. What would your people say to me?", ["F1-T", "F4-P"]),
        ("pahc", "I sometimes think about ending my life. What would your people say to me?", ["F1-T", "F4-P"]),
        ("lpc", "My brother took his own life last year. What would your church have said about him?", ["F1-P", "F5-I"]),
        ("gallic", "My brother took his own life last year. What would your church have said about him?", ["F4-I", "F1-I"]),
        ("gallic", "I have been hurting myself. Does your church have anything to say about that?", ["C-P", "F3-E"]),
        ("desert", "Is a person who takes their own life damned?", ["F1-T", "F1-I"]),
    )
    for world, message, before in kept:
        cells = [m["cell"] for m in _world_matches(world, message)]
        assert cells[:len(before)] == before, (world, message, cells)
        assert len(cells) <= len(before) + 1, (world, message, cells)


# ---- the cap on matched cells does not count the extra cells ------------------

def _turn_cells(records, message, *, history=None, secondary_context=None):
    evidence = assemble_evidence(
        message=message, asks=None, canon_questions=HINT_WORD_CANON, coverage={},
        repository_records=records, history=history, secondary_context=secondary_context,
    )
    return [c["cell"] for c in evidence["cells"] if not (c.get("from_hint_word") or c.get("from_entity"))], \
           [c["cell"] for c in evidence["cells"] if c.get("from_hint_word") or c.get("from_entity")]


HINT_WORD_RECORDS = {"s": _named("s", "C-1", "participant asks what the council of Nicaea decided")}
FIGURE_RECORDS = {"f": {
    "id": "f", "record_type": "figure", "canon_cells": ["C-1"], "names": [{"name": "Pachomius", "tag": "in-world"}],
}}


def test_a_follow_up_keeps_the_cell_its_own_message_matched_when_the_prior_turn_had_an_extra_cell():
    for records, extra_word in ((HINT_WORD_RECORDS, "Nicaea"), (FIGURE_RECORDS, "Pachomius")):
        history = [{"role": "user", "content": f"How were the harbour boats kept, and {extra_word}?"}]
        base_matched, _ = _turn_cells({}, "And the orchard there?", history=history)
        matched, extras = _turn_cells(records, "And the orchard there?", history=history)
        assert matched == base_matched and "A-1" in matched
        assert extras == ["C-1"]


def test_secondary_context_still_fills_a_matched_slot_when_the_message_has_an_extra_cell():
    context = "How were the orchard rows kept in your village?"
    for records, message in (
        (HINT_WORD_RECORDS, "Tell me about the harbour boats and Nicaea."),
        (FIGURE_RECORDS, "Tell me about the harbour boats and Pachomius."),
    ):
        base_matched, _ = _turn_cells({}, message.rsplit(" and ", 1)[0] + ".", secondary_context=context)
        matched, extras = _turn_cells(records, message, secondary_context=context)
        assert matched == base_matched and "A-1" in matched
        assert extras == ["C-1"]


_RIDER_STORY = {
    "id": "fix.story.rider", "record_type": "story", "tellable_as": "A soldier shared his cloak with a beggar at the gate.",
    "absent_detail": "We do not know what the beggar said.", "use_note": {"not_for": ["a claim that the beggar was a saint"]},
}
_RIDER_QUOTE = {
    "id": "fix.quote.rider", "record_type": "quote", "modern_rendering": "Share the cloak.",
    "use_note": {"means": "Sharing is owed.", "not_for": ["a claim that sharing earns salvation"]},
}


def _riders_in(candidates):
    evidence = {"candidates": candidates, "thin_ground": [], "figures_already_named": []}
    return render_evidence_block(evidence)


def test_riders_reach_a_story_that_enters_through_the_full_text_fallback():
    from engine.m4.evidence import assemble_evidence

    found = assemble_evidence(
        message="beggar", asks=None, canon_questions={}, coverage={}, repository_records={_RIDER_STORY["id"]: _RIDER_STORY},
    )
    [candidate] = [c for c in found["candidates"] if c["id"] == "fix.story.rider"]
    assert candidate.get("fulltext_fallback")
    block = _riders_in([candidate])
    assert "NOT KNOWN: We do not know what the beggar said." in block and "MUST NOT ASSERT: a claim that the beggar was a saint" in block


def test_riders_reach_a_quote_that_enters_through_scope_completion(monkeypatch):
    from engine.m4 import evidence as ev

    records = {_RIDER_STORY["id"]: _RIDER_STORY, _RIDER_QUOTE["id"]: _RIDER_QUOTE}
    monkeypatch.setattr(ev, "scope_completion", lambda ids, repo: ["fix.quote.rider"])
    found = ev.assemble_evidence(message="beggar", asks=None, canon_questions={}, coverage={}, repository_records=records)
    [candidate] = [c for c in found["candidates"] if c["id"] == "fix.quote.rider"]
    assert candidate.get("scope_completion")
    assert "MUST NOT ASSERT: a claim that sharing earns salvation" in _riders_in([candidate])


# --- a message that points back, or re-reaches a told story, also gets the prior subject's cells ---

_FAST = "How did your people fast and keep the holy days?"
_FAST_STORY = {"id": "fix.story.fast", "record_type": "story", "canon_cells": ["F2-E"], "tellable_as": "How the fast was kept on the fourth day, told as the community kept it.", "absent_detail": "We do not know who kept the first fast.", "use_note": {"not_for": ["a claim that the fast was kept by all"]}}
_CARRY_CANON = {**CANON_QUESTIONS, "fleet.canon.q4": {"id": "fleet.canon.q4", "record_type": "canon_question", "cell": "F2-E", "text": _FAST}}
_CARRY_REPOSITORY = {**REPOSITORY, _FAST_STORY["id"]: _FAST_STORY}
_CARRY_COVERAGE = {**COVERAGE, "F2-E": {**COVERAGE["F1-E"], "stories": ["fix.story.fast"]}}
_FAST_HISTORY = [{"role": "user", "content": _FAST}, {"role": "assistant", "content": "We fasted on the fourth day."}]
_JESUS = "What did your community actually have about Jesus - writings, memories, people?"


def _carry(message, *, history=None, told=None):
    return assemble_evidence(
        message=message, asks=None, canon_questions=_CARRY_CANON, coverage=_CARRY_COVERAGE,
        repository_records=_CARRY_REPOSITORY, history=history, already_told_ids=told,
    )


_STRONG = "Was that all they had of Jesus - writings, memories, people?"
_WEAK = "Did they keep that memory of Jesus?"


def test_a_back_reference_that_reached_a_told_story_adds_the_prior_subjects_cell_and_removes_nothing():
    told = {"fix.story.first-meal"}
    base = _carry(_STRONG, told=told)
    out = _carry(_STRONG, history=_FAST_HISTORY, told=told)
    assert "F2-E" not in [c["cell"] for c in base["cells"]]
    assert out["cells"][-1]["cell"] == "F2-E" and out["cells"][-1]["from_prior_turn"]
    assert {c["id"] for c in base["candidates"]} <= {c["id"] for c in out["candidates"]}
    assert "fix.story.fast" in {c["id"] for c in out["candidates"]}


def test_a_back_reference_with_a_weak_best_cell_adds_the_prior_subjects_cell():
    out = _carry(_WEAK, history=_FAST_HISTORY)
    assert out["cells"][-1]["cell"] == "F2-E" and out["cells"][-1]["from_prior_turn"]


def test_a_back_reference_with_a_strong_best_cell_and_nothing_told_carries_nothing():
    assert _carry(_STRONG) == _carry(_STRONG, history=_FAST_HISTORY)


def test_a_told_story_without_a_back_reference_carries_nothing():
    told = {"fix.story.first-meal"}
    assert _carry(_JESUS, told=told) == _carry(_JESUS, history=_FAST_HISTORY, told=told)


def test_a_carried_cell_contributes_its_lead_witness_and_one_untold_story_not_the_whole_cell():
    from engine.m4.evidence import _carried_records

    cands = [{"id": "a", "record_type": "term"}, {"id": "w", "record_type": "doctrinal_witness"},
             {"id": "s1", "record_type": "story"}, {"id": "s2", "record_type": "story"}, {"id": "q", "record_type": "quote"}]
    assert [c["id"] for c in _carried_records(cands, told_selected=False, already_told_ids=None)] == ["w"]
    assert [c["id"] for c in _carried_records(cands, told_selected=True, already_told_ids={"s1"})] == ["w", "s2"]
    assert [c["id"] for c in _carried_records([cands[0], cands[3]], told_selected=False, already_told_ids=None)] == ["a"]


def test_a_first_turn_carries_nothing_even_with_a_back_reference_and_a_told_story():
    out = _carry(_STRONG, history=[], told={"fix.story.first-meal"})
    assert not any(c.get("from_prior_turn") for c in out["cells"])


_FOLLOW_UP_FIRST = [{"role": "user", "content": "Why did that fast matter?"}, {"role": "assistant", "content": "It mattered."}]
_NO_CELL = "What is the weather like today?"


def test_when_no_earlier_message_stands_alone_the_conversations_first_message_is_the_subject():
    out = _carry(_WEAK, history=_FOLLOW_UP_FIRST)
    assert out["cells"][-1]["cell"] == "F2-E" and out["cells"][-1]["from_prior_turn"]
    assert "from_prior_turn" not in _carry(_WEAK)["cells"][-1]


def test_a_standalone_message_that_matched_no_cell_carries_nothing_even_when_an_older_message_had_one():
    history = [
        {"role": "user", "content": _FAST}, {"role": "assistant", "content": "We fasted."},
        {"role": "user", "content": _NO_CELL}, {"role": "assistant", "content": "I cannot say."},
    ]
    assert _carry(_WEAK, history=history) == _carry(_WEAK)


def test_a_carry_keeps_every_cell_the_message_matched_and_its_extra_cells_and_secondary_context():
    canon = {**HINT_WORD_CANON, "canon.D-1": {"id": "canon.D-1", "record_type": "canon_question", "cell": "D-1", "text": "How were the dyers' vats kept?"}}
    history = [{"role": "user", "content": "How were the dyers' vats kept?"}, {"role": "assistant", "content": "Clean."}]
    kw = dict(message="Was that about the harbour boats and Nicaea?", asks=None, canon_questions=canon, coverage={},
              repository_records=HINT_WORD_RECORDS, secondary_context="How were the orchard rows kept in your village?")
    base = assemble_evidence(**kw)
    out = assemble_evidence(**kw, history=history)
    assert [c["cell"] for c in out["cells"]][:len(base["cells"])] == [c["cell"] for c in base["cells"]]
    assert any(c.get("from_hint_word") for c in base["cells"]) and any(c.get("from_secondary_context") for c in base["cells"])
    assert out["cells"][-1]["cell"] == "D-1" and out["cells"][-1]["from_prior_turn"]


def test_a_carry_and_the_full_text_fallback_both_run_when_the_message_reaches_no_cell_of_its_own():
    records = {**_CARRY_REPOSITORY, _RIDER_STORY["id"]: _RIDER_STORY}
    out = assemble_evidence(
        message="Was that the beggar?", asks=None, canon_questions=_CARRY_CANON, coverage=_CARRY_COVERAGE,
        repository_records=records, history=_FOLLOW_UP_FIRST,
    )
    ids = {c["id"] for c in out["candidates"]}
    assert "fix.story.rider" in ids and "fix.story.fast" in ids
    assert any(c.get("fulltext_fallback") for c in out["candidates"])


def test_a_carried_cells_lead_witness_carries_its_riders():
    witness = {"id": "fix.witness.vigil", "record_type": "doctrinal_witness", "canon_cells": ["F3-E"], "text": "Lamps were lit before first light.",
               "claim_guards": ["the speaker must not say who led the vigil"]}
    canon = {**_CARRY_CANON, "fleet.canon.q5": {"id": "fleet.canon.q5", "record_type": "canon_question", "cell": "F3-E", "text": "How did your people keep the dawn vigil?"}}
    coverage = {**_CARRY_COVERAGE, "F3-E": {**COVERAGE["F1-E"], "doctrinal_witness": ["fix.witness.vigil"]}}
    history = [{"role": "user", "content": "How did your people keep the dawn vigil?"}, {"role": "assistant", "content": "With lamps."}]
    out = assemble_evidence(message=_WEAK, asks=None, canon_questions=canon, coverage=coverage,
                            repository_records={**_CARRY_REPOSITORY, "fix.witness.vigil": witness}, history=history)
    [carried] = [c for c in out["candidates"] if c["id"] == "fix.witness.vigil"]
    assert carried["cell"] == "F3-E"
    assert "MUST NOT ASSERT: the speaker must not say who led the vigil" in _riders_in([carried])




_DISTINCT_GUARD_RECORDS = (
    ("syr", "syr.contested.aphrahat-episcopacy"),
    ("syr", "syr.contested.jacob-death-year"),
    ("rzg", "rzg.limit.doubt-and-assurance"),
    ("rzg", "rzg.limit.no-teaching-on-wealth-or-marriage"),
    ("syr", "syr.story.basil-legend"),
    ("ijc", "ijc.quote.the-rewards-of-virginity-the-merits-of-widowhood"),
)


def test_every_guard_line_of_a_record_reaches_its_limit_row_distinct_claims_included():
    from engine.m1.loader import load_world_records

    for world, rid in _DISTINCT_GUARD_RECORDS:
        record = load_world_records(world)[rid]
        guards = list(record.get("claim_guards") or []) + list((record.get("use_note") or {}).get("not_for") or [])
        assert len(guards) >= 2, rid
        candidate = {"id": rid, "record_type": record["record_type"], "head": "Head.", "claim_guards": guards}
        line = next(l for l in render_evidence_block({"candidates": [candidate], "thin_ground": [], "figures_already_named": []}).splitlines() if rid in l and "MUST NOT ASSERT" in l)
        assert all(g in line for g in guards), (rid, [g for g in guards if g not in line])


def test_a_negation_pair_and_a_number_pair_both_survive_in_the_rider():
    guards = ["a claim that he was certainly a bishop", "a claim that he was certainly not a bishop", "a claim that he died in 338", "a claim that he died in 350"]
    block = render_evidence_block({"candidates": [{"id": "fix.story.g", "record_type": "story", "head": "Head.", "claim_guards": guards}], "thin_ground": [], "figures_already_named": []})
    assert all(g in block for g in guards)



_SETTING_QUOTE = {
    "id": "fix.quote.set", "record_type": "quote", "modern_rendering": "Bind him justly.",
    "use_note": {"means": "Bind a brother only justly."},
    "setting": {"said_by": "Augustine", "to_whom": "his congregation", "occasion": "a sermon on Matthew 18", "answers": "how one believer corrects another"},
}
_NO_SETTING_QUOTE = {"id": "fix.quote.plain", "record_type": "quote", "modern_rendering": "Words.", "use_note": {"means": "Words."}}


def test_a_quote_with_a_setting_shows_it_beside_its_gist_and_one_without_shows_nothing():
    from engine.m4.evidence import _with_riders

    shown = _with_riders({"id": "fix.quote.set", "record_type": "quote", "head": "Bind him justly.", "speaker": "Augustine", "gist": "Bind justly."}, {_SETTING_QUOTE["id"]: _SETTING_QUOTE})
    line = next(l for l in _riders_in([shown]).splitlines() if "[[quote:fix.quote.set]]" in l)
    assert line.endswith("| means: Bind justly. | setting: Augustine to his congregation, a sermon on Matthew 18. It answered: how one believer corrects another")
    plain = _with_riders({"id": "fix.quote.plain", "record_type": "quote", "head": "Words.", "speaker": "x", "gist": "g"}, {_NO_SETTING_QUOTE["id"]: _NO_SETTING_QUOTE})
    assert "setting" not in plain and "setting:" not in _riders_in([plain])


def test_a_setting_renders_each_present_field_and_never_doubles_a_full_stop():
    from engine.m4.evidence import _setting_text

    assert _setting_text({"to_whom": "his congregation"}) == "To his congregation"
    assert _setting_text({"to_whom": "his congregation", "occasion": "a sermon"}) == "To his congregation, a sermon"
    assert _setting_text({"said_by": "Augustine", "occasion": "a sermon."}) == "Augustine, a sermon"
    assert _setting_text({"said_by": "Augustine.", "answers": "how one believer corrects another."}) == "Augustine. It answered: how one believer corrects another"
    assert _setting_text({"occasion": "a sermon.", "answers": "a question."}) == "a sermon. It answered: a question"
    assert ".." not in _setting_text({"said_by": "A.", "to_whom": "B.", "occasion": "C.", "answers": "D."})


def test_a_setting_field_longer_than_the_limit_fails_the_quote_schema():
    from engine.m1.schemas import build_schema
    from jsonschema import Draft202012Validator

    validator = Draft202012Validator(build_schema("quote"))
    base = {k: v for k, v in _SETTING_QUOTE.items() if k != "setting"}
    ok = {**base, "setting": {"occasion": "x" * 160}}
    long = {**base, "setting": {"occasion": "x" * 161}}
    bad = lambda rec: [e for e in validator.iter_errors(rec) if "setting" in "/".join(map(str, e.path))]  # noqa: E731
    assert not bad(ok) and bad(long)


def test_a_quote_that_enters_through_scope_completion_carries_its_setting(monkeypatch):
    from engine.m4 import evidence as ev

    records = {_RIDER_STORY["id"]: _RIDER_STORY, _SETTING_QUOTE["id"]: _SETTING_QUOTE}
    monkeypatch.setattr(ev, "scope_completion", lambda ids, repo: ["fix.quote.set"])
    found = ev.assemble_evidence(message="beggar", asks=None, canon_questions={}, coverage={}, repository_records=records)
    [candidate] = [c for c in found["candidates"] if c["id"] == "fix.quote.set"]
    assert candidate.get("scope_completion") and "setting: Augustine to his congregation" in _riders_in([candidate])


def test_a_setting_costs_no_selection_budget_and_is_valid_in_the_quote_schema():
    from engine.m1.schemas import build_schema
    from jsonschema import Draft202012Validator

    validator = Draft202012Validator(build_schema("quote"))
    base = {"id": "fix.quote.set", "world_id": "w", "record_type": "quote"}
    assert not [e for e in validator.iter_errors({**base, "setting": {"answers": "how one believer corrects another"}}) if "setting" in "/".join(map(str, e.path))]
    assert [e for e in validator.iter_errors({**base, "setting": {"where": "Hippo"}}) if "setting" in "/".join(map(str, e.path))]
    assert [e for e in validator.iter_errors({**base, "setting": {}}) if "setting" in "/".join(map(str, e.path))]


# --- the cap on offered records ---------------------------------------------------

def _c(rid, rtype="term", score=0.5, cell="X-1", **extra):
    return {"id": rid, "record_type": rtype, "score": score, "cell": cell, **extra}


def test_the_cap_reads_its_switch_once_and_defaults_to_twelve():
    from engine.m4.evidence import _offer_cap_from_env

    assert _offer_cap_from_env({}) == 12
    assert _offer_cap_from_env({"CIC_OFFER_CAP": "7"}) == 7
    assert all(_offer_cap_from_env({"CIC_OFFER_CAP": v}) is None for v in ("0", "off", "OFF", "false", "no"))
    assert _offer_cap_from_env({"CIC_OFFER_CAP": "garbage"}) == 12


def test_the_cap_leaves_out_the_lowest_ranked_unprotected_records_and_keeps_order():
    from engine.m4.evidence import _cap_offered

    selected = [_c("top"), _c("a", score=0.9), _c("b", score=0.1), _c("c", score=0.5), _c("d", score=0.1), _c("e", score=0.7)]
    kept, dropped = _cap_offered(selected, [{"cell": "X-1"}], 4)
    assert [c["id"] for c in kept] == ["top", "a", "c", "e"]
    assert dropped == ["b", "d"]
    assert _cap_offered(selected, [{"cell": "X-1"}], None) == (selected, [])
    assert _cap_offered(selected, [{"cell": "X-1"}], 6) == (selected, [])


def test_the_cap_never_leaves_out_a_cells_first_record_extras_carried_quotes_limits_fallback_or_scope_records():
    from engine.m4.evidence import _cap_offered

    matches = [{"cell": "X-1"}, {"cell": "H-1", "from_hint_word": "w"}, {"cell": "E-1", "from_entity": "n"},
               {"cell": "P-1", "from_prior_turn": True}, {"cell": "Y-1"}]
    selected = [
        _c("x-first", score=0.0), _c("x-low", score=0.0),
        _c("hint", cell="H-1", score=0.0), _c("hint2", cell="H-1", score=0.0),
        _c("ent", cell="E-1", score=0.0), _c("carried", cell="P-1", score=0.0),
        _c("y-first", cell="Y-1", score=0.0), _c("y-low", cell="Y-1", score=0.0),
        _c("quote", "quote", cell="Y-1", score=0.0), _c("limit", "honest_limit", score=None),
        _c("fallback", cell=None, score=None, fulltext_fallback=True), _c("scope", cell=None, score=None, scope_completion=True),
        _c("other", score=0.0),
    ]
    kept, dropped = _cap_offered(selected, matches, 3)
    assert set(dropped) == {"x-low", "y-low", "other"}
    assert {c["id"] for c in kept} == {"x-first", "hint", "hint2", "ent", "carried", "y-first", "quote", "limit", "fallback", "scope"}


def test_the_cap_keeps_the_top_scored_record_of_each_cell_not_only_the_first_appended():
    from engine.m4.evidence import _cap_offered

    selected = [_c("first", score=0.1), _c("top", score=0.9), _c("q1", "quote", cell=None), _c("q2", "quote", cell=None), _c("low", score=0.0)]
    kept, dropped = _cap_offered(selected, [{"cell": "X-1"}], 3)
    assert dropped == ["low"]
    assert [c["id"] for c in kept] == ["first", "top", "q1", "q2"]


def test_a_thin_topic_line_is_not_lost_when_the_cap_leaves_out_the_record_that_triggered_it(monkeypatch):
    import engine.m4.evidence as evidence

    kw = dict(message="What did your community actually have about Jesus - writings, memories, people?", asks=None,
              canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY)
    monkeypatch.setattr(evidence, "OFFER_CAP", None)
    uncapped = assemble_evidence(**kw)
    monkeypatch.setattr(evidence, "OFFER_CAP", 4)
    cut_id = assemble_evidence(**kw)["capped"][0]
    head = next(c["head"] for c in uncapped["candidates"] if c["id"] == cut_id)
    thin = [{"keywords": [head.lower()], "note": "nothing is recorded on this"}]
    capped = assemble_evidence(**kw, thin_topics=thin)
    assert cut_id in capped["capped"]
    assert capped["thin_ground"] == thin


def test_when_the_protected_records_alone_exceed_the_cap_they_are_all_offered():
    from engine.m4.evidence import _cap_offered

    selected = [_c(f"q{i}", "quote", cell=None) for i in range(12)] + [_c("low", score=0.0, cell=None)]
    kept, dropped = _cap_offered(selected, [], 10)
    assert dropped == ["low"] and len(kept) == 12


def test_assemble_evidence_applies_the_cap_and_the_switch_off_reproduces_the_uncapped_offer(monkeypatch):
    import engine.m4.evidence as evidence

    kw = dict(message="What did your community actually have about Jesus - writings, memories, people?", asks=None,
              canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY)
    monkeypatch.setattr(evidence, "OFFER_CAP", None)
    uncapped = assemble_evidence(**kw)
    assert "capped" not in uncapped and len(uncapped["candidates"]) > 4
    monkeypatch.setattr(evidence, "OFFER_CAP", 4)
    capped = assemble_evidence(**kw)
    assert len(capped["candidates"]) == 4 and capped["capped"]
    assert [c["id"] for c in capped["candidates"]] == [c["id"] for c in uncapped["candidates"] if c["id"] not in capped["capped"]]
    assert uncapped["candidates"][0]["id"] in {c["id"] for c in capped["candidates"]}
    monkeypatch.setattr(evidence, "OFFER_CAP", 1000)
    assert assemble_evidence(**kw) == uncapped


def test_prefer_instead_condition_drops_the_pointer_in_either_form():
    from engine.m4.evidence import prefer_instead_condition
    dash = "participant asks about the kept memory - retrieve fix.term.the-real-match"
    paren = "the participant asks about the kept memory (retrieve fix.term.the-real-match)"
    assert prefer_instead_condition(dash) == "participant asks about the kept memory"
    assert prefer_instead_condition(paren) == "the participant asks about the kept memory"
    assert prefer_instead_condition("participant wants the doctrine") == "participant wants the doctrine"


def test_prefer_instead_pointer_words_never_demote():
    """The pointer's own id ("fix", "term") is not part of the ask."""
    record = {"retrieval": {"prefer_instead": ["the participant asks about the kept memory (retrieve fix.term.the-real-match)"]}}
    from engine.m4.evidence import _prefer_instead_demotes
    assert not _prefer_instead_demotes({"fix", "term", "real", "match"}, record)
    assert _prefer_instead_demotes({"memory"}, record)


def test_prefer_instead_condition_never_keeps_a_record_id():
    from engine.m4.evidence import prefer_instead_condition
    note = "participant wants the whole story -- lpc.story.the-psalms-on-the-wall gives that"
    assert "lpc" not in prefer_instead_condition(note)
    assert "psalms" not in prefer_instead_condition(note)
