"""How many mapped records are of a type the offer never carries, and how many each layer rule drops. Writes results/map_health.json."""
import json, re
from collections import Counter
import yaml
from common import AS_BUILT, COVERAGE, FIXED, HERE, WORLDS, World, built_map, reviewed_lpc
from engine.m4.evidence import _COVERAGE_KEY_BY_TYPE
CARRIED = {*_COVERAGE_KEY_BY_TYPE, "honest_limit"}
out = {}
for code in ["lpc", *WORLDS]:
    w = World(code)
    old, m = built_map(code, w.records, False)["subquestions"], (reviewed_lpc() if code == "lpc" else built_map(code, w.records, True))["subquestions"]
    pairs = [(s, r) for s, e in m.items() for r in e.get("records") or []]
    types = Counter(w.records[r]["record_type"] for _, r in pairs if r in w.records)
    added = sum(r not in old[s]["records"] for s, e in m.items() if s in old for r in e.get("records") or [])
    only = [s for s, e in m.items() if e.get("records") and not any(w.records[r]["record_type"] in CARRIED for r in e["records"] if r in w.records)]
    out[code] = {"map": "reviewed" if code == "lpc" else "corrected build, unreviewed", "pairs": len(pairs), "pairs_never_carried": sum(n for t, n in types.items() if t not in CARRIED),
                 "never_carried_types": {t: n for t, n in types.items() if t not in CARRIED}, "sub_questions_with_only_uncarried_records": only, "pairs_added_by_corrected_layer_rule": None if code == "lpc" else added,
                 "sub_questions_mapped": sum(bool(e.get("records")) for e in m.values())}
    print(code, {k: v for k, v in out[code].items() if k != "map"})
(HERE / "results/map_health.json").write_text(json.dumps(out, indent=1) + "\n")
