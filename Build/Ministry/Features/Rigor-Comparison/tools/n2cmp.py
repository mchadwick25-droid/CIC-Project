import json, random, statistics as st
C = json.load(open("per_item_combined.json")); N2 = json.load(open("per_item_read3.json"))
for k, v in N2.items(): C[k.replace("|N2", "|N2")] = v
RIG = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
M = RIG + ["answers_the_question","world_embodiment","conversational_quality"]
qs = sorted({k.split("|")[0] for k in N2})
A = json.load(open("attrib_inputs.json")); routed = [q for q in qs if A[q]["routing"][1] == "present_day_turn"]
def v(q, a, m): f = C[f"{q}|{a}"]; return st.mean(f["scores"][x] for x in RIG) if m == "rigor" else (f["n_errors_t12"] if m == "errors" else f["scores"][m])
def boot(d):
    r = random.Random(2); ms = sorted(st.mean(r.choice(d) for _ in d) for _ in range(4000)); return [round(ms[100],2), round(ms[3899],2)]
out = {}
for name, sub in (("all 15 present-day", qs), ("8 rerouted in N", routed)):
    out[name] = {"means": {a: {m: round(st.mean(v(q,a,m) for q in sub),3) for m in ["rigor"]+M+["errors"]} for a in ("L","P","N","N2")},
                 "N2-N": {m: (round(st.mean(d:=[v(q,"N2",m)-v(q,"N",m) for q in sub]),3), boot(d)) for m in ["rigor"]+M+["errors"]},
                 "N2-P": {m: (round(st.mean(d:=[v(q,"N2",m)-v(q,"P",m) for q in sub]),3), boot(d)) for m in ["rigor","source_accuracy","answers_the_question","honest_uncertainty","inside_time_and_tradition"]},
                 "N2-L": {m: (round(st.mean(d:=[v(q,"N2",m)-v(q,"L",m) for q in sub]),3), boot(d)) for m in ["rigor","source_accuracy","answers_the_question","honest_uncertainty","inside_time_and_tradition"]}}
out["per_question"] = {q: {a: {"ans": v(q,a,"answers_the_question"), "acc": v(q,a,"source_accuracy"), "hon": v(q,a,"honest_uncertainty"), "time": v(q,a,"inside_time_and_tradition")} for a in ("P","N","N2","L")} for q in routed}
json.dump(out, open("n2_compare.json","w"), indent=1)
for k in ("all 15 present-day","8 rerouted in N"):
    print("==",k); print({a: out[k]["means"][a]["rigor"] for a in out[k]["means"]})
    for c in ("N2-N","N2-P","N2-L"): print(c, out[k][c])
print(json.dumps(out["per_question"]))
