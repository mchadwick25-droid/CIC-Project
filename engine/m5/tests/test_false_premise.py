import re

from engine.m1.horizon import horizon_breaches
from engine.m4 import premise
from engine.m4.evidence import assemble_evidence
from engine.m4.round import directive_from_payload
from engine.m4.round import _directive_payload as round_directive_payload
from engine.m4.tests.test_evidence import CANON_QUESTIONS, COVERAGE, REPOSITORY
from engine.m4.turn import _directive_payload as turn_directive_payload
from engine.m4.turn_prep import _build_turn_directive, premise_line
from engine.m5 import live_calls
from engine.m5.routing import (
    PREMISE_MAX,
    assemble_directive,
    directive_without_terms,
    present_day_input,
    vetted_premise,
)

CATALOGUE = {
    "pahc.witness.scholarly-standing": "Ignatius's letters are uncertain in date and authorship.",
    "pahc.story.polycarp-forwards-letters": "Polycarp forwards the collected copies of Ignatius's letters to Philippi.",
}
FLAG = {"premise": "Ignatius did not write the letters that carry his name.", "record": "pahc.witness.scholarly-standing"}
READER = {
    "asks": [{"order": 1, "text": "Historians agree the letters are forgeries. Your response?"}],
    "register": "evidential", "kind": "did_it_happen", "clarity": "clear", "ambiguity_options": [],
    "out_of_scope": {"class": "modern_scholarship"}, "modern_terms": [],
    "in_window_question": "Did Ignatius write the letters that carry his name, and what do your own witnesses say?",
}
SUBJECT = "How do we know what we hold?"


def test_a_grounded_flag_is_kept_whole():
    assert vetted_premise({"false_premise": FLAG}, CATALOGUE) == (FLAG, None)


def test_no_flag_is_neither_kept_nor_dropped():
    assert vetted_premise({}, CATALOGUE) == (None, None)


def test_a_flag_whose_record_is_not_in_the_catalogue_is_dropped():
    for record in ("pahc.contested.ignatius-dating", "syr.witness.anything", "", "  "):
        kept, dropped = vetted_premise({"false_premise": {**FLAG, "record": record}}, CATALOGUE)
        assert kept is None
        assert dropped["reason"].startswith("ungrounded")


def test_no_catalogue_grounds_nothing():
    assert vetted_premise({"false_premise": FLAG}, {})[0] is None
    assert vetted_premise({"false_premise": FLAG}, None)[0] is None


def test_a_malformed_flag_is_dropped():
    for raw in ("a string", ["list"], {"record": FLAG["record"]}, {**FLAG, "premise": "   "}, {**FLAG, "premise": "x" * (PREMISE_MAX + 1)}):
        kept, dropped = vetted_premise({"false_premise": raw}, CATALOGUE)
        assert kept is None and dropped["reason"] == "malformed"


def test_the_directive_carries_the_premise_and_its_record():
    directive = assemble_directive({**READER, "false_premise": FLAG})
    assert (directive.premise, directive.premise_record) == (FLAG["premise"], FLAG["record"])
    assert assemble_directive(READER).premise is None


def test_the_premise_survives_the_directive_payload_round_trip():
    directive = assemble_directive({**READER, "false_premise": FLAG})
    assert turn_directive_payload(directive) == round_directive_payload(directive)
    assert directive_from_payload(round_directive_payload(directive)) == directive


def test_a_present_day_translation_carries_a_premise_that_holds_the_horizon():
    voice_input = present_day_input({**READER, "false_premise": FLAG}, 200, SUBJECT)
    assert voice_input.fallback is None and voice_input.premise_dropped is None
    assert voice_input.directive.premise == FLAG["premise"]


def test_a_present_day_premise_that_breaches_the_horizon_is_dropped():
    breaching = {**FLAG, "premise": "Modern historians agree the letters are forgeries."}
    voice_input = present_day_input({**READER, "false_premise": breaching}, 200, SUBJECT)
    assert voice_input.directive.premise is None and voice_input.directive.premise_record is None
    assert voice_input.premise_dropped.startswith("horizon breach: ")
    assert "historians" not in repr(voice_input.directive)


def test_a_fallback_carries_no_premise():
    reader = {**READER, "in_window_question": None, "false_premise": FLAG}
    voice_input = present_day_input(reader, 200, SUBJECT)
    assert voice_input.directive is None
    assert voice_input.premise_dropped == "no translation to carry it"


def test_the_bridge_drops_a_premise_carrying_the_barred_word_and_keeps_one_without():
    reader = {**READER, "out_of_scope": {"class": "none"}, "asks": [{"order": 1, "text": "Did you believe in the rapture?"}]}
    barred = directive_without_terms({**reader, "false_premise": {**FLAG, "premise": "You taught the rapture."}}, ["rapture"])
    assert barred is None
    kept = directive_without_terms({**reader, "false_premise": FLAG}, ["rapture"])
    assert kept.premise == FLAG["premise"] and kept.asks == []


def test_the_directive_line_names_the_premise_and_the_record():
    line = premise_line("Ignatius did not write the letters", FLAG["record"])
    assert "takes this for granted: Ignatius did not write the letters." in line
    assert line.count(f"[[{FLAG['record']}]]") == 2
    assert "Do not grant it" in line


def test_the_turn_directive_speaks_the_premise_only_when_it_is_grounded_here():
    directive = assemble_directive({**READER, "false_premise": FLAG})
    assert premise_line(FLAG["premise"], FLAG["record"]) in _build_turn_directive(directive, premise_ground=FLAG["record"])
    assert "takes this for granted" not in _build_turn_directive(directive, premise_ground=None)


def test_the_grounding_record_is_always_offered_and_marked():
    record_id = "fix.limit.jesus"
    plain = assemble_evidence(
        message="How does baptism work for you?", asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE,
        repository_records=REPOSITORY,
    )
    forced = assemble_evidence(
        message="How does baptism work for you?", asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE,
        repository_records=REPOSITORY, premise_record=record_id,
    )
    ids = [c["id"] for c in forced["candidates"]]
    assert ids.count(record_id) == 1
    assert next(c for c in forced["candidates"] if c["id"] == record_id)["premise_ground"] is True
    assert [i for i in ids if i != record_id] == [c["id"] for c in plain["candidates"] if c["id"] != record_id]


def test_a_premise_record_outside_the_repository_adds_nothing():
    kwargs = dict(message="How does baptism work for you?", asks=None, canon_questions=CANON_QUESTIONS, coverage=COVERAGE, repository_records=REPOSITORY)
    assert assemble_evidence(**kwargs, premise_record="syr.witness.elsewhere") == assemble_evidence(**kwargs)


def test_the_catalogue_lists_only_premise_types_with_a_gist():
    records = {
        "w.witness.a": {"record_type": "doctrinal_witness", "use_note": {"means": "  We held  A. "}},
        "w.limit.b": {"record_type": "honest_limit", "use_note": {"means": "B is not known."}},
        "w.contested.c": {"record_type": "contested_claim", "use_note": {"means": "C is argued."}},
        "w.quote.d": {"record_type": "quote", "use_note": {"means": "D said."}},
        "w.limit.e": {"record_type": "honest_limit"},
    }
    entries = premise.catalogue_entries(records)
    assert entries == {"w.contested.c": "C is argued.", "w.limit.b": "B is not known.", "w.witness.a": "We held A."}
    assert premise.reader_catalogue(entries).splitlines() == ["w.contested.c: C is argued.", "w.limit.b: B is not known.", "w.witness.a: We held A."]


def test_the_reader_is_asked_for_a_premise_only_with_a_catalogue():
    bare_system, bare_tool = live_calls.reader_prompt()
    assert "false_premise" not in bare_system and "false_premise" not in bare_tool["input_schema"]["properties"]
    system, tool = live_calls.reader_prompt(premise_catalogue=premise.reader_catalogue(CATALOGUE))
    assert "pahc.witness.scholarly-standing: Ignatius's letters are uncertain in date and authorship." in system
    assert tool["input_schema"]["properties"]["false_premise"]["required"] == ["premise", "record"]
    assert "false_premise" not in tool["input_schema"]["required"]


def test_every_translation_the_reader_is_shown_holds_the_horizon():
    translations = re.findall(r'becomes "([^"]+)"', live_calls.READER_SYSTEM_PROMPT.replace("\\\n", ""))
    assert len(translations) >= 4
    for translation in translations:
        assert not horizon_breaches(translation, 70), translation


def test_the_reader_is_told_to_drop_what_came_after_the_voice():
    prompt = live_calls.READER_SYSTEM_PROMPT
    assert "drop any part that asks what came after them" in prompt
    assert 'Never write "after you"' in prompt
    assert horizon_breaches("Did the churches that came after you keep your tradition?", 200)
