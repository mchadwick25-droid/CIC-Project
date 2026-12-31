"""Table-session orchestration (Artifact-7): the event-log-owning layer for
mode="table", kept in its own module so engine.api.wiring's interview path
stays visibly untouched. Same division of labor as wiring: engine.m4.round /
engine.m4.turn / engine.m4.turn_selector compute and this module writes.

The turn-at-a-time shape (C2, Artifact-7 SS6): handle_table_message opens
the round (gate once, resolve routing, write the facilitator's part) and -
when voices speak at all - advances it by exactly one voice turn.
continue_table_round advances the open round by one more, or reports the
close. BOTH paths advance through the same _advance_open_round, which
re-projects the session from the store every time: all round state is a
projection of the log (engine.m4.projection's round bookkeeping), so a
continue served by a different process behind the same store continues the
same round, and the two entry points cannot disagree about where the round
stands.

THE ISOLATION PROPERTY lives one level down and is worth restating at the
layer that assembles the pieces: the selected voice's turn runs
engine.m4.turn.run_voice_turn_for_world with exactly one LoadedWorld - its
own. Evidence, grounding net, name bridge, glosses: all scoped to that
world's package. What crosses between worlds is only what this module
builds into history/context_prefix from the transcript - what was SAID at
the Table (Table Design V2.3 SS6), attributed by name, never records or
package internals - plus, on a return turn, that same engaged voice's own
display name in the directive channel (_table_engagement_directive's
engage_name), the identical label already crossing via context_prefix,
never a new kind of leak. engine/api/tests/test_table_isolation.py holds
this to account with a seeded cross-world leak.
"""
import random
import dataclasses
import uuid
from dataclasses import dataclass
from pathlib import Path

from engine.api.wiring import (
    MAX_MESSAGE_LENGTH,
    DuplicateMessage,
    MessageTooLong,
    ProviderCallFailed,
    SessionClosed,
    SessionNotFound,
            _check_admission,
    _load_world,
    _replay_text,
    replay_transcript,
)
from engine.m1.loader import load_fleet_records
from engine.m4 import events, facilitator_turns, session_code
from engine.m4 import evidence as ev
from engine.m4 import round as round_module
from engine.m4.entrance import open_session
from engine.m4.grants import GrantProvider
from engine.m4.grants import resolve as resolve_grant
from engine.m4.projection import SessionState, project_fresh
from engine.m4.rhythm import tally_from_transcript
from engine.m4.round import (
    TABLE_SESSION_ROUND_CAP,
    RoundConfig,
    open_table_round,
    voice_message_for_round,
)
from engine.m4.table_governance import detect_direct_address, governance_summary
from engine.m4.store import Store
from engine.m5.failure import SAFETY_FAILED
from engine.m4.turn import SAFETY_ROUTES, UnhandledRoutingAction, _maybe_record_usage, run_gate, run_voice_turn_for_world, world_premise_catalogue
from engine.m4.turn_selector import Selection, select_speaker
from engine.m4.uncited_claims import (
    build_uncited_claims_event,
    conversation_revealed_excerpts,
    known_tradition_names,
    match_named_tradition,
    tradition_known_in_window,
    world_records_mention_tradition,
)

import threading
from contextlib import contextmanager

# One in-process lock per table session: two overlapping
# advances both project the same open round and both run a voice turn.
# In-process is the true scope today - the SQLite store already pins the
# service to one instance; the Postgres move revisits this alongside it.
#
# THIS LOCK IS WHAT MAKES THE ROUND CAP A HARD STOP, checked against
# RoundConfig's own "exit condition" claim: two service
# instances behind a shared store could each project round_turns==cap-1
# and each run one more voice turn, producing cap+1 - the cap logic itself
# has no cross-process guard of its own. Not a live bug (one instance,
# same reason as above), but the exit-condition guarantee stands only as
# long as this lock's scope does.
_ADVANCE_LOCKS: dict[str, threading.Lock] = {}
_ADVANCE_LOCKS_GUARD = threading.Lock()


@contextmanager
def _advance_lock(session_id: str):
    with _ADVANCE_LOCKS_GUARD:
        lock = _ADVANCE_LOCKS.setdefault(session_id, threading.Lock())
    if not lock.acquire(blocking=False):
        raise TableAdvanceInFlight(session_id)
    try:
        yield
    finally:
        lock.release()
from engine.m4.world_loader import LazyWorldLoader, LoadedWorld
from engine.m5.anachronism import anachronistic_term_ids as compute_anachronistic_term_ids
from engine.m5.routing import PRESSABLE_CLASSES
from engine.m8.log_store import UsageLogStore

PARTICIPANT_LABEL = "The participant"
FACILITATOR_LABEL = "The Facilitator"
_SELECTOR_TRANSCRIPT_WINDOW = 12  # attributed entries the selector sees; the round itself is always inside this


class TableRoundNotOpen(Exception):
    """continue was called with no round in flight (or on an interview
    session) - a client sequencing error, mapped to 409 by the app layer."""


class TableAdvanceInFlight(Exception):
    """Another advance (message or /continue) for this table session is
    already running in this process - a mid-round reload's auto-resume can
    race the original tab's loop, each advancing the same round and
    doubling voice turns and spend. Refused as a 409; the client simply
    keeps continuing."""


class TableRoundStillOpen(Exception):
    """A new participant message arrived while a round is still open - the
    client must continue (or be told the close) before the next message."""


@dataclass(frozen=True)
class TableMessageResult:
    round_no: int
    round_open: bool
    routing_action: str | None
    routing_reason: str
    degraded: bool
    facilitator: list[dict]
    turn_selected: dict | None
    voice: dict | None
    position: int | None
    turn_no: int | None  # set only when this request committed the round
    session_closed: bool = False


def create_table_session(
    *,
    store: Store,
    world_loader: LazyWorldLoader,
    registry: dict,
    world_keys: list[str],
    require_admitted: bool = False,
    package_cache_dir: Path | None = None,
    visitor_id: str | None = None,
    internal: bool = False,
) -> tuple[str, str]:
    """Returns (session_id, raw_code), same contract as the interview's
    create_session. Every seated world is loaded (and its manifest hash
    pinned) before anything is written - a table with an unloadable seat is
    refused whole, never opened partially. Under admission enforcement
    (require_admitted, Settings.enforce_admission) every seat must be
    admitted/open - one unadmitted seat refuses the whole table, checked
    before any load and before anything is written.

    2-3 distinct seats, enforced here too:
    the HTTP layer (engine.api.app) already checks this, but
    engine.m4.live_table_run and engine.m4.live_table_battery call this
    function directly with an unvalidated --worlds split, and a bad count
    used to fail only well into the round - a single key spends a real,
    billed turn 1 before a fallback_world([], ...) crash at position 2; a
    fourth key silently gets RoundConfig's fallback default_cap with no
    seat ever unreachable by design. Better to refuse before anything is
    written or a single call is spent, for every caller, not only the one
    that happens to validate first."""
    if not (2 <= len(world_keys) <= 3) or len(set(world_keys)) != len(world_keys):
        raise ValueError(f"a table seats 2-3 distinct worlds, got {world_keys!r}")
    for k in world_keys:
        _check_admission(registry, k, require_admitted=require_admitted)
    worlds = [_load_world(world_loader, registry, k, package_cache_dir=package_cache_dir) for k in world_keys]
    session_id = str(uuid.uuid4())
    raw_code = session_code.generate_code()
    open_session(
        store,
        session_id=session_id,
        event_uuid=str(uuid.uuid4()),
        mode="table",
        frame=None,
        code_hash=session_code.hash_code(raw_code),
        world_keys=list(world_keys),
        package_manifest_hashes={w.world_key: w.manifest_hash for w in worlds},
        # Same directory pin as the interview path (wiring.py's
        # create_session) - one per seat, same reason.
        package_locations={k: str(registry[k]["package"]["location"]) for k in world_keys},
        visitor_id=visitor_id,
        internal=internal,
    )
    seated = [
        {
            "representative_name": w.frame["representative"]["name"],
            # card_name over display_name: see door_turn's own docstring
            # (Built-World Voice Alignment).
            "world_name": registry[w.world_key].get("card_name") or w.frame["display_name"],
        }
        for w in worlds
    ]
    door_event = facilitator_turns.table_door_turn(seated)
    events.validate("facilitator_turn", door_event)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=door_event)
    return session_id, raw_code


def _seated_worlds(
    state: SessionState, world_loader: LazyWorldLoader, registry: dict, *, package_cache_dir: Path | None = None
) -> dict[str, LoadedWorld]:
    """Every seated world, loaded against the hash AND directory pinned at
    session creation - a mid-session repin of ANY seat resolves through its
    own pinned package, same discipline and same reason as the interview's
    single pin (see wiring.py's handle_message)."""
    locations = state.package_locations or {}
    return {
        k: _load_world(
            world_loader,
            registry,
            k,
            expected_manifest_hash=state.package_manifest_hashes[k],
            package_location_override=locations.get(k),
            package_cache_dir=package_cache_dir,
        )
        for k in state.world_keys
    }


def _labels(worlds: dict[str, LoadedWorld]) -> dict[str, str]:
    labels = {k: f"{w.frame['representative']['name']} ({w.frame['display_name']})" for k, w in worlds.items()}
    labels["participant"] = PARTICIPANT_LABEL
    labels["facilitator"] = FACILITATOR_LABEL
    return labels


def _round_premise_catalogue(worlds: dict, world_keys: list[str]) -> dict[str, str]:
    """Every seated world's premise catalogue in one: one gate call serves
    the round, and record ids carry their world, so each seat's voice turn
    keeps a premise only when its record is that seat's own."""
    entries: dict[str, str] = {}
    for key in world_keys:
        entries.update(world_premise_catalogue(worlds[key]))
    return entries


def _round_anachronistic_term_ids(worlds: dict[str, LoadedWorld]) -> set:
    """A term is round-anachronistic only when it is anachronistic for EVERY
    seated world (Artifact-7 SS2) - a term inside one seated world's horizon
    is not bridged away from a voice that can answer it. Deterministic from
    the fleet records and the seated frames, which is what lets a continue
    re-derive the identical set."""
    fleet = load_fleet_records()
    per_world = [compute_anachronistic_term_ids(fleet, w.frame["time_window"]) for w in worlds.values()]
    return set.intersection(*per_world) if per_world else set()


def _attributed_lines(transcript: list[dict], labels: dict[str, str]) -> list[str]:
    lines = []
    for entry in transcript:
        text = (entry.get("text") or "").strip()
        if not text:
            continue
        speaker = entry.get("speaker")
        lines.append(f"{labels.get(speaker, speaker)}: {text}")
    return lines


def table_history_for(world_key: str, transcript: list[dict], labels: dict[str, str]) -> tuple[list[dict], list[str]]:
    """The public transcript projected for one viewer (Artifact-7 SS4, spec
    O9's "viewer-parameterized transcript projection"): the voice's own
    turns replay as assistant turns with their verified citations re-tagged
    (engine.api.wiring._replay_text - the anti-citation-decay fix, applied
    per voice); everything else said at the Table - participant, other
    voices, the Facilitator - folds into the user side, attributed by name.
    Returns (history_pairs, pending): pending is the attributed speech since
    this voice's last turn, which the caller renders into the current call's
    context_prefix. Roles alternate strictly by construction; a turn of this
    voice the net emptied out produces no pair (the interview's own
    no-dangling-role rule) and its bucket rolls forward."""
    history: list[dict] = []
    pending: list[str] = []
    for entry in transcript:
        speaker = entry.get("speaker")
        if speaker == world_key:
            said = _replay_text(entry)
            if said and pending:
                history.append({"role": "user", "content": "\n\n".join(pending)})
                history.append({"role": "assistant", "content": said})
                pending = []
            continue
        text = (entry.get("text") or "").strip()
        if text:
            pending.append(f"{labels.get(speaker, speaker)}: {text}")
    return history, pending


def _own_world_named(world_key: str, worlds: dict, message: str) -> bool:
    """THE ROUND-DESIGN FIX ("make the round design fix, papnoute confirms
    from his own witness"). Deterministic:
    the participant's message names this voice's own representative or its
    world's display name -> this voice's world is the SUBJECT under
    discussion, and its turn is framed as the witness confirming, never as
    hearsay about itself. Four seatings of battery evidence showed the
    subject-world voice otherwise adopting the round's hearsay frame about
    itself ("what Marius himself has said... His world is not ours" -
    spoken by Marius). Name-matching only - no model call, no guess: a
    subject the message never names falls back to the ordinary frame,
    where the own-world boundary line already applies."""
    world = worlds.get(world_key)
    if world is None:
        return False
    lowered = message.lower().strip()
    names = [
        (world.frame.get("representative") or {}).get("name") or "",
        world.frame.get("display_name") or "",
    ]
    for n in names:
        n = n.lower()
        if not n:
            continue
        idx = lowered.find(n)
        while idx != -1:
            after = lowered[idx + len(n):idx + len(n) + 1]
            # A leading vocative is the ADDRESSEE, not the subject:
            # "Theon, tell me about Papnoute's world" names Theon only to
            # hand him the floor - counting it would tell the addressee
            # his own world is under discussion when it is not.
            if not (idx == 0 and after in (",", ":")):
                return True
            idx = lowered.find(n, idx + len(n))
    return False


def _context_prefix(pending: list[str]) -> str | None:
    """The at-the-Table speech since this voice's last turn, and nothing
    else - real conversational content, not an instruction. Rides in the
    per-turn user message only (never the cached system prefix, same cache
    discipline as the evidence block) because the model has to actually
    read it as what-was-said, immediately ahead of the question it's now
    being asked. Deliberately thin (see
    _table_engagement_directive's own docstring): the behavioral rule about
    this content used to live here too, appended after it, ahead of the
    evidence block and the bare participant message that ends the turn -
    exactly the shape the ambiguity_options fix (engine.m4.turn) already
    proved loses to a competing pressure. The rule moved; the content it's
    about stays where the model can read it as content."""
    if not pending:
        return None
    return (
        "What has been said at the Table since your last turn:\n"
        + "\n\n".join(pending)
        + "\n\n(You are being brought in now. Respond as yourself to the participant's message below.)"
    )


def _secondary_context_text(pending: list[str]) -> str | None:
    """Stage 4f (Build-Plan.md): the same at-the-Table speech
    _context_prefix wraps for the model, unwrapped - retrieval-facing, not
    participant-facing. Passed to evidence.assemble_evidence's own
    secondary_context parameter, where it can only ever fill a cell slot
    the participant's own message left empty. _context_prefix's own framing
    sentences ("What has been said at the Table...", "You are being
    brought in now...") stay out on purpose: retrieval scoring is a literal
    word-overlap match, and words like "table" or "message" are noise no
    real cell vocabulary should ever match on. Same `pending` the caller
    already computed (and, on a return turn, already scoped down via
    _scoped_pending) - no new read, the identical isolation-respecting text
    context_prefix itself shows the model."""
    return "\n\n".join(pending) if pending else None


def round_cap_for(mode: str | None) -> int | None:
    """Stage 0c (Build-Plan.md): the root of the number TableRoom.tsx used
    to hardcode ("a Table holds five rounds" - the real cap is 3, so the
    old copy was flatly wrong, not just hardcoded). None for an interview
    session (no round cap applies); TABLE_SESSION_ROUND_CAP for a table
    session, so the frontend renders the true configured number instead of
    a guess baked into src/."""
    return TABLE_SESSION_ROUND_CAP if mode == "table" else None


def _scoped_pending(pending: list[str], *, keep_labels: set[str]) -> list[str]:
    """A return turn's OWN cut of `pending` (the finding that actually
    mattered): naming one voice in the directive
    text is not structural scoping if the turn can still SEE every other
    voice's full answer sitting in its own context regardless - the exact
    material a full-table synthesis is built from, whatever one sentence
    asks the model not to do with it. Each entry is `"{label}: {text}"`
    (table_history_for's own format); kept whole or dropped whole, never
    edited. Always keeps the participant's and the Facilitator's own lines
    (the turn still needs the actual question, and any governance text) -
    only OTHER SEATED VOICES not being engaged are left out, for this one
    turn's immediate context. table_history_for's own session-memory
    reconstruction (the alternating `history` pairs) is untouched by this -
    nothing is forgotten, only left out of what this turn can see right
    now."""
    return [line for line in pending if any(line.startswith(label + ":") for label in keep_labels)]


def _table_engagement_directive(
    *, own_world_is_subject: bool, is_second_pass: bool, is_final_turn: bool, num_seats: int,
    engage_name: str | None = None,
) -> str:
    """The Table's per-turn behavioral rule - engage what another voice
    just said, stay inside your own witness, keep it compact - in the
    directive channel (engine.m4.turn._build_turn_directive), not the user
    message it used to live in entirely.

    BUG FIX ("Table mode gives independent monologues instead of
    cross-voice engagement on broad questions"). Root
    cause traced, not assumed: the turn selector (engine.m4.turn_selector)
    only ever decides WHO speaks next - it has no access to and no effect
    on HOW the selected voice answers, so "prefer an unheard voice" and
    "engage what was just said" were never actually in conflict with each
    other; they are different code paths entirely. Moving this instruction
    into the directive channel - the one already measured to win over a
    competing pressure (engine.m4.turn._build_turn_directive's own
    ambiguity_options note) - is the fix; the caller (_advance_open_round)
    only builds this when `other_voice_has_spoken`, never on a round's true
    opening turn (see that call site's own note - the earlier `if pending`
    guard was dead code, since pending also carries the participant's own
    message and Facilitator turns).

    DESIGN ENHANCEMENT ("the
    quality of the voice doesn't change... a little increase of pressure
    to shorten... no hard cap or post conversation monitoring"):

    is_second_pass - a voice's FIRST turn in a round (False, points 6-8)
    keeps the engage-and-answer framing, naming agreement as readily as
    difference. A voice speaking again later in the same round (True,
    point 9) gets a different instruction: not another full answer, but
    depth on one uncovered thing, OR a named point of alignment or
    contrast (point 10 names both - the pre-review wording only offered
    contrast, a real bias the review caught), zeroing in on one point
    rather than surveying everyone.

    is_final_turn - NOT the same set as is_second_pass, and conflating them
    was the review's sharpest finding: a first-time speaker can land on
    the cap-forced last turn (told to "leave room" for a voice it can
    never be drawn back to), and a provably-non-final second-pass turn was
    claiming "this round may well end" while turn_selector.round_facts told
    the selector the opposite in the same round. Only is_final_turn (the
    round loop knows this precisely: position == the seat-scaled cap)
    licenses the "settle and hand the floor to the participant" framing;
    every other turn keeps its ordinary "leave room, you can be drawn back
    in" ending regardless of pass.

    num_seats - point 3's compactness pressure scales by how many other
    voices are actually seated, and stays a prompt nudge only - no
    word-count enforcement. Kept as an absolute framing per pass (never
    two stacked relative ceilings on the same turn - the review's other
    finding: "half the length" and "shorter than your first answer" used
    to both apply to a second-pass turn at once).

    THE ROUND-DESIGN FIX (unchanged by any of
    the above): when the round loop detects that THIS voice's own world is
    the question's subject (_own_world_named), the hearsay frame is
    replaced structurally - the subject voice is the witness, confirming
    or correcting what the Table has said of it. On a second-pass turn,
    that confirming/correcting is scoped to the one thing most worth it,
    not an open "add what you would add" - the review's own find: the
    unscoped wording collided outright with "not another full answer".

    BUG FIX, found by the first live proof of this whole design
    (not the deterministic tests - this only shows up against a real
    model): a voice's own generated text opened with a fabricated line -
    "The Facilitator: Theon, the desert voice has brought something in -
    would you speak to it?" followed by a "---" separator - before its
    real answer. The Facilitator is a separate, code-owned voice
    (engine.m4.facilitator_turns); a Representative inventing one is a
    structural violation, not a register nuance, and the live sample that
    produced it was otherwise excellent (real alignment AND contrast, a
    settled close, no self-reference or forward-vantage slip). The likely
    trigger predates this whole design pass: _context_prefix's own
    "(You are being brought in now...)" parenthetical - the project
    lead's own wording, unchanged since - reads to a model as a cue
    worth dramatizing. Fixed here, in the stronger channel, rather than by
    touching that already-approved user-message text: an explicit
    "begin speaking as yourself... never write a line for the
    Facilitator... never open with a separator or a stage direction"
    instruction, opening this whole directive so it's the first thing
    read, before the risky phrase's own echo even has room to land.

    STRUCTURAL FIX (after a live
    round closed at the floor on a full-table synthesis - "the three of
    us are saying one thing, from different rooms in the same house":
    "i dont want the voices closing the conversation as it can
    continue... no smoothing, no coming together with a nice conclusion...
    i dont want fix on fix, this should be a base program than generates
    this, not after fixes"). Raising the floor again, or adding another
    sentence forbidding a survey of the whole Table, would both have been
    exactly that - a patch on the same symptom, since a return turn was
    ALWAYS structurally handed every prior voice's answer at once with
    nothing scoping it to one, whatever turn number that happened to land
    on or however firmly worded the plea against it. The real fix lives
    one level down: engine.m4.turn_selector.Selection now carries its own
    `engages` field - which ONE prior speaker a return pick is meant to
    respond to, resolved on every path (a real model choice, or
    deterministically on a forced/fallback move) rather than left open.
    engage_name is that target's own display name, threaded in by the
    caller - is_second_pass's focus text below is now built to name ONE
    specific voice, never "the other voices" in the aggregate, so a
    return turn is never structurally invited to tie the whole Table
    together in the first place."""
    other_voices = "the other voice" if num_seats <= 2 else "the other voices"
    if own_world_is_subject:
        add_clause = (
            "the one thing most worth confirming or correcting - not everything, this is still not another "
            "full answer."
            if is_second_pass else
            "and add what you would add."
        )
        stance = (
            "The participant has been asking the Table about YOUR OWN world - yours is the one under "
            "discussion, and what the others have said about it stands above. You are not reporting "
            "hearsay about yourself: you are the witness. Confirm or correct what has been said of your "
            "world from your own records, saying \"we\" for your tradition's own perspective, " + add_clause
        )
    else:
        other_voices_possessive_world = (
            "the other voice's world" if num_seats <= 2 else "the other voices' worlds"
        )
        stance = (
            "If the participant asks you about another voice's world, say plainly that we know only what we have "
            "heard at this Table, saying \"we\" for your tradition's own perspective. That rule is about " + other_voices_possessive_world +
            ", never your own: if the question touches your own world, answer from your own witness as "
            "you always do."
        )

    if is_second_pass:
        engage_ref = engage_name or other_voices
        not_concluding = (
            " This exchange is not concluding here: leave every other thread untouched rather than "
            "tying the whole Table together."
        )
        if own_world_is_subject:
            # Independent review: the non-subject branch below
            # says "never a correction of theirs" - correct THERE, where
            # two peer witnesses are being compared, but flatly contradicts
            # this branch's own stance (below), which tells the same voice
            # to confirm OR CORRECT what has been said of its own world.
            # This branch names which prior statement is in view and
            # leaves the confirm-or-correct instruction itself to stance,
            # once, rather than repeating or contradicting it here.
            focus = (
                "You have already answered this question once this round - this turn is not another "
                "full answer, and not a survey of everyone at the Table. What " + engage_ref + " said "
                "about your own world is what to weigh here, per the witness stance below." + not_concluding
            )
        else:
            focus = (
                "You have already answered this question once this round - this turn is not another full "
                "answer, and not a survey of everyone at the Table. This turn responds specifically to what " +
                engage_ref + " said: go deeper on one real thing your own first answer left out, or name "
                "plainly where what " + engage_ref + " said meets or parts from your own witness - a genuine "
                "alignment or a genuine contrast, held in your own witness, never a correction of theirs." +
                not_concluding
            )
        length_note = (
            "Keep this turn shorter than your first answer - one thing, said plainly, is worth more here "
            "than a survey of everything said so far."
        )
    else:
        focus = (
            "Answer the participant first. Where " + other_voices + " said something that genuinely "
            "touches your own world's witness, engage it directly - name real agreement as readily as "
            "difference; never describe, summarize, or characterize their world yourself."
        )
        length_note = (
            "Keep this turn compact - this is a table, not a lecture. Say the one or two things most worth "
            "saying right now, at perhaps half the length you would take alone with the participant."
        )
    if is_final_turn:
        ending = (
            "This is very likely the Table's last turn before the participant speaks again - settle your "
            "point rather than opening a new question to " + other_voices + ", and leave the floor open "
            "for the participant, not for another voice."
        )
    else:
        ending = (
            "Leave room for " + other_voices + " rather than opening a new question of your own to press "
            "on - you do not have to be the one drawn back in every time, and you can always be drawn back "
            "in later."
        )
    return (
        "You are being brought into a Table round, not answering alone: what another voice said since "
        "your last turn is quoted above, in your own opening context. Begin speaking as yourself, in your "
        "own voice, from your first word - never write a line for the Facilitator, never narrate your own "
        "entrance or address as though it were being staged or announced, and never open with a separator "
        "or a stage direction before your real answer. You know " + other_voices + " at "
        "this Table only through what they have said there - you have no knowledge of their worlds, "
        "traditions, practices, or people beyond their own spoken words, and no memory of meeting them "
        "before this Table. " + focus + " " + stance + " "
        "What another voice has said is THEIR witness, never yours: never retell their stories, figures, "
        "or claims in your own world's first person - your 'we' and 'our' reach only what your own world "
        "holds. Everything you say about your OWN world stays grounded in your own records, exactly as "
        "always. " + length_note + " " + ending
    )


def _already_sets_for(world_key: str, transcript: list[dict]) -> tuple[set, set, set]:
    """The interview's three session-memory sets, PER WORLD (Artifact-7
    SS3): a story desert told is not "already told" for alx, and a figure
    alx bridged is not bridged for desert - so each derivation filters by
    this speaker's own turns."""
    own = [t for t in transcript if t.get("speaker") == world_key]
    told = {rid for t in own for c in (t.get("citations") or []) for rid in c.get("record_ids", [])}
    figures = {f["id"] for t in own for f in (t.get("figures_used") or [])}
    glosses = {g["id"] for t in own for g in (t.get("glosses") or [])}
    return told, figures, glosses


def _last_gate_payload(state: SessionState) -> dict:
    for event in reversed(state.raw_events):
        if event.event_type == "gate_decision":
            return event.payload
    raise TableRoundNotOpen(f"session {state.session_id} has an open round but no gate_decision on record")


def _last_participant_text(state: SessionState) -> str:
    for entry in reversed(state.transcript):
        if entry.get("speaker") == "participant":
            return entry.get("text") or ""
    raise TableRoundNotOpen(f"session {state.session_id} has an open round but no participant message on record")


def _close_round(
    store: Store, state: SessionState, *, reason: str, turns: int, selector_reason: str | None = None, counts: bool = True,
) -> int:
    """round_closed + turn_committed, in that order - a round, not a voice
    turn, is the committed unit (Artifact-7 SS2). Returns the turn_no. A round
    for a message the safety check could not read (counts=False) closes
    without turn_committed: it was not answered, so it is not a round used.

    Every close carries the deterministic governance summary (C5,
    engine.m4.table_governance): per-voice word/turn shares and any
    dominance findings over the conversation so far - detected and
    audit-visible on the round_closed event, never blocking. Convergence
    is deliberately absent here: the poc implemented it as a conservative
    model judgment, so it runs in the live battery, not the round loop.

    selector_reason (motivated by a real question: why isn't a round
    reaching second passes?): the real turn-selector call's own free-text
    Selection.reason USED TO BE DISCARDED ENTIRELY on a genuine selector
    close - `reason="selector_closed"` is only ever the fixed ENUM
    category (round_closed.reason's own allowed values), never the
    model's actual stated justification, and no turn_selected event is
    written for a close (only for a voice pick). So there was no way to
    read back WHY any round actually closed when it did - checked while
    investigating this exact question: two live-proof runs and one real
    production round all closed with reason: "selector_closed" and
    nothing else, the model's own reasoning nowhere in the log. Optional
    and additive (round_closed's schema floor is a minimum, not an
    exhaustive whitelist - engine.m4.events.validate only checks required
    keys are present) - None on the "cap" and "floor_unmet_exhausted"
    paths, where no real selector free-text reasoning exists for the close
    itself."""
    closed_payload = {
        "round_no": state.round_no, "reason": reason, "turns": turns,
        "governance": governance_summary(state.transcript, state.world_keys or []),
    }
    if selector_reason is not None:
        closed_payload["selector_reason"] = selector_reason
    events.validate("round_closed", closed_payload)
    store.append(session_id=state.session_id, event_uuid=str(uuid.uuid4()), event_type="round_closed", payload=closed_payload)
    if not counts:
        # A message the safety check could not read was not answered, so it is not a round used: the
        # sitting's count stays where it was and the person may send it again.
        return state.turn_count
    turn_no = state.turn_count + 1
    store.append(session_id=state.session_id, event_uuid=str(uuid.uuid4()), event_type="turn_committed", payload={"turn_no": turn_no})
    return turn_no


def _advance_open_round(
    *,
    store: Store,
    usage_store: UsageLogStore,
    worlds: dict[str, LoadedWorld],
    registry: dict,
    voice_client,
    voice_model_id: str,
    safety_client,
    safety_model_id: str,
    session_id: str,
    config: RoundConfig,
    routing_action: str,
    routing_reason: str,
    degraded: bool,
    facilitator: list[dict],
    out_of_scope_class: str | None = None,
    r27_enforce: bool = False,
    self_revision_enabled: bool = True,
    citation_attach_enabled: bool = False,
    qc_recorder=None,
    on_sentence=None,
) -> TableMessageResult:
    """One voice-turn advance of the open round - selector step, then the
    selected voice's turn, then the close when the cap lands. Re-projects
    from the store first (module docstring: the log is the only round
    state), so message-open and continue share this identically."""
    state = project_fresh(session_id, store)
    if not state.round_open:
        raise TableRoundNotOpen(session_id)

    gate_payload = _last_gate_payload(state)
    participant_text = _last_participant_text(state)
    anachronistic_ids = _round_anachronistic_term_ids(worlds)
    voice_message, directive = voice_message_for_round(gate_payload, participant_text, anachronistic_ids)
    labels = _labels(worlds)
    # Everything a voice or the selector reads back from the session -
    # history, context, the selector's window - replays bridged rounds'
    # participant text as the underlying subject (SS77 applied to session
    # memory; engine.api.wiring.replay_transcript's docstring is the full
    # account). Citations and speakers are untouched, so the per-world
    # memory sets read the same entries.
    transcript = replay_transcript(state, anachronistic_ids)

    common = dict(
        round_no=state.round_no, routing_action=routing_action, routing_reason=routing_reason,
        degraded=degraded, facilitator=facilitator,
    )

    num_seats = len(worlds)

    if config.cap_reached(state.round_turns, num_seats=num_seats):
        # Defensive only: the cap closes the round in the same request that
        # reaches it (below), so a continue should never find this - but a
        # crash between voice_turn and round_closed would, and the honest
        # answer is to close now rather than run turn cap+1.
        turn_no = _close_round(store, state, reason="cap", turns=state.round_turns)
        return TableMessageResult(**common, round_open=False, turn_selected=None, voice=None, position=None, turn_no=turn_no)

    # DIRECT ADDRESS BY NAME (Facilitator Governance SS8, C5): a participant
    # who names exactly one seated Representative gets that voice at the
    # round's opening position - immediately, with no selector call. The
    # detection runs on the participant's RAW message (names are not modern
    # terms; a bridged round's underlying subject carries no names to find).
    direct_address = None
    if state.round_turns == 0:
        name_to_world = {w.frame["representative"]["name"]: k for k, w in worlds.items()}
        direct_address = detect_direct_address(participant_text, name_to_world)
    if direct_address is not None:
        selection = Selection(
            world_key=direct_address, close=False,
            reason="direct address by name - routed immediately, no selector call (Facilitator Governance SS8)",
            degraded=False,
        )
        selector_outcomes = []
    else:
        selector_transcript = "\n\n".join(_attributed_lines(transcript, labels)[-_SELECTOR_TRANSCRIPT_WINDOW:])
        # Presentation order only: a fresh shuffle of this session's own
        # world_keys, re-rolled on every selector call, never the
        # canonical state.world_keys itself (worlds, labels, direct
        # address, and every other seating-order reader are untouched).
        # LLM list-position primacy is a documented bias; with a genuinely
        # open question the model has no other signal to break the tie on,
        # so a fixed seating order would quietly decide who opens.
        # "Most directly positioned" still wins when a question really
        # does call for one voice - shuffling only removes the artifact
        # where nothing else does.
        presentation_order = list(state.world_keys)
        random.shuffle(presentation_order)
        seated_lines = "\n".join(
            f"- {worlds[k].frame['representative']['name']} of {worlds[k].frame['display_name']} (world_key: {k})"
            for k in presentation_order
        )
        transcript_speakers = [t["speaker"] for t in transcript if t.get("speaker") not in ("participant", "facilitator", None)]
        selection, selector_outcomes = select_speaker(
            safety_client,
            safety_model_id,
            message=voice_message,
            transcript_text=selector_transcript or "(nothing yet - this is the opening turn)",
            seated_lines=seated_lines,
            world_keys=presentation_order,
            last_speaker=state.round_speakers[-1] if state.round_speakers else None,
            close_allowed=config.close_allowed(state.round_turns, num_seats=num_seats),
            transcript_speakers=transcript_speakers,
            round_speakers=list(state.round_speakers),
        )
    usage_records = []
    for outcome in selector_outcomes:
        if rec := _maybe_record_usage(
            outcome, session_id=session_id, call_kind="turn_selector", model_id=safety_model_id, world_key=selection.world_key
        ):
            usage_records.append(rec)

    if selection.close:
        for rec in usage_records:
            usage_store.append(rec)
        # selection.close is only ever True from a genuine, successful
        # selector call (select_speaker's own fallback path never returns
        # close=True), so selection.reason here is always real model
        # reasoning, never a degraded placeholder - safe to log outright.
        turn_no = _close_round(store, state, reason="selector_closed", turns=state.round_turns, selector_reason=selection.reason)
        return TableMessageResult(**common, round_open=False, turn_selected=None, voice=None, position=None, turn_no=turn_no)

    position = state.round_turns + 1
    selected_payload = {
        "round_no": state.round_no, "position": position, "world_key": selection.world_key,
        "reason": selection.reason, "degraded": selection.degraded,
    }
    if selection.engages is not None:
        # Additive, same discipline as round_closed.selector_reason (added
        # the same day for the identical reason): without this, the log
        # cannot say which prior turn any return actually engaged - the
        # exact "computed once, then discarded" gap that made "why isn't
        # it reaching second passes" unanswerable before.
        selected_payload["engages"] = selection.engages
    events.validate("turn_selected", selected_payload)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="turn_selected", payload=selected_payload)

    world = worlds[selection.world_key]
    already_told, already_figures, already_glosses = _already_sets_for(selection.world_key, transcript)
    history, pending = table_history_for(selection.world_key, transcript, labels)
    # A1 (independent review): `pending` is never actually empty
    # on a table call - table_history_for buckets the participant's own
    # message and every Facilitator turn into it too, not only other
    # voices' answers, so the old `if pending` guard fired on every round's
    # true opening turn and told the FIRST speaker to "engage what another
    # voice said" when no voice had spoken yet. The real question is
    # whether any OTHER SEATED VOICE appears anywhere in the transcript
    # (this round or a prior one - "since your last turn" spans rounds).
    other_voice_has_spoken = any(
        t.get("speaker") in worlds and t.get("speaker") != selection.world_key for t in transcript
    )
    # A2/A3 (independent review): whether THIS is the cap-forced last turn
    # is knowable in advance from position and seat count - use it, not
    # is_second_pass, to decide whether a turn may claim the round is
    # ending. The two are different sets at 3 seats (a first-time speaker
    # can land on the cap turn; a mid-round second-pass turn provably is
    # not the last one), and conflating them was exactly backwards on both
    # sides in the review's own live probe.
    is_final_turn = config.cap_reached(position, num_seats=num_seats)

    # SECOND independent review, the finding that actually
    # mattered: naming ONE voice in the directive text (engage_name, below)
    # is not a structural fix on its own if `pending` still hands the turn
    # every OTHER voice's full answer too - the material for exactly the
    # full-table synthesis this whole change exists to prevent, sitting
    # right there regardless of what one sentence asks the model not to do
    # with it. is_second_pass is real scoping only when what the turn can
    # SEE is scoped, not only what it's told to focus on.
    is_second_pass = selection.world_key in state.round_speakers
    engage_name = labels.get(selection.engages) if selection.engages else None
    if is_second_pass and engage_name:
        pending = _scoped_pending(pending, keep_labels={PARTICIPANT_LABEL, FACILITATOR_LABEL, engage_name})

    # SEAT-IDENTITY GUARD: the Facilitator's label plus every OTHER seated
    # voice's label, both full ("Name (World)") and bare ("Name") forms -
    # never the speaking voice's
    # own label (self-labeling is a separate, milder, out-of-scope defect;
    # see engine.m4.seat_identity_guard's own module docstring).
    guard_labels = [FACILITATOR_LABEL]
    for k, w in worlds.items():
        if k == selection.world_key:
            continue
        guard_labels.append(labels[k])
        guard_labels.append(w.frame["representative"]["name"])

    # OTHER-TRADITION PARITY WITH INTERVIEW: this seat's own directive
    # gets the same out-of-scope treatment engine.m4.turn.run_turn uses
    # for interview - out_of_scope_class == "other_tradition" - never
    # re-derived per turn within a round (out_of_scope_class, above, is
    # the round's own opening classification, read back unchanged on
    # every continue; see _continue_table_round_unlocked). The evidence
    # lookup is scoped to THIS SEAT'S world (not a single
    # fixed world the way interview's one-voice session is): does this
    # seat's own package already name the tradition asked about, from the
    # participant's own raw text. The Table's own seat-to-seat clause
    # (table_engagement, below) is a separate channel in
    # _build_turn_directive and composes with this one - neither
    # suppresses the other.
    #
    # FIX 1 (a seat drawn back in repeats the fixed sentence): turn_
    # selector may draw the same seat back into the SAME round (is_
    # second_pass, computed above) - interview never repeats a first-ask
    # answer (its own second ask routes to etic_turn instead), so this
    # seat's own SECOND OR LATER turn this round must drop the fixed
    # honest-limit sentence while keeping the knowledge-scope
    # framing and any evidence ids - engine.m4.turn._other_tradition_
    # directive's own repeat_turn parameter.
    #
    # FIX 2 (the named tradition is seated at this Table), corrected
    # after the first version got it wrong: match_named_tradition only
    # ever excludes the SPEAKING seat, so a tradition seated ELSEWHERE at
    # this same table can still match - the fixed sentence would then be
    # false (that tradition's own Representative sits right there).
    # tradition_seated suppresses the fixed sentence unconditionally; the
    # evidence branch still applies if this seat's own records happen to
    # name the seated tradition.
    #
    # The first version assumed that with no evidence, the Table's own
    # seat-to-seat clause (table_engagement) already governed, and
    # returned None. That was wrong: table_engagement is built only when
    # other_voice_has_spoken (below) - NEVER on a round's true opening
    # turn, which is exactly the turn that names the seated tradition in
    # the first place. Returning None there left the model completely
    # ungoverned on it, and the live battery caught the real result: a
    # voice claiming the seated tradition's own name as its own.
    # other_tradition_seated_name (the seated tradition's
    # own registry card_name) now threads through so
    # engine.m4.turn._other_tradition_directive can build a real
    # seated-tradition directive instead of returning None.
    is_other_tradition_first_ask = out_of_scope_class == "other_tradition"
    other_tradition_evidence_ids = None
    other_tradition_seated = False
    other_tradition_seated_name = None
    other_tradition_repeat_turn = is_second_pass
    other_tradition_known_in_window = None
    other_tradition_revealed = None
    if is_other_tradition_first_ask:
        named_tradition_key = match_named_tradition(participant_text, registry, exclude_world_key=selection.world_key)
        other_tradition_seated = named_tradition_key in state.world_keys if named_tradition_key else False
        other_tradition_seated_name = registry[named_tradition_key]["card_name"] if other_tradition_seated else None
        other_tradition_evidence_ids = (
            world_records_mention_tradition(ev.repository_records_by_id(world.repository), registry[named_tradition_key])
            if named_tradition_key else None
        )
        # Per seat: condition (a) is THIS seat's own window against the
        # named tradition's; condition (b) is what the Facilitator, the
        # participant, and every other seat have actually said about it,
        # read from the same replayed transcript this seat's own history is built
        # from. The round's own opening participant message is the
        # question itself, not a revelation, so it is dropped; every seat
        # turn after it in this round still counts.
        if named_tradition_key:
            other_tradition_known_in_window = tradition_known_in_window(
                registry[selection.world_key], registry[named_tradition_key]
            )
            question_index = max(i for i, t in enumerate(transcript) if t.get("speaker") == "participant")
            other_tradition_revealed = conversation_revealed_excerpts(
                transcript[:question_index] + transcript[question_index + 1:],
                registry[named_tradition_key],
                speaking_world_key=selection.world_key,
                labels=labels,
            )

    try:
        voice_event, voice_usage = run_voice_turn_for_world(
            voice_client=voice_client,
            voice_model_id=voice_model_id,
            world=world,
            participant_message=voice_message,
            directive=directive,
            session_id=session_id,
            already_told_ids=already_told,
            already_bridged_figure_ids=already_figures,
            already_bridged_gloss_ids=already_glosses,
            rhythm=tally_from_transcript(transcript, speaker=selection.world_key, question_recorded=True),
            history=history,
            context_prefix=_context_prefix(pending) if other_voice_has_spoken else None,
            secondary_context=_secondary_context_text(pending) if other_voice_has_spoken else None,
            table_engagement=(
                _table_engagement_directive(
                    own_world_is_subject=_own_world_named(selection.world_key, worlds, voice_message),
                    is_second_pass=is_second_pass,
                    is_final_turn=is_final_turn,
                    num_seats=num_seats,
                    engage_name=engage_name,
                )
                if other_voice_has_spoken
                else None
            ),
            usage_world_key=selection.world_key,
            guard_labels=guard_labels,
            is_other_tradition_first_ask=is_other_tradition_first_ask,
            other_tradition_evidence_ids=other_tradition_evidence_ids,
            other_tradition_seated=other_tradition_seated,
            other_tradition_seated_name=other_tradition_seated_name,
            other_tradition_repeat_turn=other_tradition_repeat_turn,
            other_tradition_known_in_window=other_tradition_known_in_window,
            other_tradition_revealed=other_tradition_revealed,
            r27_enforce=r27_enforce,
            known_tradition_names=known_tradition_names(registry, exclude_world_key=selection.world_key) if r27_enforce else None,
            self_revision_enabled=self_revision_enabled,
            citation_attach_model_id=safety_model_id if citation_attach_enabled else None,
            on_sentence=on_sentence,
        )
    except UnhandledRoutingAction:
        raise
    except Exception as exc:
        # Same seam as the interview's handle_message: the events written so
        # far this request (participant_message, gate, turn_selected) stay
        # in the log as evidence; the round stays open and a continue can
        # retry the voice turn.
        for rec in usage_records:
            usage_store.append(rec)
        raise ProviderCallFailed(str(exc)) from exc

    usage_records.extend(voice_usage)

    # SEAT-IDENTITY GUARD, continued: log every
    # catch (0, 1, or 2 - round_no/position filled in here, the only
    # things engine.m4.turn's own call couldn't know), then either persist
    # this as a normal voice_turn (clean on the first try, or clean after
    # one regeneration) or - on the guard's own second catch - persist it
    # with empty text (voice_event["text"] is already "" from turn.py) and
    # hand this turn to the Facilitator instead, so the voice's text is
    # never shown.
    for violation in voice_event.get("seat_identity_violations", []):
        violation_payload = {**violation, "round_no": state.round_no, "position": position}
        events.validate("seat_identity_violation", violation_payload)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="seat_identity_violation", payload=violation_payload)

    events.validate("voice_turn", voice_event)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="voice_turn", payload=voice_event)

    # Uncited-claims event: out_of_scope_class is the one the caller read off
    # the opening gate_decision (or, on a continue, the round's last one). A
    # voice_event without the check's keys (a Facilitator-authored fallback,
    # or a turn run with enforcement off) writes no event.
    uncited_event = build_uncited_claims_event(
        voice_event,
        registry=registry,
        is_other_tradition_turn=(routing_action == "voice_with_directive" and out_of_scope_class == "other_tradition"),
    )
    if uncited_event is not None:
        events.validate("uncited_claims", uncited_event)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="uncited_claims", payload=uncited_event)

    if voice_event.get("seat_identity_cut"):
        cut_event = facilitator_turns.table_seat_cut_turn(world.frame["representative"]["name"])
        events.validate("facilitator_turn", cut_event)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=cut_event)
        common["facilitator"] = [*common["facilitator"], cut_event]

    if voice_event.get("seat_identity_guard_exhausted"):
        fallback_event = facilitator_turns.table_seat_correction_turn(world.frame["representative"]["name"])
        events.validate("facilitator_turn", fallback_event)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fallback_event)
        common["facilitator"] = [*common["facilitator"], fallback_event]

    # Same fallback for the enforcement-exhausted case as the guard case
    # above: table_seat_correction_turn reused as-is, same kind, same
    # wording, since the participant-facing outcome (this seat's own turn
    # didn't hold together, so it's set aside) reads correctly for either
    # cause. Only interview mode needed new wording
    # (engine.m4.facilitator_turns.voice_rejected_turn) - see that
    # function's own docstring for why.
    if voice_event.get("r27_enforcement_exhausted"):
        fallback_event = facilitator_turns.table_seat_correction_turn(world.frame["representative"]["name"])
        events.validate("facilitator_turn", fallback_event)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fallback_event)
        common["facilitator"] = [*common["facilitator"], fallback_event]

    for rec in usage_records:
        usage_store.append(rec)

    if qc_recorder is not None:
        set_aside = voice_event.get("seat_identity_guard_exhausted") or voice_event.get("r27_enforcement_exhausted")
        qc_recorder.record_safely(
            session_id=session_id, world_key=selection.world_key, world=world,
            package_hash=(state.package_manifest_hashes or {}).get(selection.world_key),
            model_id=None if set_aside else voice_model_id, question=participant_text,
            routing_action=routing_action, safety=_last_gate_payload(state).get("safety"),
            voice_event=None if set_aside else voice_event,
            answer_text=common["facilitator"][-1].get("text") if set_aside else voice_event.get("text"),
        )

    turns_now = position
    if config.cap_reached(turns_now, num_seats=num_seats):
        # `state` still reflects pre-turn bookkeeping, and round_no/turn_count
        # are unchanged by a voice_turn fold - so _close_round must re-project
        # fresh (project_fresh below) rather than pass state.transcript
        # directly, or governance_summary silently misses the turn just
        # written two lines above, undercounting whichever voice closes a
        # cap-forced round by exactly one turn.
        turn_no = _close_round(store, project_fresh(session_id, store), reason="cap", turns=turns_now)
        return TableMessageResult(
            **common, round_open=False, turn_selected=selected_payload, voice=voice_event, position=position, turn_no=turn_no
        )
    return TableMessageResult(
        **common, round_open=True, turn_selected=selected_payload, voice=voice_event, position=position, turn_no=None
    )


def _screen_refused_table_message(
    *,
    store: Store,
    usage_store: UsageLogStore,
    state: SessionState,
    worlds: dict[str, LoadedWorld],
    session_id: str,
    text: str,
    safety_client,
    safety_model_id: str,
) -> TableMessageResult | None:
    """System Hub decision 35, at the table: a message about to be refused
    unread (a closed session, an open round, an over-long message) goes
    through the safety call first. On a safety route (not the fixed line for
    a message nothing could read, which is refused as before), an open round is
    closed (reason "safety", no further voice speaks in it) and the message
    becomes a governed round whose whole content is the Facilitator's safety
    turn, exactly as an opening message would; a closed session stays
    closed. Otherwise None, and the caller raises its refusal as before."""
    gate_run = run_gate(
        session_id=session_id, safety_client=safety_client, safety_model_id=safety_model_id,
        participant_message=text, pressed=state.pressed, anachronistic_term_ids=set(),
        track_b_accumulator=state.safety.track_b_accumulator, world_key=None,
        check_ins_shown=state.safety.check_ins_shown,
    )
    for rec in gate_run.usage_records:
        usage_store.append(rec)
    if gate_run.gate_result.routing.action not in SAFETY_ROUTES:
        return None
    unread = gate_run.gate_result.routing.action == SAFETY_FAILED.action
    if unread and state.round_open:
        # The page does not let a message be sent while the table is speaking; over the API it is refused as before.
        return None
    representative_names = [worlds[k].frame["representative"]["name"] for k in state.world_keys]
    opening = open_table_round(
        gate_run=gate_run, representative_names=representative_names, track_a_last=state.safety.track_a_last,
        rounds_completed=state.turn_count, anachronistic_term_ids=set(),
    )
    if unread:
        # Refused anyway (a closed sitting, an over-long message): the fixed line with the redirect, no promise to send again.
        opening = dataclasses.replace(opening, facilitator_events=[facilitator_turns.safety_unread_refused_turn()])
    if state.round_open:
        _close_round(store, state, reason="safety", turns=state.round_turns)
    participant_payload = {"text": text, "client_msg_id": str(uuid.uuid4())}
    events.validate("participant_message", participant_payload)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload=participant_payload)
    events.validate("gate_decision", opening.gate)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="gate_decision", payload=opening.gate)
    for safety_state in opening.safety_state_events:
        events.validate("safety_state", safety_state)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="safety_state", payload=safety_state)
    for fe in opening.facilitator_events:
        events.validate("facilitator_turn", fe)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fe)
    governed_state = project_fresh(session_id, store)
    turn_no = _close_round(store, governed_state, reason="selector_closed", turns=0, counts=not unread)
    return TableMessageResult(
        round_no=governed_state.round_no, round_open=False, routing_action=opening.routing_action,
        routing_reason=opening.routing_reason, degraded=opening.degraded,
        facilitator=opening.facilitator_events, turn_selected=None, voice=None, position=None, turn_no=turn_no,
    )


def _handle_table_message_unlocked(
    *,
    store: Store,
    usage_store: UsageLogStore,
    world_loader: LazyWorldLoader,
    registry: dict,
    voice_client,
    voice_model_id: str,
    safety_client,
    safety_model_id: str,
    session_id: str,
    text: str,
    client_msg_id: str | None = None,
    config: RoundConfig | None = None,
    package_cache_dir: Path | None = None,
    r27_enforce: bool = False,
    self_revision_enabled: bool = True,
    citation_attach_enabled: bool = False,
    qc_recorder=None,
    grant_for: GrantProvider | None = None,
    on_sentence=None,
) -> TableMessageResult:
    config = config or RoundConfig()
    state = project_fresh(session_id, store)
    if not state.exists:
        raise SessionNotFound(session_id)
    # An idle close (engine.m4.idle_close) is reporting-only - see
    # engine.api.wiring.handle_message's own identical comment.
    if state.mode != "table":
        raise TableRoundNotOpen(f"session {session_id} is not a table session")
    refusal: Exception | None = None
    if state.closed and state.close_reason != "idle":
        refusal = SessionClosed(session_id)
    elif state.round_open:
        refusal = TableRoundStillOpen(session_id)
    elif len(text) > MAX_MESSAGE_LENGTH:
        refusal = MessageTooLong(session_id)

    worlds = _seated_worlds(state, world_loader, registry, package_cache_dir=package_cache_dir)
    if refusal is not None:
        screened = _screen_refused_table_message(
            store=store, usage_store=usage_store, state=state, worlds=worlds, session_id=session_id, text=text,
            safety_client=safety_client, safety_model_id=safety_model_id,
        )
        if screened is None:
            raise refusal
        return screened
    representative_names = [worlds[k].frame["representative"]["name"] for k in state.world_keys]
    anachronistic_ids = _round_anachronistic_term_ids(worlds)

    msg_uuid = client_msg_id or str(uuid.uuid4())
    participant_event_uuid = (
        str(uuid.uuid5(uuid.NAMESPACE_URL, f"cic:{session_id}:{msg_uuid}")) if client_msg_id else str(uuid.uuid4())
    )
    if client_msg_id and store.event_exists(participant_event_uuid):
        raise DuplicateMessage(session_id)
    participant_payload = {"text": text, "client_msg_id": msg_uuid}
    events.validate("participant_message", participant_payload)
    store.append(session_id=session_id, event_uuid=participant_event_uuid, event_type="participant_message", payload=participant_payload)
    round_no = state.round_no + 1

    gate_run = run_gate(
        session_id=session_id,
        safety_client=safety_client,
        safety_model_id=safety_model_id,
        participant_message=text,
        pressed=state.pressed,
        anachronistic_term_ids=anachronistic_ids,
        track_b_accumulator=state.safety.track_b_accumulator,
        world_key=None,
        check_ins_shown=state.safety.check_ins_shown,
        premise_catalogue=_round_premise_catalogue(worlds, state.world_keys),
    )
    grant = resolve_grant(
        grant_for, completed=state.turn_count, free_cap=round_module.TABLE_SESSION_ROUND_CAP
    )
    opening = open_table_round(
        gate_run=gate_run,
        representative_names=representative_names,
        track_a_last=state.safety.track_a_last,
        rounds_completed=state.turn_count,
        anachronistic_term_ids=anachronistic_ids,
        round_cap=grant.cap,
        limit_text=grant.limit_text,
        present_day_explained=state.present_day_explained,
        window_ends=[(worlds[k].frame.get("time_window") or {}).get("end") for k in state.world_keys],
        living_traditions=[bool(worlds[k].frame.get("living_tradition_flag")) for k in state.world_keys],
        analytic_premise_records={rid: r for k in state.world_keys for rid, r in worlds[k].analytic_premise_records.items()},
    )

    # The gate payload is written AFTER open_table_round - the bridge branch
    # updates its directive in place (engine.m4.round's own
    # record-what-the-voices-were-handed discipline), and a continue reads
    # this event back to re-derive what the voices are answering.
    events.validate("gate_decision", opening.gate)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="gate_decision", payload=opening.gate)
    for safety_state in opening.safety_state_events:
        events.validate("safety_state", safety_state)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="safety_state", payload=safety_state)
    for rec in gate_run.usage_records:
        usage_store.append(rec)

    # THE PRESSED FLAG - identical rule and identical reason as the
    # interview's handle_message (its own comment block is authoritative):
    # fires on the in-world answer, recording that this class has HAD its
    # first answer.
    out_of_scope_class = (opening.gate.get("out_of_scope") or {}).get("class")
    if opening.routing_action == "voice_with_directive" and out_of_scope_class in PRESSABLE_CLASSES:
        pressed_payload = {"class": out_of_scope_class}
        events.validate("escalation_pressed", pressed_payload)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="escalation_pressed", payload=pressed_payload)

    for fe in opening.facilitator_events:
        events.validate("facilitator_turn", fe)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fe)

    if opening.session_capped:
        capped_state = project_fresh(session_id, store)
        turn_no = _close_round(store, capped_state, reason="cap", turns=0)
        closed_payload = {"reason": "cap"}
        events.validate("session_closed", closed_payload)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="session_closed", payload=closed_payload)
        return TableMessageResult(
            round_no=round_no, round_open=False, routing_action=opening.routing_action,
            routing_reason=opening.routing_reason, degraded=opening.degraded,
            facilitator=opening.facilitator_events, turn_selected=None, voice=None, position=None,
            turn_no=turn_no, session_closed=True,
        )

    if not opening.voices_speak:
        # A governed round: the Facilitator's events above are the whole
        # round (Artifact-7 SS2) - closed immediately, turns: 0.
        if qc_recorder is not None:
            qc_recorder.record_safely(
                session_id=session_id, world_key="table:" + "+".join(sorted(worlds)), world=None,
                package_hash=None, model_id=None, question=text, routing_action=opening.routing_action,
                safety=opening.gate.get("safety"), voice_event=None,
                answer_text=opening.facilitator_events[-1].get("text") if opening.facilitator_events else None,
            )
        governed_state = project_fresh(session_id, store)
        turn_no = _close_round(store, governed_state, reason="selector_closed", turns=0, counts=opening.routing_action != SAFETY_FAILED.action)
        return TableMessageResult(
            round_no=round_no, round_open=False, routing_action=opening.routing_action,
            routing_reason=opening.routing_reason, degraded=opening.degraded,
            facilitator=opening.facilitator_events, turn_selected=None, voice=None, position=None, turn_no=turn_no,
        )

    return _advance_open_round(
        store=store, usage_store=usage_store, worlds=worlds, registry=registry,
        voice_client=voice_client, voice_model_id=voice_model_id,
        safety_client=safety_client, safety_model_id=safety_model_id,
        session_id=session_id, config=config,
        routing_action=opening.routing_action, routing_reason=opening.routing_reason,
        degraded=opening.degraded, facilitator=opening.facilitator_events,
        out_of_scope_class=out_of_scope_class,
        r27_enforce=r27_enforce,
        self_revision_enabled=self_revision_enabled,
        citation_attach_enabled=citation_attach_enabled,
        qc_recorder=qc_recorder,
        on_sentence=on_sentence,
    )


def _continue_table_round_unlocked(
    *,
    store: Store,
    usage_store: UsageLogStore,
    world_loader: LazyWorldLoader,
    registry: dict,
    voice_client,
    voice_model_id: str,
    safety_client,
    safety_model_id: str,
    session_id: str,
    config: RoundConfig | None = None,
    package_cache_dir: Path | None = None,
    r27_enforce: bool = False,
    self_revision_enabled: bool = True,
    citation_attach_enabled: bool = False,
    qc_recorder=None,
    on_sentence=None,
) -> TableMessageResult:
    config = config or RoundConfig()
    state = project_fresh(session_id, store)
    if not state.exists:
        raise SessionNotFound(session_id)
    # An idle close (engine.m4.idle_close) is reporting-only - see
    # engine.api.wiring.handle_message's own identical comment.
    if state.closed and state.close_reason != "idle":
        raise SessionClosed(session_id)
    if state.mode != "table" or not state.round_open:
        raise TableRoundNotOpen(session_id)

    worlds = _seated_worlds(state, world_loader, registry, package_cache_dir=package_cache_dir)
    gate_payload = _last_gate_payload(state)
    return _advance_open_round(
        store=store, usage_store=usage_store, worlds=worlds, registry=registry,
        voice_client=voice_client, voice_model_id=voice_model_id,
        safety_client=safety_client, safety_model_id=safety_model_id,
        session_id=session_id, config=config,
        routing_action=gate_payload.get("route") or "voice_pass_through",
        routing_reason="continuing the open round",
        degraded=bool(gate_payload.get("degraded")),
        facilitator=[],
        out_of_scope_class=(gate_payload.get("out_of_scope") or {}).get("class"),
        r27_enforce=r27_enforce,
        self_revision_enabled=self_revision_enabled,
        citation_attach_enabled=citation_attach_enabled,
        qc_recorder=qc_recorder,
        on_sentence=on_sentence,
    )


def handle_table_message(*, session_id: str, **kwargs) -> TableMessageResult:
    """Public entry - one advance in flight per table session (see
    _advance_lock). All real work is _handle_table_message_unlocked."""
    with _advance_lock(session_id):
        return _handle_table_message_unlocked(session_id=session_id, **kwargs)


def continue_table_round(*, session_id: str, **kwargs) -> TableMessageResult:
    """Public entry - same single-advance guarantee as handle_table_message:
    the mid-round-reload race (two clients continuing one round) is refused
    as TableAdvanceInFlight instead of doubling voice turns and spend."""
    with _advance_lock(session_id):
        return _continue_table_round_unlocked(session_id=session_id, **kwargs)


def get_round_close_reasons(store: Store, session_id: str) -> list[dict]:
    """Every round_closed event's own payload, oldest round first -
    diagnostic-only read (motivated by a real production round's own
    question: "why did it close there?"). selector_reason is
    present only on a genuine selector close (_close_round); the cap and
    floor_unmet_exhausted paths carry reason/turns/governance with no
    model free-text to show."""
    state = project_fresh(session_id, store)
    if not state.exists:
        raise SessionNotFound(session_id)
    return [event.payload for event in state.raw_events if event.event_type == "round_closed"]
