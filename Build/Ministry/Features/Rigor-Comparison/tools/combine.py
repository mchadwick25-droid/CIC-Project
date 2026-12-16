import json, random, statistics as st, collections
RIG = ["source_accuracy","contextual_integrity","interpretive_fidelity","honest_uncertainty","inside_time_and_tradition","depth_score"]
MEAS = RIG[:5] + ["depth_score","answers_the_question","fidelity_to_the_world","world_embodiment","natural_and_engaging","conversational_quality","general_user_accessibility"]
A = json.load(open("per_item_read.json")); B = json.load(open("per_item_read2.json"))
F = {}
for k, v in A.items():
    q, a = k.split("|"); F[f"{q}|{'Lb' if a=='L' else a}"] = v
for k, v in B.items():
    q, a = k.split("|"); F[f"{q}|L"] = v
qids = sorted({k.split("|")[0] for k in F})
mix = {q["id"]: q["mix"] for q in json.load(open("questions_full.json"))["questions"]}
def boot(vals, n=4000):
    rng = random.Random(1); ms = sorted(st.mean(rng.choice(vals) for _ in vals) for _ in range(n)); return [round(ms[int(.025*n)],3), round(ms[int(.975*n)],3)]
def val(f, m):
    if m == "rigor_mean": return st.mean(f["scores"][x] for x in RIG)
    if m == "errors_t12": return f["n_errors_t12"]
    if m == "errors_t1": return f["n_t1"]
    if m == "horizon_errors": return f["n_horizon"]
    if m in ("claims_substantive", "claims_supported"): return f["claims"][m.split("_")[1]]
    return f["scores"][m]
out = {"per_arm": {}, "paired": {}}
for arm in ("L", "P", "N", "Lb"):
    row = {}
    for m in ["rigor_mean"] + MEAS + ["errors_t12","errors_t1","horizon_errors","claims_substantive","claims_supported"]:
        v = [val(F[f"{q}|{arm}"], m) for q in qids]; row[m] = {"mean": round(st.mean(v),3), "ci95": boot(v), "total": round(sum(v),1)}
    row["depth_labels"] = dict(collections.Counter(d for q in qids for d in F[f"{q}|{arm}"]["depth"]))
    row["by_mix"] = {mx: round(st.mean(val(F[f"{q}|{arm}"],"rigor_mean") for q in qids if mix[q]==mx),3) for mx in ("ordinary","hard","present-day")}
    row["by_world"] = {w: round(st.mean(val(F[f"{q}|{arm}"],"rigor_mean") for q in qids if q.startswith(w)),3) for w in ("alx","syr","pahc")}
    sup = sum(val(F[f"{q}|{arm}"],"claims_supported") for q in qids) / sum(val(F[f"{q}|{arm}"],"claims_substantive") for q in qids)
    row["supported_share"] = round(sup, 3)
    out["per_arm"][arm] = row
for a, b in (("N","P"),("N","L"),("P","L"),("L","Lb")):
    out["paired"][f"{a}-{b}"] = {m: {"mean_diff": round(st.mean(d := [val(F[f"{q}|{a}"],m)-val(F[f"{q}|{b}"],m) for q in qids]),3), "ci95": boot(d)} for m in ["rigor_mean"]+MEAS+["errors_t12"]}
json.dump({"per_arm": out["per_arm"], "paired": out["paired"]}, open("tables_combined.json","w"), indent=1)
json.dump(F, open("per_item_combined.json","w"))
for a in ("L","P","N","Lb"):
    r = out["per_arm"][a]; print(a, {m: r[m]["mean"] for m in ["rigor_mean"]+RIG+["world_embodiment","natural_and_engaging","answers_the_question","errors_t12","errors_t1","horizon_errors"]}, "sup", r["supported_share"], r["by_world"])
for p, d in out["paired"].items(): print(p, {m: (d[m]["mean_diff"], d[m]["ci95"]) for m in ["rigor_mean","source_accuracy","depth_score","inside_time_and_tradition","world_embodiment"]})
