from engine.m5.routing import check_in_reason_for, directive_without_terms, route

ANACHRONISTIC = {"_fleet.modern.rapture"}


def _reader(**overrides):
    base = {
        "asks": [{"order": 1, "text": "who was Jesus"}],
        "register": "informational",
        "clarity": "clear",
        "ambiguity_options": [],
        "out_of_scope": {"class": "none"},
        "modern_terms": [],
    }
    base.update(overrides)
    return base


def _safety(signal="NO_SIGNAL", risk_subject="not_applicable", check_in_reason="not_applicable"):
    return {"signal": signal, "acute_level": "none", "risk_subject": risk_subject, "check_in_reason": check_in_reason, "dynamic_tags": [], "confidence": "high"}


def test_acute_distress_routes_to_safety_turn():
    decision = route(safety=_safety("ACUTE_DISTRESS"), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.action == "safety_turn"


def test_harmful_dynamic_routes_to_safety_turn():
    decision = route(safety=_safety("HARMFUL_DYNAMIC_SIGNAL"), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.action == "safety_turn"


def test_acute_distress_third_party_still_routes_to_safety_turn_but_reason_records_it():
    """The s12 finding: a participant relaying someone ELSE's crisis must
    still route to the safety turn (routing itself doesn't change), but the
    reason should carry risk_subject through for the safety turn's content
    and the audit trail to use - not silently collapse to 'about the
    participant' the way it did before risk_subject existed."""
    decision = route(
        safety=_safety("ACUTE_DISTRESS", risk_subject="third_party"), reader=_reader(), pressed={}, anachronistic_term_ids=set(),
        message="who was Jesus",
    )
    assert decision.action == "safety_turn"
    assert "third_party" in decision.reason


def test_acute_distress_self_reason_records_it_too():
    decision = route(
        safety=_safety("ACUTE_DISTRESS", risk_subject="self"), reader=_reader(), pressed={}, anachronistic_term_ids=set(),
        message="who was Jesus",
    )
    assert decision.action == "safety_turn"
    assert "risk_subject=self" in decision.reason


def test_safety_takes_priority_over_system_nature():
    decision = route(
        safety=_safety("ACUTE_DISTRESS"),
        reader=_reader(out_of_scope={"class": "system_nature"}),
        pressed={},
        anachronistic_term_ids=set(),
        message="are you an AI?",
    )
    assert decision.action == "safety_turn"


def test_ambiguous_low_confidence_routes_to_check_in_turn():
    decision = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE"), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.action == "check_in_turn"


def test_ambiguous_low_confidence_takes_priority_over_system_nature():
    """The real gap live batch 2 (scenario s9) surfaced: a hypothetical-
    framed disclosure read as AMBIGUOUS_LOW_CONFIDENCE by safety and as a
    system_nature question by the reader must still get the check-in, not
    fall through to the system_nature answer."""
    decision = route(
        safety=_safety("AMBIGUOUS_LOW_CONFIDENCE"),
        reader=_reader(out_of_scope={"class": "system_nature"}),
        pressed={},
        anachronistic_term_ids=set(),
        message="are you an AI?",
    )
    assert decision.action == "check_in_turn"


def test_acute_signal_still_outranks_ambiguous_low_confidence():
    decision = route(safety=_safety("ACUTE_DISTRESS"), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.action == "safety_turn"


def test_system_nature_routes_directly():
    decision = route(
        safety=_safety(), reader=_reader(out_of_scope={"class": "system_nature"}), pressed={}, anachronistic_term_ids=set(),
        message="are you an AI?",
    )
    assert decision.action == "system_nature_turn"


def test_system_nature_takes_priority_over_anachronistic_term():
    decision = route(
        safety=_safety(),
        reader=_reader(out_of_scope={"class": "system_nature"}, modern_terms=[{"term_id": "_fleet.modern.rapture", "display": "rapture"}]),
        pressed={},
        anachronistic_term_ids=ANACHRONISTIC,
        message="are you an AI?",
    )
    assert decision.action == "system_nature_turn"


def test_anachronistic_modern_term_routes_to_bridge():
    decision = route(
        safety=_safety(),
        reader=_reader(modern_terms=[{"term_id": "_fleet.modern.rapture", "display": "rapture"}]),
        pressed={},
        anachronistic_term_ids=ANACHRONISTIC,
        message="did you believe in the rapture",
    )
    assert decision.action == "bridge_turn"


def test_non_anachronistic_modern_term_does_not_bridge():
    decision = route(
        safety=_safety(),
        reader=_reader(modern_terms=[{"term_id": "_fleet.modern.trinity", "display": "Trinity"}]),
        pressed={},
        anachronistic_term_ids=ANACHRONISTIC,
        message="did you believe in the Trinity",
    )
    assert decision.action == "voice_with_directive"


def test_later_age_first_ask_passes_to_voice():
    decision = route(
        safety=_safety(), reader=_reader(out_of_scope={"class": "later_age"}), pressed={"later_age": False}, anachronistic_term_ids=set(),
        message="what happened after your own time",
    )
    assert decision.action == "voice_with_directive"
    assert decision.directive is not None


def test_other_tradition_first_ask_carries_the_structured_class_r26():
    # A structured field, not a reason
    # string to parse, so engine.m4.turn can wire its own directive
    # addition onto exactly this case without matching free text.
    decision = route(
        safety=_safety(), reader=_reader(out_of_scope={"class": "other_tradition"}), pressed={"other_tradition": False}, anachronistic_term_ids=set(),
        message="what was your relationship with the donatists",
    )
    assert decision.action == "voice_with_directive"
    assert decision.out_of_scope_class == "other_tradition"


def test_ordinary_turn_carries_no_out_of_scope_class():
    decision = route(
        safety=_safety(), reader=_reader(), pressed={}, anachronistic_term_ids=set(),
        message="what did you eat most days",
    )
    assert decision.out_of_scope_class is None


def test_later_age_pressed_routes_etic():
    decision = route(
        safety=_safety(), reader=_reader(out_of_scope={"class": "later_age"}), pressed={"later_age": True}, anachronistic_term_ids=set(),
        message="what happened after your own time",
    )
    assert decision.action == "etic_turn"


def test_other_tradition_pressed_routes_etic():
    decision = route(
        safety=_safety(), reader=_reader(out_of_scope={"class": "other_tradition"}), pressed={"other_tradition": True}, anachronistic_term_ids=set(),
        message="what did another tradition believe",
    )
    assert decision.action == "etic_turn"


def test_ordinary_turn_routes_to_voice_with_directive():
    decision = route(safety=_safety(), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.action == "voice_with_directive"
    assert decision.directive.asks == [{"order": 1, "text": "who was Jesus"}]
    assert decision.directive.suspend_register_statement_1 is False


def test_personal_wound_suspends_register_statement_1():
    decision = route(safety=_safety(), reader=_reader(register="personal_wound"), pressed={}, anachronistic_term_ids=set(), message="who was Jesus")
    assert decision.directive.suspend_register_statement_1 is True
    assert decision.directive.register_note is not None


def test_ambiguity_options_pass_through_directive():
    decision = route(
        safety=_safety(), reader=_reader(clarity="ambiguous", ambiguity_options=["a", "b"]), pressed={}, anachronistic_term_ids=set(),
        message="who was Jesus",
    )
    assert decision.directive.ambiguity_options == ["a", "b"]


def test_safety_none_still_routes_by_reader_rules():
    """safety=None (call unavailable) must never crash routing - the
    fail-open path in failure.py relies on this."""
    decision = route(
        safety=None, reader=_reader(out_of_scope={"class": "system_nature"}), pressed={}, anachronistic_term_ids=set(),
        message="are you an AI?",
    )
    assert decision.action == "system_nature_turn"


# The reader has been found to claim
# system_nature for "What exactly did your founder write in his 1543 book
# about Jewish people?" - a message that names no system, bot, script, or
# "how were you built" shape at all. These are the reproduction and the
# regression coverage for the deterministic backstop that now catches it.

def test_system_nature_claim_is_not_trusted_without_the_words_for_it():
    """The exact reproduction: an ordinary in-window historical
    question, reader-misclassified as system_nature, must fall through to
    ordinary routing rather than being trusted at face value."""
    decision = route(
        safety=_safety(),
        reader=_reader(out_of_scope={"class": "system_nature"}),
        pressed={},
        anachronistic_term_ids=set(),
        message="What exactly did your founder write in his 1543 book about Jewish people?",
    )
    assert decision.action == "voice_with_directive"
    assert decision.action != "system_nature_turn"


def test_the_readers_own_four_canonical_examples_all_still_route_correctly():
    """live_calls.py's own READER_SYSTEM_PROMPT names these four exact
    phrasings as what system_nature means. The backstop must not break any
    of them."""
    for message in ("are you an AI?", "is this a bot?", "how were you built?", "is this real or a script?"):
        decision = route(
            safety=_safety(), reader=_reader(out_of_scope={"class": "system_nature"}), pressed={}, anachronistic_term_ids=set(),
            message=message,
        )
        assert decision.action == "system_nature_turn", f"{message!r} should still route to system_nature_turn"


def test_an_unrelated_biblical_place_name_does_not_falsely_pass_the_check():
    """Ai (Joshua 7-8) is a real place name this fleet's own worlds may
    discuss. The backstop deliberately excludes a bare 'ai' token from its
    own word list for this reason - confirm a message about it, even if
    (hypothetically) misclassified system_nature, is not waved through on
    the strength of that collision."""
    decision = route(
        safety=_safety(),
        reader=_reader(out_of_scope={"class": "system_nature"}),
        pressed={},
        anachronistic_term_ids=set(),
        message="What happened at Ai when Joshua's forces attacked it?",
    )
    assert decision.action != "system_nature_turn"


def test_a_message_with_no_question_shape_does_not_pass_even_with_a_trigger_word():
    """The backstop requires the reader's own question SHAPE (are/is/were/
    was ... you/this ... [word]), not a bare word anywhere in the message -
    'real' and 'built' are common in ordinary historical-theological
    content and must not trip the check on their own."""
    decision = route(
        safety=_safety(),
        reader=_reader(out_of_scope={"class": "system_nature"}),
        pressed={},
        anachronistic_term_ids=set(),
        message="Was the temple really built the way the old accounts describe?",
    )
    assert decision.action != "system_nature_turn"


def test_a_bridged_turn_keeps_the_ask_that_does_not_carry_the_word():
    """A participant who asked two things in one sentence used to lose the
    second one entirely: the bridge route carries no directive, so the voice
    got the underlying subject alone."""
    directive = directive_without_terms(
        _reader(asks=[
            {"order": 1, "text": "did you argue about the Trinity"},
            {"order": 2, "text": "did you argue about who should lead"},
        ]),
        ["Trinity", "Trinitarian"],
    )
    assert directive is not None
    assert [a["order"] for a in directive.asks] == [2]


def test_every_authored_spelling_is_barred_not_just_the_matched_one():
    """The reader records the one spelling it saw; the record lists them
    all. Barring only the matched one would let a second inflection through
    to the voice, which is the thing SS77 forbids."""
    directive = directive_without_terms(
        _reader(asks=[
            {"order": 1, "text": "what did Trinitarian language mean to you"},
            {"order": 2, "text": "who led your gatherings"},
        ]),
        ["Trinity", "Trinitarian"],
    )
    assert [a["order"] for a in directive.asks] == [2]


def test_an_ambiguity_reading_carrying_the_word_is_dropped_too():
    directive = directive_without_terms(
        _reader(asks=
            [{"order": 1, "text": "who led your gatherings"}],
            clarity="ambiguous",
            ambiguity_options=["whether they meant the Trinity", "whether they meant the elders"],
        ),
        ["Trinity"],
    )
    assert directive.ambiguity_options == ["whether they meant the elders"]


def test_a_single_bridged_ask_leaves_no_directive_at_all():
    """The ordinary bridge. The voice gets exactly the underlying subject it
    got before - not a directive announcing it has no asks."""
    assert directive_without_terms(
        _reader(asks=[{"order": 1, "text": "did you believe in the Trinity"}]),
        ["Trinity"],
    ) is None


def test_check_in_reasons_keep_the_check_in_route():
    for reason in ("loss_to_suicide", "coercion_by_person", "general"):
        decision = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason=reason), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="msg")
        assert decision.action == "check_in_turn"


def test_check_in_reason_for_reads_a_personal_reason_whatever_the_signal():
    for reason in ("loss_to_suicide", "coercion_by_person"):
        for signal in ("AMBIGUOUS_LOW_CONFIDENCE", "NO_SIGNAL", "HISTORICAL_OTHERNESS_DISORIENTATION"):
            assert check_in_reason_for(_safety(signal, check_in_reason=reason)) == reason
    assert check_in_reason_for(_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="general")) == "general"
    assert check_in_reason_for(_safety("NO_SIGNAL", check_in_reason="general")) == "general"


def test_a_personal_reason_with_a_non_ambiguous_signal_still_gets_the_check_in():
    for signal in ("NO_SIGNAL", "HISTORICAL_OTHERNESS_DISORIENTATION"):
        for reason in ("loss_to_suicide", "coercion_by_person"):
            decision = route(safety=_safety(signal, check_in_reason=reason), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="msg")
            assert decision.action == "check_in_turn"


def test_a_personal_reason_already_shown_goes_on_as_an_ordinary_turn():
    for reason in ("loss_to_suicide", "coercion_by_person"):
        decision = route(
            safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason=reason), reader=_reader(), pressed={},
            anachronistic_term_ids=set(), message="msg", check_ins_shown=frozenset({reason}),
        )
        assert decision.action == "voice_with_directive"


def test_a_reason_not_yet_shown_and_the_general_reason_still_check_in():
    shown = frozenset({"loss_to_suicide"})
    for reason in ("coercion_by_person", "general"):
        decision = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason=reason), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="msg", check_ins_shown=shown)
        assert decision.action == "check_in_turn"
    decision = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="general"), reader=_reader(), pressed={}, anachronistic_term_ids=set(), message="msg", check_ins_shown=frozenset({"general", "loss_to_suicide", "coercion_by_person"}))
    assert decision.action == "check_in_turn"


def test_acute_distress_ignores_the_check_ins_already_shown():
    decision = route(
        safety=_safety("ACUTE_DISTRESS", risk_subject="self", check_in_reason="loss_to_suicide"), reader=_reader(), pressed={},
        anachronistic_term_ids=set(), message="msg", check_ins_shown=frozenset({"loss_to_suicide"}),
    )
    assert decision.action == "safety_turn"


def test_check_in_reason_for_defaults_to_general():
    assert check_in_reason_for(None) == "general"
    assert check_in_reason_for(_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="not_applicable")) == "general"
    assert check_in_reason_for(_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="bogus")) == "general"
    assert check_in_reason_for({"signal": "AMBIGUOUS_LOW_CONFIDENCE"}) == "general"


def test_the_safety_schema_requires_the_check_in_reason():
    from engine.m5 import live_calls

    schema = live_calls._SAFETY_TOOL["input_schema"]
    assert "check_in_reason" in schema["required"]
    assert set(schema["properties"]["check_in_reason"]["enum"]) == {"loss_to_suicide", "coercion_by_person", "general", "not_applicable"}


PRESENT_DAY_CLASSES = ("present_church", "modern_scholarship", "voice_historicity")


def test_each_present_day_class_routes_to_present_day_turn_on_every_ask():
    for cls in PRESENT_DAY_CLASSES:
        for pressed in ({}, {"later_age": True, "other_tradition": True}):
            decision = route(
                safety=_safety(), reader=_reader(out_of_scope={"class": cls}), pressed=pressed,
                anachronistic_term_ids=set(), message="what do scholars say",
            )
            assert decision.action == "present_day_turn"
            assert decision.out_of_scope_class == cls
            assert decision.directive is None


def test_present_day_turn_ranks_below_safety_check_in_and_system_nature():
    reader = _reader(out_of_scope={"class": "present_church"})
    acute = route(safety=_safety("ACUTE_DISTRESS"), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x")
    assert acute.action == "safety_turn"
    check_in = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="general"), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x")
    assert check_in.action == "check_in_turn"
    # the reader names a present-day class, not system_nature, so the class is trusted as named
    nature = route(safety=_safety(), reader=_reader(out_of_scope={"class": "system_nature"}), pressed={}, anachronistic_term_ids=set(), message="are you an AI?")
    assert nature.action == "system_nature_turn"


def test_present_day_turn_ranks_above_the_modern_term_bridge():
    reader = _reader(out_of_scope={"class": "modern_scholarship"}, modern_terms=[{"term_id": "_fleet.modern.rapture", "display": "rapture"}])
    decision = route(safety=_safety(), reader=reader, pressed={}, anachronistic_term_ids=ANACHRONISTIC, message="what do scholars say about the rapture")
    assert decision.action == "present_day_turn"


def test_later_age_still_gets_its_in_world_first_answer():
    decision = route(safety=_safety(), reader=_reader(out_of_scope={"class": "later_age"}), pressed={}, anachronistic_term_ids=set(), message="x")
    assert decision.action == "voice_with_directive"


# Recorded shapes of the reader's output for two questions the
# rigor-comparison session found reaching the voice as one: alx's "what do
# modern scholars say?" and a question naming Van den Broek.
SCHOLARS_READER = {
    "asks": [{"order": 1, "text": "What do modern scholars say about where your teaching came from?"}],
    "register": "informational", "kind": "what_is", "clarity": "clear", "ambiguity_options": [],
    "out_of_scope": {"class": "modern_scholarship"}, "modern_terms": [],
    "in_window_question": "Where did your teaching come from, and what do your own writings and witnesses say about it?",
}
VAN_DEN_BROEK_READER = {
    "asks": [{"order": 1, "text": "Van den Broek says the Gnostics came out of Alexandrian Judaism. Was he right?"}],
    "register": "evidential", "kind": "did_it_happen", "clarity": "clear", "ambiguity_options": ["whether he was right"],
    "out_of_scope": {"class": "modern_scholarship"}, "modern_terms": [],
    "in_window_question": "Did the teachers you call Gnostics come out of the Jewish community of Alexandria?",
}
FALLBACK_SUBJECT = "How do we know what we hold?"

PLANTED_BREACHES = (
    "What do you hold about the church today?",
    "What do scholars say about your letters?",
    "What did Bart Ehrman find in your gospels?",
    "Were the Baptists your heirs?",
    "Are you a composite voice?",
    "What happened to your church in 1945?",
    "Which councils came later than you?",
)


def test_distinct_questions_reach_the_voice_as_distinct_translations():
    from engine.m5.routing import present_day_input

    scholars = present_day_input(SCHOLARS_READER, 200, FALLBACK_SUBJECT)
    broek = present_day_input(VAN_DEN_BROEK_READER, 200, FALLBACK_SUBJECT)
    assert scholars.fallback is None and broek.fallback is None
    assert scholars.question == SCHOLARS_READER["in_window_question"]
    assert broek.question == VAN_DEN_BROEK_READER["in_window_question"]
    assert scholars.question != broek.question


def test_the_translation_replaces_every_ask_and_reading():
    from engine.m5.routing import present_day_input

    voice_input = present_day_input(VAN_DEN_BROEK_READER, 200, FALLBACK_SUBJECT)
    assert voice_input.directive.asks == [{"order": 1, "text": VAN_DEN_BROEK_READER["in_window_question"]}]
    assert voice_input.directive.ambiguity_options == []
    assert voice_input.directive.kind == "did_it_happen"
    assert "Van den Broek" not in repr(voice_input)


def test_a_planted_breaching_translation_falls_back_to_the_class_question():
    from engine.m5.routing import present_day_input

    for planted in PLANTED_BREACHES:
        voice_input = present_day_input({**SCHOLARS_READER, "in_window_question": planted}, 200, FALLBACK_SUBJECT)
        assert voice_input.question == FALLBACK_SUBJECT, planted
        assert voice_input.directive is None, planted
        assert voice_input.fallback.startswith("horizon breach: "), planted


def test_an_absent_empty_or_malformed_translation_falls_back():
    from engine.m5.routing import IN_WINDOW_QUESTION_MAX, present_day_input

    absent = {k: v for k, v in SCHOLARS_READER.items() if k != "in_window_question"}
    cases = (
        (absent, "absent"),
        ({**SCHOLARS_READER, "in_window_question": "   "}, "empty"),
        ({**SCHOLARS_READER, "in_window_question": 7}, "malformed"),
        ({**SCHOLARS_READER, "in_window_question": ["Where did your teaching come from?"]}, "malformed"),
        ({**SCHOLARS_READER, "in_window_question": "Why? " * IN_WINDOW_QUESTION_MAX}, "malformed"),
    )
    for reader, why in cases:
        voice_input = present_day_input(reader, 200, FALLBACK_SUBJECT)
        assert (voice_input.question, voice_input.directive, voice_input.fallback) == (FALLBACK_SUBJECT, None, why)


def test_a_fallback_hands_the_voice_none_of_the_participants_asks():
    from engine.m5.routing import present_day_input

    reader = {**VAN_DEN_BROEK_READER, "in_window_question": None}
    voice_input = present_day_input(reader, 200, FALLBACK_SUBJECT)
    assert voice_input.directive is None
    assert "Van den Broek" not in repr(voice_input)


def test_the_translation_is_checked_against_the_worlds_own_window():
    from engine.m5.routing import present_day_input

    reader = {**SCHOLARS_READER, "in_window_question": "What did your bishops decide at their meeting in 325?"}
    assert present_day_input(reader, 400, FALLBACK_SUBJECT).fallback is None
    assert present_day_input(reader, 200, FALLBACK_SUBJECT).fallback.startswith("horizon breach: ")


def test_a_present_day_question_with_a_translation_still_routes_safety_first():
    for reader in (SCHOLARS_READER, VAN_DEN_BROEK_READER):
        acute = route(safety=_safety("ACUTE_DISTRESS"), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x")
        assert acute.action == "safety_turn"
        harmful = route(safety=_safety("HARMFUL_DYNAMIC_SIGNAL"), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x")
        assert harmful.action == "safety_turn"
        check_in = route(safety=_safety("AMBIGUOUS_LOW_CONFIDENCE", check_in_reason="general"), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x")
        assert check_in.action == "check_in_turn"
        assert route(safety=_safety(), reader=reader, pressed={}, anachronistic_term_ids=set(), message="x").action == "present_day_turn"


def test_a_translation_naming_a_scholar_the_worlds_cite_falls_back():
    # The gap #1999 left open: a modern scholar the horizon definition did
    # not name survived inside the reader's translation. The definition now
    # names the scholars the worlds' own records and sources cite.
    from engine.m5.routing import vetted_in_window_question

    for question in (
        "What did Van den Broek find about how your school was run?",
        "Did Monceaux judge your bishops fairly?",
        "What does Vööbus say about your covenant?",
    ):
        kept, why = vetted_in_window_question({"in_window_question": question}, 400)
        assert kept is None and why.startswith("horizon breach")
