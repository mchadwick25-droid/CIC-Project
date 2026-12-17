"""Blind reading export for the lpc before-and-after answer test, after Rigor-Comparison/tools/export.py.

Items are both arms' answers plus the seeded copies. Each question has one evidence pack, the same for both arms: the
records either arm's answer cites (from either arm's records) and their source passages. Item ids are shuffled from a
seed fixed before the shuffle; the key is written apart from the requests. Batches mix arms and hold no two items of
one question where that can be avoided.

usage: export.py <seed> <records_before.json> <records_after.json>
"""
import hashlib
import json
import random
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(REPO))
from engine.m3 import v7_passages  # noqa: E402
from engine.m3.v7_read import DIMENSIONS, REPLY_SCHEMA, _record_view, lexicon_flags  # noqa: E402

HERE = Path(__file__).resolve().parents[1] / "lpc"
seed = int(sys.argv[1])
REC = {"B": json.load(open(sys.argv[2])), "A": json.load(open(sys.argv[3]))}
ARMS = {"B": "before", "A": "after"}
NAME = "Datus"
QUESTIONS = {q["id"]: q for q in json.load(open(HERE / "questions.json"))["questions"]}
MEASURES = list(DIMENSIONS) + ["inside_time_and_tradition", "depth_score"]


def answer(arm, qid):
    return json.load(open(HERE / "answers" / ARMS[arm] / f"{qid}.json"))


def visible(row):
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in row.get("facilitator_events") or [] if e.get("text")]
    ve = row.get("voice_event") or {}
    if ve.get("r27_enforcement_exhausted"):
        parts.append(f"[Facilitator]\n{row['text'].strip()}")
    elif ve:
        parts.append(f"[{NAME}]\n{row['text'].strip()}")
    return "\n\n".join(parts)


def pack(rows):
    ids = []
    for arm in ("B", "A"):
        for rid in rows[arm].get("citations") or []:
            if rid not in ids:
                ids.append(rid)
    views, passages, unresolved, files = [], [], [], set()
    for rid in ids:
        records = REC["A"] if rid in REC["A"] else REC["B"]
        base = records.get(rid)
        if base is None:
            continue
        views.append({"record": _record_view(base)})
        got = v7_passages.resolve_record(base, records, REPO, 900)
        for p in got["passages"]:
            passages.append({k: p[k] for k in ("record_id", "source_id", "locus", "file", "division_path", "lines", "trimmed", "text")})
            files.add(p["file"])
        unresolved.extend(got["unresolved"])
    return {"records": views, "source_passages": passages, "source_passages_unresolved": unresolved,
            "files_you_may_open": sorted(files), "lexicon_risk_flags": lexicon_flags(REC["A"])}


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
for qid in QUESTIONS:
    rows = {a: answer(a, qid) for a in ARMS}
    pk = pack(rows)
    for a in ARMS:
        items.append({"key": f"{qid}|{a}", "qid": qid, "arm": a, "reply": visible(rows[a]), "pack": pk})
by_key = {i["key"]: i for i in items}
for n, s in enumerate(json.load(open(HERE / "seeded.json"))):
    b = by_key[s["base"]]
    items.append({"key": f"SEED{n:02d}|{s['base']}", "qid": b["qid"], "arm": "seed", "reply": s["reply"], "pack": b["pack"],
                  "planted": s["planted"], "kind": s["kind"]})
rng = random.Random(seed)
for it in items:
    it["item_id"] = "r" + hashlib.sha256(f"{seed}|{it['key']}".encode()).hexdigest()[:12]
out = HERE / "read"
(out / "requests").mkdir(parents=True, exist_ok=True)
key = {}
for it in items:
    q = QUESTIONS[it["qid"]]
    for reader in ("reader-1", "reader-2"):
        req = {"item_id": it["item_id"], "reader": reader, "world": "lpc", "representative": NAME, "instructions": INSTR,
               "rubric": RUBRIC, "reply_format": REPLY, "question": q["text"], "reply_seen_by_visitor": it["reply"], **it["pack"]}
        (out / "requests" / f"{it['item_id']}.{reader}.json").write_text(json.dumps(req, ensure_ascii=False, indent=1))
    key[it["item_id"]] = {k: it[k] for k in ("key", "qid", "arm")} | (
        {"planted": it["planted"], "kind": it["kind"]} if it["arm"] == "seed" else {})
kdir = HERE / "key"
kdir.mkdir(exist_ok=True)
(kdir / "key.json").write_text(json.dumps({"seed": seed, "items": key}, indent=1))
batches = {}
for reader in ("reader-1", "reader-2"):
    ids = list(items)
    rng.shuffle(ids)
    nb = -(-len(ids) // 9)
    bins = [[] for _ in range(nb)]
    for it in ids:
        best = min(range(nb), key=lambda b: (any(x["qid"] == it["qid"] for x in bins[b]), len(bins[b])))
        bins[best].append(it)
    batches[reader] = [[x["item_id"] for x in b] for b in bins]
(out / "batches.json").write_text(json.dumps(batches, indent=1))
print(len(items), "items;", sum(len(v) for v in batches.values()), "batches")
