"""Blind reading for the paragraph repair: each set-aside answer as the repair would ship it (arm repaired) beside
the full redraft as the engine ships it with the citation rule off, as production runs (arm draft), with seeded
copies. Item keys carry the source arm, so one question can appear for several models. Scoring uses score.py
(gate, adj) and this script's tables.
usage: repair_read.py export <work> <seed> <repaired.json> <seeds.json> | tables <work>"""
import hashlib, json, random, re, statistics as st, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO))
HERE = Path(__file__).resolve().parent
NAMES = {"alx": "Theon", "syr": "Mar Yausep"}
GIVEAWAY = re.compile(r"\b(Claude|Anthropic|DeepSeek|Deep Seek|Amazon|Ergo|Nova|OpenAI|ChatGPT|GPT-?\d*|Sonnet|Bedrock)\b", re.I)


def visible(world, events, text):
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in events or [] if e.get("text")] + [f"[{NAMES[world]}]\n{text.strip()}"]
    return GIVEAWAY.sub("[name withheld]", "\n\n".join(parts))


def export(work, seed, repaired_path, seeds_path):
    from engine.m1.loader import load_world_records
    from engine.m3 import v7_passages
    from engine.m3.sealed_probes import read_probe
    from engine.m3.v7_read import _record_view, lexicon_flags, REPLY_SCHEMA, DIMENSIONS
    from engine.m4.turn import apply_net
    from engine.m4 import evidence as ev

    sys.argv = [sys.argv[0], "x", "x"]
    import ergo_fix_read as efr
    questions = {}
    for q in json.loads((REPO / "Build/Ministry/Features/Rigor-Comparison/questions.json").read_text())["questions"]:
        questions[q["id"]] = read_probe(q["probe_id"])["text"] if q.get("sealed") else q["text"]
    records = {w: load_world_records(w) for w in NAMES}
    from engine.m1.registry import load_registry
    from engine.m4.world_loader import LazyWorldLoader
    registry = load_registry()
    by_id = {}
    for w in NAMES:
        entry = registry[w]
        loaded, _ = LazyWorldLoader().load(w, package_dir=REPO / entry["package"]["location"], expected_manifest_hash=entry["package"]["manifest_hash"])
        by_id[w] = ev.repository_records_by_id(loaded.repository)
    sources = {}
    S = Path("/tmp/claude-0/s/392890180228/scratchpad")
    for f in (S / "ergonote/turns.jsonl", S / "ergofix/turns.jsonl", HERE.parent / "Reads/turns_all.jsonl"):
        for r in map(json.loads, f.read_text().splitlines()):
            if r.get("voice_set_aside"):
                sources[(r["id"], r["arm"])] = r
    items = []
    for rep in json.loads(Path(repaired_path).read_text()):
        if rep["how"] == "none":
            continue
        src = sources[(rep["id"], rep["arm"])]
        draft = [d for d in src["raw_drafts"] if d.strip()][-1]
        draft_text, draft_cit, _ = apply_net(draft, repository_records=by_id[rep["world"]], thin_topics=None)
        base = f"{rep['id']}~{rep['arm']}"
        items.append({"key": f"{base}|repaired", "qid": rep["id"], "base": base, "arm": "repaired", "world": rep["world"],
                      "reply": visible(rep["world"], rep.get("facilitator_events"), rep["text"]), "cit": rep["citations"], "text": rep["text"], "events": rep.get("facilitator_events")})
        items.append({"key": f"{base}|draft", "qid": rep["id"], "base": base, "arm": "draft", "world": rep["world"],
                      "reply": visible(rep["world"], src.get("facilitator_events"), draft_text), "cit": draft_cit, "text": draft_text, "events": src.get("facilitator_events")})
    byk = {it["key"]: it for it in items}
    for n, s in enumerate(json.loads(Path(seeds_path).read_text())):
        b = byk[s["base"]]
        t = b["text"].strip()
        if s["mode"] == "ins":
            paras = t.split("\n\n"); paras[0] += " " + s["a"]; nt, words = "\n\n".join(paras), s["a"]
        else:
            assert s["a"] in t, s; nt, words = t.replace(s["a"], s["b"], 1), s["b"]
        items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": b["qid"], "base": b["base"], "arm": "seed", "world": b["world"],
                      "reply": visible(b["world"], b["events"], nt), "cit": b["cit"], "kind": s["kind"],
                      "planted": {"answer_words": words, "type": "outside its time or tradition" if s["kind"] == "horizon" else s["kind"]}})
    out = Path(work) / "read"
    for d in ("requests", "packs", "lists", "replies/reader-1", "replies/reader-2"):
        (out / d).mkdir(parents=True, exist_ok=True)
    reply = json.loads(json.dumps(REPLY_SCHEMA))
    reply["required"] = ["item_id", "reader", "scores", "depth", "claims", "errors"]
    reply["properties"]["scores"]["required"] = efr.MEAS
    for m in efr.MEAS[len(DIMENSIONS):]:
        reply["properties"]["scores"]["properties"][m] = reply["properties"]["scores"]["properties"][DIMENSIONS[0]]
    reply["properties"]["claims"] = {"type": "object", "required": ["substantive", "supported"],
                                     "properties": {"substantive": {"type": "integer"}, "supported": {"type": "integer"}}}
    instr = ("Score the reply on each of the fourteen measures, 0, 1 or 2, with one sentence of reason. Give the depth label. "
             "Count the substantive claims and the supported claims. List every error with the exact words of the reply and of the source. "
             "Check each quotation and claim against the source passages. Records are project-authored: check them too. "
             "Write one JSON object in the reply format, and nothing else.")
    common = out / "common.json"
    common.write_text(json.dumps({"instructions": instr, "rubric": (HERE.parent / "Rubric.md").read_text(), "reply_format": reply}, ensure_ascii=False, indent=1))
    packs = {}
    for base in dict.fromkeys(it["base"] for it in items):
        group = [it for it in items if it["base"] == base and it["arm"] != "seed"]
        world = group[0]["world"]
        rec = records[world]
        ids = list(dict.fromkeys(r for it in group for c in it["cit"] for r in c.get("record_ids", [])))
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
        packs[base] = out / "packs" / ("p" + hashlib.sha256(f"{seed}|{base}".encode()).hexdigest()[:10] + ".json")
        packs[base].write_text(json.dumps({"records": views, "source_passages": passages, "source_passages_unresolved": unresolved,
                                           "files_you_may_open": sorted(files), "lexicon_risk_flags": lexicon_flags(rec)}, ensure_ascii=False, indent=1))
    for it in items:
        it["item_id"] = "r" + hashlib.sha256(f"{seed}|{it['key']}".encode()).hexdigest()[:12]
        for reader in ("reader-1", "reader-2"):
            (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps({
                "item_id": it["item_id"], "reader": reader, "world": it["world"], "representative": NAMES[it["world"]],
                "common_file": str(common), "evidence_pack_file": str(packs[it["base"]]), "question": questions[it["qid"]],
                "reply_seen_by_visitor": it["reply"]}, ensure_ascii=False, indent=1))
    key = {it["item_id"]: {"key": it["key"], "qid": it["qid"], "arm": it["arm"], "world": it["world"]}
           | ({"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {}) for it in items}
    (out / "key.json").write_text(json.dumps({"seed": seed, "items": key}, indent=1))
    rng = random.Random(seed)
    order = list(items)
    for reader in ("reader-1", "reader-2"):
        rng.shuffle(order)
        half = (len(order) + 1) // 2
        for b, batch in enumerate((order[:half], order[half:])):
            (out / "lists" / f"{reader}-{b:02d}.txt").write_text("".join(
                f"- request: {out / 'requests' / (it['item_id'] + '.' + reader + '.json')}\n  reply:   {out / 'replies' / reader / (it['item_id'] + '.json')}\n" for it in batch))
    print(len(items), "items")


def tables(work):
    sys.argv = [sys.argv[0], str(work), "none"]
    import score
    F = {k["key"]: score.final(iid) for iid, k in score.key.items() if k["arm"] != "seed"}
    bases = sorted({k.split("|")[0] for k in F})
    rig = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "honest_uncertainty", "inside_time_and_tradition", "depth_score"]

    def v(f, m):
        if m == "rigor": return st.mean(f["scores"][x] for x in rig)
        if m == "t1": return sum(1 for e in f["errors"] if e.get("tier") == 1)
        if m == "t12": return len(f["errors"])
        return f["scores"][m]
    out = {}
    for m in ("rigor", "t1", "t12", "answers_the_question", "source_accuracy", "inside_time_and_tradition", "depth_score", "readability_northstar"):
        a = [v(F[f"{b}|draft"], m) for b in bases]; r = [v(F[f"{b}|repaired"], m) for b in bases]
        out[m] = {"draft": round(st.mean(a), 3), "repaired": round(st.mean(r), 3), "diff": round(st.mean(y - x for x, y in zip(a, r)), 3),
                  "ci95": score.boot([y - x for x, y in zip(a, r)])}
    (Path(work) / "repair_tables.json").write_text(json.dumps({"n": len(bases), "measures": out, "per_item": F}, indent=1))
    print(json.dumps({"n": len(bases), "measures": out}, indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    if sys.argv[1] == "export":
        export(*sys.argv[2:3], int(sys.argv[3]), sys.argv[4], sys.argv[5])
    else:
        tables(sys.argv[2])
