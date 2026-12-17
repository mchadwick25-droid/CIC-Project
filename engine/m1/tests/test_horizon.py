"""engine.m1.horizon and the three slice-5 gates: status-ready,
cells-required and horizon."""
from engine.m1 import gates
from engine.m1.horizon import post_window_mentions
from engine.m1.loader import voiced_records

REGISTRY = {"w": {"world_id": "test-world", "time_window": {"start": 150, "end": 400}}}


def _rec(rid, rtype, **fields):
    return {rid: {"id": rid, "world_id": "test-world", "record_type": rtype, "status": "ready", **fields}}


def test_a_gazetteer_event_after_the_window_is_named():
    assert post_window_mentions("After the Council of Chalcedon we parted.", 400) == ["the Council of Chalcedon (451)"]
    assert post_window_mentions("At the Council of Nicaea we were present.", 400) == []


def test_an_explicit_later_year_or_century_is_named():
    assert post_window_mentions("In 641 the city fell.", 400) == ["the year 641"]
    assert post_window_mentions("By the fifth century the school had gone.", 400) == ["the fifth century"]
    assert post_window_mentions("The 5th-century copies survive.", 400) == ["the 5th-century"]


def test_years_and_centuries_inside_the_window_and_bare_numbers_are_not():
    text = "In 250 our teachers wrote; the fourth century was ours; 500 people came; 600 years later."
    assert post_window_mentions(text, 400) == []


def test_a_modern_term_after_the_window_is_named():
    import re
    terms = [("the modern term 'Trinity'", 325, re.compile(r"\bTrinity\b"))]
    assert post_window_mentions("We did not speak of the Trinity.", 200, terms) == ["the modern term 'Trinity' (325)"]
    assert post_window_mentions("We did not speak of the Trinity.", 400, terms) == []


def test_analytic_records_are_not_voiced():
    records = {**_rec("w.force.a", "force", voice="analytic"), **_rec("w.force.b", "force")}
    assert list(voiced_records(records)) == ["w.force.b"]


def test_the_status_gate_fails_a_voiced_draft_and_spares_unshipped_and_analytic_records():
    records = {
        **_rec("w.story.a", "story", status="draft"),
        **_rec("w.story.b", "story", status="draft", voice="analytic"),
        **_rec("w.search.c", "search_record", status="draft"),
        **_rec("w.story.d", "story"),
    }
    findings = gates.gate_status_ready(records, {}, REGISTRY)
    assert len(findings) == 1 and findings[0].startswith("w.story.a:")


def test_the_cells_gate_fails_a_routed_type_with_no_cells_and_spares_figures():
    records = {
        **_rec("w.term.a", "term", canon_cells=[]),
        **_rec("w.term.b", "term", canon_cells=["C-I"]),
        **_rec("w.figure.c", "figure", canon_cells=[]),
        **_rec("w.term.d", "term", canon_cells=[], voice="analytic"),
    }
    findings = gates.gate_cells_required(records, {}, REGISTRY)
    assert len(findings) == 1 and findings[0].startswith("w.term.a:")


def test_the_horizon_gate_scans_voice_facing_fields_and_the_horizon_and_spares_analytic_records():
    records = {
        **_rec("w.force.a", "force", description="After the Council of Chalcedon the churches split."),
        **_rec("w.force.b", "force", description="After the Council of Chalcedon the churches split.", voice="analytic"),
        **_rec("w.core.w", "world_core", horizon="Our years end before the Council of Chalcedon."),
        **_rec("w.quote.c", "quote", text="In 641 it fell.", modern_rendering="It fell."),
    }
    findings = gates.gate_horizon(records, {}, REGISTRY)
    assert [f.split(":")[0] for f in findings] == ["w.core.w.horizon", "w.force.a.description"]
    assert "gazetteer: 'Council of Chalcedon'" in findings[1]


# ---- the shared definition (engine/m1/data/horizon_definition.yaml) ----

import pytest

from engine.m1.horizon import definition, horizon_breaches

_PLANTED = definition()["planted"]


@pytest.mark.parametrize("line", _PLANTED["breach"], ids=lambda l: l["text"][:40])
def test_every_planted_breach_is_found_with_its_families(line):
    found = {b["family"] for b in horizon_breaches(line["text"], _PLANTED["window_end"])}
    assert found == set(line["families"])


@pytest.mark.parametrize("text", _PLANTED["clean"], ids=lambda t: t[:40])
def test_every_planted_clean_line_passes(text):
    assert horizon_breaches(text, _PLANTED["window_end"]) == []


def test_a_dated_name_counts_only_after_the_window():
    assert horizon_breaches("Some called them Lutherans.", 1500)[0]["family"] == "modern_church"
    assert horizon_breaches("Some called them Lutherans.", 1580) == []


def test_project_language_counts_in_every_world_and_without_a_window():
    assert {b["family"] for b in horizon_breaches("This build allows one fabrication.", None)} == {"project_language"}


def test_an_echo_names_the_visitors_word_as_theirs():
    assert horizon_breaches("The Maronite church you are asking about is not a name we knew.", 410)[0]["family"] == "modern_church"
    assert horizon_breaches("What you call the Maronite church, we cannot speak of.", 410) == []
    assert horizon_breaches("What your people would later call Maronite we never knew.", 410) != []


def test_the_gate_reads_voice_craft_and_exempts_guards_and_quote_wording():
    registry = {"w": {"world_id": "test-world", "time_window": {"start": 150, "end": 400}}}
    records = {
        **_rec("w.voice.craft", "voice_craft", identity="Her name is the only sanctioned fabrication this build allows."),
        **_rec("w.core.w", "world_core", cautions="The catacombs come later and do not exist for this voice."),
        **_rec("w.quote.a", "quote", modern_rendering="It stands to this day.", text="usque in hodiernum diem"),
        **_rec("w.limit.a", "honest_limit", statement="The councils came after us."),
    }
    findings = gates.gate_horizon(records, {}, registry)
    assert sorted(f.split(":")[0] for f in findings) == ["w.limit.a.statement", "w.voice.craft.identity"]


def test_record_talk_binds_the_representative_only():
    line = "Your question treats one point as known, and the surviving evidence does not show it."
    assert {b["family"] for b in horizon_breaches(line, 200)} == {"record_talk"}
    assert horizon_breaches(line, 200, speaker="facilitator") == []


@pytest.mark.parametrize("text", [
    "This record does not describe the rooms where we met in Numidia.",
    "This record describes no Numidian church of ours.",
    "The build gives no account of it.",
    "Registry rows name it.",
])
def test_project_language_is_caught_at_the_start_of_a_sentence(text):
    assert "project_language" in {b["family"] for b in horizon_breaches(text, None)}


def test_a_place_called_ai_is_not_the_machine():
    assert horizon_breaches("The men of Ai went out against Israel.", None) == []

def test_a_facilitator_text_may_name_a_modern_scholar():
    line = "Peter Lampe, a scholar, holds that elders led the Christians of Rome."
    assert {b["family"] for b in horizon_breaches(line, 200)} == {"modern_scholar"}
    assert horizon_breaches(line, 200, speaker="facilitator") == []
    assert horizon_breaches("Today scholars agree.", 200, speaker="facilitator") != []


def test_an_unknown_speaker_is_refused():
    with pytest.raises(ValueError):
        horizon_breaches("We held it.", 200, speaker="narrator")


def test_record_talk_in_a_quote_rendering_is_the_source_speaking():
    from engine.m1 import gates

    assert "record_talk" not in gates._SOURCE_VOICE_FAMILIES
    assert "record_talk" in gates._GUARD_FAMILIES


def test_the_horizon_gate_reads_each_flavor_note_the_voice_is_given():
    from engine.m1 import gates

    craft = {"record_type": "voice_craft", "flavor_notes": [{"segment": "place", "tag": "x", "note": "Our record is thin here."}]}
    assert gates._voiced_texts(craft, "flavor_notes") == ["Our record is thin here."]
