"""Lay candidates over a copy of the records in memory and compare engine.m1 gates with the unchanged baseline. Free; no model calls.
Run from the repository root: env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 <folder>/validate.py <world>"""
import copy
import json
import pathlib
import sys

sys.path.insert(0, ".")
from engine.m1 import gates, loader

HERE = pathlib.Path(__file__).parent
world = sys.argv[1]
base = loader.load_world_records(world)
fleet = loader.load_fleet_records()
from engine.m1 import registry as reg
registry = reg.load_registry() if hasattr(reg, "load_registry") else reg.load()
over = copy.deepcopy(base)
ids = []
for path in sorted((HERE / "candidates" / world).glob("*.md")):
    rec = loader.parse_record_file(path)
    if rec["id"] in base:
        rec["_path"] = base[rec["id"]].get("_path", "")
    else:
        rec["_path"] = str(pathlib.Path("records") / world / rec["record_type"] / path.name)
    over[rec["id"]] = rec
    ids.append(rec["id"])
before, after = gates.run_all(base, fleet, registry), gates.run_all(over, fleet, registry)
out = {"world": world, "candidates": len(ids), "baseline_findings": sum(map(len, before.values())), "overlay_findings": sum(map(len, after.values())), "new": {}, "cleared": {}}
for name in after:
    new = [x for x in after[name] if x not in before[name]]
    gone = [x for x in before[name] if x not in after[name]]
    if name == "status-ready":
        out["expected_draft_status"] = len(new)
        new = []
    if new:
        out["new"][name] = new
    if gone:
        out["cleared"][name] = gone
print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
