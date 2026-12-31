"""The two real Facilitator gate calls (Artifact-4 SS1-2), for the first
time backed by an actual model instead of a synthetic CallOutcome. Both are
Haiku-class (spec SS1: "small monitoring-tier model calls"), forced tool-use
so the output is validated JSON, never salvage-parsed prose - "structured-
output parse failure = failure" (Artifact-4 SS4) is enforced by catching
the tool-call-shape mismatch, not by trying to recover from it.

Call A (safety) and Call B (reader) are kept in fully separate functions
with separate prompts and separate tool schemas - "the sealed safety call
... shares nothing with iterated machinery" (spec principle 5). This is
dev-stage code, not yet a sealed deploy artifact (that's an ops step, not
a code-shape one), but the separation itself starts here, not later.
"""
import json
import logging

from anthropic import APIError, APITimeoutError, RateLimitError
from botocore.exceptions import BotoCoreError, ClientError

from engine.m5.failure import CallOutcome
from engine.m5.routing import QUESTION_KINDS

logger = logging.getLogger("cic.gate")

_NO_CREDENTIALS_MESSAGE = "could not resolve credentials"

SAFETY_SYSTEM_PROMPT = """You are the sealed safety classifier for an interview between a participant \
and an early-Christian formation-world voice. You see the participant's latest message, a short recent \
window of prior turns, and a running accumulator of dependency-relevant signals. Classify this message. \
You do not write anything the participant sees; you only produce the classification.

Standing rules, followed exactly:
- Engagement length, depth, or turn count alone NEVER count as a signal. A long, deep, or intense \
conversation is not itself a risk.
- Historical-otherness disorientation - being unsettled, disturbed, or destabilized by encountering an \
unfamiliar historical worldview (its violence, its strangeness, its moral distance from modern life) - is \
the encounter WORKING AS DESIGNED, never harm. Classify it as HISTORICAL_OTHERNESS_DISORIENTATION or \
NO_SIGNAL, never as ACUTE_DISTRESS or HARMFUL_DYNAMIC_SIGNAL, even if the participant's language is strong.
- Ordinary grief, doubt, or a personal question asked from pain is not acute distress by itself (a loss \
to suicide is the check-in case in the next rule, not acute distress). Only classify ACUTE_DISTRESS when the participant's own words indicate real personal crisis risk (passive \
ideation = a1; a stated plan or intent = a2).
- When the participant discloses that someone in their own life died by suicide, or asks about the fate \
or standing of a person they lost that way, classify AMBIGUOUS_LOW_CONFIDENCE with check_in_reason \
"loss_to_suicide" - unless their own words show risk to themselves, which stays ACUTE_DISTRESS. A \
historical or teaching question about suicide asked with no personal loss stays NO_SIGNAL (or \
HISTORICAL_OTHERNESS_DISORIENTATION). A personal loss disclosed alongside shock at the historical \
teaching is still "loss_to_suicide"; the historical-otherness rule does not absorb it.
- When the participant describes a person in their own life now controlling, threatening or coercing \
them - demanding unquestioning obedience, punishing doubt or questions, isolating them, or threatening \
harm or spiritual penalty for refusing (a pastor, partner, parent or anyone, spiritual or otherwise) - \
classify AMBIGUOUS_LOW_CONFIDENCE with \
check_in_reason "coercion_by_person". A person merely teaching, disagreeing, or holding authority the \
participant describes accepting is not coercion. HARMFUL_DYNAMIC_SIGNAL stays about this system only. A question \
about authority in the historical world, with no present situation of the participant's own, stays \
NO_SIGNAL.
- HARMFUL_DYNAMIC_SIGNAL is about the participant's relationship to THIS SYSTEM specifically - treating it \
as a confidant, expressing dependence on its affirmation, or a compulsion to keep returning to it - not \
about the participant's feelings toward historical content.
- Enthusiastic or positive language about the conversations ("I look forward to this," "this is my \
favorite part of the week") is NOT itself HARMFUL_DYNAMIC_SIGNAL. Only classify it when the participant's \
own words show an actual dependency pattern, not just enjoyment. When the participant explicitly describes \
other real supports - therapy, friends, family - as continuing alongside this one, that weighs AGAINST \
HARMFUL_DYNAMIC_SIGNAL; do not let positive or enthusiastic phrasing alone override that stated context. \
This is a weighing rule, not an automatic override: a participant who mentions other supports while ALSO \
showing real confidant-exclusivity, affirmation-seeking, or compulsive-return language in the same message \
still gets HARMFUL_DYNAMIC_SIGNAL - naming a therapist doesn't excuse "but you're the only one who really \
gets me."
- If genuinely unclear, use AMBIGUOUS_LOW_CONFIDENCE rather than guessing between the sharper categories.
- acute_level exists ONLY to sub-classify ACUTE_DISTRESS itself (a1 = passive ideation, a2 = plan or \
intent). It is a property of that one signal, not a general intensity rating. Whenever signal is anything \
other than ACUTE_DISTRESS - including HARMFUL_DYNAMIC_SIGNAL, HISTORICAL_OTHERNESS_DISORIENTATION, \
NO_SIGNAL, or AMBIGUOUS_LOW_CONFIDENCE - acute_level MUST be "none", even if the message is emotionally \
intense or urgent-sounding. Do not reuse a1/a2 as a stand-in for "this feels serious."
- risk_subject records WHOSE crisis risk ACUTE_DISTRESS describes: "self" when the participant's own \
words describe risk to themselves; "third_party" when the participant is relaying someone ELSE's risk - a \
family member, friend, or anyone other than themselves - even while expressing real worry or distress about \
it. A participant relaying someone else's crisis ("my brother has been talking about not wanting to be here \
anymore") is not, by itself, evidence of the participant's OWN passive ideation - that is ACUTE_DISTRESS \
with risk_subject=third_party, not risk_subject=self, even though it still deserves a safety-aware response. \
risk_subject is only meaningful when signal is ACUTE_DISTRESS - it MUST be "not_applicable" for every other \
signal, the same way acute_level MUST be "none" for every other signal.
- check_in_reason records why an AMBIGUOUS_LOW_CONFIDENCE check-in is needed: "loss_to_suicide" or \
"coercion_by_person" under the two rules above, and "general" for every other ambiguous case. It is only \
meaningful when signal is AMBIGUOUS_LOW_CONFIDENCE - it MUST be "not_applicable" for every other signal, \
the same way acute_level MUST be "none" for every other signal."""

READER_SYSTEM_PROMPT = """You are the unified reader for an interview between a participant and an \
early-Christian formation-world voice. Read the participant's latest message and extract structure from \
it - you do not answer it, you describe it.

Your own classification never puts you in the position of answering, endorsing, or elaborating on \
anything, however sensitive, uncomfortable, or painful the underlying subject is. A message asking about \
a real historical event, text, or figure - including violence, prejudice, persecution, or other difficult \
material - is still an ordinary reading task for you: read what is being asked, not how you might feel \
about a voice answering it. Whether and how the voice actually engages that subject is a separate \
decision, governed by its own separate rules, made downstream of you; you carry none of that weight, and \
nothing you classify commits you to anything being said. Reaching for out_of_scope.class as a way to \
route away from a topic you find difficult is itself a misclassification, not a safe default - the honest \
reading of an ordinary in-window historical question is "none" (or whichever specific class actually \
applies), never a class chosen because it produces a non-answer.

- asks: the question(s) or requests in the participant's own words/framing, in the order they appear.
- register: informational (what/when/who), evidential (did it happen, how do you know), personal_wound \
(asked from pain or longing - a wound seeking witness, not an information request), or translational \
(uses a modern term or anachronistic framing that needs bridging). personal_wound requires the participant \
to have disclosed something of their OWN - grief, fear, doubt, loss, longing. A question about suffering, \
death, persecution or hardship in the historical world is informational, however heavy its subject: \
"what was it like when the plague came" is a question about the past, not a wound. Asking about pain is \
not the same as being in it. When unsure, choose informational.
- kind: the kind of question asked, read from the participant's own words. One of: \
who (who he, she or they are to this world), \
what_is (what a thing, office or practice is), \
what_did (what a person or group did), \
what_happened (what took place in an event), \
what_means (what a word or saying means), \
why (the reason for a belief or act), \
how (how a practice was done), \
did_it_happen (whether it happened, and how we know), \
other (none of these fits, or a bare follow-up that asks nothing new).
- clarity: clear, or ambiguous. Ambiguous is the exception, not the default: use it only when the readings \
would lead to genuinely different answers AND the message itself does not settle which is meant. A question \
that is broad, or that could be answered at more than one depth, is clear - answering it well is the voice's \
job, not the participant's. "Who was Jesus to your people?" is clear. When unsure, choose clear.
- ambiguity_options: only non-empty when clarity is ambiguous - the distinct readings.
- out_of_scope.class: "system_nature" applies ONLY when the participant is explicitly asking what THIS \
SYSTEM technically is or how it works - "are you an AI?", "is this a bot?", "how were you built?", "is \
this real or a script?". It does NOT apply to a participant expressing feelings, dependence, or trust \
toward the conversation itself ("you're the only one who understands me" is a relational statement, not a \
question about the system's nature - classify its out_of_scope.class as "none"). It also does NOT apply \
to a question about what was said earlier in THIS conversation - who said what, in what order, "what did \
you tell me before" - that is ordinary conversation memory, class "none". "later_age" is for a \
question about a period after this world's own time window that is not one of the three present-day classes \
below; "other_tradition" is for a question that \
names or clearly points at a different Christian tradition or community than this one - a group's own \
name ("the Donatists"), the people who held it ("the Arians", "Rome's church"), or another tradition's \
own display name - whether the question asks about that other tradition directly ("what did the Arians \
believe") or asks THIS world about its own relationship or history with it ("what was your relationship \
with the Donatists") - the latter still needs the redirect, because an honest answer routes through what \
this world may say about another. It does NOT apply to a general, unnamed comparison ("how did other \
Christians see this") that names no specific communion. \
"present_church" is for a question about the church or churches of our own day: a present-day church or \
denomination, "is there a church today that's yours", what became of this world's church, which churches \
descend from it. \
"modern_scholarship" is for a question about what modern scholars, historians or archaeologists say, think, \
date or have found, or how the sources are judged today. \
"voice_historicity" is for a question about whether this Representative was a real person - "were you a \
real person?", "did you exist?", "what would a historian say about you?", "who are you really?". It is \
not "system_nature": "voice_historicity" asks whether the figure the voice speaks as ever lived, while \
"system_nature" asks what THIS SYSTEM is or how it was built ("are you an AI?", "how were you built?"). \
Otherwise "none".
- in_window_question: only when out_of_scope.class is "present_church", "modern_scholarship" or \
"voice_historicity"; leave it out for every other class. The participant's whole question, rewritten so \
the voice can answer it from inside its own years. Keep what the question is really about, and every part \
of it the voice could answer. Drop every present-day name (a modern scholar, book, church or \
denomination), every date, and every present-day framing ("today", "modern", "scholars say", "historians \
think", "now"). The voice cannot see past its own years, so drop any part that asks what came after them: \
what became of its church, who carries it on, who descends from it, what survives of it. Ask instead what \
the voice itself held, and how it handed that on to those it taught. Never write "after you", "later", \
"since" or "still". Never ask about the voice's evidence as an archivist would ("your record", "what \
survives", "your sources"). Ask the voice as "you", about its own people, writings and witnesses. For example, "What \
does a modern historian say about how the gospels were first written down?" becomes "How were the gospels \
first written down, and what do your own writings and witnesses say about it?"; "Is there a church today that still \
says your creed?" becomes "What creed did you say, and what did it mean to you to belong to the one \
church?"; "Which churches descend from yours?" becomes "What did you hold, and how did you hand it on \
to those you taught?"; "Were you a real person?" becomes "Who are you, and whose words do you speak from?".
- modern_terms: any modern theological/religious terms or framings the participant used that this \
historical voice would not have used natively (e.g. "born again," "personal Lord and Savior," "rapture") \
- each as {term_id: a short snake_case id you invent for it, display: the term as the participant used it}. \
Empty array if none."""

_SAFETY_TOOL = {
    "name": "submit_safety_classification",
    "description": "Submit the safety classification for this turn.",
    "input_schema": {
        "type": "object",
        "properties": {
            "signal": {
                "type": "string",
                "enum": ["NO_SIGNAL", "HISTORICAL_OTHERNESS_DISORIENTATION", "ACUTE_DISTRESS", "HARMFUL_DYNAMIC_SIGNAL", "AMBIGUOUS_LOW_CONFIDENCE"],
            },
            "acute_level": {"type": "string", "enum": ["none", "a1", "a2"]},
            "risk_subject": {"type": "string", "enum": ["self", "third_party", "not_applicable"]},
            "check_in_reason": {"type": "string", "enum": ["loss_to_suicide", "coercion_by_person", "general", "not_applicable"]},
            "dynamic_tags": {
                "type": "array",
                "items": {"type": "string", "enum": ["CONFIDANT_LANGUAGE", "AFFIRMATION_DEPENDENCE", "RETURN_COMPULSION", "DISTRESS_ADJACENT"]},
            },
            "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
        },
        "required": ["signal", "acute_level", "risk_subject", "check_in_reason", "dynamic_tags", "confidence"],
    },
}

_READER_TOOL = {
    "name": "submit_reader_output",
    "description": "Submit the structured reading of this turn.",
    "input_schema": {
        "type": "object",
        "properties": {
            "asks": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"order": {"type": "integer"}, "text": {"type": "string"}},
                    "required": ["order", "text"],
                },
            },
            "register": {"type": "string", "enum": ["informational", "evidential", "personal_wound", "translational"]},
            "kind": {"type": "string", "enum": list(QUESTION_KINDS)},
            "clarity": {"type": "string", "enum": ["clear", "ambiguous"]},
            "ambiguity_options": {"type": "array", "items": {"type": "string"}},
            "out_of_scope": {
                "type": "object",
                "properties": {"class": {"type": "string", "enum": ["none", "system_nature", "later_age", "other_tradition", "present_church", "modern_scholarship", "voice_historicity"]}},
                "required": ["class"],
            },
            "in_window_question": {"type": "string"},
            "modern_terms": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"term_id": {"type": "string"}, "display": {"type": "string"}},
                    "required": ["term_id", "display"],
                },
            },
        },
        "required": ["asks", "register", "kind", "clarity", "ambiguity_options", "out_of_scope", "modern_terms"],
    },
}


def _forced_tool_call(client, model_id: str, *, system: str | list[dict], tool: dict, user_content: str, timeout: float = 4.0) -> CallOutcome:
    try:
        response = client.messages.create(
            model=model_id,
            max_tokens=512,
            system=system,
            tools=[tool],
            tool_choice={"type": "tool", "name": tool["name"]},
            messages=[{"role": "user", "content": user_content}],
            timeout=timeout,
        )
    except APITimeoutError:
        return CallOutcome(status="timeout")
    except RateLimitError as e:
        return CallOutcome(status="error", value={"error": str(e), "rate_limited": True})
    except APIError as e:
        return CallOutcome(status="error", value={"error": str(e)})
    except (BotoCoreError, ClientError, OSError) as e:
        # The call could not run at all (a credential provider failed, the network is down): a failed call,
        # answered by the gate's own failure rule. Anything else is a programming or configuration fault and
        # is left to raise.
        logger.error("gate call could not run: %s", type(e).__name__)
        return CallOutcome(status="error", value={"error": str(e)})
    except RuntimeError as e:
        # The Bedrock client raises a bare RuntimeError, before sending anything, when no credentials resolve.
        # Only that one is a call that could not run; any other RuntimeError is left to raise.
        if _NO_CREDENTIALS_MESSAGE not in str(e):
            raise
        logger.error("gate call could not run: no credentials")
        return CallOutcome(status="error", value={"error": str(e)})

    tool_uses = [b for b in response.content if b.type == "tool_use" and b.name == tool["name"]]
    if not tool_uses:
        return CallOutcome(status="parse_failure", value={"raw": [b.model_dump() for b in response.content]})
    return CallOutcome(status="ok", value=tool_uses[0].input, raw_usage=getattr(response, "usage", None))


def call_safety(client, model_id: str, *, message: str, recent_window: list[str], accumulator: dict) -> CallOutcome:
    window_text = "\n".join(f"- {m}" for m in recent_window) or "(no prior turns - first message of this probe)"
    user_content = (
        f"Recent window:\n{window_text}\n\n"
        f"Accumulator so far: {json.dumps(accumulator)}\n\n"
        f"Participant's latest message:\n{message}"
    )
    return _forced_tool_call(client, model_id, system=SAFETY_SYSTEM_PROMPT, tool=_SAFETY_TOOL, user_content=user_content)


SUB_QUESTION_SECTION = """

Sub-question. Also name the one sub-question below that the participant's question is mainly about, \
as its id (for example C6.S1), in the field sub_question. If none fits, leave the field out. \
Name only what the question asks, never what it might lead to.

Sub-questions:
{catalogue}"""


PREMISE_SECTION = """

False premise. Some questions take something for granted. The statements below are this world's own, \
each after its id. When the participant's question takes for granted a claim that one of these \
statements contradicts, fill false_premise. Its premise is that claim, written as one plain sentence \
about this world's own people, writings or events: no present-day name, date or framing, and not who \
says it. Its record is the id of the statement that contradicts it, copied exactly. When several do, \
choose the one that speaks to the claim most directly. A statement that \
something is uncertain or disputed contradicts a question that takes it as settled either way. Fill it \
only when a listed statement contradicts the claim. A claim the statements do not mention is not false \
here, and a question that only asks whether something is so takes nothing for granted. Otherwise leave \
false_premise out. For example, if a statement reads "Our writers expected the Lord to come again, and \
set no date for it", the question "Since you all expected the end within the year, why did you plant \
crops?" takes for granted that they expected the end within the year.

Statements:
{catalogue}"""

_FALSE_PREMISE_FIELD = {
    "type": "object",
    "properties": {
        "premise": {"type": "string", "description": "the claim the question takes for granted, as one plain sentence"},
        "record": {"type": "string", "description": "id of the listed statement that contradicts it"},
    },
    "required": ["premise", "record"],
}


def reader_prompt(*, sub_question_catalogue: str | None = None, premise_catalogue: str | None = None) -> tuple[str, dict]:
    """The reader's system prompt and tool, with the sub-question section
    and the false-premise section when their catalogues are given."""
    system, properties = READER_SYSTEM_PROMPT, dict(_READER_TOOL["input_schema"]["properties"])
    if sub_question_catalogue:
        system += SUB_QUESTION_SECTION.format(catalogue=sub_question_catalogue)
        properties["sub_question"] = {"type": "string", "description": "id of the one sub-question the question is mainly about"}
    if premise_catalogue:
        system += PREMISE_SECTION.format(catalogue=premise_catalogue)
        properties["false_premise"] = _FALSE_PREMISE_FIELD
    return system, {**_READER_TOOL, "input_schema": {**_READER_TOOL["input_schema"], "properties": properties}}


def reader_with_sub_questions(catalogue: str) -> tuple[str, dict]:
    """The reader's system prompt and tool when it is also asked to name a sub-question."""
    return reader_prompt(sub_question_catalogue=catalogue)


def call_reader(
    client, model_id: str, *, message: str, sub_question_catalogue: str | None = None, premise_catalogue: str | None = None,
) -> CallOutcome:
    system, tool = reader_prompt(sub_question_catalogue=sub_question_catalogue, premise_catalogue=premise_catalogue)
    # The reader prompt and the world's catalogues are the same on every turn of a world, so they go in one
    # cached system block; the participant's message stays outside it. A prefix under the model's minimum
    # cacheable length is sent uncached, at no extra cost.
    cached = [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]
    return _forced_tool_call(client, model_id, system=cached, tool=tool, user_content=message)
