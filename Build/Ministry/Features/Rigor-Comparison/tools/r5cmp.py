import json, random, statistics as st
RIG = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
M = RIG + ["answers_the_question","world_embodiment","conversational_quality","natural_and_engaging","fidelity_to_the_world","general_user_accessibility"]
C = {}
for l in open("/home/user/CIC-Project/Build/Ministry/Features/Rigor-Comparison/Reads/answers.jsonl"):
    r = json.loads(l); C[f"{r['question_id']}|{r['arm']}"] = r["final"]
for k, v in json.load(open("per_item_round5.json")).items(): C[k] = v
Q = json.load(open("questions_full.json"))["questions"]; mix = {q["id"]: q["mix"] for q in Q}
pres = [q for q in mix if mix[q] == "present-day"]; other = [q for q in mix if mix[q] != "present-day"]; allq = sorted(mix)
A = json.load(open("/home/user/CIC-Project/Build/Ministry/Features/Rigor-Comparison/Reads/attrib_inputs.json"))
routed = [q for q in pres if A[q]["routing"][1] == "present_day_turn"]
def v(q, a, m):
    if a == "N4": return (v(q, "N4a", m) + v(q, "N4b", m)) / 2
    f = C[f"{q}|{a}"]
    if m == "rigor": return st.mean(f["scores"][x] for x in RIG)
    if m == "errors": return f["n_errors_t12"]
    if m == "t1": return f["n_t1"]
    if m == "horizon": return f["n_horizon"]
    if m == "claims_sub": return f["claims"]["substantive"]
    if m == "claims_sup": return f["claims"]["supported"]
    return f["scores"][m]
def boot(d, n=4000):
    r = random.Random(3); ms = sorted(st.mean(r.choice(d) for _ in d) for _ in range(n)); return [round(ms[int(.025*n)],2), round(ms[int(.975*n)],2)]
MM = ["rigor"] + M + ["errors","t1","horizon"]
def table(arms, sub, diffs):
    o = {"n": len(sub), "means": {a: {m: round(st.mean(v(q,a,m) for q in sub),3) for m in MM} for a in arms},
         "ci95": {a: {m: boot([v(q,a,m) for q in sub]) for m in MM} for a in arms},
         "totals": {a: {m: round(sum(v(q,a,m) for q in sub),1) for m in ("horizon","errors","t1","claims_sub","claims_sup")} for a in arms}}
    for a, b in diffs:
        o[f"{a}-{b}"] = {m: (round(st.mean(d := [v(q,a,m)-v(q,b,m) for q in sub]),3), boot(d)) for m in MM}
    for a in arms:
        o["totals"][a]["supported_share"] = round(o["totals"][a]["claims_sup"] / max(1e-9, o["totals"][a]["claims_sub"]), 3)
    return o
out = {}
out["present_all15"] = table(["L","P","N","N2","N3","N4a","N4b","N4"], pres, [("N4","N3"),("N4","N2"),("N4","N"),("N4","P"),("N4","L"),("N4a","N4b")])
out["present_routed8"] = table(["L","P","N","N2","N3","N4a","N4b","N4"], routed, [("N4","N3"),("N4","N2"),("N4","N"),("N4","P"),("N4","L"),("N4a","N4b")])
out["other45"] = table(["L","P","N","NR","NL"], other, [("NR","N"),("NR","P"),("N","P"),("NL","N"),("NL","NR"),("NL","L")])
pahc_other = [q for q in other if q.startswith("pahc")]
out["pahc_other15"] = table(["P","N","NR"], pahc_other, [("NR","N"),("NR","P"),("N","P")])
out["all60_NL"] = table(["L","P","N","NL"], allq, [("NL","N"),("NL","L"),("NL","P")])
out["routed"] = routed
json.dump(out, open("r5_compare.json","w"), indent=1)
for k in ("present_all15","present_routed8","other45","pahc_other15","all60_NL"):
    print("==", k, out[k]["n"])
    for a, mm in out[k]["means"].items(): print(" ", a, {m: mm[m] for m in ("rigor","source_accuracy","depth_score","inside_time_and_tradition","world_embodiment","answers_the_question","errors","t1")})
    for c in [x for x in out[k] if "-" in x and x not in ("ci95",)]:
        print("  ", c, {m: out[k][c][m] for m in ("rigor","source_accuracy","depth_score","inside_time_and_tradition","world_embodiment","answers_the_question","contextual_integrity","interpretive_fidelity","t1")})
out["present_NL_vs_N4"] = table(["N4","NL"], pres, [("NL","N4")])
json.dump(out, open("r5_compare.json","w"), indent=1)
