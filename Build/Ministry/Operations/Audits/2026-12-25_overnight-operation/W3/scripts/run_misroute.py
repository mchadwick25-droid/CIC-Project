"""SIMULATED label errors on the Latin questions. No observed reader behavior is used or implied.
right / missing / incomplete (inputs/incomplete_labels.yaml) / related (every other mapped label in the cluster) / unrelated (10 seeded labels elsewhere)."""
import csv, json, random, statistics
from collections import defaultdict
from multiprocessing import get_context
import yaml
from common import HERE, World, december, map_a, map_b, reviewed_lpc
w, rows, side = World("lpc"), december(), reviewed_lpc()
ARMS = {"A_solution": ("A", w.merged(map_a(side))), "AF_strict_option": ("AF", w.merged(map_a(side))), "B_solution": ("B", w.merged(map_b(side))), "R_router_only": ("today", w.merged(side))}
PART = yaml.safe_load((HERE / "inputs/incomplete_labels.yaml").read_text())
J = defaultdict(dict)
for r in csv.DictReader(open(HERE / "results/latin_judgments.csv")):
    J[r["question"]][r["record_id"]] = r["judgment"]

def one(arm):
    engine, cov = ARMS[arm]
    mapped = sorted(k for k in cov if k not in w.coverage)
    rng, out = random.Random(20261225), []
    for q in rows:
        n = q["id"][-2:]
        right = "C5.S8a" if n == "12" and arm.startswith("A") else q["sub"]
        cluster = right.split(".")[0]
        trials = {"right": [right], "missing": [None], "incomplete": [PART[n]],
                  "related": [k for k in mapped if k.split(".")[0] == cluster and k not in (right, q["sub"])],
                  "unrelated": rng.sample([k for k in mapped if k.split(".")[0] != cluster], 10)}
        for kind, labels in trials.items():
            for label in labels:
                o = w.offer(engine, cov, q["text"], q["asks"], q["kind"], label)
                c = [J[n].get(r, "?") for r in o["ids"]]
                out.append([arm, kind, n, label or "", *[c.count(x) for x in "DCLI?"], c[0] == "D" if c else False, len(o["ids"]), o["chars"]])
    return out

if __name__ == "__main__":
    with get_context("fork").Pool(4) as p:
        data = [r for part in p.map(one, ARMS) for r in part]
    today = json.loads((HERE / "results/latin_offers.json").read_text())
    for q in rows:
        o, n = today[q["id"]]["arms"]["T_today"], q["id"][-2:]
        c = [J[n].get(r, "?") for r in o["ids"]]
        data.append(["T_today", "any", n, "", *[c.count(x) for x in "DCLI?"], c[0] == "D", len(o["ids"]), o["chars"]])
    with open(HERE / "results/latin_label_errors.csv", "w", newline="") as f:
        csv.writer(f).writerows([["arm", "simulated_label", "question", "label_named", "direct", "complementary", "limit_or_conflict", "irrelevant", "not_judged", "direct_first", "records", "characters"], *data])
    groups = defaultdict(lambda: defaultdict(list))
    for r in data:
        groups[r[0], r[1]][r[2]].append(r[4:])
    summary = {}
    for key, qs in groups.items():   # mean within a question first, so clusters with many labels do not dominate
        m = [[statistics.mean(float(x[i]) for x in v) for i in range(8)] for v in qs.values()]
        s = [round(sum(x[i] for x in m), 1) for i in range(8)]
        summary["|".join(key)] = dict(zip(("direct", "complementary", "limit", "irrelevant", "not_judged", "direct_first", "records", "characters"), s)) | {"trials": sum(map(len, qs.values()))}
        print(f"{key[0]:18}{key[1]:11}", summary["|".join(key)])
    (HERE / "results/latin_label_errors.json").write_text(json.dumps(summary, indent=1) + "\n")
