"""Blind reading export: items (answers + seeded copies), shared per-question evidence packs, shuffled ids, batches.
usage: export.py <seed>   (writes read/requests, read/key (key held apart), read/batches.json)"""
import hashlib, json, random, re, sys
from pathlib import Path
sys.path.insert(0, "/home/user/CIC-Project")
from engine.m3 import v7_passages
from engine.m3.v7_read import _record_view, lexicon_flags, REPLY_SCHEMA, ERROR_SCHEMA, DIMENSIONS, DEPTHS
RC = Path(__file__).resolve().parent
REPO = Path("/home/user/CIC-Project")
seed = int(sys.argv[1]); ROUND_ARMS = sys.argv[2].split(","); SEEDS = sys.argv[3]; OUT = sys.argv[4]; QFILTER = sys.argv[5] if len(sys.argv) > 5 else ""
Q = {q["id"]: q for q in json.load(open(RC / "questions_full.json"))["questions"]}
REC = {a: json.load(open(RC / f"records_{a}.json")) for a in ("P", "N", "T")}
NAMES = {"alx": "Theon", "syr": "Mar Yausep", "pahc": "Chloe"}
ARMS = ("L", "P", "N")  # packs always come from P and N citations
MEASURES = list(DIMENSIONS) + ["inside_time_and_tradition", "depth_score"]

def visible(arm, row, world):
    if arm.startswith("L"):
        return f"[{NAMES[world]}]\n{row['text'].strip()}"
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in row.get("facilitator_events") or [] if e.get("text")]
    ve = row.get("voice_event") or {}
    if ve.get("r27_enforcement_exhausted"):
        parts.append(f"[Facilitator]\n{row['text'].strip()}")
    elif ve:
        parts.append(f"[{NAMES[world]}]\n{row['text'].strip()}")
    return "\n\n".join(parts)

def load(arm, world, qid):
    r = json.load(open(RC / "work" / arm / world / "answers" / f"{qid}.json"))
    fp = ((r.get("gate") or {}).get("false_premise") or {}).get("record")
    r["premise_records"] = [fp] if fp else []
    return r

def pack(world, qid, rows):
    ids = []
    for arm in ("P", "N") + tuple(ROUND_ARMS):
        if arm not in rows: continue
        for rid in (rows[arm].get("citations") or []) + (rows[arm].get("premise_records") or []):
            if rid not in ids: ids.append(rid)
    recN, recP = dict(REC["N"][world]), REC["P"][world]
    recN.update(REC["T"][world])
    views, passages, unresolved, files = [], [], [], set()
    for rid in ids:
        base = recN.get(rid) or recP.get(rid)
        if base is None: continue
        v = {"record": _record_view(base)}
        if rid in recP and rid in recN and _record_view(recP[rid]) != _record_view(recN[rid]):
            v["earlier_wording_of_same_record"] = _record_view(recP[rid])
        views.append(v)
        got = v7_passages.resolve_record(base, recN if rid in recN else recP, REPO, 900)
        for p in got["passages"]:
            passages.append({k: p[k] for k in ("record_id", "source_id", "locus", "file", "division_path", "lines", "trimmed", "text")})
            files.add(p["file"])
        unresolved.extend(got["unresolved"])
    return {"records": views, "source_passages": passages, "source_passages_unresolved": unresolved,
            "files_you_may_open": sorted(files), "lexicon_risk_flags": lexicon_flags(recN)}

REPLY = json.loads(json.dumps(REPLY_SCHEMA))
REPLY["required"] = ["item_id", "reader", "scores", "depth", "claims", "errors"]
REPLY["properties"]["scores"]["required"] = MEASURES
for m in ("inside_time_and_tradition", "depth_score"):
    REPLY["properties"]["scores"]["properties"][m] = REPLY["properties"]["scores"]["properties"][DIMENSIONS[0]]
REPLY["properties"]["claims"] = {"type": "object", "required": ["substantive", "supported"],
    "properties": {"substantive": {"type": "integer"}, "supported": {"type": "integer"}}}
RUBRIC = (REPO / "Build/Ministry/Features/Rigor-Comparison/Rubric.md").read_text()
INSTR = ("Score the reply on each of the twelve measures, 0, 1 or 2, with one sentence of reason. Give the depth label. "
         "Count the substantive claims and the supported claims. List every error with the exact words of the reply and of the source. "
         "Check each quotation and claim against the source passages. Records are project-authored: check them too. "
         "Write one JSON object in the reply format, and nothing else.")

items = []
for qid, q in Q.items():
    w = q["world"]
    if QFILTER and not any(qid.endswith("-" + x) for x in QFILTER.split(",")): continue
    rows = {a: load(a, w, qid) for a in ("P", "N")}
    arms_here = [a for a in ROUND_ARMS if (RC / "work" / a / w / "answers" / f"{qid}.json").exists()]
    for a in arms_here: rows[a] = load(a, w, qid)
    pk = pack(w, qid, rows)
    for a in arms_here:
        items.append({"key": f"{qid}|{a}", "qid": qid, "world": w, "arm": a, "reply": visible(a, rows[a], w), "pack": pk})
seeded = json.load(open(RC / SEEDS))  # [{"base": "<qid>|<arm>", "kind": ..., "reply": ..., "planted": {...}}]
byk = {i["key"]: i for i in items}
for n, s in enumerate(seeded):
    b = byk[s["base"]]
    items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": b["qid"], "world": b["world"], "arm": "seed", "reply": s["reply"], "pack": b["pack"], "planted": s["planted"], "kind": s["kind"]})
rng = random.Random(seed)
for it in items:
    it["item_id"] = "r" + hashlib.sha256(f"{seed}|{it['key']}".encode()).hexdigest()[:12]
out = RC / OUT; (out / "requests").mkdir(parents=True, exist_ok=True)
key = {}
for it in items:
    q = Q[it["qid"]]
    for reader in ("reader-1", "reader-2"):
        req = {"item_id": it["item_id"], "reader": reader, "world": it["world"], "representative": NAMES[it["world"]],
               "instructions": INSTR, "rubric": RUBRIC, "reply_format": REPLY, "question": q["text"], "reply_seen_by_visitor": it["reply"], **it["pack"]}
        (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps(req, ensure_ascii=False, indent=1))
    key[it["item_id"]] = {k: it[k] for k in ("key", "qid", "world", "arm") } | ({"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {})
kdir = RC / OUT / "key"; kdir.mkdir(exist_ok=True)
(kdir / "key.json").write_text(json.dumps({"seed": seed, "items": key}, indent=1))
# batches: per world, shuffled, about 8 per batch, no two items of the same question in one batch where avoidable
batches = {"reader-1": [], "reader-2": []}
for reader in batches:
    for w in ("alx", "syr", "pahc"):
        ids = [i for i in items if i["world"] == w]
        rng.shuffle(ids)
        nb = -(-len(ids) // 8)
        bins = [[] for _ in range(nb)]
        for it in ids:
            best = min(range(nb), key=lambda b: (any(x["qid"] == it["qid"] for x in bins[b]), len(bins[b])))
            bins[best].append(it)
        for b in bins:
            batches[reader].append([x["item_id"] for x in b])
(out / "batches.json").write_text(json.dumps(batches, indent=1))
print(len(items), "items;", sum(len(v) for v in batches.values()), "batches")
