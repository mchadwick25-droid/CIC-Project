"""Scores today, A and B in the eleven other worlds on the 44 sampled questions. Writes results/others_by_question.csv, results/others_scores.json."""
import csv, json
from collections import defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
offers = json.loads((HERE / "results/worlds_offers.json").read_text())
J = defaultdict(dict)
for r in csv.DictReader(open(HERE / "results/others_judgments.csv")):
    J[r["question"]][r["record_id"]] = r["judgment"]
total, rows = defaultdict(lambda: defaultdict(int)), []
for key, judged in J.items():
    code, q = key.rsplit("-", 1)
    e = offers[code]["questions"][q]
    base = [r for r in e["arms"]["T_today"]["ids"] if r in judged]
    known = sum(c == "D" for c in judged.values())
    for arm, o in e["arms"].items():
        ids = [r for r in o["ids"] if r in judged]     # records under blind review are not judged
        c = [judged[r] for r in ids]
        gained = [r for r in ids if judged[r] != "I" and r not in base]
        lost = [r for r in base if judged[r] != "I" and r not in ids]
        t = total[arm]
        for x in "DCLI": t[x] += c.count(x)
        t["D_known"] += known; t["omitted_D"] += known - c.count("D"); t["gained"] += len(gained); t["lost"] += len(lost)
        t["records"] += len(ids); t["chars"] += o["chars"]; t["q_with_D"] += "D" in c; t["D_first"] += bool(c) and c[0] == "D"
        t["q_nothing"] += all(x == "I" for x in c); t["top3_relevant"] += sum(x != "I" for x in c[:3]); t["withheld"] += len(o["ids"]) - len(ids)
        rows.append([code, q, e["text"], arm, len(e["mapped_as_built"]), len(e["mapped_fixed"]), *[c.count(x) for x in "DCLI"], known, o["chars"], round(o["chars"] / 4), "; ".join(gained), "; ".join(lost)])
with open(HERE / "results/others_by_question.csv", "w", newline="") as f:
    csv.writer(f).writerows([["world", "question", "text", "arm", "mapped_as_built", "mapped_fixed", "direct", "complementary", "limit_or_conflict", "irrelevant", "direct_known", "characters", "tokens_estimated_4_chars", "relevant_gained_vs_today", "relevant_lost_vs_today"], *rows])
(HERE / "results/others_scores.json").write_text(json.dumps(total, indent=1) + "\n")
cols = ("D", "D_known", "omitted_D", "C", "L", "I", "q_with_D", "D_first", "top3_relevant", "gained", "lost", "records", "chars", "q_nothing")
print(f"{'':12}", *[f"{c[:9]:>9}" for c in cols])
for a, t in total.items(): print(f"{a:12}", *[f"{t[c]:9}" for c in cols])
for r in rows:
    if r[3] in ("B_fixed",) and (r[13] or r[14]): print(r[0], r[1], r[3], f"map {r[4]}->{r[5]}", "| +", r[13], "| -", r[14])
print("nothing relevant in any arm or map:", [k for k, v in J.items() if all(c == "I" for c in v.values())])
print("relevant judged but offered by no arm:", {k: x for k, v in J.items() if (x := [r for r, c in v.items() if c != "I" and not any(r in o["ids"] for o in offers[k.rsplit("-",1)[0]]["questions"][k.rsplit("-",1)[1]]["arms"].values())])})
