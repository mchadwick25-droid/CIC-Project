"""Run the passage-finding step, stage by stage. Every model step is a set of request files and a list of reply paths,
answered by readers inside the plan; this tool never calls a model.

  python -m cic.engine.passage_finding.cli proof-export   --world W --db DB --out DIR [--count 60] [--seed S]
  python -m cic.engine.passage_finding.cli proof-gate     --world W --db DB --out DIR
  python -m cic.engine.passage_finding.cli proof-score    --out DIR
  python -m cic.engine.passage_finding.cli net            --world W --db DB --models M --vectors V --questions Q --out DIR
  python -m cic.engine.passage_finding.cli read-export    --db DB --out DIR
  python -m cic.engine.passage_finding.cli propose-export --world W --db DB --out DIR
  python -m cic.engine.passage_finding.cli gate-export    --world W --db DB --out DIR --proof RESULT
  python -m cic.engine.passage_finding.cli narrow-export  --db DB --out DIR
  python -m cic.engine.passage_finding.cli recheck-export --world W --db DB --out DIR
  python -m cic.engine.passage_finding.cli final          --out DIR

A stage writes <out>/<stage>/requests/*.json, <out>/<stage>/replies/ (empty, for the readers) and one list file per reader,
each line a request path and the reply path to write. The next stage reads the replies.
"""
import argparse
import json
import sys
from dataclasses import asdict
from datetime import date
from functools import lru_cache
from pathlib import Path

from . import gate, narrowing, net, permission, proof, reader, texts
from .paths import REPO_ROOT

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def _read(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _safe(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in name)


def _export(stage: Path, by_reader: dict[str, list[dict]]) -> None:
    (stage / "replies").mkdir(parents=True, exist_ok=True)
    for name, requests in by_reader.items():
        lines = []
        for body in requests:
            request_path = stage / "requests" / f"{_safe(body['item_id'])}.json"
            _write(request_path, body)
            lines.append(f"{request_path} {stage / 'replies' / (_safe(body['item_id']) + '.json')}")
        (stage / f"list_{name}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{stage}: {sum(len(r) for r in by_reader.values())} request(s) for {len(by_reader)} reader(s)")


def _replies(stage: Path) -> dict[str, dict]:
    out = {}
    for path in sorted((stage / "replies").glob("*.json")):
        reply = _read(path)
        out[reply["item_id"]] = reply
    return out


def _split(items: list, per: int) -> dict[str, list]:
    count = max(1, -(-len(items) // per))
    return {f"R{n + 1}": items[n::count] for n in range(count)}


@lru_cache
def _world(world: str) -> tuple[dict, dict]:
    from engine.m1.registry import load_registry

    from .search.lens import world_rows

    return world_rows(world), load_registry()[world]["time_window"]


def cmd_proof_export(args) -> int:
    out = Path(args.out)
    items = proof.draw(proof.eligible(args.world, Path(args.db)), args.count, args.seed)
    _write(out / "items.json", {"world": args.world, "seed": args.seed, "count": len(items), "items": items})
    _export(out / "shape", _split([proof.shape_request(i, Path(args.db)) for i in items], 30))
    return 0


def cmd_proof_gate(args) -> int:
    out = Path(args.out)
    data = _read(out / "items.json")
    shaped = _replies(out / "shape")
    missing = [i["record_id"] for i in data["items"] if i["record_id"] not in shaped]
    if missing:
        raise SystemExit(f"no shaped claim for {len(missing)} item(s), first {missing[0]}")
    rows, _ = _world(args.world)
    entries = proof.proposals(data["items"], shaped, args.world)
    readers = proof.assign(entries, data["seed"])
    truth, by_reader, n = {}, {}, 0
    for name, group in readers.items():
        by_reader[name] = []
        for p, version, _ in group:
            n += 1
            item_id = f"G{n:03d}"
            truth[item_id] = {"proposal": p.proposal_id, "truth": version}
            p.proposal_id = item_id
            by_reader[name].append(gate.reader_request(p, Path(args.db), name, rows))
    _write(out / "truth.json", truth)
    _export(out / "gate", by_reader)
    return 0


def cmd_proof_score(args) -> int:
    out = Path(args.out)
    truth = _read(out / "truth.json")
    replies = _replies(out / "gate")
    unnamed = [k for k in sorted(truth) if k in replies and not gate.parse_verdict(replies[k]).testimony]
    if unnamed:
        raise SystemExit(f"{len(unnamed)} repl(ies) name no kind of testimony, first {unnamed[0]}")
    decisions = {k: gate.parse_verdict(r).passed for k, r in replies.items() if k in truth}
    result = proof.score({k: v["truth"] for k, v in truth.items()}, decisions)
    record = {"world": _read(out / "items.json")["world"], "date": str(date.today()), "reader_model": proof.READER_MODEL,
              "gate_brief_sha256": gate.brief_digest(), "score": result,
              "items": {k: {**truth[k], "passed": decisions.get(k), "note": replies.get(k, {}).get("note", ""),
                            "unsupported_part": replies.get(k, {}).get("unsupported_part", ""),
                            "who_speaks": replies.get(k, {}).get("who_speaks", "")} for k in sorted(truth)}}
    _write(out / "result.json", record)
    print(json.dumps(result, indent=1))
    return 0 if result["passed"] else 1


def cmd_net(args) -> int:
    from .search.engine import Search
    from .search.meaning import VectorStore
    from .search.onnx_models import BgeSmallEmbedder

    from .search.lens import rows_reached

    rows, _ = _world(args.world)
    models = Path(args.models)
    embedder = BgeSmallEmbedder(models / "bge-small-en-v1.5.onnx", models / "bge-small-en-v1.5.tokenizer.json")
    search = Search(Path(args.db), args.world, embedder=embedder, rows=rows)
    full = VectorStore.load(VectorStore.folder_for(Path(args.vectors), Path(args.db), args.world, embedder.model_id, search.lens))
    if full is None:
        raise SystemExit("no vectors for this world's lens; build them first")
    search.store = full
    labels, reached = net.row_labels(rows), rows_reached(Path(args.db), rows, search.lens)
    unreached = sorted(set(labels) - set(reached.values()))
    questions = net.load_questions(Path(args.questions))
    result = {"world": args.world, "questions_sha256": net.questions_digest(Path(args.questions)),
              "searched_rows": len(labels) - len(unreached), "unreached_rows": unreached,
              "lens_passages": len(search.lens), "nets": {}, "labels": {}}
    for q in questions["questions"]:
        result["nets"][q["id"]] = [texts.get(Path(args.db), i).passage_id for i in net.cast(search, q)]
    result["labels"] = {p: {"row_id": reached[p], **labels[reached[p]]} for p in sorted({p for ps in result["nets"].values() for p in ps})}
    _write(Path(args.out) / "net.json", result)
    print(f"net: {len(result['nets'])} question(s), {result['searched_rows']} row(s), {len(search.lens)} passage(s) in the lens; "
          f"{len(unreached)} row(s) with no passage to search")
    return 0


def cmd_read_export(args) -> int:
    out = Path(args.out)
    nets = _read(out / "net.json")
    questions = {q["id"]: q for q in net.load_questions(Path(args.questions))["questions"]}
    requests, keys = [], {}
    for qid, pids in nets["nets"].items():
        ids = [texts.get(Path(args.db), p).id for p in pids]
        body, key = reader.request(questions[qid], ids, Path(args.db), args.seed, "")
        requests.append(body)
        keys[qid] = key
    by_reader = _split(requests, args.per_reader)
    for name, bodies in by_reader.items():
        for body in bodies:
            body["reader"] = name
    _write(out / "read_keys.json", keys)
    _export(out / "read", by_reader)
    return 0


def work_dates(row: dict, window: dict) -> dict:
    """The dates offered for words in the work's own voice: the book's, cut to the world's window where they meet.
    A tradition's own undated book is offered the window; an undated outside book is offered nothing."""
    dated = gate.carrier_date(row)
    if dated is None:
        return {"from": window["start"], "to": window["end"]} if row.get("role") == "tradition" else {}
    if dated["end"] < window["start"] or dated["start"] > window["end"]:
        return {"from": dated["start"], "to": dated["end"]}
    return {"from": max(dated["start"], window["start"]), "to": min(dated["end"], window["end"])}


def _settled(p: gate.Proposal, checks: list[dict], reply: dict | None) -> gate.Decision:
    """The gate's decision on a proposal, then what kind of evidence it is and whether a Representative may use it."""
    verdict = gate.parse_verdict(reply) if reply else None
    decision = gate.decide(p, [gate.Check(**c) for c in checks], verdict)
    return gate.settle(p, decision, verdict, gate.shelf_row(p, _world(p.world)[0]), permission.rules_for(p.world))


def cmd_propose_export(args) -> int:
    from .search.lens import bound_row

    out = Path(args.out)
    rows, window = _world(args.world)
    keys = _read(out / "read_keys.json")
    questions = {q["id"]: q for q in net.load_questions(Path(args.questions))["questions"]}
    picks, requests = {}, []
    for qid, reply in _replies(out / "read").items():
        pid = reader.pick(reply, keys[qid])
        picks[qid] = {"pick": pid, "reply": reply}
        if pid is None:
            continue
        passage = texts.get(Path(args.db), pid)
        row_id = bound_row(rows[passage.file], passage.division_locus)
        row = next(r for r in rows[passage.file] if r["row_id"] == row_id)
        requests.append({"item_id": qid, "question": questions[qid]["wordings"][0], "work": row_id,
                         **texts.setting_of(Path(args.db), passage),
                         "speaker_names": sorted({proof.speaker_name(p.stem) for p in (Path(gate.RECORDS_DIR) / args.world / "figure").glob("*.md")}),
                         "work_dates": work_dates(row, window),
                         "reply_format": {"item_id": "copy", "quote": "exact words", "speaker": "name",
                                          "setting": {f: "text or empty" for f in gate.SETTING_FIELDS}, "claim": "one sentence",
                                          "years": {"from": "year or empty", "to": "year or empty"}}})
        picks[qid].update({"passage_id": pid, "row_id": row_id})
    _write(out / "picks.json", picks)
    _export(out / "propose", _split(requests, args.per_reader))
    return 0


def _proposal_from(qid: str, reply: dict, pick: dict, db: Path, world: str, sources: dict) -> gate.Proposal:
    passage = texts.get(db, pick["passage_id"])
    first, last = gate.line_span(passage.file, passage.byte_start, passage.byte_end)
    source_id = next((sid for sid, s in sources.items() if s.get("shelf_row") == pick["row_id"]), None)
    years = {k: int(v) for k, v in (reply.get("years") or {}).items() if str(v).lstrip("-").isdigit()}
    setting = {k: str(v).strip() for k, v in (reply.get("setting") or {}).items() if k in gate.SETTING_FIELDS and str(v).strip()}
    return gate.Proposal(proposal_id=qid, world=world, passage_id=pick["passage_id"], file=passage.file, line_start=first,
                         line_end=last, row_id=pick["row_id"], work=pick["row_id"], quote=str(reply.get("quote", "")),
                         speaker=str(reply.get("speaker", "")), setting=setting, claim=str(reply.get("claim", "")),
                         years=years, source_id=source_id, question_id=qid)


def cmd_gate_export(args) -> int:
    ok, why = proof.current(Path(args.proof))
    if not ok:
        raise SystemExit(f"the gate may not guard records in this world: {why}")
    out, db = Path(args.out), Path(args.db)
    rows, window = _world(args.world)
    sources = gate.source_records(args.world)
    picks = _read(out / "picks.json")
    proposals, requests = {}, []
    for qid, reply in _replies(out / "propose").items():
        p = _proposal_from(qid, reply, picks[qid], db, args.world, sources)
        checks = gate.code_checks(p, db, rows, sources)
        proposals[qid] = {"proposal": asdict(p), "checks": [asdict(c) for c in checks]}
        if all(c.ok for c in checks):
            requests.append(gate.reader_request(p, db, "", rows))
    by_reader = _split(requests, args.per_reader)
    for name, bodies in by_reader.items():
        for body in bodies:
            body["reader"] = name
    _write(out / "proposals.json", proposals)
    _export(out / "gate", by_reader)
    return 0


def cmd_narrow_export(args) -> int:
    out, db = Path(args.out), Path(args.db)
    proposals = _read(out / "proposals.json")
    decisions, requests = {}, []
    replies = _replies(out / "gate")
    for qid, entry in proposals.items():
        p = gate.Proposal.from_dict(entry["proposal"])
        decision = _settled(p, entry["checks"], replies.get(qid))
        decisions[qid] = asdict(decision)
        if decision.outcome == "fail_claim":
            requests.append(narrowing.request(p, db, decision.verdict["note"], decision.verdict["unsupported_part"]))
    _write(out / "gate_decisions.json", decisions)
    _export(out / "narrow", _split(requests, args.per_reader))
    return 0


def cmd_recheck_export(args) -> int:
    out, db = Path(args.out), Path(args.db)
    rows, window = _world(args.world)
    sources = gate.source_records(args.world)
    proposals = _read(out / "proposals.json")
    narrowed, requests = {}, []
    for qid, reply in _replies(out / "narrow").items():
        old = gate.Proposal.from_dict(proposals[qid]["proposal"])
        new, why = narrowing.apply(old, reply)
        if new is None:
            narrowed[qid] = {"dropped": why}
            continue
        checks = gate.code_checks(new, db, rows, sources)
        narrowed[qid] = {"proposal": asdict(new), "checks": [asdict(c) for c in checks]}
        if all(c.ok for c in checks):
            requests.append(gate.reader_request(new, db, "", rows))
        else:
            narrowed[qid]["dropped"] = "a code check failed after narrowing"
    by_reader = _split(requests, args.per_reader)
    for name, bodies in by_reader.items():
        for body in bodies:
            body["reader"] = name
    _write(out / "narrowed.json", narrowed)
    _export(out / "recheck", by_reader)
    return 0


def cmd_final(args) -> int:
    out = Path(args.out)
    picks = _read(out / "picks.json")
    proposals = _read(out / "proposals.json") if (out / "proposals.json").is_file() else {}
    decisions = _read(out / "gate_decisions.json") if (out / "gate_decisions.json").is_file() else {}
    narrowed = _read(out / "narrowed.json") if (out / "narrowed.json").is_file() else {}
    rechecks = _replies(out / "recheck") if (out / "recheck").is_dir() else {}
    final = {}
    for qid, pick in picks.items():
        if pick.get("pick") is None:
            final[qid] = {"outcome": "none", "why": pick["reply"].get("why", "")}
        elif qid not in proposals:
            final[qid] = {"outcome": "no_proposal"}
        elif decisions.get(qid, {}).get("outcome") in ("pass", "evidence"):
            final[qid] = {"outcome": decisions[qid]["outcome"], "proposal": proposals[qid]["proposal"], "narrowed": False,
                          "evidence": decisions[qid].get("evidence")}
        elif qid in narrowed and "proposal" in narrowed[qid] and "dropped" not in narrowed[qid]:
            reply = rechecks.get(f"{qid}.n")
            again = _settled(gate.Proposal.from_dict(narrowed[qid]["proposal"]), narrowed[qid]["checks"], reply)
            final[qid] = ({"outcome": again.outcome, "proposal": narrowed[qid]["proposal"], "narrowed": True, "evidence": again.evidence}
                          if again.outcome in ("pass", "evidence")
                          else {"outcome": "dropped", "stage": "recheck", "note": (reply or {}).get("note", "unread")})
        else:
            d = decisions.get(qid, {})
            final[qid] = {"outcome": "dropped", "stage": d.get("outcome", "gate"),
                          "note": (narrowed.get(qid) or {}).get("dropped") or (d.get("verdict") or {}).get("note", "")}
    _write(out / "final.json", final)
    counts = {}
    for v in final.values():
        counts[v["outcome"]] = counts.get(v["outcome"], 0) + 1
    print(json.dumps(counts))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="The passage-finding step")
    sub = parser.add_subparsers(dest="command", required=True)

    def add(name, func, *flags):
        p = sub.add_parser(name)
        for flag in flags:
            p.add_argument(f"--{flag}", required=True)
        p.add_argument("--per-reader", type=int, default=10)
        p.set_defaults(func=func)
        return p

    p = add("proof-export", cmd_proof_export, "world", "db", "out", "seed")
    p.add_argument("--count", type=int, default=60)
    add("proof-gate", cmd_proof_gate, "world", "db", "out")
    add("proof-score", cmd_proof_score, "out")
    add("net", cmd_net, "world", "db", "models", "vectors", "questions", "out")
    add("read-export", cmd_read_export, "db", "out", "questions", "seed")
    add("propose-export", cmd_propose_export, "world", "db", "out", "questions")
    add("gate-export", cmd_gate_export, "world", "db", "out", "proof")
    add("narrow-export", cmd_narrow_export, "db", "out")
    add("recheck-export", cmd_recheck_export, "world", "db", "out")
    add("final", cmd_final, "out")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
