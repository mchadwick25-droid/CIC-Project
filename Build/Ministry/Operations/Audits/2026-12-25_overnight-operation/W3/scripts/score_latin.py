"""Scores every Latin arm under the shared judgments and under each agent's own labels; reports agreement between readers.
Writes results/latin_scores.json, results/latin_by_question.csv, results/agreement.json, shared-judgments.csv."""
import csv, json
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parents[1]
offers = json.loads((HERE / "results/latin_offers.json").read_text())
mine = defaultdict(dict)
for r in csv.DictReader(open(HERE / "results/latin_judgments.csv")):
    mine[r["question"]][r["record_id"]] = r["judgment"]
A, B = yaml.safe_load((HERE / "inputs/A_judgements.yaml").read_text()), yaml.safe_load((HERE / "inputs/B_labels.yaml").read_text())
def of_a(q, r): e = A["lpc-pf-" + q]; return "D" if r in e["direct"] else "C" if r in e["beside"] else "I"
def of_b(q, r):
    e, s = B["lpc-pf-" + q], r.removeprefix("lpc.")
    return next((c for k, c in (("direct", "D"), ("complementary", "C"), ("qualification", "L")) if s in (e.get(k) or [])), "I")
READERS = {"shared": lambda q, r: mine[q].get(r), "A": of_a, "B": of_b}
pairs = [(q, r) for q in mine for r in mine[q]]

def score(ids, base, q, reader, known):
    j = [reader(q, r) or "I" for r in ids]
    rel = [r for r, c in zip(ids, j) if c != "I"]
    lost = [r for r in base if (reader(q, r) or "I") != "I" and r not in ids]
    return {"D": j.count("D"), "C": j.count("C"), "L": j.count("L"), "I": j.count("I"), "known_D": known,
            "omitted_D": known - j.count("D"), "first_relevant": next((i + 1 for i, c in enumerate(j) if c != "I"), None),
            "first_direct": next((i + 1 for i, c in enumerate(j) if c == "D"), None),
            "top3_relevant": sum(c != "I" for c in j[:3]), "lost": lost, "gained": [r for r in rel if r not in base]}

out, table = {}, []
for name, reader in READERS.items():
    for arm in next(iter(offers.values()))["arms"]:
        t = defaultdict(int)
        for qid, e in offers.items():
            q, o, base = qid[-2:], e["arms"][arm], e["arms"]["T_today"]["ids"]
            known = sum(reader(q, r) == "D" for r in mine[q])
            s = score(o["ids"], base, q, reader, known)
            for k in ("D", "C", "L", "I", "known_D", "omitted_D", "top3_relevant"):
                t[k] += s[k]
            t["records"] += len(o["ids"]); t["chars"] += o["chars"]; t["lost"] += len(s["lost"]); t["gained"] += len(s["gained"])
            t["q_with_D"] += s["D"] > 0; t["q_D_first"] += s["first_direct"] == 1; t["q_nothing_relevant"] += s["D"] + s["C"] + s["L"] == 0
            t["max_records"] = max(t["max_records"], len(o["ids"]))
            if name == "shared":
                table.append([q, e["text"], arm, s["D"], known, s["C"], s["L"], s["I"], s["first_direct"] or "", s["top3_relevant"], o["chars"], round(o["chars"] / 4),
                              "; ".join(r[4:] for r in s["gained"]), "; ".join(r[4:] for r in s["lost"])])
        t["tokens_estimated"] = round(t["chars"] / 4)
        out.setdefault(name, {})[arm] = dict(t)
(HERE / "results/latin_scores.json").write_text(json.dumps(out, indent=1) + "\n")
with open(HERE / "results/latin_by_question.csv", "w", newline="") as f:
    csv.writer(f).writerows([["question", "text", "arm", "direct", "direct_known", "complementary", "limit_or_conflict", "irrelevant", "rank_first_direct",
                              "relevant_in_first_3", "characters", "tokens_estimated_4_chars", "relevant_gained_vs_today", "relevant_lost_vs_today"], *table])

def kappa(x, y):
    n, cats = len(x), set(x) | set(y)
    po = sum(a == b for a, b in zip(x, y)) / n
    pe = sum(x.count(c) * y.count(c) for c in cats) / n ** 2
    return round((po - pe) / (1 - pe), 3)
agree = {}
for a, b in combinations(READERS, 2):
    x, y = [READERS[a](*p) for p in pairs], [READERS[b](*p) for p in pairs]
    rx, ry = [c != "I" for c in x], [c != "I" for c in y]
    dx, dy = [c == "D" for c in x], [c == "D" for c in y]
    agree[f"{a} v {b}"] = {"pairs": len(pairs), "relevant_same": sum(i == j for i, j in zip(rx, ry)), "relevant_kappa": kappa(rx, ry), "direct_same": sum(i == j for i, j in zip(dx, dy)), "direct_kappa": kappa(dx, dy)}
(HERE / "results/agreement.json").write_text(json.dumps(agree, indent=1) + "\n")
with open(HERE / "shared-judgments.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["world", "question", "record_id", "shared_judgment", "agent_A_label", "agent_B_label", "offered_by_today", "offered_by_A", "offered_by_B"])
    for q, r in pairs:
        arms = offers["lpc-pf-" + q]["arms"]
        w.writerow(["lpc", q, r, mine[q][r], of_a(q, r), of_b(q, r), *[int(r in arms[x]["ids"]) for x in ("T_today", "A_solution", "B_solution")]])
cols = ("D", "omitted_D", "C", "L", "I", "q_with_D", "q_D_first", "top3_relevant", "gained", "lost", "records", "max_records", "chars", "q_nothing_relevant")
for name in out:
    print(f"\n{name:22}", *[f"{c[:9]:>9}" for c in cols])
    for arm, t in out[name].items():
        print(f"{arm:22}", *[f"{t[c]:9}" for c in cols])
print(json.dumps(agree, indent=0))
print("\nshared: gains and losses, A and B")
for row in table:
    if row[2] in ("A_solution", "B_solution", "AF_strict_option") and (row[12] or row[13]):
        print(row[0], row[2], "| +", row[12], "| -", row[13])
