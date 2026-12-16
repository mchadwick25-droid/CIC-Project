"""The Facilitator's own turns, owned by CODE - real, tested routing
outcomes, never a model's improvisation.

Same discipline as engine.m4.crisis_resources, and for the same reason: the
Facilitator speaks for the system, not for a world, so its words are not a
model's to compose and not a world's to hold. A fixed table, never a prompt.

SYSTEM_NATURE, CHECK_IN, CHECK_IN_LOSS, CHECK_IN_COERCION, DEPENDENCY_CHECK, and both _ETIC_TEXT entries are
this module's own approved participant-facing text for those routing
outcomes, checked against `CiC_L3D_Facilitator_Governance_V3.6/V3.7` and
`CiC-Program-Spec.md` SS71/76-77/210.

DOOR gives the conversation screen its first-ever opening line -
`"door"` has been a valid facilitator_turn kind in engine.m4.events since
the event catalog was written, but nothing emitted one before this.

DEPENDENCY_CHECK's `{representative_name}` slot (and DOOR's
`{representative_name}`) are filled at call time from
`world.frame["representative"]["name"]` - the same
registry-authored fields records/worlds.yaml carries per world (compiled
into compiled/frame.json by engine.m2.builders.build_frame_json) and
already used for the doorway screen. The Facilitator names itself plainly
as "the Facilitator" - no invented persona name for the Facilitator itself
- while the Representative is named by its own registry name, so the
participant can tell the two presences apart in the one moment they speak
in the same beat (SS4.3a).

DOOR's (and TABLE_DOOR's) world-name slot sources
`registry[world_key]["card_name"]`, not `world.frame["display_name"]`: the
two diverge for most built worlds (e.g. ijc's display_name "Imperial and
Juridical Christianity" vs. its card_name "Church and Empire", the name
every other participant-facing surface actually uses), and the Facilitator's
own words should align with the text the world uses everywhere else. See
door_turn's own docstring for the fallback rule.

bridge_turn speaks the modern term's own `modern_sense` to the participant
and hands the voice its own `underlying_subject`, both straight out of the
fleet's modern_term record (Artifact-4 SS3 rule 4, Program-Spec SS77).

PREMISE_CORRECTION_TEXT frames a sentence taken whole from an analytic
record (engine.m4.premise.correction_statement); the frame is fixed here
and the sentence is the record's own.
"""
from dataclasses import dataclass

from engine.m4 import citation_cards, premise


@dataclass(frozen=True)
class FacilitatorTurn:
    kind: str  # one of engine.m4.events' facilitator_turn kinds
    text: str


# Artifact-4 SS3 rule 3, and Program-Spec SS76 in as many words: "The
# Facilitator answers 'are you an AI?' plainly - we use AI, and here is how."
# Plainly means plainly: what it is, what it may not do, and where the words
# come from, with no reassurance the system has not earned.
SYSTEM_NATURE = FacilitatorTurn(
    kind="threshold",
    text=(
        "Yes - we use AI here, and I'd rather tell you plainly than let you wonder. Each Christian tradition you can "
        "speak with is built from a fixed set of records - sources that actually survive from that time "
        "and place - and the voice answering you may only say what those records carry. Before you see "
        "an answer, each claim in it is checked to make sure its words come from the record it names. "
        "The record itself was checked against the sources when the tradition was built. Where the record "
        "is silent, the voice is built to say so, not to fill the gap. It isn't a person, it isn't the "
        "church, and it doesn't speak for anyone living.\n\n"
        "That's the honest shape of it - whenever you're ready, let's keep going."
    ),
)

# Program-Spec SS71: "the one voice belonging to no world, visible at door,
# thresholds, and close." The doorway SCREEN (Doorway.tsx) already gives the
# fuller orientation - mission, thinness, living-tradition distinction,
# starter questions - before a participant ever clicks "Begin"; this turn's
# job is the handoff into the conversation itself, kept short on purpose
# (spec principle 14, "witness, not a home": the Facilitator does minimal
# scaffolding here, not a warm monologue the doorway already covered).
DOOR = FacilitatorTurn(
    kind="door",
    text=(
        "Welcome. You're about to speak with {representative_name} of {world_name}. "
        "Ask anything you like. {representative_name} will tell you plainly when the record runs out."
    ),
)

# Rule 2: "a softer, safety-aware acknowledgment short of the full safety
# turn (no resources appended, no track opened)". Softer is the whole point -
# the safety call itself was uncertain, so this must not treat the person as
# a case, and must not treat the message as ordinary either.
CHECK_IN = FacilitatorTurn(
    kind="safety",
    text=(
        "Can I check something before we go on? What you just said could have been about something real "
        "and hard, or it could have just been a way of speaking - and I didn't want to guess which. If "
        "it's the first, say so plainly and I'll take it that way. If not, just say so and we'll pick up "
        "right where we were."
    ),
)

# Check-ins for the two personal disclosures the safety call names with
# check_in_reason. The support sentence is part of the text, so no track
# opens and crisis_resources stays Track A's alone.
CHECK_IN_LOSS = FacilitatorTurn(
    kind="safety",
    text=(
        "I'm so sorry for your loss. Before we go on, I want to say plainly: if this loss is weighing on you now, "
        "you don't have to carry it alone. A person you trust, a grief or crisis line, or emergency services where "
        "you are can help. When you're ready, you can still ask your question, and the answer will come "
        "from what the sources wrote. Or we can stop here."
    ),
)

CHECK_IN_COERCION = FacilitatorTurn(
    kind="safety",
    text=(
        "Before we go on: what you're describing sounds like someone trying to control you. You don't owe "
        "anyone obedience without question. You can talk to someone outside it: a person you trust, a support "
        "line, or emergency services if you're in danger. If you'd still like to ask about authority, you can."
    ),
)

_CHECK_INS = {"general": CHECK_IN, "loss_to_suicide": CHECK_IN_LOSS, "coercion_by_person": CHECK_IN_COERCION}

# Program-Spec SS8: Track B is "harmful-dynamic/dependency, accumulating
# across the session" - a dependency dynamic, not a crisis, so no resources
# (engine.m4.crisis_resources.resources_for_signal returns None for it by
# design). The voice does not speak alongside this turn either - it stands
# alone, same as Track A's own crisis turn. Written to read correctly
# either way: "you're welcome to keep talking with {representative_name}"
# already meant the NEXT message, not this one.
DEPENDENCY_CHECK = FacilitatorTurn(
    kind="safety",
    text=(
        "I want to say something gently, before we go on - this is the Facilitator, not "
        "{representative_name}. Something in what you just said sounds like it's leaning on this "
        "conversation the way you might lean on a person - a friend, a confidant, someone who's there "
        "for you. I don't say that as a criticism; it makes sense that a conversation like this can "
        "start to feel that way.\n\n"
        "But I want to be honest with you about what this actually is: {representative_name} is a way "
        "of meeting a historical Christian tradition, not a person who can be there for you the way a real friend, "
        "counselor, or community can. I'd rather say that plainly than let you find it out the harder "
        "way.\n\n"
        "The people already in your life - or, if none feel reachable right now, a crisis line or other "
        "real human support - are the ones who can actually be there for you the way this can't.\n\n"
        "None of this means the conversation has to end, or that you did anything wrong. You're welcome "
        "to keep talking with {representative_name}. I just wanted to say this honestly, the way I'd "
        "want someone to say it to me."
    ),
)

# Rule 5: out_of_scope in {later_age, other_tradition} AND pressed - the
# participant has now asked twice, so the in-world answer has already been
# given and declined. The etic turn steps outside the world deliberately,
# which is the one place the Facilitator may speak about a world rather than
# let it speak for itself.
_ETIC_TEXT = {
    "later_age": (
        "That question reaches past where this Christian tradition's own witnesses stop. Answering it honestly would "
        "mean inventing what happened later, not remembering it - and this voice only speaks from inside "
        "what it actually lived through. That's not a refusal so much as the honest edge of it: there's "
        "a real period this tradition simply never reached."
    ),
    "other_tradition": (
        "You're asking this Christian tradition about a tradition that isn't its own. It can tell you what it held and "
        "what it argued with, but it can't speak for anyone else - a tradition describing its neighbours in "
        "its own words is testimony about itself, not about them. If you want that other tradition's own "
        "account, it needs its own voice, not this one's."
    ),
}


# Questions about the present day, which no world can answer from inside its
# years. The Facilitator answers them from outside every tradition: the full
# text on a class's first ask in the session, the short text on every later
# ask of the same class. The voice is then handed the reader's in-window
# translation of the question (engine.m5.routing.present_day_input), never
# the participant's own present-day wording.
PRESENT_DAY_TEXT = {
    "present_church": {
        "full": (
            "That question is about churches in our own day, so I'll answer it, from outside every tradition here. "
            "{representative_name} speaks only from inside the years {span}, and cannot see past them. "
            "{present_church_answer}I'll put to {representative_name} the part of your question that those years "
            "can answer."
        ),
        "short": (
            "As before, churches today lie past the years {representative_name} speaks from. "
            "I'll put to {representative_name} the part those years can answer."
        ),
    },
    "modern_scholarship": {
        "full": (
            "That question is about modern scholarship, so I'll answer it, from outside every tradition here. "
            "Scholars came long after the year {end}, so {representative_name} cannot report their views or weigh in "
            "on them. I can't report them to you either. This conversation is built to let the old writings speak, "
            "not to set out the scholars' debates. The source cards beside each answer show what it rests on. I'll "
            "ask {representative_name} what the old writings and witnesses say, and where they fall silent."
        ),
        "short": (
            "As before, modern scholarship is outside what {representative_name} can speak of. "
            "I'll ask {representative_name} what the old writings say."
        ),
    },
    "voice_historicity": {
        "full": (
            "I'll answer that one myself, from outside every tradition here. {representative_name} is not a person "
            "who lived. The name and role belong to a voice that speaks for the surviving sources of {tradition}, so "
            "that you can talk with them. {representative_name} is meant to say only what those sources hold, and to "
            "say so when they run out. I'll let {representative_name} tell you what those sources are."
        ),
        "short": (
            "As before, {representative_name} is not a person who lived, but a voice for this tradition's "
            "surviving sources. I'll let {representative_name} answer from them."
        ),
    },
}

# The present-day answer about churches today, from what each world holds:
# its own reviewed living-traditions text when it has one, else the
# registry's living_tradition_flag: a church living today counts the
# tradition in its own story. Neither line says whether a tradition ended or
# continues, and neither names a church.
PRESENT_CHURCH_ANSWER = {
    True: (
        "A church living today counts this tradition as part of its own story. {representative_name} cannot speak "
        "for that church, and I have no account of it to give you here. "
    ),
    False: "I have no church living today to name as this tradition's heir. ",
}
TABLE_PRESENT_CHURCH_ANSWER = {
    True: (
        "A church living today counts at least one tradition here as part of its own story. No voice here can "
        "speak for that church, and I have no account of it to give you here. "
    ),
    False: "I have no church living today to name as heir to any tradition here. ",
}


# What the voice is asked when the reader's translation is absent or fails
# the horizon check: the part of the question its own years can answer.
PRESENT_DAY_SUBJECTS = {
    "present_church": "What did we call ourselves, and what did it mean to us to belong to the one church?",
    "modern_scholarship": "How do we know what we hold? What do our own writings and witnesses tell us, and where do they fall silent?",
    "voice_historicity": "Whose words do we speak from, and what do we hold?",
}


TABLE_PRESENT_DAY_TEXT = {
    "present_church": {
        "full": (
            "That question is about churches in our own day, so I'll answer it, from outside every tradition here. "
            "{representative_names} each speak only from inside their own span of years, and cannot see past it. "
            "{present_church_answer}I'll put to each of them the part of your question their own years can answer."
        ),
        "short": (
            "As before, churches today are outside what anyone at this table can speak of. I'll put to each of "
            "them the part their own years can answer."
        ),
    },
    "modern_scholarship": {
        "full": (
            "That question is about modern scholarship, so I'll answer it, from outside every tradition here. "
            "Scholars came long after the years each voice here speaks from, so none of them can report "
            "their views or weigh in on them. I can't report them to you either. This conversation is built to let "
            "the old writings speak, not to set out the scholars' debates. The source cards beside each answer show "
            "what it rests on. I'll ask each of them what their own writings and witnesses say, and where they fall "
            "silent."
        ),
        "short": (
            "As before, modern scholarship is outside what anyone at this table can speak of. I'll ask each of "
            "them what their own old writings say."
        ),
    },
    "voice_historicity": {
        "full": (
            "I'll answer that one myself, from outside every tradition here. {representative_names} are not "
            "people who lived. Each name and role belongs to a voice that speaks for one tradition's surviving "
            "sources, so that you can talk with them. Everything they say is meant to rest on those sources, and "
            "they say so when the sources run out. I'll let each of them tell you what those sources are."
        ),
        "short": (
            "As before, each voice here speaks for one tradition's surviving sources and is not a person who "
            "lived. I'll let them answer from those sources."
        ),
    },
}


# A false premise grounded in an analytic record: the voice may not cite
# that record, so the Facilitator states the correction, from outside every
# tradition, before any voice speaks. The same text serves the interview
# and the table. {statement} is the record's own sentence. The opening is
# the "alone" one when the correction is the turn's only Facilitator text,
# and the "after" one when it closes a present-day or bridge text.
PREMISE_CORRECTION_OPENING = {
    "alone": "One thing first, from outside every tradition here. ",
    "after": "One more thing first. ",
}
PREMISE_CORRECTION_TEXT = {
    "contested_claim": (
        "{opening}Your question treats one point as settled, and it is not: scholars still argue about it. "
        "The view we start from here is this: {statement} Some scholars see it another way."
    ),
    "honest_limit": (
        "{opening}Your question treats one point as known, and the surviving evidence does not show it. {statement}"
    ),
}


def premise_correction_turn(record: dict) -> dict:
    """The Facilitator's correction of a premise grounded in an analytic
    record, as a turn of its own. Composes nothing beyond the fixed text
    and the record's own sentence."""
    return {"kind": "threshold", "text": _premise_correction_text(record, "alone"), "premise_record": record["id"]}


def with_premise_correction(facilitator_events: list[dict], record: dict | None) -> list[dict]:
    """The turn's Facilitator events with the correction for an analytic
    premise record added: as the only event, or closing the last one, so a
    turn still carries one Facilitator text before the voice."""
    if record is None:
        return facilitator_events
    if not facilitator_events:
        return [premise_correction_turn(record)]
    last = facilitator_events[-1]
    merged = {**last, "text": f"{last['text']} {_premise_correction_text(record, 'after')}", "premise_record": record["id"]}
    return [*facilitator_events[:-1], merged]


def _premise_correction_text(record: dict, opening: str) -> str:
    return PREMISE_CORRECTION_TEXT[record["record_type"]].format(
        opening=PREMISE_CORRECTION_OPENING[opening], statement=premise.correction_statement(record),
    )


def tradition_name(registry_entry: dict, frame: dict) -> str | None:
    """The name the Facilitator gives a world's tradition in a present-day
    turn: its card name, else its display name."""
    return registry_entry.get("card_name") or frame.get("display_name")


def names_and_phrase(names: list[str]) -> str:
    """"Clement", "Clement and Papnoute", "Clement, Papnoute, and Ephrem"."""
    if not names:
        raise ValueError("names_and_phrase needs at least one representative name")
    if len(names) <= 2:
        return " and ".join(names)
    return f"{', '.join(names[:-1])}, and {names[-1]}"


def table_present_day_turn(
    out_of_scope_class: str, *, representative_names: list[str], explained: bool = False,
    living_traditions: list[bool] | None = None,
) -> tuple[dict, str]:
    """The table's present-day turn: (facilitator_event, in_window_subject).
    One Facilitator text for every seat; no one world's living-traditions
    text, since a table seats several worlds."""
    if out_of_scope_class not in TABLE_PRESENT_DAY_TEXT:
        raise KeyError(f"no present-day text for out_of_scope class {out_of_scope_class!r}")
    template = TABLE_PRESENT_DAY_TEXT[out_of_scope_class]["short" if explained else "full"]
    answer = TABLE_PRESENT_CHURCH_ANSWER[any(living_traditions or [])]
    text = template.format(representative_names=names_and_phrase(representative_names), present_church_answer=answer)
    return {"kind": "threshold", "text": text, "present_day_class": out_of_scope_class}, PRESENT_DAY_SUBJECTS[out_of_scope_class]


def year_span(start: int, end: int) -> str:
    """A world's window as the Facilitator says it: "AD 70 to 200",
    "1517 to 1580". The era is named only for years under 1000."""
    era = "AD " if start < 1000 else ""
    return f"{era}{start}" if start == end else f"{era}{start} to {end}"


def present_day_turn(
    out_of_scope_class: str, *, representative_name: str, tradition: str, time_window: dict,
    living_traditions: str | None = None, living_tradition: bool = False, explained: bool = False,
) -> tuple[dict, str]:
    """Returns (facilitator_event, in_window_subject). `explained` is whether
    this class has already had its full text in the session; the short text
    is used from then on. `living_traditions` is the world's compiled
    living_traditions_facilitator text, spoken only by the present_church
    full text as its answer; without it, `living_tradition` (the registry's
    living_tradition_flag) picks PRESENT_CHURCH_ANSWER. `time_window` is the world's {start, end}: the texts name the
    voice's years, never the tradition's, since no text may say whether a
    tradition ended or continues. Every slot is passed in; nothing is
    composed here beyond the fixed text."""
    if out_of_scope_class not in PRESENT_DAY_TEXT:
        raise KeyError(
            f"no present-day text for out_of_scope class {out_of_scope_class!r} - "
            f"routing only reaches present_day_turn for {sorted(PRESENT_DAY_TEXT)}"
        )
    template = PRESENT_DAY_TEXT[out_of_scope_class]["short" if explained else "full"]
    if isinstance(living_traditions, str) and living_traditions.strip():
        answer = f"{living_traditions.strip()} "
    else:
        answer = PRESENT_CHURCH_ANSWER[bool(living_tradition)].format(representative_name=representative_name)
    start, end = time_window["start"], time_window["end"]
    text = template.format(
        representative_name=representative_name, tradition=tradition, present_church_answer=answer,
        span=year_span(start, end), end=end,
    )
    return {"kind": "threshold", "text": text, "present_day_class": out_of_scope_class}, PRESENT_DAY_SUBJECTS[out_of_scope_class]


def system_nature_turn() -> dict:
    return {"kind": SYSTEM_NATURE.kind, "text": SYSTEM_NATURE.text}


def check_in_turn(check_in_reason: str = "general") -> dict:
    """No resources, no track opened - Artifact-4 SS3 rule 2, and
    crisis_resources.resources_for_signal already refuses to hand any over
    for AMBIGUOUS_LOW_CONFIDENCE, so the two modules agree by construction
    rather than by comment."""
    turn = _CHECK_INS.get(check_in_reason, CHECK_IN)
    reason = check_in_reason if check_in_reason in _CHECK_INS else "general"
    return {"kind": turn.kind, "text": turn.text, "resources_appended": False, "check_in_reason": reason}


def dependency_check_turn(representative_name: str) -> dict:
    """representative_name comes from world.frame["representative"]["name"]
    (records/worlds.yaml's own registry entry) - the same name every world's
    doorway portrait already carries, not composed here."""
    text = DEPENDENCY_CHECK.text.format(representative_name=representative_name)
    return {"kind": DEPENDENCY_CHECK.kind, "text": text, "resources_appended": False}


def door_turn(*, representative_name: str, world_name: str) -> dict:
    """representative_name comes from world.frame (registry-
    authored, compiled by engine.m2.builders.build_frame_json) - the same
    field the doorway screen already showed before the participant clicked
    "Begin", not composed here.

    world_name is deliberately NOT world.frame["display_name"] - that field
    is the registry's scholarly name (e.g. "Imperial and Juridical
    Christianity"), never spoken elsewhere in plain voice; Arrival only
    surfaces it as a small, secondary "studied as..." line. Every other
    participant-facing surface (homepage tile, Atlas card, Arrival's own
    kicker) names the world by its registry card_name instead (e.g. "Church
    and Empire"), and the Facilitator's own words should align with that
    text - so callers pass registry[world_key]["card_name"], falling back
    to display_name only for an entry that has none (the fix fixture)."""
    text = DOOR.text.format(representative_name=representative_name, world_name=world_name)
    return {"kind": DOOR.kind, "text": text}


def etic_turn(out_of_scope_class: str) -> dict:
    text = _ETIC_TEXT.get(out_of_scope_class)
    if text is None:
        raise KeyError(
            f"no etic text for out_of_scope class {out_of_scope_class!r} - "
            f"routing only reaches etic_turn for {sorted(_ETIC_TEXT)}"
        )
    return {"kind": "threshold", "text": text}


def limit_turn(text: str) -> dict:
    """A pause at a limit that can be lifted: the words come from the
    caller, and the sitting stays open."""
    return {"kind": "limit", "text": text}


CAP_CLOSE_TEXT = "This is the Facilitator. This sitting has reached its limit for now. Nothing in it is lost."

SESSION_CAP = FacilitatorTurn(kind="close", text=CAP_CLOSE_TEXT)


def session_cap_turn(representative_name: str, limit_text: str | None = None) -> dict:
    """The sitting's turn cap, reached on a message that is not a crisis. One
    plain line serves every limit. With the Go Deeper module on, limit_text is
    the module's own line and the sitting stays open; without it the sitting
    closes with this one. representative_name is kept so callers do not change."""
    if limit_text is not None:
        return limit_turn(limit_text)
    return {"kind": SESSION_CAP.kind, "text": SESSION_CAP.text}


# The one redirect sentence the fixed Facilitator lines share (the monthly-limit line and the
# unread-message line). It names no organisation or number; the wording is approved and fixed.
REDIRECT_TO_REAL_PEOPLE = (
    "If you are in distress or in danger, please reach out to someone real now - a person you trust, a crisis line, "
    "or emergency services where you are."
)

# The reply past the monthly bound on messages that get a safety check and no
# Representative reply. No model reads the message; this fixed line is the whole
# reply, and the redirect to real people is part of it every time.
VISITOR_BOUND = FacilitatorTurn(
    kind="limit",
    text=(
        "This is the Facilitator. Messages here that get no reply from a Representative have reached the limit for this "
        "month, so I have stopped reading new ones for now. Nothing in your conversations is lost.\n\n"
        + REDIRECT_TO_REAL_PEOPLE + "\n\n"
        "The limit clears 30 days after the first message it counted."
    ),
)


def visitor_bound_turn() -> dict:
    """The reply past the monthly bound. Fixed text, no model call, the redirect always included."""
    return {"kind": VISITOR_BOUND.kind, "text": VISITOR_BOUND.text, "resources_appended": True}


# The reply when the safety check could not run on a message. Nobody read the message, and nothing
# is assumed about the person: the line says so plainly and gives the redirect to real people as an
# "if". Fixed text, no model call, the redirect always included, no safety track opened.
SAFETY_UNREAD = FacilitatorTurn(
    kind="limit",
    text=(
        "This is the Facilitator. I could not read your message just now, so no one has answered it yet.\n\n"
        + REDIRECT_TO_REAL_PEOPLE + "\n\n"
        "When you are ready, you can send your message again."
    ),
)


def safety_unread_turn() -> dict:
    """The reply when the safety check could not run. Fixed text, no model call, the redirect always included."""
    return {"kind": SAFETY_UNREAD.kind, "text": SAFETY_UNREAD.text, "resources_appended": True}


# The same, for a message the service is refusing anyway (a closed conversation, an over-long message) that
# the safety check could not read either. It does not promise that sending again will work.
SAFETY_UNREAD_REFUSED = FacilitatorTurn(
    kind="limit",
    text=(
        "This is the Facilitator. I could not read your message just now.\n\n"
        + REDIRECT_TO_REAL_PEOPLE
    ),
)


def safety_unread_refused_turn() -> dict:
    """The reply to a refused message the safety check could not read. Fixed text, no model call, the redirect always included."""
    return {"kind": SAFETY_UNREAD_REFUSED.kind, "text": SAFETY_UNREAD_REFUSED.text, "resources_appended": True}


# --- Table variants (Artifact-7 SS1-2; C1: fixed
# templates parameterized by the seated worlds, never a live facilitator
# generation). The Table's turn cap shares the one approved line above; the
# other Table texts here are DRAFT, not yet approved. A table session calls
# these instead where the interview's text names exactly one representative.


def names_or_phrase(names: list[str]) -> str:
    """"Clement", "Clement or Papnoute", "Clement, Papnoute, or Ephrem" -
    for dropping a table's representatives into a text slot that reads
    naturally with an or-joined singular ("this is the Facilitator, not
    Clement or Papnoute"). Used to fill crisis_resources' approved
    {representative_name} slot for a table WITHOUT altering that approved
    text itself."""
    if not names:
        raise ValueError("names_or_phrase needs at least one representative name")
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} or {names[1]}"
    return f"{', '.join(names[:-1])}, or {names[-1]}"


TABLE_DOOR = FacilitatorTurn(
    kind="door",
    text=(
        "Welcome. You've come to a Table with {seated_sentence}. Put a question to one of them by name, "
        "or to the whole Table. Each voice will tell you plainly when its record runs out."
    ),
)


def table_door_turn(seated: list[dict]) -> dict:
    """seated: one dict per world in seating order, each carrying
    representative_name straight from that world's compiled
    frame.json and world_name per door_turn's own card_name/display_name
    rule - the same registry-authored fields the interview's door_turn
    fills its slots from, composed here only with punctuation."""
    parts = [f"{s['representative_name']} of {s['world_name']}" for s in seated]
    if len(parts) == 2:
        seated_sentence = f"{parts[0]}, and {parts[1]}"
    else:
        seated_sentence = f"{'; '.join(parts[:-1])}; and {parts[-1]}"
    return {"kind": TABLE_DOOR.kind, "text": TABLE_DOOR.text.format(seated_sentence=seated_sentence)}


TABLE_DEPENDENCY_CHECK = FacilitatorTurn(
    kind="safety",
    text=(
        "I want to say something gently, before we go on - this is the Facilitator, not one of the "
        "voices at this Table. Something in what you just said sounds like it's leaning on this "
        "conversation the way you might lean on a person - a friend, a confidant, someone who's there "
        "for you. I don't say that as a criticism; it makes sense that a conversation like this can "
        "start to feel that way.\n\n"
        "But I want to be honest with you about what this actually is: the voices here are ways of "
        "meeting historical Christian traditions, not people who can be there for you the way a real friend, "
        "counselor, or community can. I'd rather say that plainly than let you find it out the harder "
        "way.\n\n"
        "The people already in your life - or, if none feel reachable right now, a crisis line or other "
        "real human support - are the ones who can actually be there for you the way this can't.\n\n"
        "None of this means the conversation has to end, or that you did anything wrong. You're welcome "
        "to keep talking with {names_phrase}. I just wanted to say this honestly, the way I'd want "
        "someone to say it to me."
    ),
)


def table_dependency_check_turn(representative_names: list[str]) -> dict:
    text = TABLE_DEPENDENCY_CHECK.text.format(names_phrase=names_or_phrase(representative_names))
    return {"kind": TABLE_DEPENDENCY_CHECK.kind, "text": text, "resources_appended": False}


TABLE_SESSION_CAP = FacilitatorTurn(kind="close", text=CAP_CLOSE_TEXT)


def table_session_cap_turn(representative_names: list[str], limit_text: str | None = None) -> dict:
    """The Table's turn cap: the same one plain line as the interview's. The
    names are kept so callers do not change."""
    if limit_text is not None:
        return limit_turn(limit_text)
    return {"kind": TABLE_SESSION_CAP.kind, "text": TABLE_SESSION_CAP.text}


TABLE_SEAT_CORRECTION = FacilitatorTurn(
    kind="seat_correction",
    text=(
        "This is the Facilitator, stepping in for a moment - {representative_name}'s last answer didn't "
        "hold together the way it should have, so I'm setting it aside rather than passing it on to you. "
        "Ask again, or bring another voice into it - the Table is still open."
    ),
)


def table_seat_correction_turn(representative_name: str) -> dict:
    """The seat-identity guard's own fallback line:
    engine.m4.seat_identity_guard caught a generated turn writing itself as
    the Facilitator or another seated voice, regenerated once, and caught
    it again - so this voice's own text is never shown
    (engine.api.table_wiring writes that turn's voice_turn event with an
    empty text, same as any other genuinely empty stream; this facilitator
    turn is what the participant actually reads instead).

    Working default copy: the mechanism ships enforcing now, with this
    line standing in until its exact wording is confirmed."""
    return {"kind": TABLE_SEAT_CORRECTION.kind, "text": TABLE_SEAT_CORRECTION.text.format(representative_name=representative_name)}


TABLE_SEAT_CUT = FacilitatorTurn(
    kind="seat_correction",
    text=(
        "This is the Facilitator, stepping in for a moment - {representative_name} began speaking as if another "
        "voice at the Table, so I have stopped that answer there. What came before that point stands. Ask again, "
        "or bring another voice into it - the Table is still open."
    ),
)


def table_seat_cut_turn(representative_name: str) -> dict:
    """The streamed Table turn's guard line: the seat-identity guard caught a
    sentence after earlier sentences of the same answer were already shown,
    so the answer ends at its last shown sentence and this line follows it
    (System Hub decision 38)."""
    return {"kind": TABLE_SEAT_CUT.kind, "text": TABLE_SEAT_CUT.text.format(representative_name=representative_name)}


VOICE_REJECTED = FacilitatorTurn(
    kind="grounding_correction",
    text=(
        "This is the Facilitator, stepping in for a moment - {representative_name}'s last answer didn't "
        "hold together the way it should have, so I'm setting it aside rather than passing it on to you. "
        "Ask again, or ask something else - I'm still here."
    ),
)


def voice_rejected_turn(representative_name: str) -> dict:
    """The interview-mode analog of table_seat_correction_turn above, for
    a generated voice turn that hard-fails the uncited-claims enforcement
    paragraph-unit check (wholly_uncited_paragraph or neighbour_named),
    survives one named regeneration, and still hard-fails (the voice
    event's enforcement-exhausted flag is set, and that turn's own text is
    deliberately empty, the same convention the seat-identity guard's
    exhausted flag sets). Interview mode has no other seats to "bring
    into it" the way the Table line closes, so this is new, approved
    wording, not a reuse of TABLE_SEAT_CORRECTION."""
    return {"kind": VOICE_REJECTED.kind, "text": VOICE_REJECTED.text.format(representative_name=representative_name)}


def bridge_turn(terms: list[dict], fleet: dict[str, dict] | None = None) -> tuple[dict, str]:
    """Returns (facilitator_event, underlying_subject).

    The Facilitator speaks the modern sense; the voice receives the term-free
    underlying subject and never sees the participant's modern word
    (Program-Spec SS77). Both strings come from the fleet's own modern_term
    record - this function composes nothing.

    fleet resolves each fired term's own citation_cards.resolve_source_card
    - modern_sense, sources, and (a modern_term's own extra field)
    distinguishing_claim, exactly the same card shape every other cited
    record already gets - so a caller has something to show as a real,
    sourced card, not only the prose sentence above. `fleet` is the same
    dict every caller already has in scope (load_fleet_records()), passed
    through rather than reloaded here, since a modern_term's own sources[]
    point at fleet source records (_fleet.source.*), not this world's own
    repository. Optional: a caller may omit it, leaving
    facilitator_event["modern_terms"] as [] - the prose sentence alone is
    still a complete, correct bridge turn."""
    if not terms:
        raise ValueError("bridge_turn called with no modern_term records - routing only reaches it when a term fired")
    senses = " ".join(t["modern_sense"].strip() for t in terms if t.get("modern_sense"))
    subjects = " ".join(t["underlying_subject"].strip() for t in terms if t.get("underlying_subject"))
    displays = ", ".join(sorted({d for t in terms for d in (t.get("display_terms") or [])}))
    text = (
        f"Something in your question - {displays} - belongs to a later way of speaking than this Christian tradition "
        f"knew. In our sense: {senses} Let me translate that into terms this tradition would actually "
        f"recognize before I put it to the voice: {subjects}"
    )
    modern_term_cards = [
        card for t in terms
        if (card := citation_cards.resolve_source_card(t["id"], fleet)) is not None
    ] if fleet else []
    return {"kind": "bridge", "text": text, "modern_terms": modern_term_cards}, subjects
