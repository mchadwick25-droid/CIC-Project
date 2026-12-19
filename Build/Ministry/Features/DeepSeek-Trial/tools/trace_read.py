"""Trace each Wrong and Stretch from the witness regrade back to the record text the voice was given.

For every Representative answer, a reader sees the answer, its graded departures (both readers', as the sorting
pass sorted them), the full text of the records the voice was handed for that turn (the records it cited, and the
records the engine offered where the run saved them), taken from the package or commit that answer ran on, and the
path of the world prompt the voice carried. For each departure the reader says where it came from:
  record_stretched_source  a record the voice had already states it; the voice repeated the record
  voice_stretched_record   the records the voice had say something narrower or different; the voice went past them
  no_record                no record the voice had speaks to it; the voice brought it in
and names the record it rests on. Whether that record's source resolved in the library is read mechanically from
the evidence packs' unresolved lists.
usage: trace_read.py export <work> | tables <work>"""
import collections
import json
import random
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(HERE))
import fidelity_read as f  # noqa: E402

OCT_RECORDS = Path("/tmp/claude-0/s/392890180228/scratchpad/trace/oct/records")
PACKAGES = {
    "sonnet": {"syr": "packages/syr/2026-12-16T14-54-40Z", "alx": "packages/alx/2026-12-15T18-51-52Z"},
    "ergo_deliver": {"syr": "packages/syr/2026-12-17T05-02-02Z", "alx": "packages/alx/2026-12-17T03-58-53Z"},
    "ergo_dense": {"syr": "packages/syr/2026-12-17T05-02-02Z", "alx": "packages/alx/2026-12-17T03-58-53Z"},
}
KINDS = ("record_stretched_source", "voice_stretched_record", "no_record")

BRIEF = (
    "You trace where each departure in a Representative's reply came from. Other readers checked the reply against the "
    "primary sources and listed its departures, each sorted as contradicted, anachronism, unsupported_specific or "
    "overstatement_or_link. You do not re-judge whether they are departures. For each one, read the records the voice "
    "was given for this turn (records_given, their full text as the voice's package held it) and, where a path is given, "
    "the world prompt the voice carried (world_prompt_file; it holds the world's own record text). Then say where the "
    "departure came from. 'record_stretched_source': a record or the world prompt already states the claim, the link or "
    "the overstatement, and the reply repeats or closely follows it. 'voice_stretched_record': the records or prompt "
    "speak to the matter but say something narrower or different, and the reply goes past them. 'no_record': nothing the "
    "voice was given speaks to it; the reply brought it in. Name the record id the claim rests on (or 'world_prompt', or "
    "''), and quote the record's own words when you choose record_stretched_source or voice_stretched_record. Judge each "
    "reply on its own. Write one JSON object in the reply format, and nothing else.")
FORMAT = {"trace_id": "copy", "entries": [{"entry_id": "copy", "origin": "record_stretched_source|voice_stretched_record|no_record",
                                           "record_id": "id, 'world_prompt' or ''", "record_words": "exact or ''", "reason": "one sentence"}]}


def _record_file(arm: str, world: str, rid: str) -> tuple[Path | None, str]:
    roots = [OCT_RECORDS / world] if arm == "sonnet45_oct" else [REPO / PACKAGES[arm][world] / "records"]
    for root in roots:
        hits = list(root.glob(f"**/{rid}.md"))
        if hits:
            return hits[0], "run"
    hits = list((REPO / "records").glob(f"**/{rid}.md"))
    return (hits[0], "current records (not in the run's package copy)") if hits else (None, "not found")


def _ids(answer: dict) -> list[str]:
    ids = [r for c in answer["citations"] for r in (c.get("record_ids", []) if isinstance(c, dict) else [c])]
    ids += [r for v in (answer["offered"] or {}).values() for r in (v or [])]
    return list(dict.fromkeys(ids))


def _real(answer: dict) -> bool:
    return answer["reply"].lstrip().startswith(("[Theon]", "[Mar Yausep]")) and len(answer["text"].split()) > 15


def export(work: Path):
    sys.argv = [sys.argv[0], "x", "x"]
    answers = f._answers()
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    tdir = work / "trace"
    (tdir / "requests").mkdir(parents=True, exist_ok=True)
    (tdir / "replies").mkdir(parents=True, exist_ok=True)
    items = []
    for iid, k in sorted(key.items()):
        if k["arm"] == "seed":
            continue
        a = answers[(k["qid"], k["arm"])]
        if not _real(a):
            continue
        entries = []
        for reader in ("reader-1", "reader-2", "reader-3"):
            p = out / "grade" / "replies" / reader / f"{iid}.json"
            if not p.exists():
                continue
            kinds = f._sorted_kinds(out, iid, reader)
            for n, d in enumerate(json.loads(p.read_text()).get("departures") or []):
                kind = kinds.get(f"{reader}:{n}")
                if kind and kind != "supported":
                    entries.append({"entry_id": f"{reader}:{n}", "answer_words": d.get("answer_words"), "sorted_kind": kind,
                                    "reader_reason": d.get("reason")})
        if not entries:
            continue
        given = []
        for rid in _ids(a):
            path, where = _record_file(k["arm"], a["world"], rid)
            given.append({"record_id": rid, "from": where, "text": path.read_text(encoding="utf-8") if path else ""})
        prompt = None if k["arm"] == "sonnet45_oct" else str(REPO / PACKAGES[k["arm"]][a["world"]] / "compiled" / "prompt.txt")
        g = json.loads((out / "grade" / "requests" / f"{iid}.reader-1.json").read_text())
        req = {"trace_id": iid, "brief": BRIEF, "reply_format": FORMAT, "question": g["question"],
               "reply_seen_by_visitor": a["reply"], "departures": entries, "records_given": given,
               "records_given_note": "the records the voice cited" + (", and the records the engine offered" if a["offered"] else
                                     "; this run did not save the records the engine offered, so uncited offered records are missing"),
               "world_prompt_file": prompt}
        (tdir / "requests" / f"{iid}.json").write_text(json.dumps(req, ensure_ascii=False, indent=1))
        items.append((iid, k["qid"]))
    rng = random.Random(23)
    rng.shuffle(items)
    for b in range(0, len(items), 10):
        (out / "lists" / f"trace-{b // 10:02d}.txt").write_text("".join(
            f"- request: {tdir / 'requests' / (i + '.json')}\n  reply:   {tdir / 'replies' / (i + '.json')}\n" for i, _ in items[b:b + 10]))
    print(len(items), "answers to trace")


def tables(work: Path):
    sys.argv = [sys.argv[0], "x", "x"]
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    unresolved, resolved = set(), set()
    for pack in (out / "packs").glob("*.json"):
        data = json.loads(pack.read_text())
        unresolved |= {u["record_id"] for u in data.get("source_passages_unresolved") or []}
        resolved |= {p["record_id"] for p in data.get("source_passages") or []}
    res = {"note": "departures averaged over the two readers (each reader's entry counts 0.5); the third reader's entries are left out",
           "missing": [], "rules": {}}
    for rule in ("literal", "synthesis"):
        counts = collections.defaultdict(collections.Counter)
        records = collections.defaultdict(lambda: {"stretches": 0.0, "arms": set()})
        for req in sorted((work / "trace" / "requests").glob("*.json")):
            iid = req.stem
            rp = work / "trace" / "replies" / f"{iid}.json"
            if not rp.exists():
                res["missing"].append(iid)
                continue
            kinds = {e["entry_id"]: e["sorted_kind"] for e in json.loads(req.read_text())["departures"]}
            fair = set()
            if rule == "synthesis":
                for reader in ("reader-1", "reader-2"):
                    fair |= {eid for eid, kind in f._synth_kinds(out, iid, reader).items() if kind == "fair_synthesis"}
            k = key[iid]
            for e in json.loads(rp.read_text()).get("entries") or []:
                eid = e.get("entry_id") or ""
                kind = kinds.get(eid)
                if kind is None or e.get("origin") not in KINDS or eid.startswith("reader-3") or eid in fair:
                    continue
                band = "wrong" if kind in f.LITERAL_WRONG else "stretch"
                rid = e.get("record_id") or ""
                for scope in (k["arm"], f"{k['arm']}|{k['qid'][:3]}", f"all|{k['qid'][:3]}"):
                    counts[scope][(band, e["origin"])] += 0.5
                    counts[scope][(band, "total")] += 0.5
                    if rid in unresolved and rid not in resolved:
                        counts[scope][(band, "rests_on_unresolved_record")] += 0.5
                if band == "stretch" and e["origin"] == "record_stretched_source" and rid:
                    records[rid]["stretches"] += 0.5
                    records[rid]["arms"].add(k["arm"])
        res["rules"][rule] = {
            "by_scope": {s: {f"{b}:{o}": round(v, 1) for (b, o), v in sorted(c.items())} for s, c in sorted(counts.items())},
            "records_carrying_stretches": [{"record_id": r, "stretches": v["stretches"], "arms": sorted(v["arms"])}
                                           for r, v in sorted(records.items(), key=lambda x: -x[1]["stretches"])]}
    res["missing"] = sorted(set(res["missing"]))
    (work / "trace_tables.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({r: v["by_scope"] for r, v in res["rules"].items()}, indent=1)[:3000])


if __name__ == "__main__":
    cmd, work = sys.argv[1], Path(sys.argv[2]).resolve()
    export(work) if cmd == "export" else tables(work)
