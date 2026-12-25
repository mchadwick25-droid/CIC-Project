"""Writes failure-causes.csv and proposed-mappings/*.yaml, and masks records under blind review in results/worlds_offers.json."""
import csv, json
from collections import Counter, defaultdict
import yaml
from common import HERE, WORLDS, World, built_map, december, held
from engine.m4.evidence import _COVERAGE_KEY_BY_TYPE
NAMES = {0: "none left", 1: "evidence unavailable", 2: "evidence exists, no record", 3: "record mislabeled", 4: "record mis-mapped or unmapped", 5: "question misread", 6: "relevant evidence ranked too low",
         7: "too much irrelevant evidence", 8: "complementary or conflicting evidence missing", 9: "facts with no stated link to the question", 10: "not answerable responsibly"}
q = {r["id"][-2:]: r for r in december()}
causes = yaml.safe_load((HERE / "inputs/causes.yaml").read_text())
J = defaultdict(dict)
for f in ("latin", "others"):
    for r in csv.DictReader(open(HERE / f"results/{f}_judgments.csv")):
        J[r["question"] if f == "others" else f"lpc-{r['question']}"][r["record_id"]] = r["judgment"]
assert set(causes) == set(J), set(causes) ^ set(J)
with open(HERE / "failure-causes.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["world", "question", "sub_question", "text", "main_cause_today", "cause_name", "cause_left_after_best_arm", "cause_left_name", "basis"])
    for k, (a, b, why) in causes.items():
        c, n = k.rsplit("-", 1)
        w.writerow([c, n, q[n]["sub"], q[n]["text"], a, NAMES[a], b, NAMES[b], why])
for name, pick in (("Latin", lambda k: k.startswith("lpc")), ("other worlds", lambda k: not k.startswith("lpc"))):
    print(name, "today", dict(sorted(Counter(v[0] for k, v in causes.items() if pick(k)).items())), "| left", dict(sorted(Counter(v[1] for k, v in causes.items() if pick(k)).items())))
CARRIED = {*_COVERAGE_KEY_BY_TYPE, "honest_limit"}
hand = yaml.safe_load((HERE / "inputs/hand_pairs.yaml").read_text())
total = withheld = 0
for code in WORLDS:
    w, rows = World(code), []
    old, new = (built_map(code, w.records, x)["subquestions"] for x in (False, True))
    judged = defaultdict(dict)
    for k, v in J.items():
        if k.rsplit("-", 1)[0] == code:
            judged[q[k[-2:]]["sub"]] = v
    for s, e in new.items():
        for r in e["records"]:
            if r in old[s]["records"]: continue
            total += 1
            if held(r): withheld += 1; continue
            row = {"sub_question": s, "record": r, "from": "coverage map, dropped by the layer rule"}
            if w.records[r]["record_type"] not in CARRIED: row["note"] = "a type the offer does not carry"
            if r in judged[s]: row["shared_judgment"] = judged[s][r]
            rows.append(row)
    rows += [{"sub_question": s, "record": r, "from": "W3 reading", "reason": why} for s, r, why in hand.get(code, []) if r in w.records]
    missing = [r for _, r, _ in hand.get(code, []) if r not in w.records]
    assert not missing, missing
    (HERE / f"proposed-mappings/{code}.yaml").write_text("# Proposed, unreviewed. Each pair needs a check against the record's own limits before use, as lpc's map had.\n" + yaml.safe_dump({"world": code, "reviewed": False, "additions": rows}, sort_keys=False, allow_unicode=True, width=140))
print("pairs restored by the layer rule:", total, "| left out of these files because the record is under blind review:", withheld)
p = HERE / "results/worlds_offers.json"
def mask(x):
    if isinstance(x, dict): return {k: mask(v) for k, v in x.items()}
    if isinstance(x, list): return [mask(v) for v in x]
    return "(record under blind review)" if isinstance(x, str) and x.count(".") >= 2 and held(x) else x
p.write_text(json.dumps(mask(json.loads(p.read_text())), indent=1, ensure_ascii=False) + "\n")
