"""The per-turn preparation for a voice-generation call
(engine.m4.turn._run_ordinary_voice_turn): the evidence-assembled user
message and the private directive built for the turn. Every function here
is a pure transform over already-loaded world data and already-computed
routing state - no model call, no store write, byte-identical inputs always
produce byte-identical outputs.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field, replace

from engine.m1.loader import load_fleet_records
from engine.m4 import evidence
from engine.m4.name_bridge import find_figures_used, spoken_name
from engine.m4.rhythm import RhythmTally, asks_for_the_words
from engine.m4 import bound_draft, fit_step, passage_offer
from engine.m4.story_placement import story_lines, with_placeable_stories
from engine.m4.world_loader import LoadedWorld
from engine.m5.routing import Directive

# The same sentence as engine.m4.uncited_claims.R26_HONEST_LIMIT_SENTENCE,
# which that module's allowed-uncited detection matches exactly
# (case-insensitive); _other_tradition_directive's docstring says why the two
# must stay identical. This module keeps its own copy.
R26_HONEST_LIMIT_SENTENCE = "We have no word of our own about that Christian tradition."


def _revealed_excerpts_block(revealed_excerpts: list[tuple[str, str]] | None) -> str | None:
    """The tradition-pivot rule's condition (b) and third-source
    quoted-lines block: exactly what this
    conversation has said about the named tradition, speaker by speaker,
    word for word (engine.m4.uncited_claims.conversation_revealed_
    excerpts). A separate, labelled block in the private directive - never
    folded into history, which keeps engine.api.wiring.history_from_
    transcript's own Facilitator exclusion intact. None when nothing has
    been said."""
    if not revealed_excerpts:
        return None
    lines = "\n".join(f'- {who}: "{sentence}"' for who, sentence in revealed_excerpts)
    return (
        "What this conversation has actually said about that tradition, word for word:\n"
        f"{lines}\n"
        "That is everything you have been told about it here. Use nothing beyond these words."
    )


def _pivot_scope_clause(known_in_window: bool | None, *, has_excerpts: bool, seated: bool = False) -> str:
    """The tradition-pivot rule for the pivot - which part of this world's
    own record the answer comes from - on a question naming a tradition
    the record does not cover. known_in_window is engine.m4.uncited_claims.
    tradition_known_in_window's result (condition (a), under its
    asymmetric reading); None means the question named no registry
    tradition at all (e.g. "the Arians"), so nothing establishes the
    knowledge either way and the text says only that. has_excerpts is
    condition (b): the quoted-lines block rides alongside. seated: the
    named tradition's own chair is at this table, and everything it says
    is itself something this conversation told the voice (the third-source
    rule), named
    or not - so its speech is a source alongside the quoted lines, as the
    seated branch's own text already allows. Neither condition: the
    question's own words alone. Every branch keeps the
    rule's standing limit - content about the other tradition never
    enters the answer from outside the record."""
    sources = ["the question's own words"]
    if seated:
        sources.append("what that chair has said")
    if has_excerpts:
        sources.append("the lines quoted below")
    sources_text = sources[0] if len(sources) == 1 else f"{', '.join(sources[:-1])} and {sources[-1]}"
    if known_in_window:
        return (
            "Your own world could have known of that tradition in its own time, so you may let that knowledge "
            "guide which part of your own record you answer from. It never lets you say anything about that "
            "tradition itself beyond what your own records hold and what this conversation has told you."
        )
    if known_in_window is False:
        opening = "That tradition arose after your own world's time, so you cannot have known of it."
    else:
        opening = "Nothing establishes that your own world knew of that tradition in its own time."
    return (
        f"{opening} Choose which part of your own record to answer from using only {sources_text} - "
        "never outside knowledge of that tradition."
    )


def _other_tradition_directive(
    evidence_record_ids: list[str] | None = None,
    *,
    tradition_seated: bool = False,
    tradition_seated_name: str | None = None,
    repeat_turn: bool = False,
    known_in_window: bool | None = None,
    revealed_excerpts: list[tuple[str, str]] | None = None,
) -> str | None:
    """The honest-limit rule: a Representative should only
    know its own sources unless they would have known the sources from
    another in reality. This is the directive text an other_tradition
    first ask now carries - see _build_turn_directive's own
    is_other_tradition_first_ask parameter. The fixed sentence here is
    engine.m4.uncited_claims.R26_HONEST_LIMIT_SENTENCE, matched exactly
    (case-insensitive) by that module's own allowed-uncited detection -
    the two must stay identical by construction, not by convention.
    Always returns real text when called (never None - see
    tradition_seated's own note below for why that changed).

    evidence_record_ids (lets a world's own records stand
    in for the honest limit when they already speak to the question):
    engine.m4.uncited_claims.world_records_mention_tradition's own
    result - record ids in THIS world's own package that already,
    genuinely name the tradition asked about. The honest-limit rule
    already named this exception ("unless they would have known the sources from
    another in reality"); only the mechanism was missing until now. Empty
    or None (the true "never heard of this tradition" case, e.g. alx on
    Donatism) keeps the fixed honest-limit sentence exactly as it always
    was - nothing here changes that branch. A nonempty list (e.g. ijc on
    Donatism, whose own ijc.quote.compelled-to-come-in and
    ijc.story.emperor-builds-another-basilica already name it) skips the
    honest-limit sentence entirely, since saying it would be false, and
    hands the voice those record ids as its own ground instead - cited
    under the ordinary citation contract, the same as any other turn.

    tradition_seated (the Table-parity fix): the named tradition's own
    world is SEATED at this table - the fixed honest-limit sentence
    would be false (this seat's neighbour speaks for that tradition
    directly, right there), so it is never said regardless of evidence.
    The evidence branch above still applies if this seat's own records
    happen to name it (unchanged).

    The first version of this fix returned None here with no evidence,
    reasoning that the Table's own seat-to-seat clause (table_engagement)
    already governed. That was wrong, and catching it exposed a real
    failure it produces, not just a missing belt-and-suspenders:
    table_engagement is built only when other_voice_has_spoken
    (_table_engagement_directive's own docstring) - NEVER on a round's
    true opening turn. The opening turn is exactly the turn that names
    the seated tradition in the first place, so returning None there
    left the model completely ungoverned on it. The live battery's own
    OT3 probe caught the real result: asked about the seated tradition by
    its card name, the voice answered "we were it" - claiming that
    tradition's own name and witness as its own, the exact thing the
    tradition-pivot rule forbids. tradition_seated_name (the seated tradition's own registry
    card_name, passed through from table_wiring.py so this function
    never has to know about the registry itself) now carries a real
    directive instead: this seat may respond only to the bare fact that
    a tradition under that name is seated here with its own
    Representative, and to what that chair has actually said in this
    conversation so far (the tradition-pivot rule's condition (b): "only if
    it would have known in its own time, or if something was revealed in
    the facilitator's introduction or user, but limited only to what was
    told to them in the conversation") - never claiming that tradition's
    own name, history, or witness as this seat's own.

    repeat_turn (the same Table-parity fix): this seat's own SECOND OR
    LATER turn within the same round (turn_selector may draw a seat back
    in - the fixed sentence said once already stays true, but repeating
    it verbatim every return turn is not what interview's own single-ask
    shape ever produces). No evidence, not seated: keep the
    tradition-pivot rule's own knowledge-scope framing ("this is another tradition, answer only
    from your own records") but drop the "if nothing, say exactly..."
    clause - it was already said on this seat's first turn this round.

    known_in_window and revealed_excerpts (the tradition-pivot rule): the
    pivot itself: "only if it would have known
    in its own time, or if something what revealed in the facilitators
    introduction or user, but limited only to what was told to them in
    the conversation" - and the third source, "add or what another representitive
    revials in the conversation". known_in_window is condition (a);
    revealed_excerpts is condition (b) with its third source - see
    _pivot_scope_clause and _revealed_excerpts_block. The no-evidence
    branches each carry both. The evidence branch carries only the
    quoted lines: there the world's own records already name the
    tradition, so the record itself is the ground for the pivot. None of
    this changes R26_HONEST_LIMIT_SENTENCE or when it is said - under
    (a) the record still does not mention the tradition, so the sentence
    stays true."""
    excerpts_block = _revealed_excerpts_block(revealed_excerpts)
    if evidence_record_ids:
        ids_text = ", ".join(f"[[{rid}]]" for rid in evidence_record_ids)
        text = (
            "This question asks about another Christian tradition, not your own world - but your own "
            f"records already speak to it: {ids_text}. Answer from what those records actually say, cited "
            "as always, under the ordinary citation contract. Never speak as if you know more about that "
            "other tradition than what your own records give you and what has actually been said in this "
            "conversation."
        )
        return f"{text}\n{excerpts_block}" if excerpts_block else text
    scope = _pivot_scope_clause(known_in_window, has_excerpts=excerpts_block is not None, seated=tradition_seated)
    if tradition_seated:
        name_text = f' under the name "{tradition_seated_name}"' if tradition_seated_name else ""
        text = (
            f"This question asks about a Christian tradition seated at this table{name_text}, with its own "
            "Representative present - not your own world. Never speak for that tradition, and never claim "
            "its name, history, or witness as your own. You may respond only to the bare fact that it is "
            "seated here under that name, to what that chair has actually said in this conversation so "
            "far, and to what anyone else here has said about it - if nobody has, you know nothing more "
            "about it than its name. Where your own world's records genuinely bear on the question, answer "
            "from them as always, cited as always, but never let that stand in for the other tradition's "
            f"own voice. {scope}"
        )
    elif repeat_turn:
        text = (
            "This question asks about another Christian tradition, not your own world. Answer only from "
            "what your own world's records actually hold about it, cited as always. Never speak as if you "
            "know that other tradition's own history or doctrine - only your own, and only what you can "
            f"cite. {scope}"
        )
    else:
        text = (
            "This question asks about another Christian tradition, not your own world. Answer only from what "
            "your own world's records actually hold about it. If your own records say nothing about the "
            f'tradition named, say exactly: "{R26_HONEST_LIMIT_SENTENCE}" Then answer the rest of the question '
            "from your own records, cited as always. Never speak as if you know that other tradition's own "
            f"history or doctrine - only your own, and only what you can cite. {scope}"
        )
    return f"{text}\n{excerpts_block}" if excerpts_block else text


CONCISION_DIRECTIVE = (
    "Opening: start with the answer itself. Never restate the question, and never answer a question "
    "the participant did not ask. "
    "Length: answer first, and be succinct. Say it tightly: every sentence earns its place, and nothing "
    "goes in that does not bear on the question. A question that earns more takes more."
)


KIND_DIRECTIVES = {
    "who": (
        "The ask is who someone is. Say who he, she or they are to your world, and bring in deeds "
        "only as they show it."
    ),
    "what_is": (
        "The ask is what something is. Say what it is to your world, in your world's own words, "
        "then what it is for."
    ),
    "what_did": (
        "The ask is what was done. Where the records hold a story for this question, tell it as the "
        "record tells it rather than summarising it; where they do not, do not reach for one."
    ),
    "what_happened": (
        "The ask is what happened. Where the records hold a story for this question, tell it as the "
        "record tells it rather than summarising it; where they do not, do not reach for one."
    ),
    "what_means": (
        "The ask is what a word means. Give your world's own meaning of the word, then where it came from."
    ),
    "why": (
        "The ask is why. Give the reason your world gave, with its weight."
    ),
    "how": (
        "The ask is how it was done. Give the practice."
    ),
    "did_it_happen": (
        "The ask is whether it happened. Give the evidence and the honest limit."
    ),
}
OBLIQUE_WHO_DIRECTIVE = (
    "The ask is who someone is. Your world's own sources answer this sideways: give that way first, "
    "then say who in the next breath."
)


# The quotes a reply may place are exactly the turn's offered quotes not yet
# voiced, so the directive names them, or says there are none. Without the
# no-quote line, a turn whose ground offers no quote draws markers for ids no
# record has.
NO_QUOTE_LINE = (
    "No quote is offered this turn. Write no [[quote:...]] marker and tag no quote record. Put no one's words "
    "in quotation marks or after 'said', 'wrote' or a colon; say what they did or taught in your own words."
)
QUOTE_OFFERS_LINE = "Quotes you may place this turn, and no others: {offers}."
QUOTE_DUE_LINE = "If one of them answers the ask, place it in full. If none does, place none."
QUOTE_OPTIONAL_LINE = "Place one only where it answers the ask; no quote is needed."
QUOTE_SPEAKER_LINE = (
    "A marker ends a sentence that names the quote's speaker by the name listed with it, exactly as listed, "
    "without quotation marks: the shape is \"Ephrem wrote: [[quote:id]]\", with your own verb. "
    "A quote whose sentence does not name its speaker that way is not placed. "
    "Never put it after 'he' or 'she', after an unnamed teacher, or alone after an earlier sentence. "
    "Never write the quote's words yourself, and do not say first, in other words, what it is about to say: "
    "the lead-in names who spoke and when, and the quote says the rest."
)
NO_GROUND_LINE = (
    "No ground block this turn. Tag only with ids printed after 'cite as' above, each copied whole, "
    "its type part included."
)
NO_NEW_FIGURE_LINE = (
    "Speak of the people already named; introduce no new figure this turn, "
    "except a person the visitor's question or the sources offered this turn name."
)
LEXICON_LINE = "Use the world's own words for what it held."
LIMIT_LINE = (
    "After the answer itself, bring the richest material the records in the ground support: the example, the story, the quote with its application, "
    "the reason and the setting, each cited to its record. Where the sources lack or leave open what the question asks, say so "
    "plainly and succinctly, as this world's cautions require, citing a limit record if the ground holds one; then go on to what the "
    "records do hold. Say a lack the way your own people would (\"we did not write that down\", \"no letter of ours tells it\"), "
    "never as an archivist speaks of evidence: not \"our record\", \"the record shows\", \"what survives\", \"the surviving "
    "evidence\" or \"our sources\". A statement of a lack never takes the place of material you have. "
    "Never name a confidence level or say how a claim is tagged."
)
REFER_BACK_LINE = (
    "Where a record marked as already used bears on this answer, refer back to it in your own way "
    "rather than repeating it."
)
PREMISE_LINE = (
    "The question takes this for granted: {premise} Your record [[{record}]] does not bear that out. "
    "Do not grant it, and do not argue with the visitor. Say plainly what you held instead, cite "
    "[[{record}]] for it, and say in your own people's words what you did not know or did not settle."
)


# The premise rests on an analytic record, which the voice never sees or
# cites. The Facilitator has already corrected it.
ANALYTIC_PREMISE_LINE = (
    "The question takes this for granted: {premise} It is not settled, so do not grant it, and do not argue "
    "with the visitor. Answer from your own records: say plainly what you held, and say in your own people's "
    "words what you did not know or did not settle."
)


def _closed(premise: str) -> str:
    premise = premise.strip()
    return premise if premise[-1:] in ".!?" else premise + "."


def premise_line(premise: str, record: str | None) -> str:
    """The directive line for a grounded false premise: citing its record
    when the record is voiced, and the analytic line when record is None.
    The premise is the reader's sentence, closed with a full stop if it
    lacks one."""
    if record is None:
        return ANALYTIC_PREMISE_LINE.format(premise=_closed(premise))
    return PREMISE_LINE.format(premise=_closed(premise), record=record)


def _speaker_name(label: str) -> str:
    """A quote's speaker as the voice names it: the name, without the work,
    locus or note the record's speaker field adds after it."""
    return re.split(r"\s+--\s+|[,(;]", label or "", maxsplit=1)[0].strip() or "unattributed"


def _offered_speaker(candidate: dict) -> str:
    """The speaker name a quote is offered with: the one the placed-quote
    check accepts in the marker's sentence (QuotationIndex.speaker_name)."""
    return candidate.get("speaker_name") or _speaker_name(candidate.get("speaker"))


def _quote_lines(offers: list[dict], *, due: bool) -> list[str]:
    """The directive's quote lines: the quotes this reply may place, by
    marker, speaker and gist, or that there are none."""
    if not offers:
        return [NO_QUOTE_LINE]
    listed = "; ".join(
        f"[[quote:{c['id']}]], its sentence naming {_offered_speaker(c)}" + (f" ({c['gist']})" if c.get("gist") else "")
        for c in offers
    )
    return [
        QUOTE_OFFERS_LINE.format(offers=listed),
        QUOTE_DUE_LINE if due else QUOTE_OPTIONAL_LINE,
        QUOTE_SPEAKER_LINE,
    ]


def _placeable_quotes(turn_evidence: dict) -> list[dict]:
    """The evidence block's quotes that may be placed: offered, and not
    already given in this conversation (engine.m4.evidence._quote_line)."""
    return [
        c for c in turn_evidence["candidates"]
        if c["record_type"] == "quote" and not c.get("used_in_round") and not c.get("already_told_this_session")
    ]


def _kind_directive(kind: str | None, oblique: bool) -> str | None:
    """The one line this turn's question kind adds to the directive; none
    for "other", which keeps the opening line alone."""
    if kind == "who" and oblique:
        return OBLIQUE_WHO_DIRECTIVE
    return KIND_DIRECTIVES.get(kind or "other")


def _offered_ids(turn_evidence: dict) -> dict[str, list[str]]:
    """The record ids this turn's evidence block offered the voice, by record type."""
    offered: dict[str, list[str]] = {}
    for candidate in turn_evidence["candidates"]:
        offered.setdefault(candidate["record_type"], []).append(candidate["id"])
    return offered


def _lead_answers_obliquely(turn_evidence: dict, repository_records: dict[str, dict]) -> bool:
    """True when the turn's lead witness record carries answers_obliquely.
    The lead witness is the first witness candidate of the evidence block."""
    for candidate in turn_evidence["candidates"]:
        if candidate["record_type"] == "doctrinal_witness":
            return bool((repository_records.get(candidate["id"]) or {}).get("answers_obliquely"))
    return False


def _build_turn_directive(
    directive: Directive | None,
    figures_already_named: list[str] | None = None,
    table_engagement: str | None = None,
    is_other_tradition_first_ask: bool = False,
    other_tradition_evidence_ids: list[str] | None = None,
    other_tradition_seated: bool = False,
    other_tradition_seated_name: str | None = None,
    other_tradition_repeat_turn: bool = False,
    other_tradition_known_in_window: bool | None = None,
    other_tradition_revealed: list[tuple[str, str]] | None = None,
    kind: str | None = None,
    oblique: bool = False,
    rhythm: RhythmTally | None = None,
    quote_asked: bool = False,
    refer_back: bool = False,
    quote_offers: list[dict] | None = None,
    has_ground: bool = True,
    story_offers: list[dict] | None = None,
    bound_connectives: list[str] | None = None,
    premise_ground: str | None = None,
    premise_analytic: bool = False,
) -> str | None:
    """The per-turn half of the voice's system prompt, on its own - the
    world's compiled prompt is passed separately and unmodified, so that it
    stays byte-identical across a session and the cache prefix actually
    holds (see stream_voice_turn's docstring). This text changes every
    turn, so it must never be concatenated onto the cached half.

    table_engagement (bug fix for Table mode giving
    independent monologues instead of cross-voice engagement on broad
    questions): the Table's per-turn behavioral rule - engage what another
    voice just said, stay in your own witness, keep it compact - belongs
    HERE, not in the user-message context_prefix it used to live in
    entirely. That was the actual bug: the ambiguity_options note below
    already proved this channel wins over a competing pressure sitting in
    the user turn ("it sits after register statement 1 in the prompt, so it
    won"); the Table's engagement instruction was sitting in the weaker
    channel the whole time, ahead of a per-question evidence block that
    scales with how broad the question is and right before the bare
    participant message itself - exactly the position the ambiguity_options
    finding already showed losing. None on every interview call and on a
    table call's true opening turn (nothing said yet to engage), so both
    paths are unchanged there. table_wiring.py still builds the pending
    speech itself into context_prefix (real conversational content, not an
    instruction) - only the behavioral rule about it moved.

    Returns None only when there is no directive, no table_engagement, and
    is_other_tradition_first_ask is False (the crisis path), which leaves
    the call with the world prompt alone - exactly what it sent before.
    other_tradition_seated (the Table-parity fix): _other_
    tradition_directive ALWAYS returns real text now, never None - a
    round's opening turn never gets table_engagement (built only when
    other_voice_has_spoken, see _table_engagement_directive's own
    docstring), so an other-tradition-only opening turn with the named
    tradition seated and no evidence used to reach the model completely
    ungoverned: nothing told it the tradition it was just asked about is
    the seat beside it, and the live battery caught the real failure this
    produces - the voice claimed the seated tradition's own name and
    witness as its own, exactly what the tradition-pivot rule forbids. There is no genuinely
    redundant case left to return None for: table_engagement (when it
    does fire, on a later turn) is a different job entirely (engage what
    was just said) and composes with this branch rather than
    duplicating it."""
    if directive is None and not table_engagement and not is_other_tradition_first_ask:
        return None
    # The leading newline separates the heading from the block before it:
    # system blocks are joined with no separator of their own, so without it
    # the heading would run onto the prompt's last line.
    parts = ["\n## This turn's private directive (never shown to the participant)"]
    if directive is not None:
        asks_text = "; ".join(a["text"] for a in directive.asks) if directive.asks else "(none extracted)"
        parts.append(f"Asks, in order: {asks_text}")
        parts.append(CONCISION_DIRECTIVE)
        if kind_line := _kind_directive(kind, oblique):
            parts.append(kind_line)
        parts += _quote_lines(quote_offers or [], due=quote_asked or rhythm is None or rhythm.quote_due)
        parts += story_lines(story_offers or [])
        if bound_connectives is not None:
            parts += bound_draft.directive_lines(bound_connectives)
        if not has_ground:
            parts.append(NO_GROUND_LINE)
        if rhythm is not None and rhythm.figure_gate_closed:
            parts.append(NO_NEW_FIGURE_LINE)
        parts.append(LEXICON_LINE)
        if has_ground:
            parts.append(LIMIT_LINE)
        if refer_back:
            parts.append(REFER_BACK_LINE)
        if directive.premise and premise_ground:
            parts.append(premise_line(directive.premise, premise_ground))
        elif directive.premise and premise_analytic:
            parts.append(premise_line(directive.premise, None))
        if directive.register_note:
            parts.append(f"Register note: {directive.register_note}")
        if directive.suspend_register_statement_1:
            parts.append("Register statement 1 is suspended this turn (witness-before-answer licensed).")
        if directive.ambiguity_options:
            # The readings are given as information, not as options to
            # offer: an instruction to offer them sits after register
            # statement 1 and overrides it, so the reply opens with a menu
            # instead of an answer. This line restates statement 1.
            parts.append(
                f"The ask could be read these ways: {'; '.join(directive.ambiguity_options)}. "
                "Answer the most likely reading first, in your opening sentence; then, only if the others "
                "would change the answer, say briefly what they would change. Never open by listing the readings."
            )
        if figures_already_named:
            # The directive outweighs the evidence block's already-introduced
            # header: a ground record written for a first mention otherwise
            # re-introduces a figure the participant has already met.
            parts.append(
                f"Already introduced in this conversation: {', '.join(figures_already_named)}. "
                "The participant has met these names. A ground record that presents one of them afresh is "
                "written for a first mention; this turn is not one - carry the name as someone already "
                "known ('Ignatius also said...' is the shape), never re-introduced as if new."
            )
    if table_engagement:
        parts.append(table_engagement)
    if is_other_tradition_first_ask:
        other_tradition_text = _other_tradition_directive(
            other_tradition_evidence_ids,
            tradition_seated=other_tradition_seated,
            tradition_seated_name=other_tradition_seated_name,
            repeat_turn=other_tradition_repeat_turn,
            known_in_window=other_tradition_known_in_window,
            revealed_excerpts=other_tradition_revealed,
        )
        if other_tradition_text:
            parts.append(other_tradition_text)
    if len(parts) == 1:
        # Nothing was added: _other_tradition_directive always returns text
        # when called, so this path is reached only when there is no
        # directive, no table engagement and no other-tradition ask. The
        # heading alone is not a directive, so None, as on the no-directive
        # path above.
        return None
    return "\n".join(parts)


@dataclass(frozen=True)
class VoiceTurnInputs:
    """Everything a generation call needs besides the model client itself
    and the world's own cached system prompt: the evidence-assembled user
    message, the per-turn private directive, and the repository/thin-topic
    state the grounding checks downstream (whole-turn or per-sentence) run
    against. repository_records and thin_topics are returned alongside the
    message/directive rather than recomputed by each caller separately -
    both are deterministic functions of world.repository alone, but
    recomputing them a second time per turn is pure waste when the caller
    already has this dataclass in hand."""

    repository_records: dict[str, dict]
    thin_topics: list[dict] | None
    figures_already_named: list[str]
    user_message: str
    turn_directive: str | None
    kind: str = "other"
    offered_ids: dict[str, list[str]] = field(default_factory=dict)
    offered_stories: list[str] = field(default_factory=list)


def prepare_voice_turn_inputs(
    *,
    world: LoadedWorld,
    participant_message: str,
    directive: Directive | None,
    already_told_ids: set[str] | None = None,
    already_bridged_figure_ids: set[str] | None = None,
    history: list[dict] | None = None,
    context_prefix: str | None = None,
    secondary_context: str | None = None,
    table_engagement: str | None = None,
    is_other_tradition_first_ask: bool = False,
    other_tradition_evidence_ids: list[str] | None = None,
    other_tradition_seated: bool = False,
    other_tradition_seated_name: str | None = None,
    other_tradition_repeat_turn: bool = False,
    other_tradition_known_in_window: bool | None = None,
    other_tradition_revealed: list[tuple[str, str]] | None = None,
    correction: str | None = None,
    previous_kind: str | None = None,
    rhythm: RhythmTally | None = None,
) -> VoiceTurnInputs:
    """The setup every voice-generation call needs before the first model
    call: assemble this turn's evidence (design §3, engine.m4.evidence -
    deterministic, no model call, rides in the per-turn user message,
    never the cached system prefix - §3.1/§5's own cache-conscious
    framing) and build this turn's own private directive
    (_build_turn_directive).

    Every parameter here means exactly what the same-named parameter on
    _run_ordinary_voice_turn already documents - see that function's own
    docstring for context_prefix/secondary_context/table_engagement (the
    Table's additions), the other_tradition_* family (the tradition-pivot
    rule), and correction (free text appended onto whatever
    _build_turn_directive produced - the same append-not-replace channel
    _append_seat_identity_correction and _append_r27_correction already
    use for a regeneration's own retry directive)."""
    repository_records = evidence.repository_records_by_id(world.repository)
    thin_topics = evidence.thin_topics_for(repository_records)

    # canon_question records are fleet-shared, not part of any one world's
    # hash-verified package, so they are loaded directly, as engine.m1.gates
    # loads them. compiled/indexes/canon-map.json
    # (engine.m2.builders.build_canon_map_json) holds the same corpus and is
    # not read here.
    canon_questions = load_fleet_records()
    # The same set that keeps the UI's figure mark first-occurrence-only,
    # resolved to spoken names so the voice knows which figures the
    # participant has already met.
    figures_already_named = [
        name
        for figure in (world.figures.get("figures") or [])
        if figure.get("id") in (already_bridged_figure_ids or set())
        and (name := spoken_name(figure))
    ]
    kind = evidence.resolve_kind(
        directive.kind if directive else None,
        message=participant_message,
        asks=directive.asks if directive else None,
        history=history,
        previous_kind=previous_kind,
        canon_questions=canon_questions,
        repository_records=repository_records,
    )
    quote_asked = asks_for_the_words(kind, participant_message)
    if rhythm is not None:
        asked = find_figures_used(participant_message, world.figures.get("figures") or [], already_bridged_ids=set(rhythm.figures_introduced))
        rhythm = replace(rhythm, figures_asked=frozenset(f["id"] for f in asked))
    # A premise counts only when its record is in this world's own ground:
    # at a table, a premise grounded in another seat's world is not this
    # voice's to correct.
    premise_ground = (
        directive.premise_record
        if directive and directive.premise and directive.premise_record in repository_records else None
    )
    premise_analytic = bool(
        directive and directive.premise and directive.premise_record in world.analytic_premise_records
    )
    sub_question = directive.sub_question if directive and world.frame.get("subquestion_routing") else None
    passage_config = world.frame.get("passage_offer")
    offered_passages = passage_offer.select(passage_config["offer"], sub_question, passage_config["budget"]) if passage_config and sub_question else []
    turn_evidence = evidence.assemble_evidence(
        message=participant_message,
        asks=directive.asks if directive else None,
        canon_questions=canon_questions,
        coverage=world.coverage,
        repository_records=repository_records,
        thin_topics=thin_topics,
        already_told_ids=already_told_ids,
        history=history,
        figures_already_named=figures_already_named,
        secondary_context=secondary_context,
        kind=kind,
        rhythm=rhythm,
        words_asked=quote_asked,
        sub_question=sub_question,
        passage_candidates=passage_offer.candidates(offered_passages, sub_question) if offered_passages else None,
        premise_record=premise_ground,
    )
    if offered_passages:
        repository_records = {**repository_records, **passage_offer.records_by_id(offered_passages)}
    if world.frame.get("story_placement"):
        turn_evidence = with_placeable_stories(turn_evidence, repository_records)
    if world.frame.get("context_blocks"):
        turn_evidence = fit_step.with_context(turn_evidence, repository_records)
    story_offers = [c for c in turn_evidence["candidates"] if c.get("placeable")]
    evidence_block = evidence.render_evidence_block(turn_evidence)
    user_message = f"{evidence_block}\n{participant_message}" if turn_evidence["candidates"] else participant_message
    if context_prefix:
        user_message = f"{context_prefix}\n\n{user_message}"

    turn_directive = _build_turn_directive(
        directive, figures_already_named, table_engagement,
        is_other_tradition_first_ask=is_other_tradition_first_ask,
        other_tradition_evidence_ids=other_tradition_evidence_ids,
        other_tradition_seated=other_tradition_seated,
        other_tradition_seated_name=other_tradition_seated_name,
        other_tradition_repeat_turn=other_tradition_repeat_turn,
        other_tradition_known_in_window=other_tradition_known_in_window,
        other_tradition_revealed=other_tradition_revealed,
        kind=kind,
        oblique=_lead_answers_obliquely(turn_evidence, repository_records),
        rhythm=rhythm,
        quote_asked=quote_asked,
        refer_back=any(c.get("used_in_round") for c in turn_evidence["candidates"]),
        quote_offers=_placeable_quotes(turn_evidence),
        has_ground=bool(turn_evidence["candidates"]),
        story_offers=story_offers,
        bound_connectives=list(world.frame.get("bound_connectives") or []) if world.frame.get("bound_drafting") else None,
        premise_ground=premise_ground,
        premise_analytic=premise_analytic,
    )
    if correction:
        turn_directive = (turn_directive or "") + correction

    return VoiceTurnInputs(
        repository_records=repository_records,
        thin_topics=thin_topics,
        figures_already_named=figures_already_named,
        user_message=user_message,
        turn_directive=turn_directive,
        kind=kind,
        offered_ids=_offered_ids(turn_evidence),
        offered_stories=[c["id"] for c in story_offers],
    )
