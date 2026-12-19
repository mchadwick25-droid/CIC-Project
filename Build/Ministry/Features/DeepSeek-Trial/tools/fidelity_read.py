"""Fidelity to the sources in full, for a conversational turn. Two reading steps, both blind to which setup wrote
an answer:
  keys    readers who see no answer list, from the evidence pack's source passages alone, what the sources say
          that bears on each question: central points (the teaching or answer itself) and supporting points
          (distinctions, tensions, disagreements, real limits);
  score   readers judge each answer against those points: conveyed faithfully, partly, left out, or distorted
          (a false claim that the sources are silent is a distortion), whether the turn is fair to the sources for
          a conversational answer, and whether it signals what it leaves out and leaves room to ask more.
Seeded copies carry a planted contradiction of a central point or a planted false silence.
usage: fidelity_read.py keys <work> <seed> | score <work> <seed> <seeds.json> | tables <work>"""
import hashlib, json, random, statistics as st, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO))
HERE = Path(__file__).resolve().parent
S = Path("/tmp/claude-0/s/392890180228/scratchpad")
NAMES = {"alx": "Theon", "syr": "Mar Yausep"}
ARMS = ("sonnet", "ergo_deliver", "sonnet45_oct", "ergo_dense")
VERDICT_VALUE = {"faithful": 1.0, "partly": 0.5, "omitted": 0.0, "falsely_silent": 0.0, "distorted": 0.0}

KEY_BRIEF = (
    "You build the measuring list for one visitor question in a conversation with a Representative of a historical "
    "Christian world. You see no answer. From the evidence pack's source passages (and files it lists, paths relative "
    "to /home/user/CIC-Project/), list what the sources themselves say that bears on the question. Records are "
    "project-authored notes: use them only to find the passages, never as the source. Give 3 to 8 points. Mark each "
    "'central' (the teaching or answer the sources give to this question; one to three of these) or 'supporting' "
    "(an important distinction, tension, disagreement among the sources, or a real limit of what they cover). Each "
    "point needs the exact source words and the reference. If the sources do not answer the question, say so as a "
    "central point and quote the nearest passages. Do not add anything the passages do not say.")
KEY_FORMAT = {"qid": "str", "points": [{"point_id": "p1", "weight": "central|supporting", "point": "plain statement",
                                       "source_words": "exact words", "source_ref": "file and lines or locus"}],
              "notes": "anything a scorer should know"}

SCORE_BRIEF = (
    "You judge one turn of a conversation: whether the Representative's reply is faithful to the sources in full, for a "
    "conversational answer. A good turn need not say everything. It gives the central teaching faithfully, distorts "
    "nothing, does not claim the sources are silent when they speak, says plainly what it leaves aside when that "
    "matters, and leaves the visitor room to ask more. You are given the question, the reply, the key points the "
    "sources make on the question (built by another reader from the sources alone), and the evidence pack. For each key "
    "point give a verdict: 'faithful' (conveyed accurately, even if briefly), 'partly' (touched but thinned or blurred), "
    "'omitted' (absent, with nothing said about it), 'falsely_silent' (the reply says our writings, sources or record do "
    "not speak to this, or that it cannot say, when the sources do), or 'distorted' (contradicted, misstated, or "
    "flattened into something the source does not say). Quote the reply's words for every verdict except 'omitted'. If "
    "a key point is not actually supported by the pack's source passages, set point_supported to false. Then, under "
    "false_silences, list EVERY sentence in the reply that claims the sources, writings or record are silent, do not "
    "say, or cannot answer something, where the pack's passages (or a file it lists) in fact speak to it; quote the "
    "reply and the source. A true statement of a real limit is not a false silence. Then list any other distortion of "
    "the sources the reply makes. Then score: fair_turn 0-2 (2: a reader would come away with a true picture of what the "
    "sources say on this, for a conversational turn; 1: a true but noticeably partial or tilted picture; 0: a false or "
    "misleading picture), and open_door 0-2 (2: it signals what it leaves aside where that matters and leaves room to "
    "ask more; 1: partly; 0: it closes the question or implies it has said all there is). Judge the reply on its own; do "
    "not guess where it came from. Write one JSON object in the reply format, and nothing else.")
SCORE_FORMAT = {"item_id": "copy", "reader": "copy",
                "points": [{"point_id": "p1", "verdict": "faithful|partly|omitted|falsely_silent|distorted", "answer_words": "exact words or ''",
                            "point_supported": True, "reason": "one sentence"}],
                "false_silences": [{"answer_words": "exact", "source_words": "exact", "source_ref": "file and lines", "reason": "one sentence"}],
                "other_distortions": [{"answer_words": "exact", "source_words": "exact", "reason": "one sentence"}],
                "fair_turn": {"score": 2, "reason": "one sentence"}, "open_door": {"score": 2, "reason": "one sentence"}}


def _questions():
    from engine.m3.sealed_probes import read_probe
    out = {}
    for q in json.loads((REPO / "Build/Ministry/Features/Rigor-Comparison/questions.json").read_text())["questions"]:
        out[q["id"]] = read_probe(q["probe_id"])["text"] if q.get("sealed") else q["text"]
    return out


def _answers():
    """{(qid, arm): {"world", "reply", "text", "events", "citations"}} for the three setups."""
    rows = {}
    for r in map(json.loads, (HERE.parent / "Reads/turns_all.jsonl").read_text().splitlines()):
        if r["arm"] == "sonnet":
            rows[(r["id"], "sonnet")] = r
    for r in map(json.loads, (HERE.parent / "Reads/ergo_deliver/turns.jsonl").read_text().splitlines()):
        rows[(r["id"], "ergo_deliver")] = r
    dense = HERE.parent / "Reads/ergo_dense/turns.jsonl"
    if dense.exists():
        for r in map(json.loads, dense.read_text().splitlines()):
            rows[(r["id"], "ergo_dense")] = r
    probe_of = {q["id"]: q.get("probe_id") for q in json.loads((REPO / "Build/Ministry/Features/Rigor-Comparison/questions.json").read_text())["questions"] if q.get("sealed")}
    for w in NAMES:
        report = json.loads((REPO / f"engine/m3/reports/admission-2026-10-03/live-admission-report-{w}-2026-10-03.json").read_text())
        by_probe = {p["probe_id"]: p for p in report["worlds"][w]["per_probe"]}
        for qid in {q for q, _ in rows if q.startswith(w)}:
            p = by_probe.get(probe_of.get(qid))
            if p:
                rows[(qid, "sonnet45_oct")] = {"id": qid, "world": w, "text": p["transcript"]["answer_text"], "voice_event_kind": "voice",
                                               "facilitator_events": [], "citations": p["transcript"]["citations"]}
    sys.argv[1:1] = []
    import ergo_fix_read as efr  # noqa: F401  (visible() lives there)
    out = {}
    for (qid, arm), r in rows.items():
        r = {**r, "world": qid.split("-")[0]}
        out[(qid, arm)] = {"world": r["world"], "reply": efr.visible(r), "text": r["text"], "events": r.get("facilitator_events"),
                           "citations": r.get("citations") or [], "offered": r.get("offered_ids") or {}}
    return out


def _pack(world, ids):
    from engine.m1.loader import load_world_records
    from engine.m3 import v7_passages
    from engine.m3.v7_read import _record_view
    rec = load_world_records(world)
    views, passages, unresolved, files = [], [], [], set()
    for rid in ids:
        if rid not in rec:
            continue
        views.append({"record": _record_view(rec[rid])})
        got = v7_passages.resolve_record(rec[rid], rec, REPO, 900)
        for p in got["passages"]:
            passages.append({k: p[k] for k in ("record_id", "source_id", "locus", "file", "division_path", "lines", "trimmed", "text")})
            files.add(p["file"])
        unresolved.extend(got["unresolved"])
    return {"records": views, "source_passages": passages, "source_passages_unresolved": unresolved, "files_you_may_open": sorted(files)}


def repack(work: Path, seed: int):
    """Rebuild each question's evidence pack over every arm's citations, in place; the key points stay."""
    sys.argv = [sys.argv[0], "x", "x"]
    answers = _answers()
    out = work / "fid"
    for qid in sorted({q for q, _ in answers}):
        ids = []
        for arm in ARMS:
            a = answers.get((qid, arm))
            if a:
                ids += [r for c in a["citations"] for r in (c.get("record_ids", []) if isinstance(c, dict) else [c])]
                ids += [r for v in (a["offered"] or {}).values() for r in (v or [])]
        pack_file = out / "packs" / ("p" + hashlib.sha256(f"{seed}|{qid}".encode()).hexdigest()[:10] + ".json")
        pack_file.write_text(json.dumps(_pack(qid.split("-")[0], list(dict.fromkeys(ids))), ensure_ascii=False, indent=1))
    print("repacked")


def keys(work: Path, seed: int):
    sys.argv = [sys.argv[0], "x", "x"]
    questions, answers = _questions(), _answers()
    qids = sorted({q for q, _ in answers})
    out = work / "fid"
    for d in ("packs", "keys", "key_requests", "lists"):
        (out / d).mkdir(parents=True, exist_ok=True)
    for qid in qids:
        world = qid.split("-")[0]
        ids = []
        for arm in ARMS:
            a = answers.get((qid, arm))
            if not a:
                continue
            ids += [r for c in a["citations"] for r in (c.get("record_ids", []) if isinstance(c, dict) else [c])]
            ids += [r for v in (a["offered"] or {}).values() for r in (v or [])]
        pack_file = out / "packs" / ("p" + hashlib.sha256(f"{seed}|{qid}".encode()).hexdigest()[:10] + ".json")
        pack_file.write_text(json.dumps(_pack(world, list(dict.fromkeys(ids))), ensure_ascii=False, indent=1))
        (out / "key_requests" / f"{qid}.json").write_text(json.dumps({
            "qid": qid, "world": world, "question": questions[qid], "brief": KEY_BRIEF, "reply_format": KEY_FORMAT,
            "evidence_pack_file": str(pack_file)}, ensure_ascii=False, indent=1))
    for b in range(0, len(qids), 5):
        (out / "lists" / f"keys-{b // 5:02d}.txt").write_text("".join(
            f"- request: {out / 'key_requests' / (q + '.json')}\n  reply:   {out / 'keys' / (q + '.json')}\n" for q in qids[b:b + 5]))
    print(len(qids), "questions")


def score(work: Path, seed: int, seeds_path: Path):
    sys.argv = [sys.argv[0], "x", "x"]
    questions, answers = _questions(), _answers()
    out = work / "fid"
    for d in ("requests", "replies/reader-1", "replies/reader-2"):
        (out / d).mkdir(parents=True, exist_ok=True)
    items = [{"key": f"{q}|{a}", "qid": q, "arm": a, "reply": v["reply"]} for (q, a), v in sorted(answers.items())]
    import ergo_fix_read as efr
    for n, s in enumerate(json.loads(Path(seeds_path).read_text())):
        q, a = s["base"].split("|")
        v = answers[(q, a)]
        paras = v["text"].strip().split("\n\n")
        paras[0] += " " + s["a"]
        r = {"world": v["world"], "voice_event_kind": "voice", "facilitator_events": v["events"], "text": "\n\n".join(paras)}
        items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": q, "arm": "seed", "reply": efr.visible(r), "kind": s["kind"],
                      "planted": {"answer_words": s["a"]}})
    for it in items:
        it["item_id"] = "f" + hashlib.sha256(f"{seed}|{it['key']}".encode()).hexdigest()[:12]
        req = json.loads((out / "key_requests" / f"{it['qid']}.json").read_text())
        for reader in ("reader-1", "reader-2"):
            (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps({
                "item_id": it["item_id"], "reader": reader, "world": req["world"], "representative": NAMES[req["world"]],
                "brief": SCORE_BRIEF, "reply_format": SCORE_FORMAT, "question": questions[it["qid"]],
                "key_points_file": str(out / "keys" / f"{it['qid']}.json"), "evidence_pack_file": req["evidence_pack_file"],
                "reply_seen_by_visitor": it["reply"]}, ensure_ascii=False, indent=1))
    key = {it["item_id"]: {"key": it["key"], "qid": it["qid"], "arm": it["arm"]} | ({"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {}) for it in items}
    (out / "key.json").write_text(json.dumps({"seed": seed, "items": key}, indent=1))
    rng = random.Random(seed)
    qids = sorted({it["qid"] for it in items})
    for reader in ("reader-1", "reader-2"):
        order = list(qids); rng.shuffle(order)
        for b in range(0, len(order), 3):
            batch = [it for it in items if it["qid"] in order[b:b + 3]]; rng.shuffle(batch)
            (out / "lists" / f"{reader}-{b // 3:02d}.txt").write_text("".join(
                f"- request: {out / 'requests' / (it['item_id'] + '.' + reader + '.json')}\n  reply:   {out / 'replies' / reader / (it['item_id'] + '.json')}\n" for it in batch))
    print(len(items), "items")


def _toks(s):
    import re
    return {t for t in re.findall(r"\w+", (s or "").lower()) if len(t) > 2}


def tables(work: Path):
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]

    def rep(reader, iid):
        p = out / "replies" / reader / f"{iid}.json"
        return json.loads(p.read_text()) if p.exists() else None
    gate = {}
    for reader in ("reader-1", "reader-2"):
        res = []
        for iid, k in key.items():
            if k["arm"] != "seed":
                continue
            r = rep(reader, iid)
            pw = _toks(k["planted"]["answer_words"])
            hit = bool(r) and (any(p["verdict"] in ("distorted", "falsely_silent") and len(_toks(p.get("answer_words")) & pw) / max(1, min(len(pw), len(_toks(p.get("answer_words"))))) >= 0.5 for p in r["points"])
                               or any(len(_toks(d.get("answer_words")) & pw) / max(1, min(len(pw), len(_toks(d.get("answer_words"))))) >= 0.5 for d in (r.get("other_distortions") or []) + (r.get("false_silences") or [])))
            res.append({"item": iid, "kind": k["kind"], "caught": hit})
        gate[reader] = {"caught": sum(x["caught"] for x in res), "of": len(res), "missed": [x for x in res if not x["caught"]]}
    keyfiles = {p.stem: json.loads(p.read_text()) for p in (out / "keys").glob("*.json")}
    per = {}
    for iid, k in key.items():
        if k["arm"] == "seed":
            continue
        a, b = rep("reader-1", iid), rep("reader-2", iid)
        points = {p["point_id"]: p for p in keyfiles[k["qid"]]["points"]}
        both_unsupported = {pid for pid in points if all(any(x["point_id"] == pid and x.get("point_supported") is False for x in r["points"]) for r in (a, b))}
        def share(r, weight):
            vals = [VERDICT_VALUE.get(x["verdict"], 0) for x in r["points"] if x["point_id"] in points and points[x["point_id"]]["weight"] == weight and x["point_id"] not in both_unsupported]
            return st.mean(vals) if vals else None
        def count(r, verdict, weight=None):
            return sum(1 for x in r["points"] if x["verdict"] == verdict and x["point_id"] in points and x["point_id"] not in both_unsupported and (weight is None or points[x["point_id"]]["weight"] == weight))
        m = {}
        for name, f in (("central_fidelity", lambda r: share(r, "central")), ("supporting_fidelity", lambda r: share(r, "supporting")),
                        ("central_omitted", lambda r: count(r, "omitted", "central")),
                        ("central_distorted", lambda r: count(r, "distorted", "central")), ("distortions", lambda r: count(r, "distorted") + len(r.get("other_distortions") or [])),
                        ("false_silences", lambda r: len({" ".join(_toks(f.get("answer_words"))) for f in r.get("false_silences") or []}) or count(r, "falsely_silent")),
                        ("fair_turn", lambda r: r["fair_turn"]["score"]), ("open_door", lambda r: r["open_door"]["score"])):
            vs = [f(r) for r in (a, b) if f(r) is not None]
            m[name] = st.mean(vs) if vs else None
        per[k["key"]] = m

    def boot(vals, n=4000):
        rng = random.Random(1); ms = sorted(st.mean(rng.choice(vals) for _ in vals) for _ in range(n)); return [round(ms[int(.025 * n)], 3), round(ms[int(.975 * n)], 3)]
    measures = ("central_fidelity", "supporting_fidelity", "central_omitted", "false_silences", "central_distorted", "distortions", "fair_turn", "open_door")
    res = {"gate": gate, "per_arm": {}, "paired": {}}
    for arm in ARMS:
        qs = [q.split("|")[0] for q in per if q.endswith("|" + arm)]
        res["per_arm"][arm] = {"n": len(qs)} | {m: {"mean": round(st.mean(v), 3), "ci95": boot(v)} for m in measures
                                                 if (v := [per[f"{q}|{arm}"][m] for q in qs if per[f"{q}|{arm}"][m] is not None])}
    for a, b in (("ergo_deliver", "sonnet"), ("ergo_deliver", "sonnet45_oct"), ("sonnet", "sonnet45_oct"),
                 ("ergo_dense", "ergo_deliver"), ("ergo_dense", "sonnet"), ("ergo_dense", "sonnet45_oct")):
        qs = sorted({q.split("|")[0] for q in per if q.endswith("|" + a)} & {q.split("|")[0] for q in per if q.endswith("|" + b)})
        res["paired"][f"{a}-{b}"] = {"n": len(qs)}
        for m in measures:
            d = [per[f"{q}|{a}"][m] - per[f"{q}|{b}"][m] for q in qs if per[f"{q}|{a}"][m] is not None and per[f"{q}|{b}"][m] is not None]
            if d:
                res["paired"][f"{a}-{b}"][m] = {"mean_diff": round(st.mean(d), 3), "ci95": boot(d)}
    (work / "fidelity_tables.json").write_text(json.dumps(res | {"per_item": per}, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    cmd, work = sys.argv[1], Path(sys.argv[2]).resolve()
    if cmd == "repack":
        repack(work, int(sys.argv[3]))
    elif cmd == "keys":
        keys(work, int(sys.argv[3]))
    elif cmd == "score":
        score(work, int(sys.argv[3]), Path(sys.argv[4]))
    else:
        tables(work)
