"""Regression coverage for the DOOR/TABLE_DOOR world-name slot (Built-World
Voice Alignment): the words of the facilitator must align with the text
the world has. Callers must feed card_name,
not display_name - see door_turn's own docstring - and every admitted
formation world must actually carry a card_name to feed it, or the
fallback silently reintroduces the exact scholarly-name mismatch this
thread found (e.g. ijc's display_name "Imperial and Juridical
Christianity" vs. its card_name "Church and Empire")."""
from engine.api.wiring import ADMITTED_STATES
from engine.m1.registry import formation_world_keys, load_registry
from engine.m4 import facilitator_turns
from engine.m4.facilitator_turns import SYSTEM_NATURE


def test_door_turn_interpolates_world_name_not_display_name():
    event = facilitator_turns.door_turn(
        representative_name="Marius", world_name="Church and Empire"
    )
    assert event["kind"] == "door"
    assert "Church and Empire" in event["text"]
    assert "Imperial and Juridical Christianity" not in event["text"]


def test_table_door_turn_interpolates_each_seat_world_name():
    seated = [
        {"representative_name": "Theon", "world_name": "Alexandrian Christianity"},
        {"representative_name": "Chloe", "world_name": "The Scattered Households"},
    ]
    event = facilitator_turns.table_door_turn(seated)
    assert "Alexandrian Christianity" in event["text"]
    assert "The Scattered Households" in event["text"]


def test_every_admitted_formation_world_has_a_card_name():
    """The card_name-missing fallback in wiring.create_session and
    table_wiring's own seat-building exists only for the fix fixture, which
    has no card_name by design (kind == fixture, never admitted, never
    reachable by a participant). A real, admitted formation world silently
    hitting that fallback would mean the Facilitator quietly reverts to the
    scholarly display_name for that one world - the exact defect this
    thread found and fixed for the other seven."""
    registry = load_registry()
    admitted = [k for k in formation_world_keys(registry) if registry[k].get("state") in ADMITTED_STATES]
    assert admitted  # sanity: the assertion below actually exercises something
    missing = [k for k in admitted if not registry[k].get("card_name")]
    assert missing == []


"""SYSTEM_NATURE's own words are participant-facing honesty text - not
free for a future edit to drift back toward
overclaiming ("checked against the record it came from") without
noticing. Pins the exact middle sentences; an earlier reword shipped
with no such pin, which is how the wording needed a
second correction the same week."""


def test_system_nature_states_the_ruled_verification_sentences():
    assert (
        "Before you see an answer, each claim in it is checked to make sure "
        "its words come from the record it names."
    ) in SYSTEM_NATURE.text
    assert "The record itself was checked against the sources when the tradition was built." in SYSTEM_NATURE.text
    assert (
        "Where the record is silent, the voice is built to say so, not to fill the gap."
    ) in SYSTEM_NATURE.text


def test_system_nature_does_not_overclaim_truth_verification():
    """The defect this guards against: wording that reads as verifying
    the underlying history, not just the record's own wording."""
    assert "checked against the record it came from" not in SYSTEM_NATURE.text
    assert "every specific claim in it is checked against the record" not in SYSTEM_NATURE.text


def test_table_seat_correction_turn_names_the_seat_and_carries_its_own_kind():
    """The seat-identity guard's fallback line -
    pinned so a future edit can't silently drop the seat's own name or
    drift its kind back onto an existing one ("safety" is a different,
    unrelated situation - TABLE_DEPENDENCY_CHECK's own)."""
    event = facilitator_turns.table_seat_correction_turn("Papnoute")
    assert event["kind"] == "seat_correction"
    assert "Papnoute" in event["text"]
    assert "Facilitator" in event["text"]


def test_voice_rejected_turn_names_the_representative_and_carries_its_own_kind():
    """The uncited-claims enforcement's own interview-mode fallback -
    Option A, chosen for a single-voice interview. Pinned so a future
    edit can't silently drop the
    representative's own name, reuse "seat_correction" (a different,
    identity-impersonation-specific situation), or reintroduce Table-only
    language ("the Table is still open") that makes no sense with one
    voice."""
    event = facilitator_turns.voice_rejected_turn("Vera")
    assert event["kind"] == "grounding_correction"
    assert "Vera" in event["text"]
    assert "Facilitator" in event["text"]
    assert "Table" not in event["text"]


def test_check_in_turn_selects_text_by_reason():
    assert facilitator_turns.check_in_turn()["text"] == facilitator_turns.CHECK_IN.text
    assert facilitator_turns.check_in_turn("general")["text"] == facilitator_turns.CHECK_IN.text
    assert facilitator_turns.check_in_turn("loss_to_suicide")["text"] == facilitator_turns.CHECK_IN_LOSS.text
    assert facilitator_turns.check_in_turn("coercion_by_person")["text"] == facilitator_turns.CHECK_IN_COERCION.text
    assert facilitator_turns.check_in_turn("not_applicable")["text"] == facilitator_turns.CHECK_IN.text
    for reason in ("general", "loss_to_suicide", "coercion_by_person"):
        turn = facilitator_turns.check_in_turn(reason)
        assert turn["kind"] == "safety"
        assert turn["resources_appended"] is False
        assert turn["check_in_reason"] == reason
    assert facilitator_turns.check_in_turn("not_applicable")["check_in_reason"] == "general"


def _present_day(cls, **kw):
    args = dict(
        representative_name="Vera", tradition="Church and Empire", time_window={"start": 312, "end": 452},
        living_traditions=None, explained=False,
    )
    args.update(kw)
    return facilitator_turns.present_day_turn(cls, **args)


def test_present_day_full_text_is_exact_for_each_class():
    event, subject = _present_day("present_church", living_traditions="The Roman and Eastern churches each keep part of it.")
    assert event["kind"] == "threshold"
    assert event["present_day_class"] == "present_church"
    assert event["text"] == (
        "That question is about churches in our own day, so I'll answer it, from outside every tradition here. "
        "Vera speaks only from inside the years AD 312 to 452, and cannot see past them. "
        "The Roman and Eastern churches each keep part of it. "
        "I'll put to Vera the part of your question that those years can answer."
    )
    assert subject == "What did we call ourselves, and what did it mean to us to belong to the one church?"

    event, subject = _present_day("modern_scholarship")
    assert event["text"] == (
        "That question is about modern scholarship, so I'll answer it, from outside every tradition here. "
        "Scholars came long after the year 452, so Vera cannot report their views or weigh in on them. "
        "I can't report them to you either. This conversation is built to let the old writings speak, not to set out the scholars' debates. "
        "The source cards beside each answer show what it rests on. "
        "I'll ask Vera what the old writings and witnesses say, and where they fall silent."
    )
    assert subject == "How do we know what we hold? What do our own writings and witnesses tell us, and where do they fall silent?"

    event, subject = _present_day("voice_historicity")
    assert event["text"] == (
        "I'll answer that one myself, from outside every tradition here. Vera is not a person who lived. "
        "The name and role belong to a voice that speaks for the surviving sources of Church and Empire, so that you can talk with them. "
        "Vera is meant to say only what those sources hold, and to say so when they run out. "
        "I'll let Vera tell you what those sources are."
    )
    assert subject == "Whose words do we speak from, and what do we hold?"


def test_the_present_church_answer_follows_what_the_world_holds():
    # The answer is the world's own reviewed living-traditions text, else
    # the registry flag (a church living today counts the tradition in its
    # own story), and never a church the world does not name.
    with_flag = _present_day("present_church", living_tradition=True)[0]["text"]
    assert "A church living today counts this tradition as part of its own story. Vera cannot speak for that church, and I have no account of it to give you here. " in with_flag
    without = _present_day("present_church", living_tradition=False)[0]["text"]
    assert "I have no church living today to name as this tradition's heir. " in without
    spoken = "The Roman and Eastern churches each keep part of it."
    assert "own story" not in _present_day("present_church", living_traditions=spoken, living_tradition=True)[0]["text"]
    assert "Many churches" not in with_flag + without


def test_present_day_short_text_is_exact_for_each_class():
    assert _present_day("present_church", explained=True)[0]["text"] == (
        "As before, churches today lie past the years Vera speaks from. I'll put to Vera the part those years can answer."
    )
    assert _present_day("modern_scholarship", explained=True)[0]["text"] == (
        "As before, modern scholarship is outside what Vera can speak of. I'll ask Vera what the old writings say."
    )
    assert _present_day("voice_historicity", explained=True)[0]["text"] == (
        "As before, Vera is not a person who lived, but a voice for this tradition's surviving sources. "
        "I'll let Vera answer from them."
    )


def test_no_present_day_text_calls_the_representative_it():
    texts = [t for cls in facilitator_turns.PRESENT_DAY_TEXT.values() for t in cls.values()]
    for text in texts:
        assert " its own" not in text and " to it " not in text and " ask it " not in text and " let it " not in text


def test_living_traditions_text_never_in_the_short_text_or_other_classes():
    spoken = "The Roman and Eastern churches each keep part of it."
    assert spoken not in _present_day("present_church", living_traditions="   ")[0]["text"]
    assert spoken not in _present_day("present_church", living_traditions=spoken, explained=True)[0]["text"]
    assert spoken not in _present_day("modern_scholarship", living_traditions=spoken)[0]["text"]
    assert "{" not in _present_day("present_church")[0]["text"]


def test_no_present_day_text_says_whether_a_tradition_ended_or_continues():
    # The readers upheld "the years of {tradition}" as saying the tradition
    # ended. The texts name the voice's own years instead.
    texts = [t for cls in facilitator_turns.PRESENT_DAY_TEXT.values() for t in cls.values()]
    texts += [t for cls in facilitator_turns.TABLE_PRESENT_DAY_TEXT.values() for t in cls.values()]
    texts += list(facilitator_turns.PRESENT_CHURCH_ANSWER.values()) + list(facilitator_turns.TABLE_PRESENT_CHURCH_ANSWER.values())
    for text in texts:
        assert "years of" not in text
        assert "now living" not in text
        assert "still " not in text


def test_year_span_names_the_era_only_for_early_years():
    assert facilitator_turns.year_span(70, 200) == "AD 70 to 200"
    assert facilitator_turns.year_span(1517, 1580) == "1517 to 1580"
    assert facilitator_turns.year_span(100, 100) == "AD 100"


def test_present_day_turn_refuses_a_class_it_has_no_text_for():
    import pytest

    with pytest.raises(KeyError):
        _present_day("later_age")


def test_every_present_day_text_meets_the_reading_bar_for_every_registered_world():
    # Every text is scored with each world's own name, years and
    # living-tradition answer, as the engine fills them; a world with no
    # Representative yet takes the longest name in the registry.
    from engine.m7.turn_readability import score_turn

    registry = load_registry()
    names = [(e.get("representative") or {}).get("name") for e in registry.values()]
    longest = max((n for n in names if n), key=len)
    failures = []
    for key, entry in registry.items():
        name = (entry.get("representative") or {}).get("name") or longest
        tradition = entry.get("card_name") or entry.get("display_name")
        window = entry.get("time_window") or {"start": 1000, "end": 1999}
        texts = [
            facilitator_turns.present_day_turn(
                cls, representative_name=name, tradition=tradition, time_window=window, explained=explained,
                living_traditions=_living_traditions_text(key), living_tradition=bool(entry.get("living_tradition_flag")),
            )[0]["text"]
            for cls in facilitator_turns.PRESENT_DAY_TEXT for explained in (False, True)
        ]
        texts += [
            facilitator_turns.table_present_day_turn(
                cls, representative_names=[name, longest], explained=explained, living_traditions=[flag],
            )[0]["text"]
            for cls in facilitator_turns.TABLE_PRESENT_DAY_TEXT for explained in (False, True) for flag in (False, True)
        ]
        for text in texts:
            score = score_turn(text)
            if not score.passed:
                failures.append((key, text, score.failures))
    assert failures == []


def _living_traditions_text(world_key: str) -> str | None:
    from engine.m1.loader import load_world_records

    try:
        records = load_world_records(world_key)
    except FileNotFoundError:
        return None
    core = next((r for r in records.values() if r.get("record_type") == "world_core"), None) or {}
    return core.get("living_traditions")
