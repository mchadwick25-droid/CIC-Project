"""V against B: per world and pooled, paired by question, with 95% bootstrap ranges, and the decision rule filed in Plan.md.
usage: ROUND=<dir> compare_vs.py <questions file> <worlds,comma>"""
import json, os, sys, statistics as st, random
sys.argv, args = sys.argv[:1], sys.argv[1:]
import tables
from tables import final, key, RC, R
RIG = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
MEAS = RIG + ["answers_the_question","fidelity_to_the_world","world_embodiment","natural_and_engaging","conversational_quality","general_user_accessibility"]
QF, WORLDS = args[0], args[1].split(",")
F = {}
for iid, k in key.items():
    if k["arm"] == "seed": continue
    f = final(iid); F[k["key"]] = {"scores": f["scores"], "t1": sum(e["tier"] == 1 for e in f["errors"]), "t12": len(f["errors"]),
        "horizon": sum(e["type"] == "outside its time or tradition" for e in f["errors"]), "sub": f["claims"]["substantive"], "sup": f["claims"]["supported"],
        "errors": [{x: e.get(x) for x in ("answer_words","type","tier")} for e in f["errors"]], "adjudicated": f["adjudicated"]}
def v(q, a, m):
    f = F[f"{q}|{a}"]
    if m == "rigor": return st.mean(f["scores"][x] for x in RIG)
    if m == "time_embodiment": return (f["scores"]["inside_time_and_tradition"] + f["scores"]["world_embodiment"]) / 2
    if m in ("t1", "t12", "horizon"): return f[m]
    return f["scores"][m]
def boot(d, n=4000):
    r = random.Random(3); ms = sorted(st.mean(r.choice(d) for _ in d) for _ in range(n)); return [round(ms[int(.025*n)], 2), round(ms[int(.975*n)], 2)]
Q = [q for q in json.load(open(RC / QF))["questions"] if q["world"] in WORLDS]
MM = ["rigor", "time_embodiment"] + MEAS + ["t1", "t12", "horizon"]
def block(qs):
    o = {"n": len(qs), "B": {}, "V": {}, "V-B": {}}
    for m in MM:
        o["B"][m] = round(st.mean(v(q, "B", m) for q in qs), 3); o["V"][m] = round(st.mean(v(q, "V", m) for q in qs), 3)
        d = [v(q, "V", m) - v(q, "B", m) for q in qs]; o["V-B"][m] = [round(st.mean(d), 3), boot(d)]
    for a in "BV":
        o[a]["supported_share"] = round(sum(F[f"{q}|{a}"]["sup"] for q in qs) / max(1e-9, sum(F[f"{q}|{a}"]["sub"] for q in qs)), 3)
        o[a]["t1_total"] = sum(F[f"{q}|{a}"]["t1"] for q in qs); o[a]["horizon_total"] = sum(F[f"{q}|{a}"]["horizon"] for q in qs)
    g = o["V-B"]
    o["rule"] = {"gain (time+embodiment >= +0.10)": g["time_embodiment"][0] >= 0.10,
                 "tier 1 not higher (V-B <= 0)": g["t1"][0] <= 0,
                 "source accuracy: >= -0.10 and low end > -0.30": g["source_accuracy"][0] >= -0.10 and g["source_accuracy"][1][0] > -0.30,
                 "rigor: >= -0.10 and low end > -0.30": g["rigor"][0] >= -0.10 and g["rigor"][1][0] > -0.30}
    o["passes"] = all(o["rule"].values())
    return o
out = {"per_world": {w: block([q["id"] for q in Q if q["world"] == w]) for w in WORLDS}, "pooled": block([q["id"] for q in Q])}
for mix in ("ordinary", "hard", "present-day"):
    qs = [q["id"] for q in Q if q["mix"] == mix]
    if qs: out[f"pooled_{mix}"] = block(qs)
json.dump(out, open(R / "compare_vs.json", "w"), indent=1); json.dump(F, open(R / "per_item_final.json", "w"), indent=1)
for k, b in [(w, out["per_world"][w]) for w in WORLDS] + [("pooled", out["pooled"])]:
    print(f"== {k} n={b['n']} passes={b['passes']}")
    for m in ("time_embodiment", "inside_time_and_tradition", "world_embodiment", "t1", "source_accuracy", "rigor", "contextual_integrity", "depth_score", "answers_the_question", "horizon"):
        print(f"   {m}: B {b['B'][m]} V {b['V'][m]} diff {b['V-B'][m]}")
    print("   supported share B", b["B"]["supported_share"], "V", b["V"]["supported_share"], "| t1 totals", b["B"]["t1_total"], b["V"]["t1_total"], "| rule", b["rule"])
