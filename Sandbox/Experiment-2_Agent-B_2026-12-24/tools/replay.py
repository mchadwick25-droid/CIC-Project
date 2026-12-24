"""Runs every arm on the 20 December questions, on held-out wordings, and with a wrong sub-question named.
Writes results/{offers,heldout,misroute}.json. No model call. Usage: replay.py"""
import json
import statistics
import time

import yaml

import common

world = common.World()
rows = common.december()
offers, same = {}, 0
for q in rows:
    entry = {"question": q["text"], "sub_question": q["subquestion"], "gained_record": q["gained_record"],
             "saved_after_offer": q["saved_offer"], "arms": {}}
    for arm in common.ARMS:
        started = time.perf_counter()
        result, block = common.run_arm(world, arm, message=q["text"], asks=q["asks"], reader_kind=q["reader_kind"], sub_question=q["subquestion"])
        entry["arms"][arm] = {
            "offered": [c["id"] for c in result["candidates"]],
            "keyword_filled": [c["id"] for c in result["candidates"] if c.get("retrieval_fill")],
            "cells": [m["cell"] for m in result["cells"]], "capped": result.get("capped", []),
            "thin_ground": len(result["thin_ground"]), "block_chars": len(block), "ms": round(1000 * (time.perf_counter() - started), 1),
        }
    entry["baseline_equals_december"] = entry["arms"]["A0_baseline"]["offered"] == q["saved_offer"]
    same += entry["baseline_equals_december"]
    offers[q["id"]] = entry
(common.HERE / "results/offers.json").write_text(json.dumps(offers, indent=1, ensure_ascii=False))
print(f"baseline offer equals December's saved offer on {same} of {len(rows)}")
for arm in common.ARMS:
    a = [o["arms"][arm] for o in offers.values()]
    print(f"{arm:28} records {statistics.mean(len(x['offered']) for x in a):5.1f} (max {max(len(x['offered']) for x in a)})  "
          f"block chars {statistics.mean(x['block_chars'] for x in a):7.0f} (max {max(x['block_chars'] for x in a)})  "
          f"keyword-filled {sum(len(x['keyword_filled']) for x in a):3}  ms {statistics.mean(x['ms'] for x in a):.1f}")

# Held-out wordings: every other repository wording of the 19 sub-questions. No saved reader output exists for these, so
# asks and kind are left empty in every arm. The target is the record the blind gate passed for that sub-question.
target = {r["sub_question"]: r["record"] for r in common.additions() if r["from"] == "passage-finding"}
wording = {}
for path in sorted(common.REPOSITORY.glob("0[1-6]*.yaml")):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for key in ("questions", "additions"):
        for w in data.get(key) or []:
            wording[w["id"]] = w.get("t")
tested = {q["text"] for q in rows}
heldout = []
for s in yaml.safe_load((common.REPOSITORY / "07-subquestions.yaml").read_text(encoding="utf-8"))["subquestions"]:
    if s["id"] not in target:
        continue
    for wid in s["ids"]:
        if not wording.get(wid) or wording[wid] in tested:
            continue
        hit = {}
        for arm in ("A0_baseline", "B_proposed", "H_hint_match_no_reader"):
            result, _ = common.run_arm(world, arm, message=wording[wid], sub_question=s["id"])
            hit[arm] = target[s["id"]] in [c["id"] for c in result["candidates"]]
        heldout.append({"id": wid, "sub_question": s["id"], "text": wording[wid], "target": target[s["id"]], "offered": hit})
(common.HERE / "results/heldout.json").write_text(json.dumps(heldout, indent=1, ensure_ascii=False))
print("held-out wordings", len(heldout), {a: sum(h["offered"][a] for h in heldout) for a in heldout[0]["offered"]})

# Misrouting: the reader names a neighbouring sub-question of the same cluster that holds records.
wrong = []
for q in rows:
    for sid in world.sidecar["subquestions"]:
        if sid == q["subquestion"] or sid.split(".")[0] != q["subquestion"].split(".")[0] or sid not in world.coverage["proposed"]:
            continue
        result, block = common.run_arm(world, "B_proposed", message=q["text"], asks=q["asks"], reader_kind=q["reader_kind"], sub_question=sid)
        wrong.append({"id": q["id"], "named": sid, "offered": [c["id"] for c in result["candidates"]], "block_chars": len(block)})
(common.HERE / "results/misroute.json").write_text(json.dumps(wrong, indent=1))
print("misrouted runs", len(wrong))
