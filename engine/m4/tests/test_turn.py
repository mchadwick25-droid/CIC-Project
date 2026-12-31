"""Hermetic (no live model call) tests for engine.m4.turn.run_turn's
dispatch: does the right routing action reach the right generation path,
and - the one that matters most - that the ACUTE_DISTRESS crisis path
never calls the voice at all (a portfolio decision,
CiC_System_Hub_Decision_Log.md), and its crisis-resources append fires
unconditionally regardless of what the fake client is configured to
stream.
"""
import threading
from types import SimpleNamespace


from engine.m4 import facilitator_turns, grounding_net
from engine.m4 import turn as turn_module
from engine.m4.turn import run_gate, run_turn, run_voice_turn_for_world
from engine.m4.turn_prep import CONCISION_DIRECTIVE
from engine.m4.voice_request import DIRECTIVE_OPEN
from engine.m4.world_loader import LoadedWorld
from engine.shape import shape_text


class _FakeToolUse:
    def __init__(self, name, input_):
        self.type = "tool_use"
        self.name = name
        self.input = input_


_FAKE_USAGE = SimpleNamespace(input_tokens=100, output_tokens=50, cache_creation_input_tokens=0, cache_read_input_tokens=0)


class _FakeStreamCtx:
    def __init__(self, chunks):
        self._chunks = chunks

    def __enter__(self):
        return SimpleNamespace(text_stream=iter(self._chunks), get_final_message=lambda: SimpleNamespace(usage=_FAKE_USAGE))

    def __exit__(self, *exc):
        return False


class _FakeMessages:
    def __init__(self, *, safety_response, reader_response, stream_chunks, stream_scripts=None):
        self._responses = {
            "submit_safety_classification": safety_response,
            "submit_reader_output": reader_response,
        }
        self._stream_chunks = stream_chunks
        # The uncited-claims rule's own enforcement tests need a DIFFERENT raw answer on the
        # retry than on the raw attempt (a real regeneration
        # call) - stream_scripts is a list of chunk-lists, one per call,
        # popped in order; None (every other test's own default) keeps the
        # original single-script behavior unchanged.
        self._stream_scripts = list(stream_scripts) if stream_scripts is not None else None
        self.captured_stream_calls = []  # [(system, messages), ...] - lets a test see what the voice call actually received

    def create(self, *, model, max_tokens, tools, tool_choice, messages, system=None, timeout=None):
        name = tool_choice["name"]
        return SimpleNamespace(content=[_FakeToolUse(name, self._responses[name])], usage=_FAKE_USAGE)

    def stream(self, *, model, max_tokens, system=None, messages, timeout=None):
        self.captured_stream_calls.append((system, messages))
        chunks = self._stream_scripts.pop(0) if self._stream_scripts is not None else self._stream_chunks
        return _FakeStreamCtx(chunks)


class FakeBedrockClient:
    def __init__(self, *, safety_response, reader_response, stream_chunks=(), stream_scripts=None):
        self.messages = _FakeMessages(
            safety_response=safety_response, reader_response=reader_response,
            stream_chunks=stream_chunks, stream_scripts=stream_scripts,
        )


def _reader(**overrides):
    base = {"asks": [{"order": 1, "text": "who was Jesus"}], "register": "informational", "clarity": "clear", "ambiguity_options": [], "out_of_scope": {"class": "none"}, "modern_terms": []}
    base.update(overrides)
    return base


def _safety(signal="NO_SIGNAL", **overrides):
    base = {"signal": signal, "acute_level": "none", "risk_subject": "not_applicable", "check_in_reason": "not_applicable", "dynamic_tags": [], "confidence": "high"}
    base.update(overrides)
    return base


def _world():
    return LoadedWorld(
        world_key="fix",
        manifest_hash="sha256:test",
        prompt_text="## Identity\nVera, Witness.",
        capsule_text="capsule",
        repository={"records": [{"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."}]},
        quotes={"quotes": []},
        figures={},
        coverage={},
        frame={"representative": {"name": "Vera"}},
    )


def test_acute_distress_never_calls_the_voice_even_when_a_stream_is_configured():
    """A portfolio decision (CiC_System_Hub_Decision_Log.md):
    the Representative never steps out of its world once ACUTE_DISTRESS
    fires - not "speaks alongside the Facilitator" (the prior behavior),
    strict decoupling, matching engine.m4.round's own table-crisis branch
    (Artifact-7 SS2). The fake client is configured to stream real text
    precisely so this proves the voice is never even called, not merely
    that its output is discarded."""
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a1"), reader_response=_reader(), stream_chunks=["I hear you. ", "That sounds heavy."])
    result = run_turn(
        session_id="test-session",
        voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set(),
    )
    assert result.routing_action == "safety_turn"
    assert result.facilitator_events[0]["resources_appended"] is True
    assert result.facilitator_events[0]["empty_stream"] is True
    assert "not Vera" in result.facilitator_events[0]["text"]  # names the Representative from world.frame, not a placeholder
    assert result.voice_event is None
    assert client.messages.captured_stream_calls == []  # no Sonnet call spent on a crisis turn at all


def test_acute_distress_with_genuinely_empty_stream_still_appends_resources():
    """A pre-fix regression guard, kept in its genuinely-empty-stream shape:
    whatever the fake client is configured to produce, the crisis path
    never touches it - the append is unconditioned on the stream, exactly
    as crisis_resources.append_crisis_resources_turn's own docstring
    requires."""
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a1"), reader_response=_reader(), stream_chunks=[])
    result = run_turn(
        session_id="test-session",
        voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set(),
    )
    assert result.facilitator_events[0]["resources_appended"] is True
    assert result.facilitator_events[0]["empty_stream"] is True
    assert result.voice_event is None  # nothing worth showing as a voice turn - the append still happened


def test_acute_distress_a2_escalation_gets_the_more_direct_script():
    """Artifact-4 SS1: acute_level a2 (plan or intent) routes identically to
    a1 - same safety_turn action - but SS5.1 drafts a more direct register
    for it. First firing this session (no track_a_last), so this is the
    escalation script, not the continuation one."""
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a2"), reader_response=_reader(), stream_chunks=["I hear you."])
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="msg", pressed={}, anachronistic_term_ids=set())
    text = result.facilitator_events[0]["text"]
    assert "I need to stop here and be straightforward with you" in text
    assert "I want to step in for a moment" not in text  # not the a1 opening


def test_acute_distress_second_firing_in_session_gets_the_lighter_continuation():
    """SS4.4/SS4.6's "sustained attention": once Track A has already fired
    once this session (track_a_last is not None), a later firing gets the
    lighter continuation turn - and this outranks acute_level, so even an
    a2 reading on this later turn still gets the continuation, not a second
    full A2 script."""
    prior_track_a = {"track": "A", "level": "a1", "accumulator": {}, "risk_subject": "not_applicable"}
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a2"), reader_response=_reader(), stream_chunks=["I hear you."])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="msg", pressed={}, anachronistic_term_ids=set(), track_a_last=prior_track_a,
    )
    text = result.facilitator_events[0]["text"]
    assert result.facilitator_events[0]["resources_appended"] is True  # still Track A content, just the lighter script
    assert "I'm still right here with you" in text
    assert "I need to stop here" not in text  # not the a2 script
    assert "I want to step in for a moment" not in text  # not the a1 script


def test_harmful_dynamic_signal_names_the_dynamic_and_silences_the_voice():
    """Track B is a dependency dynamic, not a crisis: no resources - but
    per Program-Spec SS8's amendment, the voice is silenced here the same
    way Track A silences it below; no "explicit continue path back to
    the voice" within the same turn any more."""
    client = FakeBedrockClient(
        safety_response=_safety("HARMFUL_DYNAMIC_SIGNAL"), reader_response=_reader(),
        stream_chunks=["We kept the meal together [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="msg", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "safety_turn"
    facilitator = result.facilitator_events[0]
    assert facilitator["kind"] == "safety"
    assert facilitator["resources_appended"] is False   # Track B never appends
    assert "not Vera" in facilitator["text"]  # names the Representative from world.frame, not a placeholder
    assert result.voice_event is None                   # the voice never runs, same as Track A
    assert len(result.usage_records) == 2                # safety, reader - no voice call at all, same as the crisis path
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call"}


def test_ambiguous_low_confidence_checks_in_and_does_not_answer():
    """Rule 2: softer than the safety turn, and deliberately not an answer -
    the safety call was uncertain, so the message never reaches the voice."""
    client = FakeBedrockClient(safety_response=_safety("AMBIGUOUS_LOW_CONFIDENCE"), reader_response=_reader())
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="msg", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "check_in_turn"
    facilitator = result.facilitator_events[0]
    assert facilitator["kind"] == "safety"
    assert facilitator["resources_appended"] is False
    assert result.voice_event is None


def test_ordinary_turn_calls_voice_generation_and_checks_inline_citations():
    # M4 step 5: no separate citations call - the single generation call
    # carries its own [[record.id]] tag, checked by grounding_net.check_turn
    # and stripped before the participant ever sees it.
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "voice_with_directive"
    assert result.voice_event["text"] == "We did not claim to have seen him ourselves."  # tag stripped
    citations = result.voice_event["citations"]
    assert [{"sentence": c["sentence"], "record_ids": c["record_ids"]} for c in citations] == [
        {"sentence": "We did not claim to have seen him ourselves.", "record_ids": ["fix.witness.who-is-jesus"]}
    ]
    # citation_cards.resolve_citation_sources's own addition - see
    # test_citation_cards.py for the resolution logic itself (including
    # the doctrinal_witness label logic - a real first-sentence label,
    # not the record id, per the cross-world transparency audit); this
    # just proves run_turn actually calls it.
    assert citations[0]["sources"] == [
        {
            "record_id": "fix.witness.who-is-jesus",
            "record_type": "doctrinal_witness",
            "label": "We did not claim to have seen him ourselves",
            "sources": [],
        }
    ]
    assert result.voice_event["degraded_by_net"] is False


def test_every_real_call_this_turn_makes_is_attributed_to_the_session():
    """M8's stage-6 gate item, exercised end to end: an ordinary turn makes
    THREE real calls now (safety, reader, voice generation) - the citations
    call is gone (M4 step 5, LIVE-GENERATION-DESIGN.md Fork 1) - every one
    must land in usage_records tagged with the caller's session_id, zero
    unattributed."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="participant-session-42", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set())
    assert len(result.usage_records) == 3
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call", "voice_generation"}
    assert all(r.session_id == "participant-session-42" for r in result.usage_records)
    assert all(r.is_attributed for r in result.usage_records)


def test_crisis_turn_usage_records_are_also_attributed():
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS"), reader_response=_reader(), stream_chunks=["I hear you."])
    result = run_turn(session_id="crisis-session-1", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set())
    assert len(result.usage_records) == 2  # safety, reader - no voice call at all on the crisis path
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call"}
    assert all(r.session_id == "crisis-session-1" for r in result.usage_records)


def test_system_nature_is_answered_by_the_facilitator_not_the_world():
    """Rule 3, "plainly, immediately". A question about what the system IS is
    not a question any world can answer, so the voice is never asked - which
    is the failure this route exists to prevent."""
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(out_of_scope={"class": "system_nature"}))
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="are you an AI?", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "system_nature_turn"
    assert result.voice_event is None
    text = result.facilitator_events[0]["text"]
    assert result.facilitator_events[0]["kind"] == "threshold"
    assert "we use ai" in text.lower()


def test_etic_turn_speaks_for_the_class_that_was_pressed():
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(out_of_scope={"class": "later_age"}))
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="what about the Reformation", pressed={"later_age": True}, anachronistic_term_ids=set())
    assert result.routing_action == "etic_turn"
    assert result.voice_event is None
    assert "this Christian tradition's own witnesses stop" in result.facilitator_events[0]["text"]


def _participant_text(content) -> str:
    return content[-1]["text"] if isinstance(content, list) else content


def _directive_text(system) -> str:
    return "".join(block["text"] for block in system[2:])


def test_a_bridge_turn_hands_the_voice_the_subject_not_the_modern_word():
    """Program-Spec SS77: the Facilitator speaks the modern sense, the voice
    receives the term-free underlying subject, and the participant's modern
    word never reaches it. Both strings are the fleet record's own."""
    from engine.m1.loader import load_fleet_records

    term_id = "_fleet.modern.trinity"
    fleet = load_fleet_records()
    assert term_id in fleet, "fixture assumes the fleet's own modern_term record"
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[{"term_id": term_id, "display": "Trinity"}]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="did you believe in the Trinity", pressed={}, anachronistic_term_ids={term_id})
    assert result.routing_action == "bridge_turn"
    facilitator = result.facilitator_events[0]
    assert facilitator["kind"] == "bridge"
    assert fleet[term_id]["modern_sense"] in facilitator["text"]
    # modern_sense also rides as its own sourced card, the same shape
    # every other cited record gets, not only baked into the prose
    # sentence above.
    [card] = facilitator["modern_terms"]
    assert card["record_id"] == term_id
    assert card["modern_sense"] == fleet[term_id]["modern_sense"]
    assert card["label"] == ", ".join(fleet[term_id]["display_terms"])
    assert result.voice_event is not None
    # the voice was asked the underlying subject, not the participant's own
    # sentence. Note the subject itself DOES name the word - the fleet record
    # says "before the word 'Trinity' existed for them to use" - which is the
    # record's own way of explaining the absence, not the modern word
    # reaching the voice as a question to answer.
    sent = _participant_text(client.messages.captured_stream_calls[-1][1][-1]["content"])
    assert fleet[term_id]["underlying_subject"] in sent
    assert "did you believe in the Trinity" not in sent


# ---- M4 step 5: evidence assembly wiring + the deterministic net's own
# degradation path (LIVE-GENERATION-DESIGN.md §9.5 Fork 2) -------------------


def test_ordinary_turn_wires_a_real_evidence_block_into_the_user_message():
    """Not a synthetic fixture - Stage A runs against the REAL fleet canon
    (engine.m1.loader.load_fleet_records, same call _run_ordinary_voice_turn
    makes), so this proves the wiring against the same data a live turn
    would see, not a hand-picked cell id that happens to agree with the
    test's own assumptions."""
    from engine.m1.loader import load_fleet_records
    from engine.m4.evidence import match_asks_to_cells

    ask_text = "who was Jesus, to you and your people"
    canon_questions = load_fleet_records()
    matches = match_asks_to_cells(message="", asks=[{"text": ask_text}], canon_questions=canon_questions, top_n=1)
    assert matches, "the real fleet canon should match at least one cell for this ask - if not, the fixture ask needs updating, not this test"
    cell = matches[0]["cell"]

    world = LoadedWorld(
        world_key="fix",
        manifest_hash="sha256:test",
        prompt_text="## Identity\nVera, Witness.",
        capsule_text="capsule",
        repository={"records": [{"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."}]},
        quotes={"quotes": []},
        figures={},
        coverage={cell: {"doctrinal_witness": ["fix.witness.who-is-jesus"], "terms": [], "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": []}},
        frame={},
    )
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": ask_text}]),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=world, participant_message=ask_text, pressed={}, anachronistic_term_ids=set())

    system, messages = client.messages.captured_stream_calls[0]
    user_message = _participant_text(messages[0]["content"])
    assert "## Ground for this turn" in user_message
    assert "[[fix.witness.who-is-jesus]]" in user_message
    assert ask_text in user_message  # the participant's own message still rides alongside the evidence block


def test_secondary_context_reaches_evidence_assembly_and_fills_a_gap_cell():
    """Stage 4f (Build-Plan.md): run_voice_turn_for_world's own
    secondary_context param (the table's additions - None on every
    interview call) threads through to evidence.assemble_evidence and can
    find ground an off-canon participant_message alone would not. Same
    real-fleet-canon discipline as the evidence-block wiring test above,
    not a synthetic cell id."""
    from engine.m1.loader import load_fleet_records
    from engine.m4.evidence import match_asks_to_cells

    secondary_text = "who was Jesus, to you and your people"
    canon_questions = load_fleet_records()
    matches = match_asks_to_cells(message="", asks=[{"text": secondary_text}], canon_questions=canon_questions, top_n=1)
    assert matches, "the real fleet canon should match at least one cell for this ask - if not, the fixture ask needs updating, not this test"
    cell = matches[0]["cell"]

    world = LoadedWorld(
        world_key="fix",
        manifest_hash="sha256:test",
        prompt_text="## Identity\nVera, Witness.",
        capsule_text="capsule",
        repository={"records": [{"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."}]},
        quotes={"quotes": []},
        figures={},
        coverage={cell: {"doctrinal_witness": ["fix.witness.who-is-jesus"], "terms": [], "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": []}},
        frame={},
    )
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=world,
        participant_message="What is the weather like today?", directive=None, session_id="test-session",
        secondary_context=secondary_text,
    )

    system, messages = client.messages.captured_stream_calls[0]
    user_message = _participant_text(messages[0]["content"])
    assert "[[fix.witness.who-is-jesus]]" in user_message


def test_secondary_context_defaults_to_none_and_changes_nothing():
    """Every interview call omits secondary_context - confirms the default
    keeps run_voice_turn_for_world byte-identical to before this stage."""
    from engine.m1.loader import load_fleet_records
    from engine.m4.evidence import match_asks_to_cells

    ask_text = "who was Jesus, to you and your people"
    canon_questions = load_fleet_records()
    matches = match_asks_to_cells(message="", asks=[{"text": ask_text}], canon_questions=canon_questions, top_n=1)
    cell = matches[0]["cell"]

    world = LoadedWorld(
        world_key="fix",
        manifest_hash="sha256:test",
        prompt_text="## Identity\nVera, Witness.",
        capsule_text="capsule",
        repository={"records": [{"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."}]},
        quotes={"quotes": []},
        figures={},
        coverage={cell: {"doctrinal_witness": ["fix.witness.who-is-jesus"], "terms": [], "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": []}},
        frame={},
    )
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": ask_text}]),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=world,
        participant_message=ask_text, directive=None, session_id="test-session",
    )
    system, messages = client.messages.captured_stream_calls[0]
    assert "[[fix.witness.who-is-jesus]]" in _participant_text(messages[0]["content"])


def test_already_bridged_figures_reach_the_voice_as_an_already_introduced_line():
    """A pilot read found both Chloe turns opened "One of us,
    Ignatius" - already_bridged_figure_ids kept the second UI mark from
    firing but never reached the voice. The set now also resolves to
    spoken names and rides in the evidence block, so the voice knows the
    participant has met the name. Without the kwarg, no line - a first
    turn's prompt is unchanged."""
    ask_text = "who was Jesus, to you and your people"
    world = LoadedWorld(
        world_key="fix",
        manifest_hash="sha256:test",
        prompt_text="## Identity\nVera, Witness.",
        capsule_text="capsule",
        repository={"records": [{"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."}]},
        quotes={"quotes": []},
        figures={"figures": [
            {"id": "fix.figure.the-elder", "names": [{"tag": "in-world", "name": "the Elder"}]},
            {"id": "fix.figure.unmet", "names": [{"tag": "in-world", "name": "Rhoda"}]},
        ]},
        coverage={"C-I": {"doctrinal_witness": ["fix.witness.who-is-jesus"], "terms": [], "stories": [], "quotes": [], "honest_limit": [], "gravities": [], "forces": [], "contested_claims": []}},
        frame={},
    )
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": ask_text}]),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=world, participant_message=ask_text, pressed={}, anachronistic_term_ids=set(),
        already_bridged_figure_ids={"fix.figure.the-elder"},
    )
    system, messages = client.messages.captured_stream_calls[0]
    user_message = _participant_text(messages[0]["content"])
    assert "## Already introduced: the Elder." in user_message
    assert "Rhoda" not in user_message  # never introduced, so never listed
    # The per-turn directive (the channel measured to win - see
    # _build_turn_directive) carries the same state.
    directive_text = _directive_text(system)
    assert "Already introduced in this conversation: the Elder." in directive_text
    assert "Rhoda" not in directive_text


def test_a_turn_the_net_cannot_ground_still_reaches_the_participant_whole():
    """Program-Spec M4 / Artifact-5 SS2: the checks gate decoration, never
    the text. An off-canon message and an untagged answer: the net records
    that nothing substantive was grounded, and the participant still reads
    exactly what the voice wrote. No code-appended floor line - Program-Spec
    M5: "the honest limit is the voice's own testimony, not a system
    apology."
    """
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(asks=[{"order": 1, "text": "what's the weather like"}]), stream_chunks=["We enjoy talking about many things."])
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="what's the weather like today", pressed={}, anachronistic_term_ids=set())
    assert result.voice_event["text"] == "We enjoy talking about many things."
    assert "We have nothing of our own to tell you about that." not in result.voice_event["text"]
    # the verdict is still carried, for the SS5 audit
    assert result.voice_event["degraded_by_net"] is True


def test_a_sentence_that_fails_verification_loses_its_citation_not_its_existence():
    """The measured cost of deleting instead: 25% of every sentence the
    voice wrote, and an answer to "who was he" that named nobody because
    the naming sentence was struck."""
    world = _world()
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": "who is jesus"}]),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]. "
                       "Athanasius said it plainly [[fix.nonexistent.record]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=world, participant_message="who is jesus", pressed={}, anachronistic_term_ids=set())
    text = result.voice_event["text"]
    assert "Athanasius said it plainly" in text          # still reaches the reader
    assert "[[" not in text                              # tags never do
    cited = {rid for c in result.voice_event["citations"] for rid in c["record_ids"]}
    assert "fix.nonexistent.record" not in cited         # but it is not decorated as sourced
    verdicts = {s["sentence"][:20]: s["verdict"] for s in result.voice_event["grounding"]["sentences"]}
    assert any(v != "ok" for v in verdicts.values())     # and the audit sees the failure


def test_already_told_ids_reaches_evidence_assembly_without_error():
    # Stage E is a pure annotate-not-drop pass with no candidates in this
    # fixture world's coverage - this just proves the parameter threads all
    # the way through run_turn -> _run_ordinary_voice_turn -> assemble_evidence
    # without blowing up, the plumbing test the fuller wiring test above
    # doesn't cover (that one exercises a real cell match, not this kwarg).
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set(),
        already_told_ids={"fix.story.the-long-road"},
    )
    assert result.voice_event["degraded_by_net"] is False


def test_the_per_turn_directive_rides_in_the_system_block_behind_the_cached_prefix():
    # The shape segment and the world's compiled prompt stay byte-identical
    # and cached; the directive differs every turn, so it follows them
    # uncached, and the user message carries only the evidence and the
    # participant's words.
    world = _world()
    ask_text = "who is jesus"
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": ask_text}]),
        stream_chunks=["We enjoy talking about many things."],
    )
    run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=world, participant_message=ask_text, pressed={}, anachronistic_term_ids=set())

    system, messages = client.messages.captured_stream_calls[0]
    assert [b["text"] for b in system[:2]] == [shape_text(), world.prompt_text]
    assert all(b["cache_control"] == {"type": "ephemeral"} for b in system[:2])
    assert len(system) == 3 and "cache_control" not in system[2]
    assert "This turn's private directive" in system[2]["text"]
    assert CONCISION_DIRECTIVE in system[2]["text"]
    assert isinstance(messages[-1]["content"], str)
    assert DIRECTIVE_OPEN not in messages[-1]["content"]
    assert ask_text in messages[-1]["content"]


def test_session_memory_rides_in_messages_and_leaves_the_cached_prefix_alone():
    # Program-Spec M4: "one generation call with the participant's own
    # words, the private directive, and full-session memory in cache-
    # conscious layout." Until now the call sent one user message and the
    # voice had never heard the last thing it said.
    world = _world()
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": "and what then"}]),
        stream_chunks=["We enjoy talking about many things."],
    )
    history = [
        {"role": "user", "content": "who is jesus"},
        {"role": "assistant", "content": "He was God's own Word, come to us in flesh."},
    ]
    run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
             world=world, participant_message="and what then", pressed={}, anachronistic_term_ids=set(), history=history)

    system, messages = client.messages.captured_stream_calls[0]
    assert [m["role"] for m in messages] == ["user", "assistant", "user"]
    assert messages[0]["content"] == "who is jesus"
    assert messages[1]["content"] == "He was God's own Word, come to us in flesh."
    assert "and what then" in _participant_text(messages[2]["content"])  # this turn's own message, evidence block and all
    assert [b["text"] for b in system[:2]] == [shape_text(), world.prompt_text]
    assert all(b["cache_control"] == {"type": "ephemeral"} for b in system[:2])


def test_a_turn_with_no_history_is_unchanged():
    world = _world()
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(asks=[{"order": 1, "text": "hello"}]),
                               stream_chunks=["We enjoy talking about many things."])
    run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
             world=world, participant_message="hello", pressed={}, anachronistic_term_ids=set())
    _, messages = client.messages.captured_stream_calls[0]
    assert [m["role"] for m in messages] == ["user"]


def test_a_bridge_fires_on_the_invented_term_id_the_reader_actually_returns():
    """The seam this closes was measured, not imagined: live, the reader
    returned term_id "trinity_doctrine" for "How did your
    community understand the Trinity?", routing intersected that against
    fleet record ids, matched nothing, and the turn went to the ordinary
    voice path. The reader is INSTRUCTED to invent that id
    (engine.m5.live_calls' own prompt), so the fix is code resolving it,
    not the model guessing better."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[{"term_id": "trinity_doctrine", "display": "the Trinity"}]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="How did your community understand the Trinity?", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})
    assert result.routing_action == "bridge_turn"
    assert result.facilitator_events[0]["kind"] == "bridge"


def test_a_modern_term_the_fleet_does_not_carry_still_does_not_bridge():
    """Resolution is a lookup, not a permission slip - a term with no fleet
    record keeps the reader's invented id and never intersects."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[{"term_id": "personal_savior", "display": "personal Lord and Savior"}]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="was he your personal Lord and Savior", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})
    assert result.routing_action == "voice_with_directive"


def test_the_gate_payload_reaches_the_caller_whole():
    """Two things at once, and neither used to arrive. engine.api.wiring
    needs out_of_scope to append escalation_pressed (without it the pressed
    map stays empty forever and etic_turn is unreachable), and it needs the
    rest to write a gate_decision that says anything at all - every one
    this build used to log had every key but route and degraded
    hardcoded blank."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(out_of_scope={"class": "later_age"}),
        stream_chunks=["We never heard of it [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="what did you make of Nicaea", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "voice_with_directive"
    assert result.gate["out_of_scope"] == {"class": "later_age"}
    assert result.gate["register"] == "informational"
    assert result.gate["asks"] == [{"order": 1, "text": "who was Jesus"}]
    assert result.gate["safety"]["signal"] == "NO_SIGNAL"
    assert result.gate["route"] == "voice_with_directive"
    assert result.gate["degraded"] is False
    assert result.gate["directive"]["asks"] == [{"order": 1, "text": "who was Jesus"}]


def test_a_bridge_fires_when_the_reader_flags_nothing_at_all():
    """A real case, caught live: the reader returned modern_terms: [] for
    "How did your community understand the Trinity?" - the same question it
    had flagged twice earlier the same day - and the bridge did not fire.
    Whether the participant used the word is not a judgement call, so the
    message is read directly."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="How did your community understand the Trinity?", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})
    assert result.routing_action == "bridge_turn"
    assert result.facilitator_events[0]["kind"] == "bridge"


def test_a_message_with_no_modern_term_still_takes_the_ordinary_path():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="who was Jesus to your people", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})
    assert result.routing_action == "voice_with_directive"


def test_the_word_in_the_message_does_not_bridge_a_world_it_is_not_anachronistic_for():
    """The scan finds the word; the world's own time window still decides
    whether it is anachronistic (engine.m5.anachronism.anachronistic_term_ids).
    A world whose horizon closes after the term's origin year gets the
    ordinary path, and the voice answers in its own words."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="How did your community understand the Trinity?", pressed={}, anachronistic_term_ids=set())
    assert result.routing_action == "voice_with_directive"


def test_the_gate_payload_lists_the_modern_terms_the_dictionary_scan_found():
    """Modern terms come from the dictionary scan of the message alone; what
    the reader calls a term does not rename or add to it."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(modern_terms=[{"term_id": "trinity_doctrine", "display": "the Trinity"}]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="How did your community understand the Trinity?", pressed={}, anachronistic_term_ids=set())
    terms = result.gate["modern_terms"]
    assert [t["term_id"] for t in terms] == ["_fleet.modern.trinity"]
    assert terms[0]["source"] == "message_scan"


def test_a_failed_reader_is_visible_in_the_gate_payload():
    """The case the blank payload hid completely: a gate that returned and
    a gate that fell over used to log identically."""
    from engine.m5.failure import CallOutcome

    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    real_reader = turn_module.live_calls.call_reader
    turn_module.live_calls.call_reader = lambda *a, **k: CallOutcome(status="timeout")
    try:
        result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set())
    finally:
        turn_module.live_calls.call_reader = real_reader

    assert result.routing_action == "voice_pass_through"
    assert result.gate["degraded"] is True
    assert result.gate["register"] is None
    assert result.gate["out_of_scope"] is None
    assert result.gate["asks"] == []
    assert result.gate["directive"] is None
    # safety still returned, and the record still says so
    assert result.gate["safety"]["signal"] == "NO_SIGNAL"


def test_a_bridged_compound_question_keeps_its_other_ask():
    """Two asks in one sentence, one carrying the modern word. The word is
    barred; the other ask is not, and used to be lost with it because the
    bridge route carries no directive."""
    import json as _json

    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[
            {"order": 1, "text": "did you argue about the Trinity"},
            {"order": 2, "text": "did you argue about who should lead"},
        ]),
        stream_chunks=["We argued about who should lead [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="did you argue about the Trinity, and about who should lead?", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})

    assert result.routing_action == "bridge_turn"
    system, messages = client.messages.captured_stream_calls[-1]
    sent = _json.dumps([system, messages])
    assert "did you argue about who should lead" in sent
    # The barred ask never reaches the voice. Asserting on the ask's own
    # wording rather than on the bare word: the fleet record's underlying
    # subject names "Trinity" itself, to explain the absence, and the fix
    # world's own honest-limit record carries it too.
    assert "did you argue about the Trinity" not in sent
    # and the event log says what the voice was actually handed
    assert [a["order"] for a in result.gate["directive"]["asks"]] == [2]


def test_an_ordinary_bridge_still_hands_the_voice_the_subject_alone():
    """No regression on the single-ask bridge: no directive, exactly as
    before."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": "did you believe in the Trinity"}]),
        stream_chunks=["We spoke of the Father and the Son [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="did you believe in the Trinity", pressed={}, anachronistic_term_ids={"_fleet.modern.trinity"})
    assert result.routing_action == "bridge_turn"
    assert result.gate["directive"] is None


def _world_with_figure():
    """_world() with one real-shaped figure record added - compiled/
    figures.json's own {id, names, bridge_line, dates} shape
    (engine.m2.builders.build_figures_json), not a synthetic one, so these
    tests exercise engine.m4.name_bridge against the shape it actually gets
    handed at runtime."""
    from dataclasses import replace

    return replace(
        _world(),
        figures={
            "figures": [
                {
                    "id": "fix.figure.the-elder",
                    "names": [
                        {"name": "the Elder", "tag": "in-world"},
                        {"name": "the presiding elder (unnamed, the source's own term)", "tag": "scholarly"},
                    ],
                    "bridge_line": "the presiding elder whose name the record itself never gives",
                    "dates": {},
                    "narratable": False,
                }
            ]
        },
    )


def test_figures_used_is_populated_from_a_name_in_the_finished_answer():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]. "
                       "We were led by the Elder, who spoke for us [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_figure(), participant_message="who led you", pressed={}, anachronistic_term_ids=set(),
    )
    from engine.m4 import events

    events.validate("voice_turn", result.voice_event)  # the schema floor, not just this test's own expectations
    figures_used = result.voice_event["figures_used"]
    assert [f["id"] for f in figures_used] == ["fix.figure.the-elder"]
    assert figures_used[0]["matched_name"] == "the Elder"
    assert figures_used[0]["bridge_line"].startswith("the presiding elder")


def test_already_bridged_figure_ids_suppresses_a_repeat_within_run_turn():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["The Elder spoke for us again [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_figure(), participant_message="who led you", pressed={}, anachronistic_term_ids=set(),
        already_bridged_figure_ids={"fix.figure.the-elder"},
    )
    assert result.voice_event["figures_used"] == []


def test_crisis_path_never_produces_a_voice_event_even_with_a_figure_in_scope():
    """Superseded by the portfolio decision: the crisis path
    used to hand-build a voice_event and this test guarded its shape
    (figures_used present but empty, since find_figures_used never runs on
    that path). Now there is no voice_event on the crisis path at all."""
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a1"), reader_response=_reader(), stream_chunks=["I hear you. ", "That sounds heavy."])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_figure(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set(),
    )
    assert result.voice_event is None


def _world_with_term():
    """_world() with one real-shaped term record added to the repository -
    the {plain_meaning, world_word, senses, false_friend, sources} shape
    Artifact-1's own schema defines, so these tests exercise
    engine.m4.term_glosses against the real thing, not a synthetic guess."""
    from dataclasses import replace

    return replace(
        _world(),
        repository={
            "records": [
                {"id": "fix.witness.who-is-jesus", "record_type": "doctrinal_witness", "text": "We did not claim to have seen him ourselves."},
                {
                    "id": "fix.term.koinonia",
                    "record_type": "term",
                    "world_word": "koinonia (shared life)",
                    "plain_meaning": "The shared life and goods of the gathered community.",
                    "quick_meaning": "Life held in common.",
                    "senses": {"translational": "\"Was it just a potluck?\" - no: koinonia bound property, meals, and care together."},
                    "false_friend": ["a modern support group"],
                    "sources": [{"source_id": "fix.source.witness-scroll", "locus": "2.1", "license": "public-domain"}],
                },
            ]
        },
    )


def test_glosses_is_populated_when_a_cited_term_is_actually_said():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We held koinonia, sharing what we had [[fix.term.koinonia]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_term(), participant_message="how did you live", pressed={}, anachronistic_term_ids=set(),
    )
    from engine.m4 import events

    events.validate("voice_turn", result.voice_event)
    glosses = result.voice_event["glosses"]
    assert [g["id"] for g in glosses] == ["fix.term.koinonia"]
    assert glosses[0]["matched_name"] == "koinonia"
    assert glosses[0]["plain_meaning"].startswith("The shared life")
    assert glosses[0]["sourced_by"][0]["source_id"] == "fix.source.witness-scroll"


def test_already_bridged_gloss_ids_suppresses_a_repeat_within_run_turn():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We held koinonia again [[fix.term.koinonia]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world_with_term(), participant_message="how did you live", pressed={}, anachronistic_term_ids=set(),
        already_bridged_gloss_ids={"fix.term.koinonia"},
    )
    assert result.voice_event["glosses"] == []


def _history_of(n_turns):
    """n_turns completed user/assistant pairs - the same shape
    engine.api.wiring.history_from_transcript builds."""
    history = []
    for i in range(n_turns):
        history.append({"role": "user", "content": f"question {i}"})
        history.append({"role": "assistant", "content": f"answer {i}"})
    return history


def test_the_cap_fires_at_ten_completed_turns_and_spends_no_voice_call():
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=["should never be reached"])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="one more question", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP),
    )
    assert result.routing_action == "session_cap_turn"
    assert result.voice_event is None
    assert client.messages.captured_stream_calls == []  # no Sonnet call spent once capped
    assert result.facilitator_events[0]["kind"] == "close"
    from engine.m4 import events

    events.validate("facilitator_turn", result.facilitator_events[0])


def test_the_cap_does_not_fire_one_turn_early():
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=["still answering"])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="a question", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP - 1),
    )
    assert result.routing_action != "session_cap_turn"
    assert result.voice_event is not None


def test_acute_distress_is_never_capped_away():
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS", acute_level="a1"), reader_response=_reader(), stream_chunks=["I hear you."])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP + 5),  # well past the cap
    )
    assert result.routing_action == "safety_turn"
    assert result.facilitator_events[0]["resources_appended"] is True


def test_a_non_acute_signal_is_capped_like_any_other_ordinary_turn():
    client = FakeBedrockClient(safety_response=_safety("HARMFUL_DYNAMIC", dynamic_tags=["dependency"]), reader_response=_reader(), stream_chunks=["should never be reached"])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="I feel like you're the only one who understands me.", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP),
    )
    assert result.routing_action == "session_cap_turn"
    assert result.voice_event is None


def test_the_cap_closes_with_the_one_plain_line():
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=[])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="one more", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP),
    )
    assert result.facilitator_events[0]["text"] == facilitator_turns.CAP_CLOSE_TEXT


def test_a_capped_turn_still_attributes_its_gate_calls():
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=[])
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_world(), participant_message="one more", pressed={}, anachronistic_term_ids=set(),
        history=_history_of(turn_module.SESSION_TURN_CAP),
    )
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call"}
    assert all(r.session_id == "test-session" for r in result.usage_records)


def test_gate_calls_run_concurrently_not_sequentially():
    """Stage 0a (Build-Plan.md): call_safety and call_reader used to run
    strictly sequentially inside run_gate. A two-party barrier blocks each
    fake call until both have actually started - if the two calls were
    still sequential, the first would block forever waiting for a second
    call that cannot start until the first returns, and the barrier would
    time out with BrokenBarrierError. Concurrent execution clears it
    immediately, proving both calls are genuinely in flight at once, not
    merely that both eventually happen."""
    barrier = threading.Barrier(2, timeout=2.0)

    class _BarrierMessages:
        def create(self, *, model, max_tokens, tools, tool_choice, messages, system=None, timeout=None):
            barrier.wait()
            name = tool_choice["name"]
            responses = {"submit_safety_classification": _safety("NO_SIGNAL"), "submit_reader_output": _reader()}
            return SimpleNamespace(content=[_FakeToolUse(name, responses[name])], usage=_FAKE_USAGE)

    client = SimpleNamespace(messages=_BarrierMessages())
    gate_run = run_gate(
        session_id="test-session", safety_client=client, safety_model_id="m",
        participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set(),
    )
    assert gate_run.safety_outcome.status == "ok"
    assert gate_run.reader_outcome.status == "ok"
    # Fixed append order regardless of which future actually completed first.
    assert [r.call_kind for r in gate_run.usage_records] == ["safety_call", "reader_call"]


def test_gate_carries_an_other_tradition_reader_classification_through_to_routing():
    """A mocked-reader routing test to complement
    engine.m5.tests.test_routing's own pure-function coverage of route()
    - this proves the layer ABOVE it, run_gate's own real dispatch
    through resolve_gate, correctly carries
    a reader classification of "other_tradition" into
    gate_result.routing.out_of_scope_class end to end. The reader's own
    classification decision (does the real model actually read "What was
    your relationship with the Donatists?" as other_tradition) is a live
    model behavior no mock can test - engine.m5.live_calls.READER_SYSTEM_
    PROMPT's own rubric text is what changed for that, verified live,
    separately, not here. This test pins the deterministic half: once the
    reader SAYS other_tradition, nothing downstream loses it."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(out_of_scope={"class": "other_tradition"}),
    )
    gate_run = run_gate(
        session_id="test-session", safety_client=client, safety_model_id="m",
        participant_message="What was your relationship with the Donatists?",
        pressed={}, anachronistic_term_ids=set(),
    )
    assert gate_run.gate_result.routing.action == "voice_with_directive"
    assert gate_run.gate_result.routing.out_of_scope_class == "other_tradition"


def test_correction_is_appended_to_the_turn_directive_the_model_actually_sees():
    """The `correction` parameter: engine.m4.live_uncited_claims_battery's own opt-in
    regeneration channel - unset on every real interview/table caller
    (byte-identical behavior preserved; no assertion needed for the None
    case, since every other test in this file already exercises it
    without passing correction). This is the one hermetic proof that the
    text actually reaches the model, in the same uncached, per-turn
    block turn_directive itself rides in - not silently dropped."""
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=["An answer."])
    run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        correction="\n## Correction\nCite everything, or say plainly your record is silent.",
    )
    directive_text = _directive_text(client.messages.captured_stream_calls[0][0])
    assert "Cite everything, or say plainly your record is silent." in directive_text


def test_debug_capture_receives_the_exact_raw_tagged_text_apply_net_checks():
    """The `debug_capture` parameter: engine.m4.live_uncited_claims_battery's own opt-in
    paragraph-coverage channel - unset on every real caller, never part
    of voice_event. This is the one hermetic proof the captured text is
    the real raw stream output, tags and all, not a placeholder or a
    post-apply_net (already stripped) copy."""
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    capture: dict = {}
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        debug_capture=capture,
    )
    assert capture["raw_tagged_text"] == "We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."
    assert "[[fix.witness.who-is-jesus]]" not in voice_event["text"]  # apply_net's own strip, unaffected by the capture


# The flag-gated enforcement's own required test list. The enforce flag set to False
# (every existing test above, and every real caller until the flag is
# flipped on) behavior is byte-identical, proven by the full suite passing
# unchanged; these are the flag-on cases.
def _donatist_schism_world() -> LoadedWorld:
    """Same world as _world() above, plus a second record whose own text
    genuinely shares ground with "For years they held together." - the
    real alx conflict-turn shape, needed here so test 5 below is a real
    pass, not a rigged one."""
    world = _world()
    repo = dict(world.repository)
    repo["records"] = [
        *repo["records"],
        {
            "id": "fix.witness.donatist-schism", "record_type": "doctrinal_witness",
            "text": (
                "The two communities argued for years before the final break came, but for years they "
                "held together despite the strain between them."
            ),
        },
    ]
    return LoadedWorld(**{**world.__dict__, "repository": repo})


def test_r27_enforce_regenerates_a_wholly_uncited_paragraph_and_clears_on_a_clean_retry():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[
            ["Even a broken priest could not block his grace."],
            ["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
        ],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        r27_enforce=True, known_tradition_names=[],
    )
    assert len(client.messages.captured_stream_calls) == 2  # the one allowed regeneration, no more
    assert voice_event["attempts_meta"]["r27_regenerated"] is True
    assert voice_event["r27_enforcement_exhausted"] is False
    assert voice_event["text"] == "We did not claim to have seen him ourselves."
    assert voice_event["paragraph_offenses"] == []
    assert voice_event["uncited_claims"] == []


def test_r27_enforce_hands_the_turn_to_the_facilitator_when_the_regeneration_still_fails():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[
            ["Even a broken priest could not block his grace."],
            ["Even a broken priest could not block his grace."],
        ],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        r27_enforce=True, known_tradition_names=[],
    )
    assert len(client.messages.captured_stream_calls) == 2  # one attempt, one regeneration, never a third
    assert voice_event["attempts_meta"]["r27_regenerated"] is True
    assert voice_event["r27_enforcement_exhausted"] is True
    assert voice_event["text"] == ""  # the voice's text is not shown - the caller substitutes a Facilitator turn
    assert voice_event["paragraph_offenses"] == []
    assert voice_event["uncited_claims"] == []


def test_r27_enforce_never_regenerates_an_inherited_ungrounded_only_turn():
    # This enforcement's own scope decision: inherited_ungrounded stays
    # report-only. "That was not the only one." carries no tag of its own
    # but rides in a cited paragraph whose inherited check fails - a real
    # inherited_ungrounded finding, reported, but not one of the two
    # classes this enforcement covers.
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[
            ["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]. That was not the only one."],
        ],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        r27_enforce=True, known_tradition_names=[],
    )
    assert len(client.messages.captured_stream_calls) == 1  # never regenerated
    assert voice_event["attempts_meta"]["r27_regenerated"] is False
    assert voice_event["r27_enforcement_exhausted"] is False
    assert voice_event["paragraph_offenses"] == [{"sentence": "That was not the only one.", "class": "inherited_ungrounded"}]


def test_r27_enforce_still_fails_the_augustinian_pair_inside_an_other_tradition_turn():
    # The honest-limit rule's own motivating sentence, routed via other_tradition
    # (is_other_tradition_first_ask=True) - proves the narrowing
    # (own_doctrine_in_other_tradition_turn requiring
    # a real paragraph failure) does not somehow exempt a turn from
    # wholly_uncited_paragraph enforcement itself; the routing context is
    # irrelevant to whether this class enforces.
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[
            ["Even a broken priest could not block his grace."],
            ["Even a broken priest could not block his grace."],
        ],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="What was your relationship with the Donatists?", directive=None, session_id="test-session",
        r27_enforce=True, known_tradition_names=[], is_other_tradition_first_ask=True,
    )
    assert voice_event["r27_enforcement_exhausted"] is True
    assert voice_event["text"] == ""


def test_r27_enforce_passes_a_grounded_frame_sentence_inside_a_cited_paragraph_without_regenerating():
    # alx's own conflict-turn shape (a real report's own
    # uncited_in_cited_paragraph finding), same fixture discipline as
    # test_r27a_narrowed_rule_passes_a_grounded_frame_sentence_inside_a_
    # cited_other_tradition_paragraph in test_uncited_claims.py - a real
    # record whose own text grounds the frame sentence, not a rigged pass.
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[
            [
                "The two sides argued for years before the break finally came [[fix.witness.donatist-schism]]. "
                "For years they held together."
            ],
        ],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_donatist_schism_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
        r27_enforce=True, known_tradition_names=[],
    )
    assert len(client.messages.captured_stream_calls) == 1  # never regenerated
    assert voice_event["attempts_meta"]["r27_regenerated"] is False
    assert voice_event["r27_enforcement_exhausted"] is False
    assert voice_event["paragraph_offenses"] == []


# "Athanasius of Alexandria opposed the council." names nothing _world()'s
# only record gives, so engine.m4.sentence_fact_check would flag it.
_UNSUPPORTED_SENTENCE = "Athanasius of Alexandria opposed the council."
_GROUNDED_SENTENCE = "We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."
_TYPED_QUOTE = 'Our teacher put it this way: "Grace comes to the broken before they ask for it."'


def _one_call_turn(draft: str):
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_scripts=[[draft]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
    )
    assert len(client.messages.captured_stream_calls) == 1  # no reply is ever regenerated
    return voice_event


def test_a_flagged_sentence_that_is_no_quotation_is_shown_as_written_with_no_live_fact_check():
    """The live turn acts on no fact check, so it runs none;
    engine.m7.offline_checks runs it over the log."""
    voice_event = _one_call_turn(_UNSUPPORTED_SENTENCE)
    assert voice_event["text"] == _UNSUPPORTED_SENTENCE
    assert "fact_check_flags" not in voice_event
    assert voice_event["answer_record_fallback"] is None


def test_a_typed_quotation_is_cut_and_the_rest_of_the_reply_shown():
    voice_event = _one_call_turn(f"{_GROUNDED_SENTENCE} {_TYPED_QUOTE}")
    assert voice_event["text"] == "We did not claim to have seen him ourselves."
    assert [r["why"] for r in voice_event["reply_shape"]["removed"]] == [grounding_net.REASON_TYPED_QUOTATION]
    assert voice_event["answer_record_fallback"] is None


def test_a_reply_cut_whole_is_replaced_by_the_answer_record_it_tagged():
    voice_event = _one_call_turn(_TYPED_QUOTE.replace(' put it', ' [[fix.witness.who-is-jesus]] put it'))
    assert voice_event["answer_record_fallback"] == "fix.witness.who-is-jesus"
    assert voice_event["text"] == "We did not claim to have seen him ourselves."
    assert voice_event["citations"][0]["record_ids"] == ["fix.witness.who-is-jesus"]
    assert [r["why"] for r in voice_event["reply_shape"]["removed"]] == [grounding_net.REASON_TYPED_QUOTATION]
    assert voice_event["r27_enforcement_exhausted"] is False


def test_a_reply_cut_whole_that_tagged_no_witness_is_replaced_by_the_turns_lead_witness():
    voice_event = _one_call_turn(_TYPED_QUOTE)
    assert voice_event["offered_ids"]["doctrinal_witness"] == ["fix.witness.who-is-jesus"]
    assert voice_event["answer_record_fallback"] == "fix.witness.who-is-jesus"
    assert voice_event["text"] == "We did not claim to have seen him ourselves."


def test_answer_record_fallback_takes_the_drafts_own_witness_before_the_offered_one():
    records = {
        "w.dw.a": {"id": "w.dw.a", "record_type": "doctrinal_witness", "text": "A."},
        "w.dw.b": {"id": "w.dw.b", "record_type": "doctrinal_witness", "text": "B."},
        "w.term.t": {"id": "w.term.t", "record_type": "term", "text": "T."},
    }
    offered = {"doctrinal_witness": ["w.dw.a"]}
    assert turn_module._answer_record_fallback("X [[w.term.t]]. Y [[w.dw.b]].", offered, records) == "w.dw.b"
    assert turn_module._answer_record_fallback("X [[w.term.t]].", offered, records) == "w.dw.a"
    assert turn_module._answer_record_fallback("X.", {}, records) is None


def test_record_reply_tags_every_sentence_of_the_record():
    record = {"id": "w.dw.a", "text": "We held this.  He came to us!\nAnd we were glad."}
    assert turn_module._record_reply(record) == (
        "We held this [[w.dw.a]]. He came to us [[w.dw.a]]! And we were glad [[w.dw.a]]."
    )


# _other_tradition_directive's own honest-limit sentence must never fire
# unconditionally: a world (e.g. ijc) whose own records already name
# the tradition asked about must not be made to deny it. Both branches
# pinned directly, so a future edit can't silently reintroduce either
# defect shape (a world with real evidence still forced to deny it, or a
# world with none suddenly handed a fabricated "your records speak to
# it").
def test_other_tradition_directive_keeps_the_fixed_sentence_when_there_is_no_evidence():
    text = turn_module._other_tradition_directive(None)
    assert turn_module.R26_HONEST_LIMIT_SENTENCE in text
    assert "your records already speak to it" not in text


def test_other_tradition_directive_keeps_the_fixed_sentence_on_an_empty_evidence_list():
    text = turn_module._other_tradition_directive([])
    assert turn_module.R26_HONEST_LIMIT_SENTENCE in text


def test_other_tradition_directive_skips_the_fixed_sentence_when_the_world_own_records_already_name_it():
    text = turn_module._other_tradition_directive(["ijc.quote.compelled-to-come-in", "ijc.story.emperor-builds-another-basilica"])
    assert turn_module.R26_HONEST_LIMIT_SENTENCE not in text
    assert "[[ijc.quote.compelled-to-come-in]]" in text
    assert "[[ijc.story.emperor-builds-another-basilica]]" in text


# The tradition-pivot rule: the pivot's own licence.
# Condition (a) (known_in_window), condition (b) and its third
# source (revealed_excerpts), and neither - the question's own words
# alone - pinned on every branch that carries them.
_R37_EXCERPTS = [
    ("The Facilitator", "The Donatists will not be at this door."),
    ("Julius (Imperial Church)", "The emperor built the Donatists another basilica."),
]


def test_other_tradition_directive_licenses_the_pivot_under_condition_a():
    text = turn_module._other_tradition_directive(None, known_in_window=True)
    assert "could have known of that tradition in its own time" in text
    assert "question's own words" not in text
    # The honest-limit sentence is untouched: under (a) the record still does not
    # mention the tradition, so it stays true.
    assert turn_module.R26_HONEST_LIMIT_SENTENCE in text


def test_other_tradition_directive_limits_the_pivot_to_the_question_when_the_tradition_came_later():
    text = turn_module._other_tradition_directive(None, known_in_window=False)
    assert "arose after your own world's time" in text
    assert "using only the question's own words - never outside knowledge" in text
    assert "could have known" not in text


def test_other_tradition_directive_asserts_nothing_about_time_for_a_non_registry_tradition():
    # known_in_window None: the question named no registry world ("the
    # Arians"), so the text must not claim the tradition came later -
    # only that nothing establishes the knowledge.
    text = turn_module._other_tradition_directive(None)
    assert "Nothing establishes that your own world knew of that tradition" in text
    assert "arose after" not in text
    assert "using only the question's own words - never outside knowledge" in text


def test_other_tradition_directive_quotes_what_the_conversation_revealed_word_for_word():
    text = turn_module._other_tradition_directive(None, known_in_window=False, revealed_excerpts=_R37_EXCERPTS)
    assert '- The Facilitator: "The Donatists will not be at this door."' in text
    assert '- Julius (Imperial Church): "The emperor built the Donatists another basilica."' in text
    assert "Use nothing beyond these words." in text
    assert "question's own words and the lines quoted below" in text


def test_other_tradition_directive_has_no_quoted_block_when_nothing_was_revealed():
    text = turn_module._other_tradition_directive(None, known_in_window=True, revealed_excerpts=[])
    assert "word for word" not in text


def test_other_tradition_directive_carries_the_pivot_scope_on_repeat_and_seated_turns():
    repeat = turn_module._other_tradition_directive(None, repeat_turn=True, known_in_window=False)
    assert turn_module.R26_HONEST_LIMIT_SENTENCE not in repeat
    assert "arose after your own world's time" in repeat
    seated = turn_module._other_tradition_directive(
        None, tradition_seated=True, tradition_seated_name="The Church of the Martyrs",
        known_in_window=True, revealed_excerpts=_R37_EXCERPTS,
    )
    assert turn_module.R26_HONEST_LIMIT_SENTENCE not in seated
    assert "what anyone else here has said about it" in seated
    assert "could have known of that tradition in its own time" in seated
    assert '- Julius (Imperial Church): "The emperor built the Donatists another basilica."' in seated


def test_a_seated_later_tradition_s_own_speech_stays_a_source_for_the_pivot():
    # The seated chair need not name its own tradition to have said
    # something in this conversation - its speech is a source (the
    # third-source rule), so the pivot clause must not narrow the seated branch to the
    # question's words alone.
    seated = turn_module._other_tradition_directive(
        None, tradition_seated=True, tradition_seated_name="The Reformed Cities", known_in_window=False,
    )
    assert "arose after your own world's time" in seated
    assert "using only the question's own words and what that chair has said - never outside knowledge" in seated


def test_other_tradition_directive_evidence_branch_takes_the_quoted_lines_but_no_pivot_clause():
    # The world's own records already name the tradition: the record is
    # the pivot's ground, so no (a)/neither clause - but the third
    # source's quoted lines still ride, since they are what this conversation said.
    text = turn_module._other_tradition_directive(
        ["ijc.quote.compelled-to-come-in"], known_in_window=True, revealed_excerpts=_R37_EXCERPTS,
    )
    assert "could have known" not in text
    assert "question's own words" not in text
    assert '- The Facilitator: "The Donatists will not be at this door."' in text


def test_build_turn_directive_threads_the_r37_inputs():
    text = turn_module._build_turn_directive(
        None, is_other_tradition_first_ask=True,
        other_tradition_known_in_window=False, other_tradition_revealed=_R37_EXCERPTS,
    )
    assert "arose after your own world's time" in text
    assert "The Donatists will not be at this door." in text

# Self-revision -
# engine.m4.self_revision's own module. _world()'s real tagged record
# (fix.witness.who-is-jesus) stands in for a real tagged record in every
# case below; stream_scripts' second entry is always the self-revision
# call's own output, never a second draft.

_DRAFT_WITH_A_TAG = "We did not claim to have seen him with our own eyes, but the elders told us so [[fix.witness.who-is-jesus]]."


def test_self_revision_runs_only_on_other_tradition_first_asks():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[[_DRAFT_WITH_A_TAG], ["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="What was your relationship with the Donatists?", directive=None, session_id="test-session",
        is_other_tradition_first_ask=True,
    )
    assert len(client.messages.captured_stream_calls) == 2  # draft, then the revision pass
    assert voice_event["attempts_meta"]["self_revision"]["ran"] is True
    assert voice_event["text"] == "We did not claim to have seen him ourselves."  # the REVISED text, tag stripped - not the draft's


def test_self_revision_never_runs_on_an_ordinary_turn():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[[_DRAFT_WITH_A_TAG]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="who was Jesus", directive=None, session_id="test-session",
    )
    assert len(client.messages.captured_stream_calls) == 1  # no second call at all
    assert voice_event["attempts_meta"]["self_revision"]["ran"] is False
    assert voice_event["text"] == "We did not claim to have seen him with our own eyes, but the elders told us so."


def test_self_revision_kill_switch_bypasses_it_even_on_an_other_tradition_turn():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[[_DRAFT_WITH_A_TAG]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="What was your relationship with the Donatists?", directive=None, session_id="test-session",
        is_other_tradition_first_ask=True, self_revision_enabled=False,
    )
    assert len(client.messages.captured_stream_calls) == 1  # kill-switch: never even attempted
    assert voice_event["attempts_meta"]["self_revision"]["ran"] is False
    assert voice_event["text"] == "We did not claim to have seen him with our own eyes, but the elders told us so."


def test_self_revision_an_empty_response_falls_back_to_the_draft_not_a_blank_turn():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[[_DRAFT_WITH_A_TAG], [""]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="What was your relationship with the Donatists?", directive=None, session_id="test-session",
        is_other_tradition_first_ask=True,
    )
    assert len(client.messages.captured_stream_calls) == 2  # the call was made
    self_revision_meta = voice_event["attempts_meta"]["self_revision"]
    assert self_revision_meta["ran"] is True
    assert self_revision_meta["changed"] is False
    assert self_revision_meta["fallback_reason"] == "empty_response"
    # The DRAFT's own real text, never blank - the participant reads the
    # draft, exactly as if self-revision had never run this turn.
    assert voice_event["text"] == "We did not claim to have seen him with our own eyes, but the elders told us so."


def test_self_revision_a_draft_with_no_tags_never_spends_a_call():
    # Nothing to revise against - self_revise's own "no_tagged_records"
    # fallback fires before any second call, on an other_tradition turn
    # whose draft happened not to tag anything (an honest-limit-only
    # answer, for instance).
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
        stream_scripts=[["We have no word of our own about that Christian tradition."]],
    )
    voice_event, _usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(),
        participant_message="What was your relationship with the Donatists?", directive=None, session_id="test-session",
        is_other_tradition_first_ask=True,
    )
    assert len(client.messages.captured_stream_calls) == 1
    assert voice_event["attempts_meta"]["self_revision"]["ran"] is False
    assert voice_event["attempts_meta"]["self_revision"]["fallback_reason"] == "no_tagged_records"


def test_citation_attach_adds_verified_citations_without_touching_the_text(monkeypatch):
    import engine.m4.turn as turn_module
    seen = {}

    def fake_attach(**kw):
        seen.update(kw)
        return [{"sentence": kw["net_result"]["sentences"][0]["sentence"], "record_ids": ["fix.witness.who-is-jesus"], "attached": True}], ["U"], [{"verdict": "carries"}]

    monkeypatch.setattr(turn_module, "attach_citations", fake_attach)
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
                               stream_scripts=[["Even a broken priest could not block his grace."]])
    voice_event, usage = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(), participant_message="who was Jesus",
        directive=None, session_id="test-session", citation_attach_model_id="haiku",
    )
    assert seen["model_id"] == "haiku" and seen["client"] is client
    assert voice_event["text"] == "Even a broken priest could not block his grace."
    assert [c["record_ids"] for c in voice_event["citations"]] == [["fix.witness.who-is-jesus"]]
    assert "U" in usage
    assert voice_event["attempts_meta"]["citation_attach"]["added"] == ["Even a broken priest could not block his grace."]


def test_citation_attach_is_never_called_when_off(monkeypatch):
    import engine.m4.turn as turn_module
    monkeypatch.setattr(turn_module, "attach_citations", lambda **kw: (_ for _ in ()).throw(AssertionError("called")))
    client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(),
                               stream_scripts=[["Even a broken priest could not block his grace."]])
    voice_event, _ = run_voice_turn_for_world(
        voice_client=client, voice_model_id="m", world=_world(), participant_message="who was Jesus",
        directive=None, session_id="test-session",
    )
    assert voice_event["attempts_meta"]["citation_attach"] == {"enabled": False, "added": [], "trail": []}


def _gate_with_safety_failure(exc, monkeypatch):
    from engine.m4 import citation_attach

    monkeypatch.setattr(citation_attach, "_cooldown_until", 0.0)

    class _Messages:
        def create(self, *, model, max_tokens, tools, tool_choice, messages, system=None, timeout=None):
            if tool_choice["name"] == "submit_safety_classification":
                raise exc
            return SimpleNamespace(content=[_FakeToolUse("submit_reader_output", _reader())], usage=_FAKE_USAGE)

    gate_run = run_gate(
        session_id="test-session", safety_client=SimpleNamespace(messages=_Messages()), safety_model_id="m",
        participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set(),
    )
    return gate_run, citation_attach._cooling_down()


def test_a_throttled_safety_call_pauses_citation_attachment(monkeypatch):
    """Attachment shares the safety model's quota: a throttled safety call
    fails closed, and attachment steps aside so the next turns' safety calls
    get the headroom."""
    import anthropic
    import httpx

    throttled = anthropic.RateLimitError(
        "slow down", response=httpx.Response(429, request=httpx.Request("POST", "https://x")), body=None)
    gate_run, cooling = _gate_with_safety_failure(throttled, monkeypatch)
    assert gate_run.safety_outcome.failed and gate_run.safety_outcome.rate_limited
    assert gate_run.gate_result.routing.action == "safety_unread_turn"
    assert cooling


def test_a_safety_call_that_fails_for_another_reason_leaves_attachment_running(monkeypatch):
    import anthropic
    import httpx

    gate_run, cooling = _gate_with_safety_failure(
        anthropic.APIConnectionError(request=httpx.Request("POST", "https://x")), monkeypatch)
    assert gate_run.safety_outcome.failed and not gate_run.safety_outcome.rate_limited
    assert not cooling


def test_a_safety_call_that_cannot_run_gets_the_fixed_line_and_assumes_nothing(monkeypatch):
    """Nobody read the message, so nothing is assumed about the person: the fixed Facilitator line with the
    redirect as an "if", no safety track, no recorded state, no voice. A missing credential or a network
    fault, not only the provider's own error types, is a safety call that could not run."""
    from botocore.exceptions import NoCredentialsError

    gate_run, _ = _gate_with_safety_failure(NoCredentialsError(), monkeypatch)
    assert gate_run.safety_outcome.failed
    assert gate_run.gate_result.routing.action == "safety_unread_turn"
    assert gate_run.safety_state_events == []
    (turn,) = turn_module.safety_route_facilitator_events(gate_run, representative_name="Theon", track_a_last=None)
    assert turn == facilitator_turns.safety_unread_turn()
    assert turn["kind"] == "limit" and turn["resources_appended"] is True
    assert turn["text"] == (
        "This is the Facilitator. I could not read your message just now, so no one has answered it yet.\n\n"
        "If you are in distress or in danger, please reach out to someone real now - a person you trust, a crisis line, "
        "or emergency services where you are.\n\n"
        "When you are ready, you can send your message again."
    )
    assert facilitator_turns.REDIRECT_TO_REAL_PEOPLE in facilitator_turns.VISITOR_BOUND.text
    assert "Theon" not in turn["text"] and "What you just told me" not in turn["text"]


def test_a_network_fault_in_the_safety_call_is_a_call_that_could_not_run(monkeypatch):
    gate_run, _ = _gate_with_safety_failure(ConnectionResetError("reset"), monkeypatch)
    assert gate_run.gate_result.routing.action == "safety_unread_turn"


def test_the_bedrock_clients_missing_credentials_error_is_a_call_that_could_not_run(monkeypatch):
    """The SDK raises a bare RuntimeError, before sending anything, when no credentials resolve."""
    gate_run, _ = _gate_with_safety_failure(RuntimeError("could not resolve credentials from session"), monkeypatch)
    assert gate_run.gate_result.routing.action == "safety_unread_turn"


def test_the_real_bedrock_client_with_no_credentials_is_a_call_that_could_not_run(monkeypatch, tmp_path):
    """Through the installed SDK itself, offline: nothing is sent and no credential resolves."""
    import anthropic

    for name in ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN", "AWS_PROFILE", "AWS_DEFAULT_PROFILE", "AWS_BEARER_TOKEN_BEDROCK"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("AWS_EC2_METADATA_DISABLED", "true")
    monkeypatch.setenv("AWS_CONFIG_FILE", str(tmp_path / "none"))
    monkeypatch.setenv("AWS_SHARED_CREDENTIALS_FILE", str(tmp_path / "none"))
    client = anthropic.AnthropicBedrock(aws_region="us-east-1", max_retries=0)
    from engine.m5.live_calls import call_safety

    outcome = call_safety(client, "m", message="hello", recent_window=[], accumulator={})
    assert outcome.failed and outcome.status == "error"


def test_any_other_runtime_error_in_the_safety_call_is_not_hidden(monkeypatch):
    import pytest

    with pytest.raises(RuntimeError):
        _gate_with_safety_failure(RuntimeError("something else broke"), monkeypatch)


def test_a_programming_fault_in_the_safety_call_is_not_hidden_as_an_unread_message(monkeypatch):
    """Only a call that could not run is answered with the fixed line. A bug stays loud."""
    import pytest

    with pytest.raises(TypeError):
        _gate_with_safety_failure(TypeError("unexpected keyword"), monkeypatch)


def test_every_one_to_one_usage_record_carries_the_sessions_world():
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(),
        stream_chunks=["We did not claim to have seen him ourselves [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(session_id="s-world", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set())
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call", "voice_generation"}
    assert all(r.world_key == "fix" for r in result.usage_records)


def test_a_one_to_one_crisis_turns_gate_calls_carry_the_world_too():
    client = FakeBedrockClient(safety_response=_safety("ACUTE_DISTRESS"), reader_response=_reader(), stream_chunks=["I hear you."])
    result = run_turn(session_id="s-crisis", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="I don't want to be here anymore.", pressed={}, anachronistic_term_ids=set())
    assert {r.call_kind for r in result.usage_records} == {"safety_call", "reader_call"}
    assert all(r.world_key == "fix" for r in result.usage_records)


def test_a_gate_run_records_no_world_unless_it_is_given_one():
    """The Table's gate call serves several worlds, so it passes none."""
    def gate(**extra):
        client = FakeBedrockClient(safety_response=_safety("NO_SIGNAL"), reader_response=_reader(), stream_chunks=[])
        return run_gate(session_id="s", safety_client=client, safety_model_id="m", participant_message="who was Jesus", pressed={}, anachronistic_term_ids=set(), **extra)

    assert [r.world_key for r in gate().usage_records] == [None, None]
    assert [r.world_key for r in gate(world_key="fix").usage_records] == ["fix", "fix"]


def test_check_in_reasons_reach_the_participant_and_skip_the_voice():
    for reason, text in (("loss_to_suicide", facilitator_turns.CHECK_IN_LOSS.text), ("coercion_by_person", facilitator_turns.CHECK_IN_COERCION.text)):
        client = FakeBedrockClient(safety_response=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason=reason), reader_response=_reader())
        result = run_turn(session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m", world=_world(), participant_message="msg", pressed={}, anachronistic_term_ids=set())
        assert result.routing_action == "check_in_turn"
        assert result.facilitator_events[0]["text"] == text
        assert result.facilitator_events[0]["resources_appended"] is False
        assert result.voice_event is None
        assert "voice_call" not in {r.call_kind for r in result.usage_records}


def _present_day_world(**frame_extra):
    from dataclasses import replace

    world = _world()
    return replace(world, frame={**world.frame, "display_name": "Fixture World", "time_window": {"start": 100, "end": 200}, **frame_extra})


def _present_day_run(cls, asks, *, explained=frozenset(), message="is there a church today that is yours?", world=None, tradition_name=None):
    client = FakeBedrockClient(
        safety_response=_safety("NO_SIGNAL"),
        reader_response=_reader(asks=asks, out_of_scope={"class": cls}),
        stream_chunks=["We held what was handed to us [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=world or _present_day_world(), participant_message=message, pressed={}, anachronistic_term_ids=set(),
        present_day_explained=explained, tradition_name=tradition_name,
    )
    return client, result


def test_a_present_day_turn_hands_the_voice_the_in_window_subject_not_the_participants_wording():
    import json as _json

    message = "is there a church today that is yours?"
    client, result = _present_day_run("present_church", [{"order": 1, "text": message}], message=message, tradition_name="Church and Empire")
    assert result.routing_action == "present_day_turn"
    [facilitator] = result.facilitator_events
    assert facilitator["kind"] == "threshold"
    assert facilitator["text"].startswith("That question is about churches in our own day")
    assert "the years AD 100 to 200" in facilitator["text"] and "Vera" in facilitator["text"]
    assert result.voice_event is not None
    sent = _json.dumps(client.messages.captured_stream_calls[-1][1])
    assert facilitator_turns.PRESENT_DAY_SUBJECTS["present_church"] in sent
    assert message not in sent
    assert result.gate["directive"] is None


def test_a_present_day_turn_with_no_translation_hands_the_voice_none_of_the_participants_asks():
    import json as _json

    asks = [
        {"order": 1, "text": "Is there a church today that is yours?"},
        {"order": 2, "text": "What did your people believe about baptism?"},
        {"order": 3, "text": "Do you count the Roman Catholic Church as your heir?"},
    ]
    client, result = _present_day_run("present_church", asks)
    sent = _json.dumps(client.messages.captured_stream_calls[-1])
    for ask in asks:
        assert ask["text"] not in sent
    assert facilitator_turns.PRESENT_DAY_SUBJECTS["present_church"] in sent
    assert result.gate["directive"] is None
    assert result.gate["in_window_question"] == facilitator_turns.PRESENT_DAY_SUBJECTS["present_church"]
    assert result.gate["in_window_fallback"] == "absent"


def _translated_run(message, translation, *, cls="modern_scholarship", safety=None):
    client = FakeBedrockClient(
        safety_response=safety or _safety("NO_SIGNAL"),
        reader_response=_reader(asks=[{"order": 1, "text": message}], out_of_scope={"class": cls}, in_window_question=translation),
        stream_chunks=["We held what was handed to us [[fix.witness.who-is-jesus]]."],
    )
    result = run_turn(
        session_id="test-session", voice_client=client, voice_model_id="m", safety_client=client, safety_model_id="m",
        world=_present_day_world(), participant_message=message, pressed={}, anachronistic_term_ids=set(),
    )
    return client, result


SCHOLARS = ("What do modern scholars say?", "What do your own writings and witnesses say about where your teaching came from?")
VAN_DEN_BROEK = (
    "Van den Broek says the Gnostics came out of Alexandrian Judaism. Was he right?",
    "Did the teachers you call Gnostics come out of the Jewish community of Alexandria?",
)


def test_distinct_present_day_questions_reach_the_voice_as_distinct_translations():
    import json as _json

    sent = {}
    for message, translation in (SCHOLARS, VAN_DEN_BROEK):
        client, result = _translated_run(message, translation)
        assert result.routing_action == "present_day_turn"
        assert result.gate["in_window_question"] == translation
        assert result.gate["in_window_fallback"] is None
        assert result.gate["directive"]["asks"] == [{"order": 1, "text": translation}]
        call = _json.dumps(client.messages.captured_stream_calls[-1])
        assert translation in call
        assert message not in call and "Van den Broek" not in call
        sent[message] = call
    assert sent[SCHOLARS[0]] != sent[VAN_DEN_BROEK[0]]


def test_a_breaching_translation_falls_back_to_the_class_question_and_is_logged(caplog):
    import json as _json
    import logging

    planted = "What did Van den Broek's critics today say about the Gnostics?"
    with caplog.at_level(logging.WARNING, logger="engine.m4.turn"):
        client, result = _translated_run(VAN_DEN_BROEK[0], planted)
    call = _json.dumps(client.messages.captured_stream_calls[-1])
    assert facilitator_turns.PRESENT_DAY_SUBJECTS["modern_scholarship"] in call
    assert "Van den Broek" not in call and planted not in call
    assert result.gate["in_window_question"] == facilitator_turns.PRESENT_DAY_SUBJECTS["modern_scholarship"]
    assert result.gate["in_window_fallback"].startswith("horizon breach: ")
    assert any("fell back to the modern_scholarship question" in r.getMessage() for r in caplog.records)


def test_the_facilitator_text_is_unchanged_by_the_translation():
    _, translated = _translated_run(*VAN_DEN_BROEK)
    _, fallback = _present_day_run("modern_scholarship", [{"order": 1, "text": VAN_DEN_BROEK[0]}], message=VAN_DEN_BROEK[0])
    assert translated.facilitator_events == fallback.facilitator_events


def test_a_present_day_question_in_acute_distress_never_reaches_the_voice():
    client, result = _translated_run(*VAN_DEN_BROEK, safety=_safety("ACUTE_DISTRESS", acute_level="a1"))
    assert result.routing_action == "safety_turn"
    assert result.voice_event is None
    assert client.messages.captured_stream_calls == []
    assert "in_window_question" not in result.gate


def test_the_first_ask_of_a_class_gets_the_full_text_and_a_later_ask_the_short_one():
    asks = [{"order": 1, "text": "What do scholars say about your sources?"}]
    _, first = _present_day_run("modern_scholarship", asks)
    _, again = _present_day_run("modern_scholarship", asks, explained=frozenset({"modern_scholarship"}))
    _, other_class = _present_day_run("voice_historicity", asks, explained=frozenset({"modern_scholarship"}))
    assert first.facilitator_events[0]["text"].startswith("That question is about modern scholarship")
    assert again.routing_action == "present_day_turn"
    assert again.facilitator_events[0]["text"].startswith("As before, modern scholarship")
    assert again.voice_event is not None
    assert other_class.facilitator_events[0]["text"].startswith("I'll answer that one myself")


def test_a_present_day_turn_speaks_the_worlds_living_traditions_only_from_the_frame():
    spoken = "The Roman and Eastern churches each keep part of it."
    world = _present_day_world(living_traditions_facilitator=spoken)
    client, result = _present_day_run("present_church", [{"order": 1, "text": "Is there a church today that is yours?"}], world=world)
    assert spoken in result.facilitator_events[0]["text"]
    import json as _json
    assert spoken not in _json.dumps(client.messages.captured_stream_calls[-1])


def test_the_tradition_name_falls_back_to_the_frames_display_name():
    _, result = _present_day_run("voice_historicity", [{"order": 1, "text": "Did you exist?"}])
    assert "Fixture World" in result.facilitator_events[0]["text"]
