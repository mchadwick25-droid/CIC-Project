"""Lay the W1d candidates over the records in memory and compare engine.m1 gates with the baseline. Free; no model calls.
Source records that W1c drafted and W1d cites are laid over first, in both runs.
Run from the repository root: env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 <folder>/validate.py <world>"""
import copy
import json
import pathlib
import sys

sys.path.insert(0, ".")
from engine.m1 import gates, loader
from engine.m1 import registry as reg

HERE = pathlib.Path(__file__).parent
world = sys.argv[1]
base, fleet = loader.load_world_records(world), loader.load_fleet_records()
registry = reg.load_registry() if hasattr(reg, "load_registry") else reg.load()


def lay(folder, target, pattern="*.md"):
    ids = []
    for path in sorted((folder / "candidates" / world).glob(pattern)):
        rec = loader.parse_record_file(path)
        rec["_path"] = target[rec["id"]].get("_path", "") if rec["id"] in target else str(pathlib.Path("records") / world / rec["record_type"] / path.name)
        target[rec["id"]] = rec
        ids.append(rec["id"])
    return ids


used = "\n".join(p.read_text(encoding="utf-8") for p in (HERE / "candidates" / world).glob("*.md"))
borrowed = [p.name for p in (HERE.parent / "W1c" / "candidates" / world).glob(f"{world}.source.*.md") if p.stem in used]
for name in borrowed:
    lay(HERE.parent / "W1c", base, name)
over = copy.deepcopy(base)
ids = lay(HERE, over)
before, after = gates.run_all(base, fleet, registry), gates.run_all(over, fleet, registry)
out = {"world": world, "candidates": len(ids), "source_records_borrowed_from_W1c": borrowed, "baseline_findings": sum(map(len, before.values())),
       "overlay_findings": sum(map(len, after.values())), "new": {}, "cleared": {}}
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
text = json.dumps(out, indent=1, ensure_ascii=False, default=str)
(HERE / f"validation_{world}.json").write_text(text + "\n", encoding="utf-8")
print(text)
