"""Per-world counts of records whose source was opened, and how many held. Risk-ordered records only: the random sample has its own rate
(sample_results.py). Run from the repository root after update_findings.py. Writes fault-rate.json."""
import json, pathlib, re
H = pathlib.Path(__file__).parent
F = [r for r in map(json.loads, open(H / "findings.jsonl", encoding="utf-8")) if r["origin"] == "risk order" and not r["withdrawn"]]
C = [r for r in map(json.loads, open(H / "examined-correct.jsonl", encoding="utf-8")) if r["origin"] == "risk order"]
# Findings that share one root fault are counted once.
SAME_ROOT = [(2, 3), (4, 110), (40, 111), (10, 11), (17, 18), (20, 21), (23, 24), (30, 37), (44, 45, 66), (46, 47), (51, 52), (54, 55, 56, 57)]
root = {n: min(g) for g in SAME_ROOT for n in g}
rid_rx = re.compile(r"\b(?:ijc|hal|pahc|rzg|witt)\.[a-z0-9_]+\.[a-z0-9-]+")
real = lambda r: any(pathlib.Path("records").glob(f"{r.split('.')[0]}/*/{r}.md"))
out, seen = {}, {}
for w in ("ijc", "hal", "pahc", "rzg", "witt"):
    fs = [r for r in F if r["world"] == w]
    faulty = {r["record_id"] for r in fs if real(r["record_id"])}
    repeats = set()
    for r in fs:
        if "Repeats" in r["dependencies"]:
            repeats |= {x for x in rid_rx.findall(r["dependencies"].split("Repeats", 1)[1]) if real(x)}
    serious = {r["record_id"] for r in fs if real(r["record_id"]) and r["severity"] != "minor"}
    ok = {rid_rx.findall(r["item"])[0] for r in C if r["item"].startswith(w + ".")}
    both = ok & faulty
    held = ok - faulty - repeats
    out[w] = {"source_opened": len(faulty | ok), "held": len(held), "faulty": len(faulty), "faulty_seriously": len(serious), "correct_in_part_but_repeats_a_fault": len((ok & repeats) - faulty), "in_both_lists": sorted(both),
              "root_faults": len({root.get(int(r["id"][-3:]), int(r["id"][-3:])) for r in fs if real(r["record_id"])}),
              "missing_record_findings": sum(not real(r["record_id"]) for r in fs), "other_records_repeating_a_fault": len(repeats - faulty),
              "blocking": sum(r["severity"] == "blocking" for r in fs), "major": sum(r["severity"] == "major" for r in fs), "minor": sum(r["severity"] == "minor" for r in fs)}
    seen[w] = faulty | ok
left = {}
for w in out:
    for d in sorted(pathlib.Path("records", w).iterdir()):
        if d.is_dir() and d.name not in ("quote", "source", "source_document"):
            ids = {p.stem for p in d.glob("*.md")}
            left.setdefault(d.name, {})[w] = [len(ids & seen[w]), len(ids)]
(H / "fault-rate.json").write_text(json.dumps({"worlds": out, "opened_by_type": left}, indent=1) + "\n", encoding="utf-8")
for w, v in out.items(): print(w, v)
for t, v in left.items(): print(t, v)
