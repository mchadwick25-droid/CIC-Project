"""Lay the W1c source candidates and all W1e candidates over a copy of the records in memory and compare engine.m1 gates with the
unchanged baseline. Free; no model calls. Run from the repository root with the four service keys unset: python3 <folder>/validate.py rzg"""
import copy, json, pathlib, sys
sys.path.insert(0, ".")
from engine.m1 import gates, loader, registry as reg
H = pathlib.Path(__file__).parent
w = sys.argv[1]
base, fleet = loader.load_world_records(w), loader.load_fleet_records()
registry = reg.load_registry() if hasattr(reg, "load_registry") else reg.load()
over, n = copy.deepcopy(base), 0
for path in sorted((H.parent / "W1c/candidates" / w).glob("*.source.*.md")) + sorted((H / "candidates" / w).glob("*.md")):
    rec = loader.parse_record_file(path)
    rec["_path"] = base[rec["id"]].get("_path", "") if rec["id"] in base else str(pathlib.Path("records") / w / rec["record_type"] / path.name)
    over[rec["id"]] = rec; n += 1
before, after = gates.run_all(base, fleet, registry), gates.run_all(over, fleet, registry)
out = {"world": w, "laid_over": n, "baseline_findings": sum(map(len, before.values())), "overlay_findings": sum(map(len, after.values())), "new": {}, "cleared": {}}
for name in after:
    new, gone = [x for x in after[name] if x not in before[name]], [x for x in before[name] if x not in after[name]]
    if name == "status-ready": out["expected_draft_status"] = len(new); new = []
    if new: out["new"][name] = new
    if gone: out["cleared"][name] = gone
s = json.dumps(out, indent=1, ensure_ascii=False, default=str)
(H / f"validation_{w}.json").write_text(s + "\n", encoding="utf-8"); print(s)
