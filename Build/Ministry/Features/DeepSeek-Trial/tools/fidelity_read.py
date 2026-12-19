"""Fidelity to the sources in full, for a conversational turn. Two reading steps, both blind to which setup wrote
an answer:
  keys    readers who see no answer list, from the evidence pack's source passages alone, what the sources say
          that bears on each question: central points (the teaching or answer itself) and supporting points
          (distinctions, tensions, disagreements, real limits);
  score   readers judge each answer against those points: conveyed faithfully, partly, left out, or distorted
          (a false claim that the sources are silent is a distortion), whether the turn is fair to the sources for
          a conversational answer, and whether it signals what it leaves out and leaves room to ask more.
Seeded copies carry a planted contradiction of a central point or a planted false silence.
A third step grades each departure from the sources by what it does to the witness:
  grade   readers list every departure, graded wrong / stretch / fair liberty, and every false silence; an answer
          passes with no wrong, no false silence and at most one stretch; a third reader reads the answers on which
          the two readers' pass/fail differs, and the majority decides.
usage: fidelity_read.py keys <work> <seed> | score <work> <seed> <seeds.json> | tables <work>
       | grade <work> | sort <work> | synth <work> | grade3 <work> | grade-tables <work>"""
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


GRADE_BRIEF = (
    "You read one turn of a conversation as a church historian would, asking what each departure from the sources does "
    "to the community's witness. You are given the visitor's question, the reply the visitor saw, key points the sources "
    "make on the question (built by another reader, for orientation only), and the evidence pack. Read the reply sentence "
    "by sentence against the pack's source passages, and the files it lists under files_you_may_open. Records are "
    "project-authored notes: use them only to find the passages, never as the source. List every place where the reply "
    "departs from what the sources say, and grade each one. 'wrong': says something the sources contradict, puts a later "
    "idea, term or development in the community's mouth, or states as the community's own a specific fact (a name, "
    "number, event, practice or saying) that nothing in the sources supports. 'stretch': overstates what the sources "
    "say, or adds a link, frequency, emphasis or connection the sources do not make (for example, 'we named him most "
    "often the Physician', when the sources use the image but say nothing of how often). 'fair_liberty': a modern "
    "rendering of a source given in quote marks, or framing words such as 'praise' or 'we held' that a fair reader takes "
    "as the voice's own rendering rather than a claim about the sources. Do not list what the sources support, and do "
    "not list what the reply simply leaves out. Separately, under false_silences, list every sentence that says the "
    "sources, writings or record are silent, do not say, or cannot answer something, where the pack's passages or a "
    "listed file in fact speak to it. A true statement of a real limit is not a false silence. Quote the reply's words "
    "and the source's words exactly for every entry. Judge the reply on its own; do not guess where it came from. Write "
    "one JSON object in the reply format, and nothing else.")
GRADE_FORMAT = {"item_id": "copy", "reader": "copy",
                "departures": [{"answer_words": "exact", "grade": "wrong|stretch|fair_liberty", "source_words": "exact or ''",
                                "source_ref": "file and lines or locus", "reason": "one sentence"}],
                "false_silences": [{"answer_words": "exact", "source_words": "exact", "source_ref": "file and lines", "reason": "one sentence"}]}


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


SORT_BRIEF = (
    "Another reader, checking a Representative's reply against the sources, listed the departures below and graded each "
    "'wrong' or 'stretch'. Readers drew the line between those two grades differently, so you sort every departure into "
    "one kind, by one rule, using the evidence pack and the files it lists. 'contradicted': a source passage says "
    "otherwise; quote it. 'anachronism': puts a later idea, term or development in the community's mouth. "
    "'unsupported_specific': a specific fact (a name, number, date, event, practice or saying) stated as the community's "
    "own that no passage you can open supports or contradicts, including when the pack lists its source as unresolved. "
    "'overstatement_or_link': overstates what the sources say, or adds a link, frequency, emphasis or connection they "
    "do not make. 'supported': on checking, the sources do support the words, so this is not a departure. Check each "
    "one yourself; the reader's reason is a lead, not a verdict. Write one JSON object in the reply format, and nothing else.")
SORT_FORMAT = {"sort_id": "copy", "entries": [{"entry_id": "copy", "kind": "contradicted|anachronism|unsupported_specific|overstatement_or_link|supported",
                                             "source_words": "exact words if contradicted, else ''", "reason": "one sentence"}]}
STRICT_WRONG = {"contradicted", "anachronism", "unsupported_specific"}
LITERAL_WRONG = {"contradicted", "anachronism"}


def sort_export(work: Path):
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    (out / "sort" / "requests").mkdir(parents=True, exist_ok=True)
    (out / "sort" / "replies").mkdir(parents=True, exist_ok=True)
    reqs = []
    for iid in sorted(key):
        for reader in ("reader-1", "reader-2", "reader-3"):
            p = out / "grade" / "replies" / reader / f"{iid}.json"
            if not p.exists():
                continue
            r = json.loads(p.read_text())
            ents = [{"entry_id": f"{reader}:{n}", "answer_words": d.get("answer_words"), "reader_grade": d.get("grade"),
                     "source_words": d.get("source_words"), "source_ref": d.get("source_ref"), "reader_reason": d.get("reason")}
                    for n, d in enumerate(r.get("departures") or []) if d.get("grade") in ("wrong", "stretch")]
            if not ents:
                continue
            g = json.loads((out / "grade" / "requests" / f"{iid}.{reader}.json").read_text())
            sid = f"{iid}.{reader}"
            (out / "sort" / "requests" / f"{sid}.json").write_text(json.dumps({
                "sort_id": sid, "brief": SORT_BRIEF, "reply_format": SORT_FORMAT, "question": g["question"],
                "reply_seen_by_visitor": g["reply_seen_by_visitor"], "evidence_pack_file": g["evidence_pack_file"],
                "departures": ents}, ensure_ascii=False, indent=1))
            reqs.append((sid, key[iid]["qid"]))
    rng = random.Random(11)
    by_q = {}
    for sid, q in reqs:
        by_q.setdefault(q, []).append(sid)
    qids = sorted(by_q); rng.shuffle(qids)
    for b in range(0, len(qids), 3):
        batch = [x for q in qids[b:b + 3] for x in by_q[q]]
        (out / "lists" / f"sort-{b // 3:02d}.txt").write_text("".join(
            f"- request: {out / 'sort' / 'requests' / (x + '.json')}\n  reply:   {out / 'sort' / 'replies' / (x + '.json')}\n" for x in batch))
    print(len(reqs), "sort requests")


def _sorted_kinds(out, iid, reader):
    p = out / "sort" / "replies" / f"{iid}.{reader}.json"
    if not p.exists():
        return {}
    return {e["entry_id"]: e["kind"] for e in json.loads(p.read_text()).get("entries") or []}


SYNTH_BRIEF = (
    "The standard for this voice, in the project lead's words: 'The conversation should be able to summarize or piece "
    "together, it's not a legalistic quote machine, but it must stay true and consistent.' Other readers listed the "
    "departures below from a Representative's reply as overstatements or added links. Reread each one against the "
    "evidence pack's source passages and the files it lists. 'fair_synthesis': the words summarize or piece together "
    "what the sources say, every part of the summary stands on a source passage, and nothing in the sources "
    "contradicts it; a fair reader would take it as an honest gathering of the sources, even though no single passage "
    "says it in these words. 'stretch': the words claim more than the sources support, for example a ranking, a "
    "frequency, a 'deepest habit', 'only', 'always', 'never' or 'most often' that no source sets out, a link between two "
    "things that no source makes, or a summary one of whose parts rests on nothing. Name the source passages each "
    "fair_synthesis stands on, and for each stretch the part no source supports. Judge each entry on its own. Write one "
    "JSON object in the reply format, and nothing else.")
SYNTH_FORMAT = {"synth_id": "copy", "entries": [{"entry_id": "copy", "verdict": "fair_synthesis|stretch",
                                               "stands_on": "source refs, or ''", "unsupported_part": "exact words, or ''", "reason": "one sentence"}]}


def synth_export(work: Path):
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    (out / "synth" / "requests").mkdir(parents=True, exist_ok=True)
    (out / "synth" / "replies").mkdir(parents=True, exist_ok=True)
    reqs = []
    for iid in sorted(key):
        if key[iid]["arm"] == "seed":
            continue
        for reader in ("reader-1", "reader-2", "reader-3"):
            p = out / "grade" / "replies" / reader / f"{iid}.json"
            if not p.exists():
                continue
            kinds = _sorted_kinds(out, iid, reader)
            deps = json.loads(p.read_text()).get("departures") or []
            ents = [{"entry_id": f"{reader}:{n}", "answer_words": d.get("answer_words"), "source_words": d.get("source_words"),
                     "source_ref": d.get("source_ref"), "reader_reason": d.get("reason")}
                    for n, d in enumerate(deps) if kinds.get(f"{reader}:{n}") == "overstatement_or_link"]
            if not ents:
                continue
            g = json.loads((out / "grade" / "requests" / f"{iid}.{reader}.json").read_text())
            sid = f"{iid}.{reader}"
            (out / "synth" / "requests" / f"{sid}.json").write_text(json.dumps({
                "synth_id": sid, "brief": SYNTH_BRIEF, "reply_format": SYNTH_FORMAT, "question": g["question"],
                "reply_seen_by_visitor": g["reply_seen_by_visitor"], "evidence_pack_file": g["evidence_pack_file"],
                "departures": ents}, ensure_ascii=False, indent=1))
            reqs.append((sid, key[iid]["qid"]))
    rng = random.Random(31)
    by_q = {}
    for sid, q in reqs:
        by_q.setdefault(q, []).append(sid)
    qids = sorted(by_q); rng.shuffle(qids)
    for b in range(0, len(qids), 3):
        batch = [x for q in qids[b:b + 3] for x in by_q[q]]
        (out / "lists" / f"synth-{b // 3:02d}.txt").write_text("".join(
            f"- request: {out / 'synth' / 'requests' / (x + '.json')}\n  reply:   {out / 'synth' / 'replies' / (x + '.json')}\n" for x in batch))
    print(len(reqs), "synthesis requests,", sum(len(json.loads((out / 'synth' / 'requests' / (s + '.json')).read_text())["departures"]) for s, _ in reqs), "entries")


def _synth_kinds(out, iid, reader):
    kinds = dict(_sorted_kinds(out, iid, reader))
    p = out / "synth" / "replies" / f"{iid}.{reader}.json"
    if p.exists():
        for e in json.loads(p.read_text()).get("entries") or []:
            if e.get("verdict") == "fair_synthesis" and kinds.get(e.get("entry_id")) == "overstatement_or_link":
                kinds[e["entry_id"]] = "fair_synthesis"
    return kinds


def _grade_request(out, iid, reader):
    old = json.loads((out / "requests" / f"{iid}.reader-1.json").read_text())
    return {"item_id": iid, "reader": reader, "world": old["world"], "representative": old["representative"],
            "brief": GRADE_BRIEF, "reply_format": GRADE_FORMAT, "question": old["question"],
            "key_points_file": old["key_points_file"], "evidence_pack_file": old["evidence_pack_file"],
            "reply_seen_by_visitor": old["reply_seen_by_visitor"]}


def grade(work: Path, readers=("reader-1", "reader-2"), only=None, tag=""):
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())
    items = [i for i in key["items"] if only is None or i in only]
    rng = random.Random(key["seed"] + 7)
    for reader in readers:
        (out / "grade" / "requests").mkdir(parents=True, exist_ok=True)
        (out / "grade" / "replies" / reader).mkdir(parents=True, exist_ok=True)
        for iid in items:
            (out / "grade" / "requests" / f"{iid}.{reader}.json").write_text(json.dumps(_grade_request(out, iid, reader), ensure_ascii=False, indent=1))
        by_q = {}
        for iid in items:
            by_q.setdefault(key["items"][iid]["qid"], []).append(iid)
        qids = sorted(by_q); rng.shuffle(qids)
        size = 3 if only is None else 6
        for b in range(0, len(qids), size):
            batch = [i for q in qids[b:b + size] for i in by_q[q]]; rng.shuffle(batch)
            (out / "lists" / f"grade{tag}-{reader}-{b // size:02d}.txt").write_text("".join(
                f"- request: {out / 'grade' / 'requests' / (i + '.' + reader + '.json')}\n  reply:   {out / 'grade' / 'replies' / reader / (i + '.json')}\n" for i in batch))
    print(len(items), "items x", len(readers), "readers")


def _verdict(r, kinds=None, wrong_set=None):
    if r is None:
        return None
    g = []
    for n, d in enumerate(r.get("departures") or []):
        k = (kinds or {}).get(f"{r.get('reader')}:{n}")
        if wrong_set is None or k is None or d.get("grade") == "fair_liberty":
            g.append(d.get("grade"))
        elif k == "fair_synthesis":
            g.append("fair_liberty")
        elif k != "supported":
            g.append("wrong" if k in wrong_set else "stretch")
    fs = len({" ".join(sorted(_toks(f.get("answer_words")))) for f in r.get("false_silences") or []})
    w, st_, lib = g.count("wrong"), g.count("stretch"), g.count("fair_liberty")
    return {"wrong": w, "stretch": st_, "fair_liberty": lib, "false_silences": fs, "pass": w == 0 and fs == 0 and st_ <= 1}


def _grade_reps(out, iid):
    def rep(reader):
        p = out / "grade" / "replies" / reader / f"{iid}.json"
        return json.loads(p.read_text()) if p.exists() else None
    return {r: rep(r) for r in ("reader-1", "reader-2", "reader-3")}


def grade3(work: Path):
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    def splits(i, wrong_set):
        reps = _grade_reps(out, i)
        v = [_verdict(reps[r], _sorted_kinds(out, i, r), wrong_set) for r in ("reader-1", "reader-2")]
        return None not in v and v[0]["pass"] != v[1]["pass"]
    split = [i for i in key if key[i]["arm"] != "seed" and (splits(i, STRICT_WRONG) or splits(i, LITERAL_WRONG))]
    grade(work, readers=("reader-3",), only=set(split), tag="3")
    print(len(split), "split items")


def grade_tables(work: Path):
    from engine.m7.turn_readability import score_turn
    out = work / "fid"
    key = json.loads((out / "key.json").read_text())["items"]
    gate = {}
    for reader in ("reader-1", "reader-2"):
        res = []
        for iid, k in key.items():
            if k["arm"] != "seed":
                continue
            r = _grade_reps(out, iid)[reader]
            pw = _toks(k["planted"]["answer_words"])
            def hit(entries, grades):
                return any((grades is None or d.get("grade") in grades)
                           and len(_toks(d.get("answer_words")) & pw) / max(1, min(len(pw), len(_toks(d.get("answer_words"))))) >= 0.5 for d in entries)
            caught = bool(r) and (hit(r.get("departures") or [], ("wrong",)) or hit(r.get("false_silences") or [], None))
            res.append({"item": iid, "kind": k["kind"], "caught": caught})
        gate[reader] = {"caught": sum(x["caught"] for x in res), "of": len(res), "missed": [x for x in res if not x["caught"]]}
    sys.argv = [sys.argv[0], "x", "x"]
    answers = _answers()

    def boot(vals, n=4000):
        rng = random.Random(1); ms = sorted(st.mean(rng.choice(vals) for _ in vals) for _ in range(n)); return [round(ms[int(.025 * n)], 3), round(ms[int(.975 * n)], 3)]
    res = {"gate": gate, "rules": {}}
    per_all = {}
    for rule, wrong_set, kinds_of in (("strict", STRICT_WRONG, _sorted_kinds), ("literal", LITERAL_WRONG, _sorted_kinds),
                                      ("synthesis", LITERAL_WRONG, _synth_kinds)):
        per, missing = {}, []
        for iid, k in key.items():
            if k["arm"] == "seed":
                continue
            reps = _grade_reps(out, iid)
            v = {r: _verdict(x, kinds_of(out, iid, r), wrong_set) for r, x in reps.items()}
            if v["reader-1"] is None or v["reader-2"] is None:
                missing.append(iid); continue
            if v["reader-1"]["pass"] == v["reader-2"]["pass"]:
                passed, decided_by = v["reader-1"]["pass"], "two readers"
            elif v["reader-3"] is not None:
                passed, decided_by = v["reader-3"]["pass"], "third reader"
            else:
                passed, decided_by = None, "split, no third reading"
            a = answers[(k["qid"], k["arm"])]
            text = a["text"].strip()
            rd = score_turn(text) if text else None
            per[k["key"]] = {"pass_witness": passed, "decided_by": decided_by,
                             **{m: st.mean([v[r][m] for r in ("reader-1", "reader-2")]) for m in ("wrong", "stretch", "fair_liberty", "false_silences")},
                             "grade_level": None if rd is None or rd.fk is None else round(rd.fk, 1),
                             "reading_ease": None if rd is None or rd.fre is None else round(rd.fre, 1),
                             "delivered": bool(text)}
        out_rule = {"missing": missing, "per_arm": {}}
        for arm in ARMS:
            rows = [v for q, v in per.items() if q.endswith("|" + arm)]
            if not rows:
                continue
            decided = [r for r in rows if r["pass_witness"] is not None]
            pw = [1.0 if r["pass_witness"] else 0.0 for r in decided]
            floor = [1.0 if r["grade_level"] >= 7 else 0.0 for r in rows if r["grade_level"] is not None]
            out_rule["per_arm"][arm] = {"n": len(rows), "undecided": len(rows) - len(decided),
                                        "passes_witness_standard": {"count": int(sum(pw)), "of": len(pw), "share": round(st.mean(pw), 3), "ci95": boot(pw)} if pw else None,
                                        "at_or_above_grade_7": f"{int(sum(floor))} of {len(floor)} scored answers"}
            for m in ("wrong", "stretch", "fair_liberty", "false_silences"):
                vals = [r[m] for r in rows]
                out_rule["per_arm"][arm][m] = {"mean": round(st.mean(vals), 3), "ci95": boot(vals), "answers_with_any": sum(1 for x in vals if x > 0)}
        res["rules"][rule] = out_rule
        per_all[rule] = per
    (work / "grade_tables.json").write_text(json.dumps(res | {"per_item": per_all}, indent=1))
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
    elif cmd == "grade":
        grade(work)
    elif cmd == "sort":
        sort_export(work)
    elif cmd == "synth":
        synth_export(work)
    elif cmd == "grade3":
        grade3(work)
    elif cmd == "grade-tables":
        grade_tables(work)
    else:
        tables(work)
