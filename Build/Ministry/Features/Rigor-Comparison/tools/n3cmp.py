import json, random, statistics as st
C = json.load(open("per_item_combined.json")); N3 = json.load(open("per_item_round4.json"))
for k, v in N3.items(): C[k] = v
RIG = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
M = RIG + ["answers_the_question","world_embodiment","conversational_quality"]
qs = sorted({k.split("|")[0] for k in N3})
A = json.load(open("attrib_inputs.json")); routed = [q for q in qs if A[q]["routing"][1] == "present_day_turn"]
ARMS = ("L","P","N","N2","N3")
def v(q, a, m): f = C[f"{q}|{a}"]; return st.mean(f["scores"][x] for x in RIG) if m == "rigor" else (f["n_errors_t12"] if m == "errors" else f["scores"][m])
def boot(d):
    r = random.Random(2); ms = sorted(st.mean(r.choice(d) for _ in d) for _ in range(4000)); return [round(ms[100],2), round(ms[3899],2)]
out = {}
K = ["rigor","source_accuracy","answers_the_question","honest_uncertainty","inside_time_and_tradition"]
for name, sub in (("all 15 present-day", qs), ("8 rerouted in N", routed)):
    out[name] = {"means": {a: {m: round(st.mean(v(q,a,m) for q in sub),3) for m in ["rigor"]+M+["errors"]} for a in ARMS},
                 "ci95": {a: {m: boot([v(q,a,m) for q in sub]) for m in K} for a in ARMS}}
    for b in ("N2","N","P","L"):
        out[name][f"N3-{b}"] = {m: (round(st.mean(d:=[v(q,"N3",m)-v(q,b,m) for q in sub]),3), boot(d)) for m in (["rigor"]+M+["errors"] if b in ("N2","N") else K)}
out["per_question"] = {q: {a: {"ans": v(q,a,"answers_the_question"), "acc": v(q,a,"source_accuracy"), "hon": v(q,a,"honest_uncertainty"), "time": v(q,a,"inside_time_and_tradition"), "rigor": round(v(q,a,"rigor"),2)} for a in ARMS} for q in qs}
out["routed"] = routed
json.dump(out, open("n3_compare.json","w"), indent=1)
for k in ("all 15 present-day","8 rerouted in N"):
    print("==",k); 
    for a in ARMS: print(a, out[k]["means"][a])
    for c in ("N3-N2","N3-N","N3-P","N3-L"): print(c, out[k][c])
