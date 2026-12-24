"""Three voice models, one turn path. Each question is answered as the first
message of a fresh interview session through engine.m3.generation's
LiveModelAnswerer, once per voice model. The safety and reader calls run on
the gate model once per question and are replayed byte-for-byte to the
other arms, so every arm answers from the same routing and evidence.

  python Sandbox/DeepSeek-Trial/run_trial.py --region us-east-1 --work <dir outside the repo> \
      --questions <questions.json> --dry-run
  python Sandbox/DeepSeek-Trial/run_trial.py ... --live-test <name> --cap-usd <n>
  python Sandbox/DeepSeek-Trial/run_trial.py ... --cache-probe --live-test <name> --cap-usd <n>
  python Sandbox/DeepSeek-Trial/run_trial.py ... --reading-context --live-test <name> --cap-usd <n>

--reading-context sets world.frame["reading_context"] on an in-memory copy of each loaded world and hands the turn's
evidence block the world and its reading cards and lens notes (engine.m4.reading_cards), so every arm of the run
answers with the reading additions of engine.m4.reading_context, including source context windows from
cic/texts/. The turn path renders the evidence block without a world, so the harness supplies it at that one
call. Each arm's name gains "_rc".

The work directory must lie outside the repository: it holds sealed probe
wording.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from engine.provider import guard  # noqa: E402

WORLDS = ("syr", "alx")
QUESTION_NUMBERS = ("01", "03", "05", "07", "09", "11", "13", "15", "17", "19")
VOICE_PATTERN = "us.anthropic.claude-sonnet-4-6"
GATE_PATTERN = "us.anthropic.claude-haiku-4-5"
CHALLENGER = "deepseek.v3.2"
ERGO_PATTERN = "us.amazon.ergo-1.0"
PLAN_A_VOICE = "us.anthropic.claude-sonnet-5-5"
PLAN_A_GATE = "us.anthropic.claude-haiku-5-5"
ERGO_MAX_TOKENS = 8192  # the Ergo model card: reasoning is fixed and uses part of the output budget; keep >= 8192
ENGINE_FLAGS = {"r27_enforce": True, "self_revision_enabled": True, "citation_attach_enabled": False, "streaming_enabled": False}
CAP_CEILING_USD = 5.00


def outside_repo(path: Path) -> Path:
    resolved = path.resolve()
    if resolved == REPO_ROOT or REPO_ROOT in resolved.parents:
        raise SystemExit(f"{path} is inside the repository; the work directory must be outside it")
    return resolved


def load_questions(path: Path) -> list[dict]:
    from engine.m3.sealed_probes import read_probe

    rows = []
    for q in json.loads(path.read_text(encoding="utf-8"))["questions"]:
        world, number = q["id"].split("-")
        if world not in WORLDS or number not in QUESTION_NUMBERS:
            continue
        text = read_probe(q["probe_id"])["text"] if q.get("sealed") else q["text"]
        if hashlib.sha256(text.encode()).hexdigest() != q["text_sha256"]:
            raise SystemExit(f"{q['id']}: wording does not match its filed hash")
        rows.append({**q, "text": text})
    return rows


def load_world(world_key: str):
    from engine.m1.registry import load_registry
    from engine.m4.world_loader import LazyWorldLoader

    registry = load_registry()
    entry = registry[world_key]
    loaded, _ = LazyWorldLoader().load(
        world_key, package_dir=REPO_ROOT / entry["package"]["location"], expected_manifest_hash=entry["package"]["manifest_hash"],
    )
    return loaded, registry, entry["package"]["manifest_hash"]


def system_chars(loaded) -> int:
    from engine.shape import shape_text

    return len(shape_text()) + len(loaded.prompt_text)


def prior_spend(name: str) -> float:
    """What earlier processes of this live test settled, from the ledger."""
    path = Path(guard.ledger_path())
    spent = 0.0
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            event = json.loads(line)
            if event.get("live_test") == name and event.get("event") == "settle":
                spent += float(event.get("priced_dollars") or 0.0)
    return spent


def price(model_id: str, usage) -> float:
    from engine.m8.cost import estimate_cost
    from engine.m8.price_tables import price_for_route
    from engine.provider.bedrock import normalize_usage

    return estimate_cost(normalize_usage(usage), price_for_route("voice_generation", model_id, "bedrock")).dollars


def usage_dict(usage) -> dict:
    return {k: getattr(usage, k, 0) or 0 for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")}


class _TimedStream:
    def __init__(self, inner, model_id: str, log: list):
        self._inner = inner
        self._model_id = model_id
        self._log = log
        self._stream = None

    def __enter__(self):
        self._started = time.monotonic()
        self._stream = self._inner.__enter__()
        return self._stream

    def __exit__(self, exc_type, exc, tb):
        entry = {"kind": "voice", "model_id": self._model_id, "seconds": round(time.monotonic() - self._started, 3), "failed": exc_type is not None}
        if exc_type is None:
            final = self._stream.get_final_message()
            entry.update(usage=usage_dict(final.usage), dollars=price(self._model_id, final.usage), stop_reason=final.stop_reason)
        self._log.append(entry)
        return self._inner.__exit__(exc_type, exc, tb)


class Router:
    """One client for the turn path: gate calls (create) to the gate model,
    replayed from disk when the same request was already answered; voice
    calls (stream) to the client of the model the request names."""

    def __init__(self, gate_client, voice_clients: dict, gate_dir: Path, log: list, max_tokens: dict | None = None, redraft: frozenset = frozenset(),
                 note_only: frozenset = frozenset(), deliver: frozenset = frozenset(), dense: frozenset = frozenset(),
                 limits: frozenset = frozenset()):
        self._gate = gate_client
        self._voice = voice_clients
        self._max_tokens = max_tokens or {}
        self._redraft = redraft
        self._note_only = note_only
        self._deliver = deliver
        self._dense = dense
        self._limits = limits
        self._dir = gate_dir
        self._log = log
        self.messages = self

    def create(self, **kwargs):
        from anthropic.types import Message

        if kwargs["model"] in self._voice:
            raise RuntimeError("a voice-model create call is outside this trial (citation attach is off)")
        key = hashlib.sha256(json.dumps({k: v for k, v in kwargs.items() if k != "timeout"}, sort_keys=True, default=str).encode()).hexdigest()
        path = self._dir / f"{key}.json"
        if path.exists():
            self._log.append({"kind": "gate", "replayed": True, "key": key[:12]})
            return Message.model_validate_json(path.read_text(encoding="utf-8"))
        started = time.monotonic()
        response = self._gate.messages.create(**kwargs)
        path.write_text(response.model_dump_json(), encoding="utf-8")
        self._log.append({
            "kind": "gate", "replayed": False, "key": key[:12], "model_id": kwargs["model"], "seconds": round(time.monotonic() - started, 3),
            "usage": usage_dict(response.usage), "dollars": price(kwargs["model"], response.usage),
        })
        return response

    def stream(self, **kwargs):
        if kwargs["model"] in self._max_tokens:
            kwargs = {**kwargs, "max_tokens": self._max_tokens[kwargs["model"]]}
        if kwargs["model"] in self._redraft:
            from ergo_fix import RedraftStream

            return RedraftStream(self._voice[kwargs["model"]], kwargs, self._log, price)
        if kwargs["model"] in self._limits:
            from ergo_fix import EMPTY_RETRY_MAX_TOKENS, LIMITS_NOTE, RedraftStream

            return RedraftStream(self._voice[kwargs["model"]], kwargs, self._log, price, note_text=LIMITS_NOTE, redraft=False,
                                 empty_retry_max_tokens=EMPTY_RETRY_MAX_TOKENS)
        if kwargs["model"] in self._dense:
            from ergo_fix import DENSE_NOTE, EMPTY_RETRY_MAX_TOKENS, RedraftStream

            return RedraftStream(self._voice[kwargs["model"]], kwargs, self._log, price, note_text=DENSE_NOTE, redraft=False,
                                 empty_retry_max_tokens=EMPTY_RETRY_MAX_TOKENS)
        if kwargs["model"] in self._deliver:
            from ergo_fix import DELIVERY_NOTE, EMPTY_RETRY_MAX_TOKENS, RedraftStream

            return RedraftStream(self._voice[kwargs["model"]], kwargs, self._log, price, note_text=DELIVERY_NOTE, redraft=False,
                                 empty_retry_max_tokens=EMPTY_RETRY_MAX_TOKENS)
        if kwargs["model"] in self._note_only:
            from ergo_fix import ERGO_NOTE_TRUE_LIMITS, RedraftStream

            return RedraftStream(self._voice[kwargs["model"]], kwargs, self._log, price, note_text=ERGO_NOTE_TRUE_LIMITS, redraft=False)
        return _TimedStream(self._voice[kwargs["model"]].messages.stream(**kwargs), kwargs["model"], self._log)


def reading_render(render, world, reading: dict):
    """render_evidence_block with the world and reading mapping on the outermost call only; the reading path
    calls render_evidence_block again for each part, and those inner calls must render bare."""
    depth = [0]

    def wrapped(evidence_block, **kwargs):
        depth[0] += 1
        try:
            if depth[0] == 1 and "world" not in kwargs:
                kwargs = {**kwargs, "world": world, "reading": reading}
            return render(evidence_block, **kwargs)
        finally:
            depth[0] -= 1
    return wrapped


def answer_one(loaded, registry, router, voice_model_id: str, gate_model_id: str, question: dict, reading: dict | None = None) -> dict:
    from engine.m3.generation import LiveModelAnswerer, LivePathSettings
    from engine.m4 import evidence as m4_evidence
    from engine.m4 import reading_context
    from engine.m4 import turn as m4_turn

    drafts: list[str] = []
    real_apply_net = m4_turn.apply_net
    real_render = m4_evidence.render_evidence_block

    def keeping_draft(*args, **kwargs):
        drafts.append(args[0] if args else kwargs["raw_text"])
        return real_apply_net(*args, **kwargs)

    m4_turn.apply_net = keeping_draft
    if reading is not None:
        import dataclasses
        loaded = dataclasses.replace(loaded, frame={**loaded.frame, reading_context.READING_CONTEXT: True})
        m4_evidence.render_evidence_block = reading_render(real_render, loaded, reading)
    try:
        answerer = LiveModelAnswerer(world=loaded, registry=registry, client=router,
                                     settings=LivePathSettings(voice_model_id=voice_model_id, safety_model_id=gate_model_id, **ENGINE_FLAGS))
        started = time.monotonic()
        result = answerer.answer(question["id"], question["text"])
        seconds = round(time.monotonic() - started, 3)
    finally:
        m4_turn.apply_net = real_apply_net
        m4_evidence.render_evidence_block = real_render
    turn = result.live_turn
    event = turn.voice_event or {}
    return {
        "text": result.text, "citations": result.citations, "routing_action": turn.routing_action, "routing_reason": turn.routing_reason,
        "sends": turn.sends, "voice_call_count": len(turn.voice_calls), "voice_calls": json.loads(json.dumps(turn.voice_calls, default=str)),
        "r27_regenerated": bool((event.get("attempts_meta") or {}).get("r27_regenerated")),
        "voice_set_aside": bool(event.get("r27_enforcement_exhausted")), "raw_drafts": drafts, "turn_seconds": seconds,
        "engine_usage": turn.usage,
        "facilitator_events": [{"kind": e.get("kind"), "text": e.get("text")} for e in (turn.facilitator_events or [])],
        "voice_event_kind": "set_aside" if event.get("r27_enforcement_exhausted") else ("voice" if turn.voice_event else None),
        "offered_ids": json.loads(json.dumps(event.get("offered_ids") or {}, default=list)),
    }


def print_settings(args, questions, worlds) -> None:
    print("SETTINGS")
    print(f"  region: {args.region}")
    print(f"  voice arms: {VOICE_PATTERN} (Bedrock Messages API, cache_control as the engine sends it); "
          f"{CHALLENGER} (Bedrock Converse, no cache points: Bedrock refuses them for this model); "
          f"{ERGO_PATTERN} (Bedrock Converse, cache points on system, voice max_tokens {ERGO_MAX_TOKENS})")
    print(f"  gate model: {GATE_PATTERN}, answered once per question and replayed to the other arms")
    print(f"  engine flags: {json.dumps(ENGINE_FLAGS, sort_keys=True)}; voice max_tokens 2048 (engine default)")
    print(f"  arms: {', '.join(args.arms)}" + ("; ergo_fix: Ergo with the writing note and one redraft below the NorthStar grade (Sandbox/DeepSeek-Trial/ergo_fix.py)" if "ergo_fix" in args.arms else "")
          + ("; ergo_note: Ergo with the writing note and its true-limits line, no redraft (Sandbox/DeepSeek-Trial/ergo_fix.py)" if "ergo_note" in args.arms else "")
          + ("; ergo_dense: ergo_deliver plus a dense-not-long line, about 150-220 words of substance (Sandbox/DeepSeek-Trial/ergo_fix.py)" if "ergo_dense" in args.arms else "")
          + ("; ergo_limits and planA_limits: the limits note (ergo_fix.LIMITS_NOTE: the writing note without modelled limit phrases, a limit only when what was given says so, every paragraph tagged), one resend on an empty draft, and the paragraph repair in place of a set-aside" if {"ergo_limits", "planA_limits"} & set(args.arms) else "")
          + (f"; planA and planA_limits: voice {PLAN_A_VOICE}, safety, reader and turn-picker calls on {PLAN_A_GATE} (their own gate, not replayed from the Haiku 4.5 one)" if {"planA", "planA_limits"} & set(args.arms) else "")
          + ("; ergo_deliver: ergo_note plus a tag-every-paragraph line, one resend at 16,384 tokens on an empty draft, and the paragraph repair in place of a set-aside (Sandbox/DeepSeek-Trial/delivery.py)" if "ergo_deliver" in args.arms else ""))
    if args.reading_context:
        print("  reading context: ON for every arm (frame reading_context set in memory; cards and lens notes from records/<world>/; arm names gain _rc)")
    print(f"  items: {len(questions)} questions x {len(args.arms)} arms = {len(args.arms) * len(questions)} voice answers")
    for w in WORLDS:
        qs = [q for q in questions if q["world"] == w]
        loaded, manifest = worlds[w]
        print(f"  {w}: package {manifest}; {len(qs)} questions, {sum(len(q['text']) for q in qs)} question characters; "
              f"cached system prompt {system_chars(loaded)} characters; ids {', '.join(q['id'] for q in qs)}")
    if args.live_test:
        print(f"  live test: {args.live_test}; cap ${args.cap_usd:.2f}; earlier processes settled ${prior_spend(args.live_test):.4f}")
    sys.stdout.flush()


def cache_probe(args, worlds) -> None:
    from engine.provider import bedrock_converse
    from engine.shape import shape_text

    from engine.provider.bedrock import resolve_model_id

    if args.probe_model == CHALLENGER:
        model_id = bedrock_converse.confirm_foundation_model(CHALLENGER, args.region)
    else:
        model_id = resolve_model_id(args.probe_model, args.region)
    client = bedrock_converse.make_client(args.region, cache_points=True)
    loaded, _ = worlds["syr"]
    system = [{"type": "text", "text": shape_text(), "cache_control": {"type": "ephemeral"}},
              {"type": "text", "text": loaded.prompt_text, "cache_control": {"type": "ephemeral"}}]
    out = []
    for n in (1, 2):
        try:
            message = client.messages.create(model=model_id, max_tokens=16, system=system, messages=[{"role": "user", "content": "Reply with one word: peace."}])
            out.append({"call": n, "model_id": model_id, "usage": usage_dict(message.usage), "cache_points_sent": message.cache_points_sent, "text": message.content[0].text})
        except RuntimeError as error:
            out.append({"call": n, "model_id": model_id, "error": str(error)})
    print(json.dumps({"cache_probe": out}, indent=1))
    (args.work / f"cache_probe_{model_id}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--region", required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--questions", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true", help="print the settings and counts; build no client")
    parser.add_argument("--cache-probe", action="store_true", help="two Converse calls with cache points on the syr prompt")
    parser.add_argument("--probe-model", default=CHALLENGER, choices=(CHALLENGER, ERGO_PATTERN), help="the model --cache-probe calls")
    parser.add_argument("--only", nargs="*", help="question ids to run")
    parser.add_argument("--arms", nargs="+", default=["sonnet", "deepseek", "ergo"], choices=("sonnet", "deepseek", "ergo", "ergo_fix", "ergo_note", "ergo_deliver", "ergo_dense", "ergo_limits", "planA", "planA_limits"), help="the arms to run")
    parser.add_argument("--reading-context", action="store_true", help="answer with the reading additions of engine.m4.reading_context")
    guard.add_arguments(parser)
    args = parser.parse_args()
    args.work = outside_repo(args.work)
    args.work.mkdir(parents=True, exist_ok=True)

    questions = load_questions(args.questions)
    if args.only:
        questions = [q for q in questions if q["id"] in set(args.only)]
    worlds = {}
    readings = {}
    for w in WORLDS:
        loaded, registry, manifest = load_world(w)
        worlds[w] = (loaded, manifest)
        if args.reading_context:
            from engine.m4.reading_cards import load_reading_context
            readings[w] = load_reading_context(REPO_ROOT / "records", w)
            if not readings[w]:
                raise SystemExit(f"--reading-context: no reading cards or lens notes for {w}")
    print_settings(args, questions, worlds)
    if args.dry_run:
        return
    if args.live_test and args.cap_usd + prior_spend(args.live_test) > CAP_CEILING_USD + 1e-9:
        raise SystemExit(f"--cap-usd {args.cap_usd} plus earlier spend ${prior_spend(args.live_test):.4f} would pass the approved ${CAP_CEILING_USD:.2f}")
    if args.cache_probe:
        cache_probe(args, worlds)
        return

    from engine.m1.registry import load_registry
    from engine.provider import bedrock_converse
    from engine.provider.bedrock import make_client, resolve_model_id

    voice_id = resolve_model_id(VOICE_PATTERN, args.region)
    gate_id = resolve_model_id(GATE_PATTERN, args.region)
    challenger_id = bedrock_converse.confirm_foundation_model(CHALLENGER, args.region)
    ergo_id = resolve_model_id(ERGO_PATTERN, args.region)
    plan_a = {"planA", "planA_limits"} & set(args.arms)
    plan_a_voice = plan_a_gate = None
    if plan_a:
        from engine.m8.price_tables import price_for_route

        plan_a_voice, plan_a_gate = resolve_model_id(PLAN_A_VOICE, args.region), resolve_model_id(PLAN_A_GATE, args.region)
        unpriced = [m for m in (plan_a_voice, plan_a_gate) if price_for_route("voice_generation", m, "bedrock") is None]
        if unpriced:
            raise SystemExit(f"no published price row for {', '.join(unpriced)} in engine/m8/price_tables.py; add it before a live run")
    anthropic_client = make_client(args.region)
    converse_client = bedrock_converse.make_client(args.region, cache_points=False)
    converse_cached = bedrock_converse.make_client(args.region, cache_points=True)
    registry = load_registry()
    gate_dir = args.work / "gate"
    gate_dir.mkdir(exist_ok=True)
    out_path = args.work / "turns.jsonl"
    done = {(r["id"], r["arm"]) for r in map(json.loads, out_path.read_text().splitlines())} if out_path.exists() else set()

    for q in questions:
        loaded, _ = worlds[q["world"]]
        for arm, model_id in (("sonnet", voice_id), ("deepseek", challenger_id), ("ergo", ergo_id), ("ergo_fix", ergo_id), ("ergo_note", ergo_id),
                              ("ergo_deliver", ergo_id), ("ergo_dense", ergo_id), ("ergo_limits", ergo_id),
                              ("planA", plan_a_voice), ("planA_limits", plan_a_voice)):
            name = arm + ("_rc" if args.reading_context else "")
            if arm not in args.arms or (q["id"], name) in done:
                continue
            log: list = []
            voice_clients = {voice_id: anthropic_client, challenger_id: converse_client, ergo_id: converse_cached}
            if plan_a_voice:
                voice_clients[plan_a_voice] = anthropic_client
            router = Router(anthropic_client, voice_clients, gate_dir, log,
                            max_tokens={ergo_id: ERGO_MAX_TOKENS}, redraft=frozenset({ergo_id}) if arm == "ergo_fix" else frozenset(),
                            note_only=frozenset({ergo_id}) if arm == "ergo_note" else frozenset(),
                            deliver=frozenset({ergo_id}) if arm == "ergo_deliver" else frozenset(),
                            dense=frozenset({ergo_id}) if arm == "ergo_dense" else frozenset(),
                            limits=frozenset({model_id}) if arm in ("ergo_limits", "planA_limits") else frozenset())
            arm_gate = plan_a_gate if arm in ("planA", "planA_limits") else gate_id
            try:
                row = answer_one(loaded, registry, router, model_id, arm_gate, q, readings.get(q["world"]) if args.reading_context else None)
            except guard.LiveTestCapReached:
                print(f"CAP REACHED before {q['id']} {arm}; stopping. Priced total ${guard.priced_total():.4f}")
                return
            except Exception as error:  # a turn that fails is recorded, not retried past the engine's own resend
                row = {"error": f"{type(error).__name__}: {error}"}
            if arm in ("ergo_deliver", "ergo_dense", "ergo_limits", "planA_limits") and not row.get("error") and (row.get("voice_set_aside") or (row.get("voice_event_kind") == "voice" and not row["text"].strip())):
                from delivery import repair
                from engine.m4 import evidence as m4_evidence

                drafts = [d for d in row.get("raw_drafts") or [] if d.strip()]
                fixed = repair(drafts[-1] if drafts else "", m4_evidence.repository_records_by_id(loaded.repository), row.get("offered_ids"))
                row["repair"] = {k: v for k, v in fixed.items() if k != "text"}
                if fixed["how"] != "none":
                    row.update(text=fixed["text"], citations=sorted({r for c in fixed["citations"] for r in c.get("record_ids", [])}),
                               voice_set_aside=False, voice_event_kind="voice")
            row.update(id=q["id"], world=q["world"], arm=name, model_id=model_id, calls=log,
                       voice_dollars=sum(c.get("dollars") or 0 for c in log if c["kind"] == "voice"),
                       gate_dollars=sum(c.get("dollars") or 0 for c in log if c["kind"] == "gate"))
            with out_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(row, ensure_ascii=False, default=str) + "\n")
            print(f"{q['id']} {arm}: {row.get('routing_action')} voice calls {row.get('voice_call_count')} "
                  f"${row['voice_dollars']:.4f} voice + ${row['gate_dollars']:.4f} gate; total ${guard.priced_total():.4f}", flush=True)
    print(json.dumps(guard.run_summary(), indent=1))


if __name__ == "__main__":
    main()
