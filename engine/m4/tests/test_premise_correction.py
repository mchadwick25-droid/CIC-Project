import json
from dataclasses import replace

import pytest

from engine.m1.loader import load_world_records, voiced_records
from engine.m4 import facilitator_turns, premise
from engine.m4.round import open_table_round
from engine.m4.tests.test_round import NAMES, _gate_run
from engine.m4.tests.test_turn import FakeBedrockClient, _reader, _safety, _world
from engine.m4.turn import run_turn
from engine.m4.turn_prep import _build_turn_directive
from engine.m4.world_loader import analytic_premise_records
from engine.m5.routing import Directive
from engine.m7.turn_readability import score_turn

ANALYTIC = "fix.contested.letters-authentic"
VOICED = "fix.witness.letters-uncertain"
STATEMENT = "The bishop wrote the seven letters himself, on his way to trial."
ANALYTIC_RECORD = {
    "id": ANALYTIC, "record_type": "contested_claim", "voice": "analytic",
    "claim": "The letters are authentic.", "held_against": ["A later hand wrote them."],
    "use_note": {"means": STATEMENT},
}
FLAG = {"premise": "Nearly everyone agrees the bishop's letters are forgeries.", "record": ANALYTIC}


def _world_with_premises():
    world = _world()
    records = world.repository["records"] + [{
        "id": VOICED, "record_type": "doctrinal_witness",
        "text": "The bishop's letters are uncertain in date and in who wrote them.",
        "use_note": {"means": "The bishop's letters are uncertain in date and in who wrote them."},
    }]
    return replace(
        world, repository={"records": records}, analytic_premise_records={ANALYTIC: ANALYTIC_RECORD},
        frame={**world.frame, "display_name": "Fixture World", "time_window": {"start": 100, "end": 200}},
    )


def _run(reader, message="Historians generally agree the bishop's letters are forgeries. Why quote them?", on_sentence=None):
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=reader,
        stream_chunks=["We hold his letters and read them in our gatherings [[fix.witness.letters-uncertain]]."],
    )
    systems = []
    create = client.messages.create

    def capturing_create(**kwargs):
        system = kwargs.get("system")
        systems.append(system if isinstance(system, str) else "".join(block["text"] for block in system or []))
        return create(**kwargs)

    client.messages.create = capturing_create
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_premises(), participant_message=message, pressed={}, anachronistic_term_ids=set(),
        on_sentence=on_sentence,
    )
    return client, systems, result


# --- the catalogue ---


def test_the_catalogue_lists_a_speakable_analytic_record_beside_the_voiced_ones():
    entries = premise.catalogue_entries({}, {ANALYTIC: ANALYTIC_RECORD}, 200)
    assert entries == {ANALYTIC: STATEMENT}


@pytest.mark.parametrize("change, problem", [
    ({"held_against": []}, "nothing held against it"),
    ({"use_note": {"means": "Its authenticity, notwithstanding considerable historiographical controversy concerning interpolation, recensional development and provenance, remains conventionally presupposed."}}, "FK grade"),
    ({"use_note": {"means": "The bishop wrote the seven letters himself, and his church kept them in the fifth century."}}, "horizon breach"),
])
def test_an_analytic_record_whose_correction_cannot_be_spoken_is_left_out(change, problem):
    record = {**ANALYTIC_RECORD, **change}
    assert any(problem in p for p in premise.correction_problems(record, 200))
    assert premise.catalogue_entries({}, {ANALYTIC: record}, 200) == {}


def test_a_voiced_record_is_never_taken_for_an_analytic_one():
    assert not premise.is_analytic_premise({**ANALYTIC_RECORD, "voice": "voiced"})
    assert not premise.is_analytic_premise({**ANALYTIC_RECORD, "record_type": "doctrinal_witness"})


def test_the_package_loader_reads_analytic_premise_records_from_the_frozen_copy():
    text = (
        "---\nid: fix.contested.a\nrecord_type: contested_claim\nvoice: analytic\nuse_note:\n  means: A.\n---\nbody\n"
    )
    voiced = text.replace("fix.contested.a", "fix.contested.b").replace("analytic", "voiced")
    package = {
        "records/contested_claim/fix.contested.a.md": text.encode(),
        "records/contested_claim/fix.contested.b.md": voiced.encode(),
        "compiled/chunks/contested_claim/fix.contested.a.md": text.encode(),
    }
    assert list(analytic_premise_records(package)) == ["fix.contested.a"]


# --- the Facilitator's text ---


def test_the_correction_frames_the_records_own_sentence():
    event = facilitator_turns.premise_correction_turn(ANALYTIC_RECORD)
    assert event == {
        "kind": "threshold",
        "premise_record": ANALYTIC,
        "text": (
            "One thing first, from outside every tradition here. Your question treats one point as settled, and it "
            "is not: scholars still argue about it. The view we start from here is this: "
            f"{STATEMENT} Some scholars see it another way."
        ),
    }


def test_after_another_facilitator_text_the_correction_closes_it():
    first = {"kind": "threshold", "text": "That question is about modern scholarship.", "present_day_class": "modern_scholarship"}
    [merged] = facilitator_turns.with_premise_correction([first], ANALYTIC_RECORD)
    assert merged["present_day_class"] == "modern_scholarship"
    assert merged["premise_record"] == ANALYTIC
    assert merged["text"].startswith("That question is about modern scholarship. One more thing first. Your question")
    assert facilitator_turns.with_premise_correction([first], None) == [first]


def test_every_correction_frame_meets_the_reading_bar():
    for record_type in facilitator_turns.PREMISE_CORRECTION_TEXT:
        record = {**ANALYTIC_RECORD, "record_type": record_type}
        for opening in facilitator_turns.PREMISE_CORRECTION_OPENING:
            assert score_turn(facilitator_turns._premise_correction_text(record, opening)).passed


# --- every analytic record in the fleet ---


def _fleet_analytic_records():
    import yaml

    from engine.m1.loader import RECORDS_ROOT

    for path in sorted((RECORDS_ROOT / "worlds").glob("*.yaml")):
        key = path.stem
        if not (RECORDS_ROOT / key).is_dir():
            continue
        end = (yaml.safe_load(path.read_text()).get("time_window") or {}).get("end")
        records = load_world_records(key)
        for rid, record in sorted(records.items()):
            if premise.is_analytic_premise(record) and rid not in voiced_records(records):
                yield key, end, rid, record


def test_every_analytic_premise_record_in_the_fleet_can_be_spoken():
    problems = {rid: premise.correction_problems(record, end) for _, end, rid, record in _fleet_analytic_records()}
    assert problems
    assert {rid: p for rid, p in problems.items() if p} == {}


# --- the interview ---


def test_an_analytic_premise_is_corrected_by_the_facilitator_before_the_voice():
    sentences = []
    client, systems, result = _run(_reader(false_premise=FLAG), on_sentence=sentences.append)
    assert any(f"{ANALYTIC}: {STATEMENT}" in (s or "") for s in systems)
    assert result.gate["false_premise"] == FLAG
    assert result.facilitator_events == [facilitator_turns.premise_correction_turn(ANALYTIC_RECORD)]
    assert sentences == []
    system, messages = client.messages.captured_stream_calls[-1]
    sent = json.dumps(system) + json.dumps(messages)
    assert "takes this for granted: Nearly everyone agrees the bishop's letters are forgeries. It is not settled" in sent
    assert ANALYTIC not in sent
    assert STATEMENT not in sent


def test_a_voiced_premise_keeps_its_own_path_with_no_facilitator_text():
    _, _, result = _run(_reader(false_premise={"premise": FLAG["premise"], "record": VOICED}))
    assert result.gate["false_premise"]["record"] == VOICED
    assert result.facilitator_events == []


def test_no_flag_no_correction():
    _, _, result = _run(_reader())
    assert result.facilitator_events == []


def test_the_voice_line_for_an_analytic_premise_cites_nothing():
    directive = Directive(asks=[{"order": 1, "text": "Why quote them?"}], premise=FLAG["premise"], premise_record=ANALYTIC)
    text = _build_turn_directive(directive, premise_analytic=True)
    assert "It is not settled, so do not grant it" in text
    assert "[[" not in text.split("takes this for granted")[1]
    assert "takes this for granted" not in (_build_turn_directive(directive) or "")


# --- the table ---


def test_a_table_round_opens_with_the_correction_before_any_seat():
    reader_value = {"asks": [{"order": 1, "text": "Why quote them?"}], "out_of_scope": {"class": "none"}, "modern_terms": []}
    gate_run = _gate_run(action="voice_pass_through", reader_value=reader_value, gate_overrides={"false_premise": FLAG})
    opening = open_table_round(
        gate_run=gate_run, representative_names=NAMES, track_a_last=None, rounds_completed=0,
        anachronistic_term_ids=set(), analytic_premise_records={ANALYTIC: ANALYTIC_RECORD},
    )
    assert opening.voices_speak
    assert opening.facilitator_events == [facilitator_turns.premise_correction_turn(ANALYTIC_RECORD)]


def test_a_table_round_with_a_voiced_premise_opens_with_no_facilitator_text():
    gate_run = _gate_run(action="voice_pass_through", gate_overrides={"false_premise": {**FLAG, "record": VOICED}})
    opening = open_table_round(
        gate_run=gate_run, representative_names=NAMES, track_a_last=None, rounds_completed=0,
        anachronistic_term_ids=set(), analytic_premise_records={ANALYTIC: ANALYTIC_RECORD},
    )
    assert opening.facilitator_events == []
