"""List the screened claim records in ijc, hal and pahc whose source W1c never opened, in the assigned order. Writes pool.json."""
import csv, json, pathlib, re
H = pathlib.Path(__file__).parent
C = H.parent / "W1c"
rx = re.compile(r"\b(?:ijc|hal|pahc)\.[a-z0-9_]+\.[a-z0-9-]+")
J = lambda n: [json.loads(x) for x in open(C / n, encoding="utf-8") if x.strip()]
op = {r["record_id"] for r in J("findings.jsonl")} | {rx.findall(r["item"])[0] for r in J("examined-correct.jsonl") if rx.findall(r["item"])} | {r["record_id"] for r in J("random-sample-results.jsonl")}
order = ["doctrinal_witness", "contested_claim", "honest_limit", "story", "figure", "demonstration", "world_core", "voice_craft", "force", "gravity", "term"]
rows = [r for r in csv.DictReader(open(C / "screening.csv", encoding="utf-8")) if r["world"] in ("ijc", "hal", "pahc") and r["record_id"] not in op]
rows.sort(key=lambda r: (order.index(r["record_type"]) if r["record_type"] in order else 99, r["world"], r["record_id"]))
json.dump([[r["record_id"], r["record_type"]] for r in rows], open(H / "pool.json", "w"), indent=0)
for r in rows: print(r["record_id"], r["risk"])
print(len(rows))
