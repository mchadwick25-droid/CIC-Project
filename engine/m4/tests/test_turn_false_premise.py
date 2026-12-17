import json
from dataclasses import replace

from engine.m4.tests.test_turn import FakeBedrockClient, _reader, _safety, _world
from engine.m4.turn import run_turn

GROUND = "fix.witness.letters-uncertain"
FLAG = {"premise": "The bishop did not write the letters that carry his name.", "record": GROUND}


def _premise_world():
    world = _world()
    records = world.repository["records"] + [{
        "id": GROUND, "record_type": "doctrinal_witness",
        "text": "The bishop's letters are uncertain in date and in who wrote them.",
        "use_note": {"means": "The bishop's letters are uncertain in date and in who wrote them."},
    }]
    return replace(
        world, repository={"records": records},
        frame={**world.frame, "display_name": "Fixture World", "time_window": {"start": 100, "end": 200}},
    )


def _run(reader, message="Everyone knows the bishop's letters are forgeries. Why do you quote them?"):
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=reader,
        stream_chunks=[f"We do not know for certain who wrote them [[{GROUND}]]."],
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
        world=_premise_world(), participant_message=message, pressed={}, anachronistic_term_ids=set(),
    )
    return client, systems, result


def test_the_reader_is_handed_the_worlds_own_statements():
    _, systems, _ = _run(_reader())
    assert any(f"{GROUND}: The bishop's letters are uncertain" in (s or "") for s in systems)


def test_a_grounded_premise_reaches_the_voice_with_its_record():
    client, _, result = _run(_reader(false_premise=FLAG))
    assert result.gate["false_premise"] == FLAG
    assert result.gate["false_premise_dropped"] is None
    assert result.gate["directive"]["premise"] == FLAG["premise"]
    assert result.gate["directive"]["premise_record"] == GROUND
    system, messages = client.messages.captured_stream_calls[-1]
    sent_system, sent_messages = json.dumps(system), json.dumps(messages)
    assert "takes this for granted: The bishop did not write the letters that carry his name." in sent_system
    assert f"[[{GROUND}]]" in sent_system
    assert GROUND in sent_messages


def test_an_ungrounded_premise_is_dropped_and_logged():
    client, _, result = _run(_reader(false_premise={**FLAG, "record": "fix.witness.invented"}))
    assert result.gate["false_premise"] is None
    assert result.gate["false_premise_dropped"]["reason"].startswith("ungrounded")
    assert result.gate["directive"]["premise"] is None
    assert "takes this for granted" not in json.dumps(client.messages.captured_stream_calls[-1])


def test_a_turn_with_no_flag_records_nothing_new():
    _, _, result = _run(_reader())
    assert "false_premise" not in result.gate
    assert result.gate["directive"]["premise"] is None


def test_the_reader_prompt_and_catalogue_ride_in_one_cached_block_and_the_message_does_not():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_chunks=[f"We do not know for certain who wrote them [[{GROUND}]]."],
    )
    calls = []
    create = client.messages.create

    def capturing_create(**kwargs):
        calls.append(kwargs)
        return create(**kwargs)

    client.messages.create = capturing_create
    message = "Everyone knows the bishop's letters are forgeries. Why do you quote them?"
    run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_premise_world(), participant_message=message, pressed={}, anachronistic_term_ids=set(),
    )
    reader = next(c for c in calls if c["tool_choice"]["name"] != "submit_safety_classification")
    system = reader["system"]
    assert isinstance(system, list) and len(system) == 1
    assert system[0]["cache_control"] == {"type": "ephemeral"}
    assert f"{GROUND}: The bishop's letters are uncertain" in system[0]["text"]
    assert message not in system[0]["text"]
    assert reader["messages"] == [{"role": "user", "content": message}]
    assert all("cache_control" not in m for m in reader["messages"])
