"""Scoring for the DeepSeek trial's blind reads, after Rigor-Comparison's score.py and tables.py:
catch gate on seeded errors, third-reader export where the readers split, final scores, and per-arm tables
with paired 95% bootstrap ranges; plus the mechanical NorthStar check and the per-turn cost table.
usage: score.py <work> gate | adj | tables"""
import json, random, re, statistics as st, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO))

WORK, CMD = Path(sys.argv[1]).resolve(), sys.argv[2]
R = WORK / "read"
key = json.loads((R / "key.json").read_text())["items"]
MEAS = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "answers_the_question", "fidelity_to_the_world",
        "natural_and_engaging", "honest_uncertainty", "world_embodiment", "conversational_quality", "general_user_accessibility",
        "inside_time_and_tradition", "depth_score", "readability_northstar", "no_ai_tells"]
RIGOR = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "honest_uncertainty", "inside_time_and_tradition", "depth_score"]
ARMS = ("sonnet", "deepseek", "ergo")
REFERENCE = "sonnet45_oct"


def rep(reader, iid):
    p = R / "replies" / reader / f"{iid}.json"
    return json.loads(p.read_text()) if p.exists() else None


def toks(s): return {t for t in re.findall(r"\w+", (s or "").lower()) if len(t) > 2}
def sim(a, b):
    ta, tb = toks(a), toks(b)
    return len(ta & tb) / max(1, min(len(ta), len(tb))) if ta and tb else 0
def big(r): return [e for e in r["errors"] if e.get("tier") in (1, 2)]


def caught(r, planted):
    return any(sim(e.get("answer_words"), planted["answer_words"]) >= 0.5 for e in big(r))


def gate():
    out = {}
    for reader in ("reader-1", "reader-2"):
        res = [{"item": iid, "kind": k["kind"], "caught": bool((r := rep(reader, iid)) and caught(r, k["planted"]))}
               for iid, k in key.items() if k["arm"] == "seed"]
        out[reader] = {"caught": sum(x["caught"] for x in res), "of": len(res), "missed": [x for x in res if not x["caught"]]}
    return out


def needs_third(a, b):
    if any(abs(a["scores"][m]["score"] - b["scores"][m]["score"]) >= 2 for m in MEAS):
        return True
    def matched(e, other): return any(sim(e["answer_words"], o["answer_words"]) >= 0.5 for o in other["errors"])
    return any(not matched(e, b) for e in big(a)) or any(not matched(e, a) for e in big(b))


def adj_export():
    out = R / "adj" / "requests"
    out.mkdir(parents=True, exist_ok=True)
    (R / "replies" / "adjudicator").mkdir(parents=True, exist_ok=True)
    ids = [iid for iid, k in key.items() if k["arm"] != "seed" and needs_third(rep("reader-1", iid), rep("reader-2", iid))]
    lines = []
    for iid in sorted(ids):
        req = json.loads((R / "requests" / f"{iid}.reader-1.json").read_text())
        req["reader"] = "adjudicator"
        common = json.loads(Path(req.pop("common_file")).read_text())
        req["rubric"] = common["rubric"]
        req.update(json.loads(Path(req.pop("evidence_pack_file")).read_text()))
        fmt = json.loads(json.dumps(common["reply_format"]))
        fmt["required"] = fmt["required"] + ["error_rulings"]
        fmt["properties"]["error_rulings"] = {"type": "array", "items": {"type": "object", "required": ["answer_words", "upheld", "reason"],
            "properties": {"answer_words": {"type": "string"}, "upheld": {"type": "boolean"}, "reason": {"type": "string"}}}}
        req["reply_format"] = fmt
        req["instructions"] = ("You are the third reader. Two readers scored this reply; their replies are below as first_reading and second_reading. "
            "Judge the reply yourself against the sources, as the rubric directs, and score all fourteen measures with a reason; your score counts where the two readers differ by two points. "
            "List the errors you find yourself. Then, under error_rulings, rule on every tier 1 or tier 2 error that either reader logged: copy its answer_words exactly, say whether it is upheld, and give one sentence of reason. "
            "Write one JSON object in the reply format, and nothing else.")
        req["first_reading"], req["second_reading"] = rep("reader-1", iid), rep("reader-2", iid)
        for r in (req["first_reading"], req["second_reading"]):
            r.pop("reader", None); r.pop("item_id", None)
        p = out / f"{iid}.adjudicator.json"
        p.write_text(json.dumps(req, ensure_ascii=False, indent=1))
        lines.append(f"- request: {p}\n  reply:   {R / 'replies' / 'adjudicator' / (iid + '.json')}")
    for n in range(0, len(lines), 6):
        (R / "adj" / f"list-{n // 6:02d}.txt").write_text("\n".join(lines[n:n + 6]) + "\n")
    return len(ids)


def final(iid):
    a, b = rep("reader-1", iid), rep("reader-2", iid)
    p = R / "replies" / "adjudicator" / f"{iid}.json"
    c = json.loads(p.read_text()) if p.exists() else None
    sc = {}
    for m in MEAS:
        x, y = a["scores"][m]["score"], b["scores"][m]["score"]
        sc[m] = c["scores"][m]["score"] if (abs(x - y) >= 2 and c) else (x + y) / 2
    errs = []
    for e in big(a) + big(b):
        if any(sim(e["answer_words"], f["answer_words"]) >= 0.5 for f in errs):
            continue
        other = b if e in big(a) else a
        if any(sim(e["answer_words"], o["answer_words"]) >= 0.5 for o in other["errors"]):
            errs.append(e); continue
        if c:
            r = max(c.get("error_rulings") or [], key=lambda r: sim(e["answer_words"], r.get("answer_words", "")), default=None)
            if r and sim(e["answer_words"], r.get("answer_words", "")) >= 0.5 and r.get("upheld"):
                errs.append(e)
    return {"scores": sc, "errors": errs, "claims": {k: st.mean([a["claims"][k], b["claims"][k]]) for k in ("substantive", "supported")},
            "depth": [a["depth"], b["depth"]] + ([c["depth"]] if c else []), "adjudicated": bool(c)}


def boot(vals, n=4000, seed=1):
    rng = random.Random(seed); k = len(vals)
    ms = sorted(st.mean(rng.choice(vals) for _ in range(k)) for _ in range(n))
    return [round(ms[int(.025 * n)], 3), round(ms[int(.975 * n)], 3)]


def val(f, m):
    if m == "rigor_mean": return st.mean(f["scores"][x] for x in RIGOR)
    if m == "errors_t1": return sum(1 for e in f["errors"] if e.get("tier") == 1)
    if m == "errors_t12": return len(f["errors"])
    if m == "horizon_errors": return sum(1 for e in f["errors"] if e.get("type") == "outside its time or tradition")
    return f["scores"][m]


def tables():
    from engine.m7.turn_readability import score_turn
    F = {k["key"]: final(iid) for iid, k in key.items() if k["arm"] != "seed"}
    qids = sorted({k.split("|")[0] for k in F})
    turns = {(r["id"], r["arm"]): r for r in map(json.loads, (WORK / "turns.jsonl").read_text().splitlines())}
    ms = ["rigor_mean"] + MEAS + ["errors_t1", "errors_t12", "horizon_errors"]
    out = {"per_arm": {}, "paired": {}, "mechanical": {}, "cost": {}}
    for arm in ARMS:
        out["per_arm"][arm] = {m: {"mean": round(st.mean(v := [val(F[f"{q}|{arm}"], m) for q in qids]), 3), "ci95": boot(v), "total": round(sum(v), 1)} for m in ms}
        sub = sum(F[f"{q}|{arm}"]["claims"]["substantive"] for q in qids)
        out["per_arm"][arm]["supported_share"] = round(sum(F[f"{q}|{arm}"]["claims"]["supported"] for q in qids) / sub, 3) if sub else None
        out["per_arm"][arm]["adjudicated"] = sum(F[f"{q}|{arm}"]["adjudicated"] for q in qids)
        voiced = [turns[(q, arm)] for q in qids if turns[(q, arm)].get("voice_event_kind") == "voice"]
        scores = [score_turn(t["text"]) for t in voiced]
        graded = [s for s in scores if s.scored]
        out["mechanical"][arm] = {"voiced_turns": len(voiced), "graded": len(graded), "northstar_pass": sum(s.passed for s in graded),
                                  "mean_fk": round(st.mean(s.fk for s in graded), 2) if graded else None,
                                  "mean_fre": round(st.mean(s.fre for s in graded), 1) if graded else None,
                                  "mean_words": round(st.mean(s.words for s in scores), 1) if scores else None}
        rows = [turns[(q, arm)] for q in qids]
        voice_calls = [c for r in rows for c in r["calls"] if c["kind"] == "voice" and not c.get("failed")]
        out["cost"][arm] = {
            "turns": len(rows), "voice_calls": len(voice_calls), "failed_voice_calls": sum(1 for r in rows for c in r["calls"] if c["kind"] == "voice" and c.get("failed")),
            "turns_with_redraft": sum(1 for r in rows if (r.get("voice_call_count") or 0) > 1), "r27_regenerated": sum(bool(r.get("r27_regenerated")) for r in rows),
            "set_aside": sum(bool(r.get("voice_set_aside")) for r in rows), "errors": sum(1 for r in rows if r.get("error")),
            "voice_dollars_total": round(sum(r["voice_dollars"] for r in rows), 4),
            "voice_dollars_per_turn": round(st.mean(r["voice_dollars"] for r in rows), 4),
            "voice_seconds_mean": round(st.mean(c["seconds"] for c in voice_calls), 2) if voice_calls else None,
            "tokens": {k: sum(c["usage"][k] for c in voice_calls) for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")},
            "stop_max_tokens": sum(1 for c in voice_calls if c.get("stop_reason") == "max_tokens"),
        }
    out["cost"]["gate_dollars_total"] = round(sum(r["gate_dollars"] for r in turns.values()), 4)
    ref_q = [q for q in qids if f"{q}|{REFERENCE}" in F]
    out["per_arm"][REFERENCE] = {m: {"mean": round(st.mean(v := [val(F[f"{q}|{REFERENCE}"], m) for q in ref_q]), 3), "ci95": boot(v), "n": len(ref_q)} for m in ms}
    for arm in ARMS:
        out["per_arm"][f"{arm}_on_reference_questions"] = {m: {"mean": round(st.mean(v := [val(F[f"{q}|{arm}"], m) for q in ref_q]), 3), "ci95": boot(v)} for m in ms}
    out["reference_questions"] = ref_q
    pairs = [(a, b, qids) for a, b in (("deepseek", "sonnet"), ("ergo", "sonnet"), ("deepseek", "ergo"))]
    pairs += [(a, REFERENCE, ref_q) for a in ARMS]
    for a, b, qs in pairs:
        out["paired"][f"{a}-{b}"] = {"n": len(qs)} | {m: {"mean_diff": round(st.mean(d := [val(F[f"{q}|{a}"], m) - val(F[f"{q}|{b}"], m) for q in qs]), 3), "ci95": boot(d)} for m in ms}
    (WORK / "tables.json").write_text(json.dumps(out, indent=1))
    (WORK / "per_item.json").write_text(json.dumps(F, indent=1))
    return out


if __name__ == "__main__":
    if CMD == "gate": print(json.dumps(gate(), indent=1))
    elif CMD == "adj": print(adj_export(), "items for the third reader")
    elif CMD == "tables":
        t = tables()
        for arm in ARMS:
            print(arm, {m: t["per_arm"][arm][m]["mean"] for m in ["rigor_mean"] + MEAS + ["errors_t1", "horizon_errors"]}, t["mechanical"][arm], t["cost"][arm])
        print(REFERENCE, {m: t["per_arm"][REFERENCE][m]["mean"] for m in ["rigor_mean"] + MEAS + ["errors_t1", "horizon_errors"]})
        for p, d in t["paired"].items():
            print(p, {m: (d[m]["mean_diff"], d[m]["ci95"]) for m in ["rigor_mean", "source_accuracy", "inside_time_and_tradition", "depth_score", "readability_northstar", "no_ai_tells", "errors_t1"]})
