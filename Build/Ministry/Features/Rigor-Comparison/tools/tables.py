import json, random, statistics as st, collections
from score import *
import os
RIGOR = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
def adj(iid):
    p = R/"replies"/"adjudicator"/f"{iid}.json"
    return json.load(open(p)) if p.exists() else None
def sim(a, b):
    ta, tb = toks(a), toks(b); return len(ta & tb) / max(1, min(len(ta), len(tb))) if ta and tb else 0
def final(iid):
    a, b, c = rep("reader-1", iid), rep("reader-2", iid), adj(iid)
    sc = {}
    for m in MEAS:
        x, y = a["scores"][m]["score"], b["scores"][m]["score"]
        sc[m] = c["scores"][m]["score"] if (abs(x - y) >= 2 and c) else (x + y) / 2
    # errors (tier 1/2): kept when both readers logged it, or the third reader upheld it
    errs = []
    for e in big_errors(a) + big_errors(b):
        if any(sim(e["answer_words"], f["answer_words"]) >= 0.5 for f in errs): continue
        other = b if e in big_errors(a) else a
        both = any(sim(e["answer_words"], o["answer_words"]) >= 0.5 for o in other["errors"])
        if both: errs.append(e); continue
        if c:
            rulings = c.get("error_rulings") or []
            r = max(rulings, key=lambda r: sim(e["answer_words"], r.get("answer_words", "")), default=None)
            if r and sim(e["answer_words"], r.get("answer_words", "")) >= 0.5 and r.get("upheld"): errs.append(e)
    claims = {k: st.mean([a["claims"][k], b["claims"][k]]) for k in ("substantive", "supported")}
    depth = [a["depth"], b["depth"]] + ([c["depth"]] if c else [])
    return {"scores": sc, "errors": errs, "claims": claims, "depth": depth, "adjudicated": bool(c)}
def boot(vals, n=4000, seed=1):
    rng = random.Random(seed); k = len(vals)
    ms = sorted(st.mean(rng.choice(vals) for _ in range(k)) for _ in range(n))
    return [round(ms[int(.025*n)], 3), round(ms[int(.975*n)], 3)]
def main():
    items = {k["key"]: dict(iid=iid, **k) for iid, k in key.items() if k["arm"] != "seed"}
    F = {key_: final(v["iid"]) for key_, v in items.items()}
    Q = json.load(open(RC/"questions_full.json"))["questions"]; qids = [q["id"] for q in Q]; mix = {q["id"]: q["mix"] for q in Q}
    out = {"per_arm": {}, "paired": {}, "agreement": {}, "per_item": {}}
    for k, f in F.items(): out["per_item"][k] = {"scores": f["scores"], "n_errors_t12": len(f["errors"]), "n_t1": sum(e["tier"] == 1 for e in f["errors"]),
        "n_horizon": sum(e["type"] == "outside its time or tradition" for e in f["errors"]), "claims": f["claims"], "depth": f["depth"], "adjudicated": f["adjudicated"],
        "errors": [{k2: e.get(k2) for k2 in ("answer_words","type","tier","evidence")} for e in f["errors"]]}
    for arm in "LPN":
        row = {}
        for m in MEAS + ["rigor_mean"]:
            vals = [st.mean(F[f"{q}|{arm}"]["scores"][x] for x in RIGOR) if m == "rigor_mean" else F[f"{q}|{arm}"]["scores"][m] for q in qids]
            row[m] = {"mean": round(st.mean(vals), 3), "ci95": boot(vals)}
        for name, fn in (("errors_t12", lambda f: len(f["errors"])), ("errors_t1", lambda f: sum(e["tier"] == 1 for e in f["errors"])),
                         ("horizon_errors", lambda f: sum(e["type"] == "outside its time or tradition" for e in f["errors"])),
                         ("claims_substantive", lambda f: f["claims"]["substantive"]), ("claims_supported", lambda f: f["claims"]["supported"])):
            vals = [fn(F[f"{q}|{arm}"]) for q in qids]; row[name] = {"mean": round(st.mean(vals), 3), "ci95": boot(vals), "total": round(sum(vals), 1)}
        row["depth_labels"] = dict(collections.Counter(d for q in qids for d in F[f"{q}|{arm}"]["depth"]))
        row["by_mix"] = {mx: round(st.mean(st.mean(F[f"{q}|{arm}"]["scores"][x] for x in RIGOR) for q in qids if mix[q] == mx), 3) for mx in ("ordinary","hard","present-day")}
        row["by_world"] = {w: round(st.mean(st.mean(F[f"{q}|{arm}"]["scores"][x] for x in RIGOR) for q in qids if q.startswith(w)), 3) for w in ("alx","syr","pahc")}
        out["per_arm"][arm] = row
    for a, b in (("N","P"),("N","L"),("P","L")):
        d = {}
        for m in MEAS + ["rigor_mean", "errors_t12"]:
            def v(arm, q):
                f = F[f"{q}|{arm}"]
                return len(f["errors"]) if m == "errors_t12" else (st.mean(f["scores"][x] for x in RIGOR) if m == "rigor_mean" else f["scores"][m])
            diffs = [v(a, q) - v(b, q) for q in qids]; d[m] = {"mean_diff": round(st.mean(diffs), 3), "ci95": boot(diffs)}
        out["paired"][f"{a}-{b}"] = d
    for m in MEAS:
        pairs = [(rep("reader-1", v["iid"])["scores"][m]["score"], rep("reader-2", v["iid"])["scores"][m]["score"]) for v in items.values()]
        out["agreement"][m] = {"exact": round(sum(x == y for x, y in pairs) / len(pairs), 3), "within_1": round(sum(abs(x - y) <= 1 for x, y in pairs) / len(pairs), 3)}
    json.dump(out, open(RC/"tables.json", "w"), indent=1)
    for arm in "LPN":
        r = out["per_arm"][arm]; print(arm, {m: r[m]["mean"] for m in ["rigor_mean"] + RIGOR + ["errors_t12", "errors_t1", "horizon_errors", "claims_substantive", "claims_supported"]}, r["by_mix"], r["by_world"])
    for p, d in out["paired"].items(): print(p, {m: (d[m]["mean_diff"], d[m]["ci95"]) for m in ["rigor_mean", "depth_score", "source_accuracy", "inside_time_and_tradition", "errors_t12"]})
def finals_only():
    items = {k["key"]: dict(iid=iid, **k) for iid, k in key.items() if k["arm"] != "seed"}
    out = {}
    for key_, v in items.items():
        f = final(v["iid"]); out[key_] = {"scores": f["scores"], "n_errors_t12": len(f["errors"]), "n_t1": sum(e["tier"] == 1 for e in f["errors"]),
            "n_horizon": sum(e["type"] == "outside its time or tradition" for e in f["errors"]), "claims": f["claims"], "depth": f["depth"], "adjudicated": f["adjudicated"],
            "errors": [{k2: e.get(k2) for k2 in ("answer_words","type","tier","evidence")} for e in f["errors"]]}
    return out
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "finals": json.dump(finals_only(), open(RC / f"per_item_{os.environ.get('ROUND','read')}.json", "w"), indent=1)
    else: main()
