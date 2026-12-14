"""Pure orchestration layer for the minimal test backend - no FastAPI import here, so this
is testable directly against a real Store/LazyWorldLoader with a fake Bedrock
client, no HTTP involved. engine.m4.turn.run_turn() has zero side effects by
design (see its own module docstring) - everything below is this module
owning the event-log/usage-log writes run_turn() deliberately leaves to its
caller.
"""
import json
import statistics
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

from engine.api.config import REPO_ROOT
from engine.m1.loader import load_fleet_records
from engine.m1.registry import is_built
from engine.m2.loader_stub import PackageRefused
from engine.m4 import events, facilitator_turns, session_code
from engine.m4.entrance import open_session
from engine.m4.package_fetch import ensure_package_local
from engine.m4.projection import SessionState, project_fresh
from engine.m4.rhythm import tally_from_transcript
from engine.m4.store import Store
from engine.m4 import evidence as ev
from engine.m4 import turn as turn_module
from engine.m4.grants import GrantProvider
from engine.m4.grants import resolve as resolve_grant
from engine.m4.turn import (
    SAFETY_ROUTES,
    TurnResult,
    UnhandledRoutingAction,
    run_gate,
    run_turn,
    safety_route_facilitator_events,
)
from engine.m4.uncited_claims import (
    build_uncited_claims_event,
    conversation_revealed_excerpts,
    known_tradition_names,
    match_named_tradition,
    tradition_known_in_window,
    world_records_mention_tradition,
)
from engine.m4.world_loader import LazyWorldLoader, LoadedWorld
from engine.m5.anachronism import anachronistic_term_ids as compute_anachronistic_term_ids
from engine.m5.failure import SAFETY_FAILED
from engine.m5.routing import PRESSABLE_CLASSES
from engine.m7.scheduler import STATUS_FILENAME
from engine.m7.session_reader import read_session
from engine.m8.cost import estimate_cost
from engine.m8.log_store import UsageLogStore
from engine.m8.price_tables import price_for_route

class UnknownWorldError(Exception):
    """world_key isn't in the registry (records/worlds.yaml)."""


class WorldNotAdmitted(Exception):
    """The world exists but its registry state is not admitted/open, and
    admission enforcement is on (Settings.enforce_admission - see its own
    comment for the stage-10 semantics). Raised before any session event is
    written; the app layer maps it to 403. Carries the world_key."""


# The registry states a participant-facing session may be built on once
# enforcement is on (Artifact-1 SS2's lifecycle: built -> admitted -> open;
# `built` means gates-green + compiled, NOT validated by the live admission
# battery or human review). The fixture world never reaches these states, so
# enforcement also closes the fixture-session hole for free.
ADMITTED_STATES = frozenset({"admitted", "open"})


def _check_admission(registry: dict, world_key: str, *, require_admitted: bool) -> None:
    entry = registry.get(world_key) or {}
    if entry.get("kind") == "formation" and not is_built(entry):
        # A formation world still being built is never seated, even with
        # enforcement off: a package pinned for its own live tests does not
        # make it built.
        raise WorldNotAdmitted(world_key)
    if not require_admitted:
        return
    if entry.get("state") not in ADMITTED_STATES:
        raise WorldNotAdmitted(world_key)


class SessionNotFound(Exception):
    """No session_started event exists for this session_id."""


class DuplicateMessage(Exception):
    """A client_msg_id this session has already processed - the retry is
    refused before any model call (409 at the API), never re-run."""


class SessionClosed(Exception):
    """A session_closed event is already on record (engine.m4.projection's
    SessionState.closed) - the session ended, most often via
    engine.m4.turn.SESSION_TURN_CAP's own graceful redirect, and no further
    message is answered. The message is still read by the safety call
    first (screen_refused_message), so a crisis typed into a closed session
    gets the Facilitator's safety turn rather than this refusal."""


class MessageTooLong(Exception):
    """The message is longer than MAX_MESSAGE_LENGTH. Like SessionClosed,
    raised only after the safety call has read it and found no safety route."""


# The longest message answered. A longer one (up to the API's hard bound)
# is still read by the safety call before it is refused.
MAX_MESSAGE_LENGTH = 4000


def screen_refused_message(
    *,
    store: Store,
    usage_store: UsageLogStore,
    state,
    session_id: str,
    text: str,
    client_msg_id: str | None,
    safety_client,
    safety_model_id: str,
    representative_name: str,
) -> "MessageResult | None":
    """System Hub decision 35: a message the service is about to refuse
    unread (a closed session, an over-long message) goes through the safety
    call first. When the safety call routes it to the Facilitator (or could
    not run, which gets the fixed line for a message nothing could read), the
    message, the gate decision and the Facilitator's safety turn are
    recorded and returned like any turn, and the session's state is
    otherwise unchanged (a closed session stays closed). Otherwise None,
    and the caller raises its refusal as before. The screen's own usage is
    always recorded."""
    gate_run = run_gate(
        session_id=session_id, safety_client=safety_client, safety_model_id=safety_model_id,
        participant_message=text, pressed=state.pressed, anachronistic_term_ids=set(),
        track_b_accumulator=state.safety.track_b_accumulator, world_key=state.world_key,
        check_ins_shown=state.safety.check_ins_shown,
    )
    for rec in gate_run.usage_records:
        usage_store.append(rec)
    action = gate_run.gate_result.routing.action
    if action not in SAFETY_ROUTES:
        return None
    unread = action == SAFETY_FAILED.action
    # A message nothing could read, sent where it is refused anyway, gets the fixed line with the redirect and
    # no promise that sending again will work. It uses no turn.
    facilitator_events = (
        [facilitator_turns.safety_unread_refused_turn()] if unread
        else safety_route_facilitator_events(gate_run, representative_name=representative_name, track_a_last=state.safety.track_a_last)
    )
    msg_uuid = client_msg_id or str(uuid.uuid4())
    participant_payload = {"text": text, "client_msg_id": msg_uuid}
    events.validate("participant_message", participant_payload)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="participant_message", payload=participant_payload)
    events.validate("gate_decision", gate_run.gate)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="gate_decision", payload=gate_run.gate)
    for safety_state in gate_run.safety_state_events:
        events.validate("safety_state", safety_state)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="safety_state", payload=safety_state)
    for fe in facilitator_events:
        events.validate("facilitator_turn", fe)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fe)
    turn_no = state.turn_count
    if not unread:
        turn_no += 1
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="turn_committed", payload={"turn_no": turn_no})
    return MessageResult(
        turn_no=turn_no, routing_action=action, routing_reason=gate_run.gate_result.routing.reason,
        degraded=gate_run.gate_result.degraded, facilitator=facilitator_events[-1], voice=None,
    )


class ProviderCallFailed(Exception):
    """run_turn() raised something other than UnhandledRoutingAction - most
    likely a failed voice call, or a programming or configuration fault. The participant_message event
    (if this happened mid-message) is already committed; nothing else is."""


@dataclass(frozen=True)
class MessageResult:
    turn_no: int
    routing_action: str | None
    routing_reason: str
    degraded: bool
    facilitator: dict | None
    voice: dict | None


def _load_world(
    world_loader: LazyWorldLoader,
    registry: dict,
    world_key: str,
    *,
    expected_manifest_hash: str | None = None,
    package_location_override: str | None = None,
    package_cache_dir: Path | None = None,
) -> LoadedWorld:
    entry = registry.get(world_key)
    if entry is None:
        raise UnknownWorldError(world_key)
    # package_location_override: an in-flight session's own pinned
    # directory, when it has one (see entrance.py's open_session
    # docstring) - never the registry's CURRENT pointer for that call, since
    # a repin between this session's open and this turn would otherwise
    # resolve a directory this session never verified against. Old packages
    # are never deleted, so the pinned directory is still there to read.
    # Falls back to today's registry pointer for callers with no pin of
    # their own (list_worlds, a fresh create_session/create_table_session)
    # and for sessions opened before this field existed.
    location = package_location_override or entry["package"]["location"]
    package_dir = REPO_ROOT / location
    # package_cache_dir is None for every caller that doesn't pass one
    # (every test app, and a real deploy with no bucket
    # configured) - ensure_package_local is a no-op in that case, package_dir
    # is used exactly as it always was. Only a real deploy with object
    # storage configured ever takes the fetch path, and only for a world
    # not already sitting on local disk.
    if package_cache_dir is not None:
        package_dir = ensure_package_local(package_dir=package_dir, cache_dir=package_cache_dir, key_prefix=location)
    world, _timing = world_loader.load(
        world_key, package_dir=package_dir, expected_manifest_hash=expected_manifest_hash or entry["package"]["manifest_hash"]
    )
    return world


def create_session(
    *,
    store: Store,
    world_loader: LazyWorldLoader,
    registry: dict,
    world_key: str,
    require_admitted: bool = False,
    package_cache_dir: Path | None = None,
    visitor_id: str | None = None,
    internal: bool = False,
) -> tuple[str, str]:
    """Returns (session_id, raw_code). The raw code is returned exactly once
    - only its hash is ever stored (engine.m4.session_code).

    require_admitted is the admission gate (Settings.enforce_admission):
    checked BEFORE the world is even loaded, so a refused create costs
    nothing and writes nothing.

    visitor_id passes straight through to open_session - see its own
    docstring; None here (anon_cap off, or a non-HTTP caller) is not an
    error, just a session the usage dashboard can't attribute to a
    visitor. internal passes through the same way."""
    _check_admission(registry, world_key, require_admitted=require_admitted)
    world = _load_world(world_loader, registry, world_key, package_cache_dir=package_cache_dir)
    session_id = str(uuid.uuid4())
    raw_code = session_code.generate_code()
    open_session(
        store,
        session_id=session_id,
        event_uuid=str(uuid.uuid4()),
        world_key=world_key,
        mode="interview",
        frame=None,
        code_hash=session_code.hash_code(raw_code),
        package_manifest_hash=world.manifest_hash,
        visitor_id=visitor_id,
        internal=internal,
        # The directory this world actually loaded from, pinned alongside
        # its hash - registry[world_key] re-read here rather than reusing
        # any value from _load_world above, since that call's own default
        # (no override) resolved through today's registry, which is
        # exactly the value this session needs to remember (see entrance.py).
        package_location=str(registry[world_key]["package"]["location"]),
    )

    # The conversation's first-ever line, Program-Spec SS71 ("visible at
    # door, thresholds, and close") - open_session above is the only
    # allowed writer of session_started itself (engine.m4.entrance's own
    # seal), not of everything create_session appends after it.
    representative = world.frame["representative"]
    # card_name over display_name: see door_turn's own docstring
    # (Built-World Voice Alignment). Falls back to display_name only for
    # an entry with no card_name (the fix fixture).
    world_name = registry[world_key].get("card_name") or world.frame["display_name"]
    door_event = facilitator_turns.door_turn(
        representative_name=representative["name"],
        world_name=world_name,
    )
    events.validate("facilitator_turn", door_event)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=door_event)

    return session_id, raw_code


def list_worlds(*, world_loader: LazyWorldLoader, registry: dict, require_admitted: bool = False, package_cache_dir: Path | None = None) -> list[dict]:
    """The doorway's own content, per formation world - never the fix
    fixture (kind == "fixture": "NOT one of the six formation worlds...
    never listed beside them, never admitted, never reachable by a
    participant", per its own registry comment). Reads each world's real
    compiled frame.json through the same LazyWorldLoader/manifest-hash
    verification path a session load uses, rather than re-deriving a second
    copy of this data by hand - the world-list screen was doing that until
    now (data/worlds.ts, baked at frontend build time, hand-copied from the
    registry with its own comment admitting "no /api/worlds endpoint exists
    yet"). Explicit field selection rather than returning `world.frame`
    whole: frame.json also carries `_generated_by`, a compiler/commit
    fingerprint with no participant-facing purpose.
    """
    worlds = []
    for world_key, entry in registry.items():
        if entry.get("kind") != "formation" or not entry.get("package") or not is_built(entry):
            continue  # a world still at the Library stage, or still being built, is not offered
        if require_admitted and entry.get("state") not in ADMITTED_STATES:
            # Under enforcement the doorway lists only worlds a participant
            # may actually enter - an unadmitted world simply is not
            # offered, rather than offered and then refused at the door.
            continue
        world = _load_world(world_loader, registry, world_key, package_cache_dir=package_cache_dir)
        frame = world.frame
        starters = frame.get("frames", {}).get("general_seeker", {}).get("starters", [])
        worlds.append(
            {
                "world_key": world_key,
                "census_id": entry.get("census_id"),
                "display_name": frame.get("display_name"),
                # BOTH name registers are kept: card_name
                # is the friendly participant-facing name ("the right
                # picture in their mind"), display_name the scholarly one
                # ("to show rigor"). The registry owns both.
                "card_name": entry.get("card_name") or frame.get("display_name"),
                # Registry-owned participant-facing doorway paragraph, plain
                # English, same registry-first
                # pattern as card_name. `horizon` below is the world_core's
                # model-facing self-description and stays served as the
                # fallback for a registry entry that hasn't authored one.
                "doorway_description": entry.get("doorway_description"),
                "representative": frame.get("representative"),
                "time_window": frame.get("time_window"),
                # doorway_place: participant-facing subtitle where the
                # registry authored one; frame's place is MODEL-FACING (it
                # compiles into the voice capsule's "Place:" line), which is
                # why the plain-English rewrite lives beside it instead of
                # replacing it.
                "place": entry.get("doorway_place") or frame.get("place"),
                "thinness_statement": frame.get("thinness_statement"),
                "horizon": frame.get("horizon"),
                "living_tradition_flag": frame.get("living_tradition_flag", False),
                "starters": starters,
                "app": entry.get("app"),
            }
        )
    return worlds


def get_transcript(store: Store, session_id: str) -> SessionState:
    state = project_fresh(session_id, store)
    if not state.exists:
        raise SessionNotFound(session_id)
    return state


@dataclass(frozen=True)
class PilotSummary:
    """Aggregate, participant-content-free counts over the whole session
    log. Never carries transcript text, citation content, or a session_id
    list - just enough to answer "how many" and "is the table round cap
    firing where it should," the two questions that prompted this."""

    total_sessions: int
    by_mode: dict[str, int]
    open_sessions: int
    closed_by_reason: dict[str, int]
    # round count -> how many table sessions closed there via the session
    # round cap (session_closed reason "cap", table mode only) - a direct
    # check on TABLE_SESSION_ROUND_CAP actually firing at the configured
    # number in real use, not just in a fake-backed test. Keys are strings
    # (JSON object keys, not a list) since the round count itself carries
    # the finding: unexpected keys mean the cap fired somewhere it
    # shouldn't have.
    table_round_counts_on_cap: dict[str, int]
    earliest_session_at: str | None
    latest_session_at: str | None
    # Sessions from a browser the team marked as its own, left out of every
    # count above.
    internal_sessions_left_out: int = 0


def get_pilot_summary(store: Store, *, since: str | None = None) -> PilotSummary:
    """Reuses engine.m7.session_reader (the M7 audit's own reader) rather
    than re-deriving the event fold a second way - this only tallies what
    that reader already exposes per session, never re-reads raw events
    itself. `since` passes straight through to Store.list_session_ids,
    the same M7-sweep filter. Internal sessions (the team's own tests) are
    left out and only counted."""
    session_ids = store.list_session_ids(since=since)
    internal_left_out = 0
    by_mode: dict[str, int] = {}
    closed_by_reason: dict[str, int] = {}
    table_round_counts_on_cap: dict[str, int] = {}
    open_sessions = 0
    earliest: str | None = None
    latest: str | None = None

    for session_id in session_ids:
        session = read_session(store, session_id)
        if session is None:
            continue
        if session.internal:
            internal_left_out += 1
            continue
        by_mode[session.mode] = by_mode.get(session.mode, 0) + 1
        if session.first_at and (earliest is None or session.first_at < earliest):
            earliest = session.first_at
        last = session.last_activity_at or session.first_at
        if last and (latest is None or last > latest):
            latest = last
        if not session.closed:
            open_sessions += 1
            continue
        reason = session.close_reason or "unknown"
        closed_by_reason[reason] = closed_by_reason.get(reason, 0) + 1
        if session.mode == "table" and reason == "cap":
            # table_wiring.handle_table_message's session_capped branch
            # always appends its OWN zero-turn round_closed (+
            # turn_committed) as the cap's own close, on top of however
            # many real rounds preceded it (the same event pair every
            # real round gets - table_wiring._close_round's own
            # docstring) - so the round count the cap actually fired AT
            # (what TABLE_SESSION_ROUND_CAP compares rounds_completed
            # against) is one fewer than the raw event count.
            round_no = str(len(session.rounds_closed) - 1)
            table_round_counts_on_cap[round_no] = table_round_counts_on_cap.get(round_no, 0) + 1

    return PilotSummary(
        total_sessions=len(session_ids) - internal_left_out,
        by_mode=by_mode,
        open_sessions=open_sessions,
        closed_by_reason=closed_by_reason,
        table_round_counts_on_cap=table_round_counts_on_cap,
        earliest_session_at=earliest,
        latest_session_at=latest,
        internal_sessions_left_out=internal_left_out,
    )


def _seconds_between(first_at: str, last_at: str) -> float:
    return (datetime.fromisoformat(last_at) - datetime.fromisoformat(first_at)).total_seconds()


def _median_and_average(values: list[float]) -> tuple[float | None, float | None]:
    if not values:
        return None, None
    return statistics.median(values), statistics.mean(values)


# usage.py: world_key is None for calls that belong to no single world
# (the Table's gate and selector calls, preflight, rows written before
# world_key existed) - bucketed here
# under an explicit key rather than dropped, so a reconciling total
# (sum of by_world calls) still equals usage_log's own row count.
_UNATTRIBUTED_WORLD_KEY = "_unattributed"


@dataclass(frozen=True)
class VisitorUsage:
    """Two duration measures: the typical single conversation's length
    (session_seconds) and how much of one
    visitor's time the app held across however many sessions they opened
    (visitor_total_seconds) - a visitor may open several sessions, so
    these can genuinely differ. Median alongside average on both, since a
    few very long or very short sessions would otherwise skew the average
    alone. A session runs from its start to its last message, reply or
    Facilitator turn; a session opened and left without a message is
    counted on its own, not as a zero-length conversation. Internal sessions
    (the team's own tests) are in none of these figures; they are only
    counted, in internal_sessions_left_out."""

    unique_visitors: int
    sessions_with_visitor_id: int
    sessions_without_a_message: int
    median_session_seconds: float | None
    average_session_seconds: float | None
    median_visitor_total_seconds: float | None
    average_visitor_total_seconds: float | None
    internal_sessions_left_out: int = 0


@dataclass(frozen=True)
class WorldUsage:
    world_key: str
    calls: int
    input_tokens: int
    output_tokens: int
    cache_creation_input_tokens: int
    cache_read_input_tokens: int
    # Sum of only the calls engine.m8.price_tables.price_for_call
    # could price - unpriced_calls says how many of `calls` are NOT
    # reflected in priced_dollars, so this never silently understates
    # itself as a complete total (spec principle 13: no guessed figure).
    priced_dollars: float
    unpriced_calls: int


@dataclass(frozen=True)
class RouteUsage:
    """What each model route's calls came to, priced as that route bills
    (a Bedrock regional profile carries its premium; the Anthropic API bills
    at list). The dollars are an estimate until the monthly reconciliation
    confirms them against the invoice. unpriced_calls reads as in WorldUsage."""
    route: str
    calls: int
    priced_dollars: float
    unpriced_calls: int


NOT_RECORDED = "not recorded"
LIVE_USE_LABEL = "live use, not yet split"
NAMED_TESTS_LABEL = "internal"
LIVE_TEST_REPORTS_DIR = Path(__file__).resolve().parents[1] / "m4" / "reports"
LIVE_TEST_REPORT_GLOB = "live-turn-report*.json"


@dataclass(frozen=True)
class LiveUse:
    """Every usage-log call that ran under no live-test name: participants'
    conversations and test conversations alike. Nothing in the log says which
    of the two a call was, and nothing here infers it, so the line stays
    unsplit until a marker exists."""
    label: str
    calls: int
    priced_dollars: float
    unpriced_calls: int


@dataclass(frozen=True)
class NamedTest:
    """One approved live test, counted as internal. name and route read
    NOT_RECORDED, and the other figures None, where the source (a report
    written before the fields existed) does not carry them; missing lists
    those fields so a gap is never read as a zero."""
    source: str
    name: str
    cap_usd: float | None
    route: str
    priced_total_usd: float | None
    calls: int | None
    world_keys: list[str]
    missing: list[str]


@dataclass(frozen=True)
class NamedTests:
    label: str
    tests: list[NamedTest]
    recorded_priced_dollars: float
    tests_with_gaps: int


@dataclass(frozen=True)
class AskCandidate:
    ask: str
    count: int
    session_ids: list[str]


@dataclass(frozen=True)
class RecentQuestion:
    asked_at: str
    world_keys: list[str]
    text: str


RECENT_QUESTION_DAYS = 7
RECENT_QUESTION_LIMIT = 500


@dataclass(frozen=True)
class UsageSummary:
    visitors: VisitorUsage
    by_world: list[WorldUsage]
    price_table_source: str | None
    by_route: list[RouteUsage] = field(default_factory=list)
    top_asks: list[AskCandidate] = field(default_factory=list)
    asks_generated_at: str | None = None
    asks_as_of_run: str | None = None
    live_use: LiveUse = field(default_factory=lambda: LiveUse(LIVE_USE_LABEL, 0, 0.0, 0))
    named_tests: NamedTests = field(default_factory=lambda: NamedTests(NAMED_TESTS_LABEL, [], 0.0, 0))
    recent_questions: list[RecentQuestion] = field(default_factory=list)
    recent_questions_total: int = 0


def _recent_questions(store: Store, now: datetime) -> tuple[list[RecentQuestion], int]:
    """Every participant message of the last RECENT_QUESTION_DAYS, word for
    word, newest first, the team's own sessions left out. Operator-only, the
    same tier as top_asks. At most RECENT_QUESTION_LIMIT, with the full count."""
    cutoff = (now - timedelta(days=RECENT_QUESTION_DAYS)).isoformat()
    found: list[RecentQuestion] = []
    for session_id in store.list_session_ids(since=cutoff):
        session = read_session(store, session_id)
        if session is None or session.internal:
            continue
        for message in session.participant_messages:
            if message["at"] >= cutoff and message["text"].strip():
                found.append(RecentQuestion(message["at"], session.world_keys, message["text"]))
    found.sort(key=lambda q: q.asked_at, reverse=True)
    return found[:RECENT_QUESTION_LIMIT], len(found)


def _latest_canon_candidates(m7_audit_root: Path) -> tuple[list[AskCandidate], str | None, str | None]:
    """Best-effort read of the M7 scheduler's own daily output
    (engine.m7.scheduler.run_once writes last_run.json every run;
    engine.m7.cli.audit calls write_canon_candidates every run - this
    reads, never recomputes). Never raises, same reporting-only posture
    as the scheduler itself: a missing or malformed file (scheduler
    hasn't run yet, or the deploy has m7_audit_root unset) comes back as
    an empty result, not an error."""
    status_path = m7_audit_root / STATUS_FILENAME
    if not status_path.exists():
        return [], None, None
    try:
        status = json.loads(status_path.read_text())
        candidates_path = Path(status["out_dir"]) / "canon-candidates.json"
        doc = json.loads(candidates_path.read_text())
    except (OSError, ValueError, KeyError):
        return [], None, None
    asks = [
        AskCandidate(ask=c["ask"], count=c["count"], session_ids=c["session_ids"])
        for c in doc.get("candidates", [])
    ]
    return asks, doc.get("generated_at"), status.get("run_at")


def _read_named_test_report(path: Path) -> NamedTest:
    """One committed live-turn report as a named test. Reports written before
    the live_test and usage fields exist read as NOT_RECORDED field by field;
    an unreadable file is listed, never dropped and never guessed at."""
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        doc = None
    if not isinstance(doc, dict):
        return NamedTest(path.name, NOT_RECORDED, None, NOT_RECORDED, None, None, [], ["live_test", "usage", "unreadable report"])
    missing: list[str] = []
    live_test = doc.get("live_test") if isinstance(doc.get("live_test"), dict) else {}

    def _text(key: str) -> str:
        value = live_test.get(key)
        if isinstance(value, str) and value.strip():
            return value
        missing.append(key)
        return NOT_RECORDED

    def _number(key: str) -> float | None:
        value = live_test.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
        missing.append(key)
        return None

    name = _text("name")
    cap_usd = _number("cap_usd")
    route = _text("route")
    priced_total = _number("priced_total_usd")
    usage = doc.get("usage")
    if isinstance(usage, list):
        calls: int | None = len(usage)
        worlds = sorted({r["world_key"] for r in usage if isinstance(r, dict) and isinstance(r.get("world_key"), str)})
    else:
        missing.append("usage")
        calls = None
        worlds = [doc["world_key"]] if isinstance(doc.get("world_key"), str) else []
    return NamedTest(path.name, name, cap_usd, route, priced_total, calls, worlds, missing)


def get_usage_summary(
    store: Store, usage_store: UsageLogStore, *, since: str | None = None, m7_audit_root: Path | None = None,
    live_test_reports_dir: Path | None = None, now: datetime | None = None,
) -> UsageSummary:
    """The usage dashboard's one aggregate:
    unique visitors and duration (the stated top priority), cost/tokens
    and per-world breakdown from usage_log, and the latest questions-asked
    rollup from the M7 daily scheduler's own canon-candidates.json - see
    _latest_canon_candidates above. Operator-only (admin-token-gated by
    its caller, engine.api.app), same tier canon-candidates.json already
    lives at (Artifact-8 §4) - never the broader shareable fleet-rollup
    tier, since top_asks carries participant-authored (if normalized)
    text.

    since filters the visitor/duration half exactly as get_pilot_summary's
    own `since` does. The cost/per-world half does NOT respect `since` yet -
    UsageLogStore.read_all() doesn't return created_at on its UsageRecord,
    so that half is always all-time until that's added - a disclosed scope
    boundary, not a silent one.

    One pass over the usage log and one over the committed live-test reports
    (live_test_reports_dir, default engine/m4/reports): a call tagged with a
    live-test name is counted as internal, every other call as live use,
    which stays one line, not yet split."""
    session_ids = store.list_session_ids(since=since)
    visitor_ids: set[str] = set()
    sessions_with_visitor = 0
    without_a_message = 0
    session_durations: list[float] = []
    visitor_totals: dict[str, float] = {}
    internal_left_out = 0

    for session_id in session_ids:
        session = read_session(store, session_id)
        if session is None or session.first_at is None:
            continue
        if session.internal:
            internal_left_out += 1
            continue
        if session.visitor_id:
            visitor_ids.add(session.visitor_id)
            sessions_with_visitor += 1
        if not session.participant_messages or session.last_activity_at is None:
            without_a_message += 1
            continue
        duration = _seconds_between(session.first_at, session.last_activity_at)
        session_durations.append(duration)
        if session.visitor_id:
            visitor_totals[session.visitor_id] = visitor_totals.get(session.visitor_id, 0.0) + duration

    median_session, average_session = _median_and_average(session_durations)
    median_visitor_total, average_visitor_total = _median_and_average(list(visitor_totals.values()))
    visitors = VisitorUsage(
        unique_visitors=len(visitor_ids),
        sessions_with_visitor_id=sessions_with_visitor,
        sessions_without_a_message=without_a_message,
        median_session_seconds=median_session,
        average_session_seconds=average_session,
        median_visitor_total_seconds=median_visitor_total,
        average_visitor_total_seconds=average_visitor_total,
        internal_sessions_left_out=internal_left_out,
    )

    by_route: dict[str, dict] = {}
    by_world: dict[str, dict] = {}
    price_sources: set[str] = set()
    live_use = {"calls": 0, "priced_dollars": 0.0, "unpriced_calls": 0}
    logged_tests: dict[str, dict] = {}
    for record in usage_store.read_all():
        key = record.world_key or _UNATTRIBUTED_WORLD_KEY
        test_bucket = (
            logged_tests.setdefault(record.live_test, {"calls": 0, "priced_dollars": 0.0, "unpriced_calls": 0, "routes": set(), "worlds": set()})
            if record.live_test else None
        )
        use_bucket = test_bucket if test_bucket is not None else live_use
        use_bucket["calls"] += 1
        if test_bucket is not None:
            test_bucket["routes"].add(record.provider)
            if record.world_key:
                test_bucket["worlds"].add(record.world_key)
        bucket = by_world.setdefault(
            key,
            {
                "calls": 0, "input_tokens": 0, "output_tokens": 0, "cache_creation_input_tokens": 0,
                "cache_read_input_tokens": 0, "priced_dollars": 0.0, "unpriced_calls": 0,
            },
        )
        bucket["calls"] += 1
        bucket["input_tokens"] += record.usage.input_tokens
        bucket["output_tokens"] += record.usage.output_tokens
        bucket["cache_creation_input_tokens"] += record.usage.cache_creation_input_tokens
        bucket["cache_read_input_tokens"] += record.usage.cache_read_input_tokens
        route_bucket = by_route.setdefault(record.provider, {"calls": 0, "priced_dollars": 0.0, "unpriced_calls": 0})
        route_bucket["calls"] += 1
        price_table = price_for_route(record.call_kind, record.model_id, record.provider)
        if price_table is None:
            bucket["unpriced_calls"] += 1
            route_bucket["unpriced_calls"] += 1
            use_bucket["unpriced_calls"] += 1
        else:
            dollars = estimate_cost(record.usage, price_table).dollars
            use_bucket["priced_dollars"] += dollars
            bucket["priced_dollars"] += dollars
            route_bucket["priced_dollars"] += dollars
            price_sources.add(price_table.source)

    by_world_list = [WorldUsage(world_key=k, **v) for k, v in sorted(by_world.items())]

    named: list[NamedTest] = [
        NamedTest(
            "usage log", name, None, ", ".join(sorted(b["routes"])), b["priced_dollars"], b["calls"], sorted(b["worlds"]),
            ["cap_usd"] + (["priced_total_usd (some calls unpriced)"] if b["unpriced_calls"] else []),
        )
        for name, b in sorted(logged_tests.items())
    ]
    reports_dir = LIVE_TEST_REPORTS_DIR if live_test_reports_dir is None else live_test_reports_dir
    named += [_read_named_test_report(p) for p in sorted(reports_dir.glob(LIVE_TEST_REPORT_GLOB))] if reports_dir.is_dir() else []

    top_asks: list[AskCandidate] = []
    asks_generated_at: str | None = None
    asks_as_of_run: str | None = None
    if m7_audit_root is not None:
        top_asks, asks_generated_at, asks_as_of_run = _latest_canon_candidates(m7_audit_root)
    recent_questions, recent_questions_total = _recent_questions(store, now or datetime.now(timezone.utc))

    return UsageSummary(
        visitors=visitors,
        by_world=by_world_list,
        by_route=[RouteUsage(route=k, **v) for k, v in sorted(by_route.items())],
        price_table_source=", ".join(sorted(price_sources)) or None,
        top_asks=top_asks,
        asks_generated_at=asks_generated_at,
        asks_as_of_run=asks_as_of_run,
        live_use=LiveUse(LIVE_USE_LABEL, **live_use),
        named_tests=NamedTests(
            NAMED_TESTS_LABEL, named,
            recorded_priced_dollars=sum(t.priced_total_usd or 0.0 for t in named),
            tests_with_gaps=sum(1 for t in named if t.missing),
        ),
        recent_questions=recent_questions,
        recent_questions_total=recent_questions_total,
    )


def _replay_text(entry: dict) -> str:
    """One past voice turn as the model should hear itself say it: every
    sentence it wrote, with the citations that VERIFIED re-attached.

    The tags have to go back on. Measured over a six-turn live conversation
    on desert: the voice cited 9 sentences on turn 1 and 6 on turn 2, then
    0, 0, 0, 0. From turn 3 every withheld sentence's reason was "with no
    citation tag" - not a bad tag, no tag at all. The model was reading its
    own prior turns in the history, seeing text with the tags stripped off,
    and copying that. Session memory was teaching the Representative to
    stop citing.

    Only the tags that survived the net are replayed, which is why this
    rebuilds from `citations` rather than keeping the raw output around.
    Turn 1 of that same run tagged three sentences to two record ids that
    do not exist (desert.dw.f6-e-struggle-interior,
    desert.dw.f1-i-discernment-contemplation - the net caught both). A
    fabricated id must not come back as an example of how to cite.

    Withheld sentences keep their text and lose their tags. They were shown
    to the participant - the net gates decoration, not text (Program-Spec
    M4) - so the model heard itself say them, and dropping them here would
    make its own memory disagree with what the person read.
    """
    said = (entry.get("text") or "").strip()
    for citation in entry.get("citations") or []:
        sentence = (citation.get("sentence") or "").strip()
        record_ids = citation.get("record_ids") or []
        if not sentence or not record_ids or sentence not in said:
            continue
        tags = " ".join(f"[[{rid}]]" for rid in record_ids)
        # BEFORE the terminal punctuation, the same rule the compiler uses
        # for demonstration tags (engine.m2.builders) and the same one the
        # net's own splitter assumes - a tag after the stop is carried onto
        # the next sentence.
        cut = max(sentence.rfind(mark) for mark in ".!?")
        tagged = f"{sentence} {tags}" if cut < 0 else f"{sentence[:cut]} {tags}{sentence[cut:]}"
        said = said.replace(sentence, tagged, 1)
    return said


def replay_transcript(state: SessionState, anachronistic_term_ids: set) -> list[dict]:
    """The transcript as session memory may replay it: each participant
    entry whose round routed bridge_turn has its text replaced by the
    underlying subject the voice actually received.

    SS77's "the voice never sees the participant's modern word" is honored
    on the bridge turn itself; without this replay it would leak one turn
    later, since history is built from the transcript's raw participant
    text, so from the next turn on the voice would read the barred word in
    its own replayed history. Fixed for both modes at once - the table's
    builders consume this same function.

    The route per participant message comes from the logged gate_decision
    (each participant_message's gate is the next gate_decision after it in
    the event order - a message whose request crashed before its gate wrote
    stays un-gated and replays raw, which is honest: no route ever resolved
    for it). The substitute text is derived by engine.m4.round.
    voice_message_for_round - the SAME derivation the live bridge turn
    used, so memory and the turn it remembers cannot disagree.

    A participant message whose gate could not run (route safety_unread_turn)
    is left out altogether.

    This does not touch _replay_text's own discipline ("history must match
    what the person read"): that rule is about the VOICE's words, which the
    participant read on screen. The participant's message was never shown
    back to the participant - substituting what the voice was actually
    handed keeps the voice's memory consistent with its own experience of
    the turn, which is the memory being replayed here.
    """
    from engine.m4.round import voice_message_for_round

    gate_for_message: list[dict | None] = []
    for event in state.raw_events:
        if event.event_type == "participant_message":
            gate_for_message.append(None)
        elif event.event_type == "gate_decision" and gate_for_message and gate_for_message[-1] is None:
            gate_for_message[-1] = event.payload

    result = []
    ordinal = 0
    for entry in state.transcript:
        if entry.get("speaker") == "participant":
            gate = gate_for_message[ordinal] if ordinal < len(gate_for_message) else None
            ordinal += 1
            if gate and gate.get("route") == SAFETY_FAILED.action:
                # Nothing read this message for risk, so no voice is ever handed it: not on its own turn, and not
                # later as part of what was said since its last turn.
                continue
            if gate and gate.get("route") in ("bridge_turn", "present_day_turn"):
                substitute, _directive = voice_message_for_round(gate, entry.get("text") or "", anachronistic_term_ids)
                if substitute:
                    entry = {**entry, "text": substitute}
        result.append(entry)
    return result


def history_from_transcript(transcript: list[dict]) -> list[dict]:
    """Program-Spec M4's "full-session memory", as Messages-API turns.
    Until now the generation call sent a single user message and the voice
    had never heard the last thing it said.

    Three deliberate choices, each with a test. The voice is replayed the
    text a participant actually read, with its verified citations back on
    it - see _replay_text for why the tags have to be there. Facilitator turns are left
    out: they belong to a different voice, and folding them in would put
    the Facilitator's words in the Representative's mouth. And pairs are
    emitted strictly alternating, so a participant message that produced no
    voice reply - a routing gap, a crisis turn, a turn the net emptied -
    leaves no dangling role behind.
    """
    history: list[dict] = []
    pending: str | None = None
    for entry in transcript:
        if entry.get("speaker") == "participant":
            pending = entry.get("text") or ""
        elif entry.get("speaker") not in (None, "facilitator") and pending is not None:
            said = _replay_text(entry)
            if said:
                history.append({"role": "user", "content": pending})
                history.append({"role": "assistant", "content": said})
            pending = None
    return history


def handle_message(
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
    package_cache_dir: Path | None = None,
    r27_enforce: bool = False,
    self_revision_enabled: bool = True,
    citation_attach_enabled: bool = False,
    grant_for: GrantProvider | None = None,
    on_sentence: Callable[[dict], None] | None = None,
    qc_recorder=None,
) -> MessageResult:
    state = project_fresh(session_id, store)
    if not state.exists:
        raise SessionNotFound(session_id)
    # An idle close (engine.m4.idle_close) is reporting-only - a
    # participant resuming with their session code is never refused for
    # it, unlike a real (cap/participant) close. project_fresh's own fold
    # already reopens state.closed once this message lands, so this is
    # the one place that still needs to look past it before that happens.
    refusal: Exception | None = None
    if state.closed and state.close_reason != "idle":
        refusal = SessionClosed(session_id)
    elif len(text) > MAX_MESSAGE_LENGTH:
        refusal = MessageTooLong(session_id)
    if refusal is not None:
        try:
            refused_world = _load_world(
                world_loader, registry, state.world_key, expected_manifest_hash=state.package_manifest_hash,
                package_location_override=state.package_location, package_cache_dir=package_cache_dir,
            )
            representative_name = refused_world.frame["representative"]["name"]
        except PackageRefused:
            representative_name = "the Representative"
        screened = screen_refused_message(
            store=store, usage_store=usage_store, state=state, session_id=session_id, text=text,
            client_msg_id=client_msg_id, safety_client=safety_client, safety_model_id=safety_model_id,
            representative_name=representative_name,
        )
        if screened is None:
            raise refusal
        return screened

    # The world pinned at session creation, not the registry's current value -
    # a mid-session recompile can't silently swap what serves an in-flight
    # session. Both the hash AND the directory are pinned (package_location):
    # a repin changes both in the registry, and resolving only
    # the hash pin against today's (post-repin) directory reliably refuses,
    # since the two no longer describe the same package - see entrance.py's
    # open_session docstring. A hash mismatch (still possible: a session
    # opened before package_location existed has no pin to fall back on)
    # surfaces as PackageRefused (engine.m2.loader_stub), left uncaught here
    # so the caller (app.py) maps it to a 503.
    world = _load_world(
        world_loader,
        registry,
        state.world_key,
        expected_manifest_hash=state.package_manifest_hash,
        package_location_override=state.package_location,
        package_cache_dir=package_cache_dir,
    )

    msg_uuid = client_msg_id or str(uuid.uuid4())
    # Idempotency, ENFORCED: client_msg_id is recorded in the payload, and
    # the dedupe key - event_uuid - is derived from it deterministically
    # rather than minted fresh every call, so the same logical message can
    # only ever be one event, a retried message cannot run a second full
    # turn and double the spend, and a replay is refused BEFORE any model
    # call runs.
    participant_event_uuid = (
        str(uuid.uuid5(uuid.NAMESPACE_URL, f"cic:{session_id}:{msg_uuid}")) if client_msg_id else str(uuid.uuid4())
    )
    if client_msg_id and store.event_exists(participant_event_uuid):
        raise DuplicateMessage(session_id)
    participant_payload = {"text": text, "client_msg_id": msg_uuid}
    events.validate("participant_message", participant_payload)
    store.append(session_id=session_id, event_uuid=participant_event_uuid, event_type="participant_message", payload=participant_payload)

    already_told_ids = {
        record_id
        for turn in state.transcript
        for citation in (turn.get("citations") or [])
        for record_id in citation.get("record_ids", [])
    }
    # Same shape, same reason, for engine.m4.name_bridge.find_figures_used:
    # figure ids a prior turn this session already bridged, read from that
    # turn's own figures_used - see engine.m4.turn.run_turn's docstring on
    # already_bridged_figure_ids for why this lives with the caller.
    already_bridged_figure_ids = {
        figure["id"]
        for turn in state.transcript
        for figure in (turn.get("figures_used") or [])
    }
    # Same shape again, for engine.m4.term_glosses.find_glosses_used: term
    # ids a prior turn this session already glossed, read from that turn's
    # own glosses (a required voice_turn key since the event catalog was
    # written; this is the first thing that ever populates it).
    already_bridged_gloss_ids = {
        gloss["id"]
        for turn in state.transcript
        for gloss in (turn.get("glosses") or [])
    }
    term_ids = compute_anachronistic_term_ids(load_fleet_records(), world.frame["time_window"])
    # History replays bridged rounds' participant text as the underlying
    # subject the voice actually received (SS77 applied to session memory,
    # not only the live turn - see replay_transcript's own docstring).
    replayed = replay_transcript(state, term_ids)
    history = history_from_transcript(replayed)

    turn_no = state.turn_count + 1

    # Unconditional, never gated behind the enforcement flag: this keeps
    # _other_tradition_directive's fixed honest-limit sentence from being
    # said when this world's own records already name the tradition
    # asked about. match_named_tradition works from the raw participant
    # text, independent of whatever the reader ends up classifying -
    # harmless to compute even on a turn the reader does not route
    # other_tradition, since _build_turn_directive only ever reads it
    # when is_other_tradition_first_ask is also true.
    named_tradition_key = match_named_tradition(text, registry, exclude_world_key=state.world_key)
    other_tradition_evidence_ids = (
        world_records_mention_tradition(ev.repository_records_by_id(world.repository), registry[named_tradition_key])
        if named_tradition_key else None
    )
    # The pivot's own licence for the same named tradition has two
    # conditions: (a) from the registry's own time_windows, (b) from what
    # this conversation actually said, read from the same replayed
    # transcript the voice's own history is (what the voice was actually
    # told). state was projected before this turn's own participant_message
    # was appended, so the question itself is not counted as a revelation.
    # No other Representative speaks in an interview, so the third
    # source - another Representative naming the tradition - is empty here
    # by construction.
    other_tradition_known_in_window = (
        tradition_known_in_window(registry[state.world_key], registry[named_tradition_key])
        if named_tradition_key else None
    )
    other_tradition_revealed = (
        conversation_revealed_excerpts(replayed, registry[named_tradition_key], speaking_world_key=state.world_key)
        if named_tradition_key else None
    )

    grant = resolve_grant(
        grant_for, completed=len(history) // 2, free_cap=turn_module.SESSION_TURN_CAP
    )
    try:
        result: TurnResult = run_turn(
            session_id=session_id,
            voice_client=voice_client,
            voice_model_id=voice_model_id,
            safety_client=safety_client,
            safety_model_id=safety_model_id,
            world=world,
            participant_message=text,
            pressed=state.pressed,
            anachronistic_term_ids=term_ids,
            track_b_accumulator=state.safety.track_b_accumulator,
            track_a_last=state.safety.track_a_last,
            check_ins_shown=state.safety.check_ins_shown,
            present_day_explained=state.present_day_explained,
            tradition_name=registry[state.world_key].get("card_name") or world.frame["display_name"],
            already_told_ids=already_told_ids,
            already_bridged_figure_ids=already_bridged_figure_ids,
            already_bridged_gloss_ids=already_bridged_gloss_ids,
            history=history,
            previous_kind=state.last_kind,
            rhythm=tally_from_transcript(state.transcript),
            r27_enforce=r27_enforce,
            known_tradition_names=known_tradition_names(registry, exclude_world_key=state.world_key) if r27_enforce else None,
            other_tradition_evidence_ids=other_tradition_evidence_ids,
            other_tradition_known_in_window=other_tradition_known_in_window,
            other_tradition_revealed=other_tradition_revealed,
            self_revision_enabled=self_revision_enabled,
            turn_cap=grant.cap,
            limit_text=grant.limit_text,
            on_sentence=on_sentence,
            citation_attach_enabled=citation_attach_enabled,
        )
    except UnhandledRoutingAction:
        # Not caught and softened into a note about a test build: every
        # routing action has real content now, so the state such a note
        # would describe cannot occur, and a graceful degradation path for
        # an impossible state would just be a permanently-false field in
        # the public response schema.
        #
        # The raise in engine.m4.turn stays as the guard for a routing action
        # someone adds without a branch. Re-raised here so it
        # surfaces as itself - a programming error, a 500 - rather than
        # being swallowed by the provider-failure catch below and reported
        # to the operator as a Bedrock problem it is not.
        raise
    except Exception as exc:
        # A failure of the voice call, or any fault the gate calls do not
        # answer for themselves (engine.m5.live_calls turns a call that could
        # not run into a failed gate call, which the gate answers with the
        # fixed Facilitator line). Nothing commits past this point; the participant_message stays in the log
        # as evidence of what was sent and they may resend.
        raise ProviderCallFailed(str(exc)) from exc

    # What the gate actually said, written whole - engine.m4.turn assembles
    # it, where the two gate outcomes are; this writes it verbatim rather
    # than rebuilding a second version that could drift from the first.
    # Any key silently hardcoded blank would make a successful gate and a
    # failed one indistinguishable in the record, leaving the M7 audit
    # nothing to audit.
    gate_payload = result.gate
    events.validate("gate_decision", gate_payload)
    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="gate_decision", payload=gate_payload)

    # THE PRESSED FLAG'S ONLY WRITER. engine.m5.routing rule 5 gives a
    # pressable out_of_scope class its in-world answer on the first ask and
    # the etic turn on the second - "second" is read from
    # SessionState.pressed, which folds from escalation_pressed
    # (engine.m4.events, folded in engine.m4.projection). Without this
    # append, `pressed` stays permanently {}, every ask reads as a first
    # ask, and etic_turn is unreachable by any real session.
    #
    # It fires on the in-world answer, not on the etic turn: what the flag
    # records is that this class has now HAD its first answer, so the next
    # ask is a press. Appending it after the etic turn would be recording a
    # state the session had already used. Re-appending on a later first-ask
    # is harmless - the projection folds it to True either way.
    # What the sealed safety call said, kept. Written straight after the
    # gate decision it derives from, and only when something changed - most
    # turns append nothing. This RECORDS ONLY: routing is untouched, the
    # safety call's own input is untouched, and nothing reads the
    # accumulator back except the next turn's own payload. The threshold
    # that would act on it is a separate decision (engine.m5.
    # safety_accumulation).
    for safety_state in result.safety_state_events:
        events.validate("safety_state", safety_state)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="safety_state", payload=safety_state)

    out_of_scope_class = (gate_payload.get("out_of_scope") or {}).get("class")
    if result.routing_action == "voice_with_directive" and out_of_scope_class in PRESSABLE_CLASSES:
        pressed_payload = {"class": out_of_scope_class}
        events.validate("escalation_pressed", pressed_payload)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="escalation_pressed", payload=pressed_payload)

    facilitator_payload = None
    for fe in result.facilitator_events:
        events.validate("facilitator_turn", fe)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fe)
        facilitator_payload = fe  # today there's ever 0 or 1; last one wins for the response shape

    # THE CAP'S OWN CLOSE. session_cap_turn's facilitator_turn (just appended
    # above, kind="close") is the participant-facing side; this is the
    # state-changing side - the same session_closed/reason="cap" shape
    # engine.m4.events and engine.m4.projection already carried, unused,
    # before this turn cap existed to fire it. Appended after the
    # facilitator_turn so a reader replaying the log sees the closing words
    # before the event that makes them final.
    if result.routing_action == "session_cap_turn" and grant.limit_text is None:
        closed_payload = {"reason": "cap"}
        events.validate("session_closed", closed_payload)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="session_closed", payload=closed_payload)

    voice_payload = None
    if result.voice_event is not None:
        events.validate("voice_turn", result.voice_event)
        store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="voice_turn", payload=result.voice_event)
        voice_payload = result.voice_event

        # Report-only: same out_of_scope_class already read above for the
        # pressed-flag append, not re-derived - a voice_with_directive turn
        # routed via other_tradition is the "own doctrine in another
        # tradition's turn" shape build_uncited_claims_event's own
        # classify_other_tradition_turn is built to catch.
        uncited_event = build_uncited_claims_event(
            result.voice_event,
            registry=registry,
            is_other_tradition_turn=(result.routing_action == "voice_with_directive" and out_of_scope_class == "other_tradition"),
        )
        if uncited_event is not None:
            events.validate("uncited_claims", uncited_event)
            store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="uncited_claims", payload=uncited_event)

        # The interview-mode analog of engine.api.table_wiring's own
        # seat_identity_guard_exhausted handling below - the voice_turn
        # just persisted above already carries empty text (engine.m4.turn
        # sets it that way), so the Facilitator's own turn is what a
        # participant actually reads. "Last one wins" (this function's own
        # established convention for facilitator_payload) is correct here
        # too: an r27-exhausted turn is a real generation failure for this
        # turn, which supersedes any other facilitator_event the same turn
        # produced.
        if result.voice_event.get("r27_enforcement_exhausted"):
            fallback_event = facilitator_turns.voice_rejected_turn(world.frame["representative"]["name"])
            events.validate("facilitator_turn", fallback_event)
            store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="facilitator_turn", payload=fallback_event)
            facilitator_payload = fallback_event

    store.append(session_id=session_id, event_uuid=str(uuid.uuid4()), event_type="turn_committed", payload={"turn_no": turn_no})

    for rec in result.usage_records:
        usage_store.append(rec)

    if qc_recorder is not None:
        set_aside = voice_payload and voice_payload.get("r27_enforcement_exhausted")
        shown_voice = voice_payload if voice_payload and not set_aside else None
        qc_recorder.record_safely(
            session_id=session_id, world_key=state.world_key, world=world,
            package_hash=state.package_manifest_hash, model_id=voice_model_id if shown_voice else None,
            question=text, routing_action=result.routing_action, safety=gate_payload.get("safety"),
            voice_event=shown_voice,
            answer_text=shown_voice["text"] if shown_voice else (facilitator_payload or {}).get("text"),
        )

    return MessageResult(
        turn_no=turn_no,
        routing_action=result.routing_action,
        routing_reason=result.routing_reason,
        degraded=result.degraded,
        facilitator=facilitator_payload,
        voice=voice_payload,
    )
