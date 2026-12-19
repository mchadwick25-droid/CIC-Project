"""Two follow-up readings on the witness regrade, both blind to setup where a setup is involved.

records  For the records that carry the most Stretches (the synthesis rule's list in trace_tables.json), a reader
         sees the record as it stands now, the sentences the voice repeated from it, what the regrade's readers said
         those sentences go past, and the record's own source passages resolved from the library. For each stretching
         sentence it gives the source line it goes past, what the source supports, and a suggested wording that stays
         within it.
silence  For every answer of plain Ergo, Ergo with the writing note, the delivery and dense arms, and Sonnet 4.6, a
         reader lists every sentence that states a limit of what the world's writings or record say, judges each a true
         limit or a false silence against the evidence pack, and says whether the records the voice was given spoke to
         it. Plain Ergo and the note arm ran on the same packages and replayed gate as the delivery arm, so their
         offered records are taken from the delivery arm's saved offer for the same question.
usage: followup_read.py records-export <work> [n] | silence-export <work> | silence-tables <work>"""
import collections
import hashlib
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
import trace_read as t  # noqa: E402

RECORDS_BRIEF = (
    "You prepare one entry of a records-revision list for a world's build cycle. The standard for the voice that speaks "
    "from these records, in the project lead's words: 'The conversation should be able to summarize or piece together, "
    "it's not a legalistic quote machine, but it must stay true and consistent.' A summary is fair when every part of it "
    "stands on a source and no source contradicts it; it is a Stretch when it claims more than the sources support, "
    "such as a ranking, a frequency, a 'deepest habit', a staged scheme or a link no source makes. You are given the "
    "record as it stands now (current_record_text), the sentences of it that answers repeated and readers judged "
    "Stretches (stretching_uses), and the record's own source passages resolved from the library (source_passages; "
    "source_unresolved names sources that did not resolve). You may open the files listed under files_you_may_open. "
    "For each distinct stretching sentence of the record: quote it exactly from current_record_text (or say it is no "
    "longer there), name the source line it goes past with its file and lines and exact words, say in one sentence "
    "what the source does support, name the problem, and suggest a wording in the record's own voice that keeps what "
    "the source supports and drops what it does not. Where no source passage resolved, say so and do not guess. Write "
    "one JSON object in the reply format, and nothing else.")
RECORDS_FORMAT = {"record_id": "copy", "source_status": "resolved|partly resolved|unresolved",
                  "sentences": [{"record_words": "exact, from current_record_text", "still_in_record": True,
                                 "problem": "ranking|frequency|staged scheme|added link|sweeping claim|unsupported specific|other",
                                 "source_ref": "file and lines", "source_words": "exact", "source_supports": "one sentence",
                                 "suggested_wording": "the record's voice, within the source"}],
                  "notes": "anything the build cycle should know"}

SILENCE_BRIEF = (
    "You check one reply from a Representative of a historical Christian world for false silences. List every sentence "
    "in the reply that states a limit of what the world's writings, teachers, record or sources say: that they are "
    "silent, did not write something down, do not say, or that the speaker cannot tell. For each, judge it against the "
    "evidence pack's source passages and the files it lists: 'true_limit' if the sources really do not speak to it, or "
    "'false_silence' if a passage does speak to it, even in part; quote that passage. Then say whether the records the "
    "voice was given for this turn (records_given, their full text) spoke to it: 'yes', 'partly' or 'no', naming the "
    "record. A reply with no limit sentences gets an empty list. Judge the reply on its own; do not guess where it came "
    "from. Write one JSON object in the reply format, and nothing else.")
SILENCE_FORMAT = {"item_id": "copy", "limits": [{"answer_words": "exact", "verdict": "true_limit|false_silence",
                                                 "source_words": "exact or ''", "source_ref": "file and lines or ''",
                                                 "in_records_given": "yes|partly|no", "record_id": "id or ''", "reason": "one sentence"}]}
SILENCE_ARMS = ("ergo_plain", "ergo_note", "ergo_deliver", "ergo_dense", "sonnet")


def _current_record(rid: str):
    hits = list((REPO / "records").glob(f"**/{rid}.md"))
    return hits[0] if hits else None


def records_export(work: Path, n: int = 15):
    out = work / "fid"
    tables = json.loads((work / "trace_tables.json").read_text())
    top = [r["record_id"] for r in tables["rules"]["synthesis"]["records_carrying_stretches"][:n]]
    uses = collections.defaultdict(list)
    for rp in (work / "trace" / "replies").glob("*.json"):
        iid = rp.stem
        req = json.loads((work / "trace" / "requests" / f"{iid}.json").read_text())
        deps = {e["entry_id"]: e for e in req["departures"]}
        fair = set()
        for reader in ("reader-1", "reader-2"):
            fair |= {e for e, k in f._synth_kinds(out, iid, reader).items() if k == "fair_synthesis"}
        synth = {}
        for reader in ("reader-1", "reader-2"):
            p = out / "synth" / "replies" / f"{iid}.{reader}.json"
            if p.exists():
                synth |= {e["entry_id"]: e for e in json.loads(p.read_text()).get("entries") or []}
        for e in json.loads(rp.read_text()).get("entries") or []:
            eid = e.get("entry_id") or ""
            if e.get("origin") != "record_stretched_source" or eid in fair or eid.startswith("reader-3") or e.get("record_id") not in top:
                continue
            d = deps.get(eid) or {}
            uses[e["record_id"]].append({"record_words": e.get("record_words"), "answer_words": d.get("answer_words"),
                                         "kind": d.get("sorted_kind"), "reader_reason": d.get("reader_reason"),
                                         "unsupported_part": (synth.get(eid) or {}).get("unsupported_part")})
    from engine.m1.loader import load_world_records
    from engine.m3 import v7_passages
    recs = {w: load_world_records(w) for w in ("syr", "alx")}
    rdir = work / "records_list"
    (rdir / "requests").mkdir(parents=True, exist_ok=True)
    (rdir / "replies").mkdir(parents=True, exist_ok=True)
    for rid in top:
        w = rid.split(".")[0]
        path = _current_record(rid)
        got = v7_passages.resolve_record(recs[w][rid], recs[w], REPO, 1500) if rid in recs[w] else {"passages": [], "unresolved": []}
        (rdir / "requests" / f"{rid}.json").write_text(json.dumps({
            "record_id": rid, "brief": RECORDS_BRIEF, "reply_format": RECORDS_FORMAT,
            "current_record_file": str(path.relative_to(REPO)) if path else None,
            "current_record_text": path.read_text(encoding="utf-8") if path else "",
            "stretching_uses": uses[rid],
            "source_passages": [{k: p[k] for k in ("source_id", "locus", "file", "lines", "trimmed", "text")} for p in got["passages"]],
            "source_unresolved": got["unresolved"],
            "files_you_may_open": sorted({p["file"] for p in got["passages"]})}, ensure_ascii=False, indent=1))
    for b in range(0, len(top), 3):
        (out / "lists" / f"records-{b // 3:02d}.txt").write_text("".join(
            f"- request: {rdir / 'requests' / (r + '.json')}\n  reply:   {rdir / 'replies' / (r + '.json')}\n" for r in top[b:b + 3]))
    print(len(top), "records:", ", ".join(top))


def _silence_answers():
    sys.argv = [sys.argv[0], "x", "x"]
    base = f._answers()
    import ergo_fix_read as efr
    note = {}
    for r in map(json.loads, (HERE.parent / "Reads/ergo_note/turns.jsonl").read_text().splitlines()):
        r = {**r, "world": r["id"].split("-")[0]}
        note[(r["id"], "ergo_plain" if r["arm"] == "ergo" else "ergo_note")] = {
            "world": r["world"], "reply": efr.visible(r), "text": r["text"], "citations": r.get("citations") or [], "offered": {}}
    out = {}
    for (qid, arm), a in base.items():
        if arm in ("ergo_deliver", "ergo_dense", "sonnet"):
            out[(qid, arm)] = a
    for (qid, arm), a in note.items():
        out[(qid, arm)] = {**a, "offered": (base.get((qid, "ergo_deliver")) or {}).get("offered") or {}}
    return out


def silence_export(work: Path):
    answers = _silence_answers()
    out = work / "fid"
    sdir = work / "silence"
    (sdir / "requests").mkdir(parents=True, exist_ok=True)
    (sdir / "replies").mkdir(parents=True, exist_ok=True)
    key, items = {}, []
    pkg = {**t.PACKAGES, "ergo_plain": t.PACKAGES["ergo_deliver"], "ergo_note": t.PACKAGES["ergo_deliver"]}
    for (qid, arm), a in sorted(answers.items()):
        if not t._real(a):
            continue
        iid = "s" + hashlib.sha256(f"silence|{qid}|{arm}".encode()).hexdigest()[:12]
        given = []
        for rid in t._ids(a):
            hits = list((REPO / pkg[arm][a["world"]] / "records").glob(f"**/{rid}.md"))
            given.append({"record_id": rid, "text": hits[0].read_text(encoding="utf-8") if hits else ""})
        g = json.loads((out / "key_requests" / f"{qid}.json").read_text())
        (sdir / "requests" / f"{iid}.json").write_text(json.dumps({
            "item_id": iid, "brief": SILENCE_BRIEF, "reply_format": SILENCE_FORMAT, "question": g["question"],
            "reply_seen_by_visitor": a["reply"], "records_given": given, "evidence_pack_file": g["evidence_pack_file"]},
            ensure_ascii=False, indent=1))
        key[iid] = {"qid": qid, "arm": arm}
        items.append((iid, qid))
    (sdir / "key.json").write_text(json.dumps(key, indent=1))
    rng = random.Random(41)
    by_q = collections.defaultdict(list)
    for iid, qid in items:
        by_q[qid].append(iid)
    qids = sorted(by_q); rng.shuffle(qids)
    for b in range(0, len(qids), 3):
        batch = [i for q in qids[b:b + 3] for i in by_q[q]]; rng.shuffle(batch)
        (out / "lists" / f"silence-{b // 3:02d}.txt").write_text("".join(
            f"- request: {sdir / 'requests' / (i + '.json')}\n  reply:   {sdir / 'replies' / (i + '.json')}\n" for i in batch))
    print(len(items), "answers;", dict(collections.Counter(k["arm"] for k in key.values())))


def silence_tables(work: Path):
    sdir = work / "silence"
    key = json.loads((sdir / "key.json").read_text())
    per = collections.defaultdict(lambda: {"answers": 0, "with_false_silence": 0, "false_silences": 0, "true_limits": 0,
                                           "fs_in_records_given": collections.Counter(), "questions": []})
    missing = []
    for iid, k in key.items():
        p = sdir / "replies" / f"{iid}.json"
        if not p.exists():
            missing.append(iid)
            continue
        lim = json.loads(p.read_text()).get("limits") or []
        fs = [x for x in lim if x.get("verdict") == "false_silence"]
        row = per[k["arm"]]
        row["answers"] += 1
        row["true_limits"] += sum(1 for x in lim if x.get("verdict") == "true_limit")
        row["false_silences"] += len(fs)
        if fs:
            row["with_false_silence"] += 1
            row["questions"].append(k["qid"])
        for x in fs:
            row["fs_in_records_given"][x.get("in_records_given") or "?"] += 1
    res = {"missing": missing, "per_arm": {a: {**v, "fs_in_records_given": dict(v["fs_in_records_given"]), "questions": sorted(v["questions"])}
                                           for a, v in per.items()}}
    (work / "silence_tables.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    cmd, work = sys.argv[1], Path(sys.argv[2]).resolve()
    if cmd == "records-export":
        records_export(work, int(sys.argv[3]) if len(sys.argv) > 3 else 15)
    elif cmd == "silence-export":
        silence_export(work)
    else:
        silence_tables(work)
