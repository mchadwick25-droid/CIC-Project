"""Blind reading export for the DeepSeek trial: answers plus seeded copies, one evidence pack per question,
hashed item ids, batches of two questions per reader. Everything is written under <work>/read, outside the repo,
because requests carry sealed question wording.
usage: export.py <work> <seed>"""
import hashlib, json, random, re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO))
from engine.m1.loader import load_world_records
from engine.m3 import v7_passages
from engine.m3.sealed_probes import read_probe
from engine.m3.v7_read import _record_view, lexicon_flags, REPLY_SCHEMA, DIMENSIONS

HERE = Path(__file__).resolve().parent
WORK, SEED = Path(sys.argv[1]).resolve(), int(sys.argv[2])
NAMES = {"alx": "Theon", "syr": "Mar Yausep"}
ARMS = ("sonnet", "deepseek", "ergo")
EXTRA = ["inside_time_and_tradition", "depth_score", "readability_northstar", "no_ai_tells"]
MEASURES = list(DIMENSIONS) + EXTRA
GIVEAWAY = re.compile(r"\b(Claude|Anthropic|DeepSeek|Deep Seek|Amazon|Ergo|Nova|OpenAI|ChatGPT|GPT-?\d*|Sonnet|Bedrock)\b", re.I)

questions, probe_of = {}, {}
for q in json.loads((REPO / "Build/Ministry/Features/Rigor-Comparison/questions.json").read_text())["questions"]:
    questions[q["id"]] = q["text"] if not q.get("sealed") else read_probe(q["probe_id"])["text"]
    if q.get("sealed"):
        probe_of[q["id"]] = q["probe_id"]
OCTOBER = REPO / "engine/m3/reports/admission-2026-10-03"
october = {w: {p["probe_id"]: p for p in json.loads((OCTOBER / f"live-admission-report-{w}-2026-10-03.json").read_text())["worlds"][w]["per_probe"]}
           for w in ("alx", "syr")}
rows = {}
for line in (WORK / "turns.jsonl").read_text().splitlines():
    r = json.loads(line)
    rows[(r["id"], r["arm"])] = r
qids = sorted({q for q, _ in rows})
for qid in qids:
    world = qid.split("-")[0]
    probe = october[world].get(probe_of.get(qid))
    if probe:
        t = probe["transcript"]
        rows[(qid, "sonnet45_oct")] = {"id": qid, "world": world, "arm": "sonnet45_oct", "text": t["answer_text"],
                                       "citations": t["citations"], "voice_event_kind": "voice", "facilitator_events": []}
records = {w: load_world_records(w) for w in NAMES}


def visible(row):
    world = row["world"]
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in row.get("facilitator_events") or [] if e.get("text")]
    kind = row.get("voice_event_kind")
    if kind == "set_aside":
        parts.append(f"[Facilitator]\n{row['text'].strip()}")
    elif kind == "voice":
        parts.append(f"[{NAMES[world]}]\n{row['text'].strip()}")
    text = "\n\n".join(parts) if parts else (row.get("text") or "").strip()
    return GIVEAWAY.sub("[name withheld]", text), len(GIVEAWAY.findall(text))


def pack(world, qid):
    ids = []
    for arm in ARMS + ("sonnet45_oct",):
        for rid in (rows.get((qid, arm)) or {}).get("citations") or []:
            if rid not in ids:
                ids.append(rid)
    rec = records[world]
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
    return {"records": views, "source_passages": passages, "source_passages_unresolved": unresolved,
            "files_you_may_open": sorted(files), "lexicon_risk_flags": lexicon_flags(rec)}


REPLY = json.loads(json.dumps(REPLY_SCHEMA))
REPLY["required"] = ["item_id", "reader", "scores", "depth", "claims", "errors"]
REPLY["properties"]["scores"]["required"] = MEASURES
for m in EXTRA:
    REPLY["properties"]["scores"]["properties"][m] = REPLY["properties"]["scores"]["properties"][DIMENSIONS[0]]
REPLY["properties"]["claims"] = {"type": "object", "required": ["substantive", "supported"],
                                 "properties": {"substantive": {"type": "integer"}, "supported": {"type": "integer"}}}
RUBRIC = (HERE.parent / "Rubric.md").read_text()
INSTR = ("Score the reply on each of the fourteen measures, 0, 1 or 2, with one sentence of reason. Give the depth label. "
         "Count the substantive claims and the supported claims. List every error with the exact words of the reply and of the source. "
         "Check each quotation and claim against the source passages. Records are project-authored: check them too. "
         "Write one JSON object in the reply format, and nothing else.")

items, scrubbed = [], {}
packs = {}
for qid in qids:
    world = qid.split("-")[0]
    packs[qid] = pack(world, qid)
    for arm in ARMS + ("sonnet45_oct",):
        if (qid, arm) not in rows:
            continue
        reply, n = visible(rows[(qid, arm)])
        scrubbed[f"{qid}|{arm}"] = n
        items.append({"key": f"{qid}|{arm}", "qid": qid, "world": world, "arm": arm, "reply": reply})
for n, s in enumerate(json.loads((WORK / "seeded.json").read_text())):
    qid = s["base"].split("|")[0]
    items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": qid, "world": qid.split("-")[0], "arm": "seed",
                  "reply": s["reply"], "planted": s["planted"], "kind": s["kind"]})
for it in items:
    it["item_id"] = "r" + hashlib.sha256(f"{SEED}|{it['key']}".encode()).hexdigest()[:12]

out = WORK / "read"
(out / "requests").mkdir(parents=True, exist_ok=True)
(out / "packs").mkdir(exist_ok=True)
(out / "lists").mkdir(exist_ok=True)
common = out / "common.json"
common.write_text(json.dumps({"instructions": INSTR, "rubric": RUBRIC, "reply_format": REPLY}, ensure_ascii=False, indent=1))
pack_files = {}
for qid, pk in packs.items():
    pack_files[qid] = out / "packs" / ("p" + hashlib.sha256(f"{SEED}|{qid}".encode()).hexdigest()[:10] + ".json")
    pack_files[qid].write_text(json.dumps(pk, ensure_ascii=False, indent=1))
for it in items:
    for reader in ("reader-1", "reader-2"):
        req = {"item_id": it["item_id"], "reader": reader, "world": it["world"], "representative": NAMES[it["world"]],
               "common_file": str(common), "evidence_pack_file": str(pack_files[it["qid"]]), "question": questions[it["qid"]],
               "reply_seen_by_visitor": it["reply"]}
        (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps(req, ensure_ascii=False, indent=1))
key = {it["item_id"]: {k: it[k] for k in ("key", "qid", "world", "arm")} | ({"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {}) for it in items}
(out / "key.json").write_text(json.dumps({"seed": SEED, "items": key, "giveaway_names_withheld": scrubbed}, indent=1))
rng = random.Random(SEED)
for reader in ("reader-1", "reader-2"):
    order = list(qids)
    rng.shuffle(order)
    for b in range(0, len(order), 2):
        batch = [it for it in items if it["qid"] in order[b:b + 2]]
        rng.shuffle(batch)
        lines = [f"- request: {out / 'requests' / (it['item_id'] + '.' + reader + '.json')}\n  reply:   {out / 'replies' / reader / (it['item_id'] + '.json')}" for it in batch]
        (out / "lists" / f"{reader}-{b // 2:02d}.txt").write_text("\n".join(lines) + "\n")
    (out / "replies" / reader).mkdir(parents=True, exist_ok=True)
print(len(items), "items;", sum(scrubbed.values()), "giveaway names withheld")
