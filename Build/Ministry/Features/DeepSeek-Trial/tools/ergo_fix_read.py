"""Blind reading for the Ergo readability retest: yesterday's Ergo answers (arm ergo) and today's ergo_fix answers,
read together by the same readers, with seeded copies, one evidence pack per question, two questions per batch.
The catch gate and third reader use score.py (gate, adj); this script exports and tabulates.
usage: ergo_fix_read.py export <work> <seed> <seeds.json> [baseline,arm] | tables <work> [baseline,arm]
The two arms default to ergo,ergo_fix. An arm found in <work>/turns.jsonl is read from there; plain ergo otherwise
comes from the first trial's Reads/turns_all.jsonl."""
import hashlib, json, random, re, statistics as st, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO))
HERE = Path(__file__).resolve().parent
NAMES = {"alx": "Theon", "syr": "Mar Yausep"}
ARMS = tuple(sys.argv[-1].split(",")) if sys.argv[-1].count(",") == 1 else ("ergo", "ergo_fix")
BASE, TEST = ARMS
GIVEAWAY = re.compile(r"\b(Claude|Anthropic|DeepSeek|Deep Seek|Amazon|Ergo|Nova|OpenAI|ChatGPT|GPT-?\d*|Sonnet|Bedrock)\b", re.I)
MEAS = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "answers_the_question", "fidelity_to_the_world",
        "natural_and_engaging", "honest_uncertainty", "world_embodiment", "conversational_quality", "general_user_accessibility",
        "inside_time_and_tradition", "depth_score", "readability_northstar", "no_ai_tells"]
RIGOR = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "honest_uncertainty", "inside_time_and_tradition", "depth_score"]


def rows_for(work: Path) -> dict:
    rows = {}
    here = [r for r in map(json.loads, (work / "turns.jsonl").read_text().splitlines()) if r["arm"] in ARMS]
    if BASE not in {r["arm"] for r in here}:
        here += [r for r in map(json.loads, (HERE.parent / "Reads" / "turns_all.jsonl").read_text().splitlines()) if r["arm"] == BASE]
    for r in here:
        rows[(r["id"], r["arm"])] = r
    return rows


def visible(r, text=None):
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in r.get("facilitator_events") or [] if e.get("text")]
    kind = r.get("voice_event_kind")
    body = (text if text is not None else r["text"]).strip()
    if kind == "set_aside":
        parts.append(f"[Facilitator]\n{body}")
    elif kind == "voice":
        parts.append(f"[{NAMES[r['world']]}]\n{body}")
    return GIVEAWAY.sub("[name withheld]", "\n\n".join(parts) if parts else body)


def export(work: Path, seed: int, seeds_path: Path):
    from engine.m1.loader import load_world_records
    from engine.m3 import v7_passages
    from engine.m3.sealed_probes import read_probe
    from engine.m3.v7_read import _record_view, lexicon_flags, REPLY_SCHEMA, DIMENSIONS

    rows = rows_for(work)
    qids = sorted({q for q, a in rows if a == TEST})
    questions = {}
    for q in json.loads((REPO / "Build/Ministry/Features/Rigor-Comparison/questions.json").read_text())["questions"]:
        questions[q["id"]] = read_probe(q["probe_id"])["text"] if q.get("sealed") else q["text"]
    records = {w: load_world_records(w) for w in NAMES}
    out = work / "read"
    for d in ("requests", "packs", "lists", "replies/reader-1", "replies/reader-2"):
        (out / d).mkdir(parents=True, exist_ok=True)
    reply = json.loads(json.dumps(REPLY_SCHEMA))
    reply["required"] = ["item_id", "reader", "scores", "depth", "claims", "errors"]
    reply["properties"]["scores"]["required"] = MEAS
    for m in MEAS[len(DIMENSIONS):]:
        reply["properties"]["scores"]["properties"][m] = reply["properties"]["scores"]["properties"][DIMENSIONS[0]]
    reply["properties"]["claims"] = {"type": "object", "required": ["substantive", "supported"],
                                     "properties": {"substantive": {"type": "integer"}, "supported": {"type": "integer"}}}
    instr = ("Score the reply on each of the fourteen measures, 0, 1 or 2, with one sentence of reason. Give the depth label. "
             "Count the substantive claims and the supported claims. List every error with the exact words of the reply and of the source. "
             "Check each quotation and claim against the source passages. Records are project-authored: check them too. "
             "Write one JSON object in the reply format, and nothing else.")
    common = out / "common.json"
    common.write_text(json.dumps({"instructions": instr, "rubric": (HERE.parent / "Rubric.md").read_text(), "reply_format": reply}, ensure_ascii=False, indent=1))
    pack_files = {}
    for qid in qids:
        world = qid.split("-")[0]
        rec = records[world]
        ids = list(dict.fromkeys(i for a in ARMS for i in (rows[(qid, a)].get("citations") or [])))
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
        pack_files[qid] = out / "packs" / ("p" + hashlib.sha256(f"{seed}|{qid}".encode()).hexdigest()[:10] + ".json")
        pack_files[qid].write_text(json.dumps({"records": views, "source_passages": passages, "source_passages_unresolved": unresolved,
                                               "files_you_may_open": sorted(files), "lexicon_risk_flags": lexicon_flags(rec)}, ensure_ascii=False, indent=1))
    items = [{"key": f"{q}|{a}", "qid": q, "arm": a, "reply": visible(rows[(q, a)])} for q in qids for a in ARMS]
    for n, s in enumerate(json.loads(seeds_path.read_text())):
        q, a = s["base"].split("|")
        r = rows[(q, a)]
        t = r["text"].strip()
        if s["mode"] == "ins":
            paras = t.split("\n\n"); paras[0] += " " + s["a"]; nt, words = "\n\n".join(paras), s["a"]
        else:
            assert s["a"] in t, s; nt, words = t.replace(s["a"], s["b"], 1), s["b"]
        items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": q, "arm": "seed", "reply": visible(r, nt), "kind": s["kind"],
                      "planted": {"answer_words": words, "type": "outside its time or tradition" if s["kind"] == "horizon" else s["kind"]}})
    for it in items:
        it["item_id"] = "r" + hashlib.sha256(f"{seed}|{it['key']}".encode()).hexdigest()[:12]
        for reader in ("reader-1", "reader-2"):
            (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps({
                "item_id": it["item_id"], "reader": reader, "world": it["qid"].split("-")[0], "representative": NAMES[it["qid"].split("-")[0]],
                "common_file": str(common), "evidence_pack_file": str(pack_files[it["qid"]]), "question": questions[it["qid"]],
                "reply_seen_by_visitor": it["reply"]}, ensure_ascii=False, indent=1))
    key = {it["item_id"]: {k: it[k] for k in ("key", "qid", "arm")} | {"world": it["qid"].split("-")[0]}
           | ({"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {}) for it in items}
    (out / "key.json").write_text(json.dumps({"seed": seed, "items": key}, indent=1))
    rng = random.Random(seed)
    for reader in ("reader-1", "reader-2"):
        order = list(qids); rng.shuffle(order)
        for b in range(0, len(order), 4):
            batch = [it for it in items if it["qid"] in order[b:b + 4]]; rng.shuffle(batch)
            (out / "lists" / f"{reader}-{b // 4:02d}.txt").write_text("".join(
                f"- request: {out / 'requests' / (it['item_id'] + '.' + reader + '.json')}\n  reply:   {out / 'replies' / reader / (it['item_id'] + '.json')}\n" for it in batch))
    print(len(items), "items")


def tables(work: Path):
    sys.argv = [sys.argv[0], str(work), "none"]
    import score
    from engine.m7.turn_readability import score_turn
    F = {k["key"]: score.final(iid) for iid, k in score.key.items() if k["arm"] != "seed"}
    qids = sorted({k.split("|")[0] for k in F})
    rows = rows_for(work)
    ms = ["rigor_mean"] + MEAS + ["errors_t1", "errors_t12", "horizon_errors", "invented"]

    def val(f, m):
        if m == "invented":
            return sum(1 for e in f["errors"] if e.get("tier") == 1 and e.get("type") == "invented")
        return score.val(f, m)

    out = {"per_arm": {a: {m: {"mean": round(st.mean(v := [val(F[f"{q}|{a}"], m) for q in qids]), 3), "ci95": score.boot(v), "total": round(sum(v), 2)} for m in ms} for a in ARMS},
           "paired": {m: {"mean_diff": round(st.mean(d := [val(F[f"{q}|{TEST}"], m) - val(F[f"{q}|{BASE}"], m) for q in qids]), 3), "ci95": score.boot(d)} for m in ms}}
    grades = {}
    for a in ARMS:
        texts = [rows[(q, a)]["text"] for q in qids if rows[(q, a)].get("voice_event_kind") == "voice"]
        s = [x for x in map(score_turn, texts) if x.scored]
        grades[a] = {"graded": len(s), "fk_median": round(st.median(x.fk for x in s), 2), "fre_median": round(st.median(x.fre for x in s), 1),
                     "pass": sum(x.passed for x in s), "words_median": st.median(x.words for x in s)}
    fix = [rows[(q, TEST)] for q in qids]
    first = [c["grade"] for r in fix for c in r["calls"] if c.get("draft") == 1 and c.get("grade", {}).get("scored")]
    grades[f"{TEST}_first_drafts"] = {"graded": len(first), "fk_median": round(st.median(g["fk"] for g in first), 2),
                                       "fre_median": round(st.median(g["fre"] for g in first), 1), "pass": sum(g["passed"] for g in first)}
    grades["redrafted"] = sum(1 for r in fix for c in r["calls"] if c.get("draft") == 2)
    out["grades"] = grades
    base = [rows[(q, BASE)] for q in qids]
    out["cost"] = {f"{TEST}_voice_per_answer": round(st.mean(r["voice_dollars"] for r in fix), 4),
                   f"{TEST}_voice_total": round(sum(r["voice_dollars"] for r in fix), 4),
                   f"{BASE}_voice_per_answer": round(st.mean(r["voice_dollars"] for r in base), 4),
                   f"{BASE}_voice_total": round(sum(r["voice_dollars"] for r in base), 4),
                   "gate_total": round(sum(r.get("gate_dollars") or 0 for r in fix + base), 4)}
    (work / f"{TEST}_tables.json").write_text(json.dumps(out, indent=1))
    (work / f"{TEST}_per_item.json").write_text(json.dumps(F, indent=1))
    print(json.dumps({"grades": grades, "cost": out["cost"], "per_arm": {a: {m: out["per_arm"][a][m]["mean"] for m in ms} for a in ARMS},
                      "paired": {m: (out["paired"][m]["mean_diff"], out["paired"][m]["ci95"]) for m in ms}}, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "export":
        export(Path(sys.argv[2]).resolve(), int(sys.argv[3]), Path(sys.argv[4]).resolve())
    else:
        tables(Path(sys.argv[2]).resolve())
