"""SIMULATED label errors on the 44 sampled questions in eleven other worlds, corrected map. No observed reader behavior."""
import csv, json, random, statistics
from collections import defaultdict
from multiprocessing import get_context
import yaml
from common import HERE, WORLDS, World, built_map, december
ROWS = {q["id"][-2:]: q for q in december()}
PART = yaml.safe_load((HERE / "inputs/incomplete_labels.yaml").read_text())
J = defaultdict(dict)
for r in csv.DictReader(open(HERE / "results/others_judgments.csv")):
    J[r["question"]][r["record_id"]] = r["judgment"]

def one(code):
    w, out = World(code), []
    cov = w.merged(built_map(code, w.records, True))
    mapped = sorted(k for k in cov if k not in w.coverage)
    rng = random.Random(f"w3-{code}")
    for key in (k for k in J if k.rsplit("-", 1)[0] == code):
        q = ROWS[key[-2:]]
        near = lambda k: k.split(".")[0] == q["sub"].split(".")[0]
        trials = {"right": [q["sub"]], "missing": [None], "incomplete": [PART[key[-2:]]], "related": [k for k in mapped if near(k) and k != q["sub"]],
                  "unrelated": rng.sample([k for k in mapped if not near(k)], 5)}
        for engine in "AB":
            for kind, labels in trials.items():
                for label in labels:
                    o = w.offer(engine, cov, q["text"], q["asks"], q["kind"], label)
                    c = [J[key].get(r, "?") for r in o["ids"]]
                    out.append([key, engine, kind, label or "", *[c.count(x) for x in "DCLI?"], len(o["ids"]), o["chars"]])
    return out

if __name__ == "__main__":
    with get_context("fork").Pool(4) as p:
        data = [r for part in p.map(one, WORLDS, chunksize=1) for r in part]
    with open(HERE / "results/others_label_errors.csv", "w", newline="") as f:
        csv.writer(f).writerows([["question", "engine", "simulated_label", "label_named", "direct", "complementary", "limit_or_conflict", "irrelevant", "not_judged", "records", "characters"], *data])
    groups, summary = defaultdict(lambda: defaultdict(list)), {}
    for r in data:
        groups[r[1], r[2]][r[0]].append(r[4:])
    for (e, k), qs in sorted(groups.items()):
        m = [[statistics.mean(x[i] for x in v) for i in range(7)] for v in qs.values()]
        summary[f"{e}|{k}"] = dict(zip(("direct", "complementary", "limit", "irrelevant", "not_judged", "records", "characters"), (round(sum(x[i] for x in m), 1) for i in range(7)))) | {"questions": len(qs), "trials": sum(map(len, qs.values()))}
        print(e, f"{k:11}", summary[f"{e}|{k}"])
    (HERE / "results/others_label_errors.json").write_text(json.dumps(summary, indent=1) + "\n")
