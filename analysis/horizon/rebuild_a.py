"""Rebuild, offline, arm A's exact voice input from A's own run commit. No model call."""
import json, sys
from pathlib import Path
B = Path(sys.argv[1]); W = sys.argv[2]; OUT = Path(sys.argv[3])
sys.path.insert(0, str(B))
from engine.m1.loader import load_fleet_records
from engine.m1.registry import load_registry
from engine.m3 import sealed_probes, protocol
from engine.m4 import evidence as m4_evidence
from engine.m4.story_placement import with_placeable_stories
from engine.m4.world_loader import LazyWorldLoader
e = load_registry()[W]["package"]
world, _ = LazyWorldLoader().load(W, package_dir=B / e["location"], expected_manifest_hash=e["manifest_hash"])
print(W, e["manifest_hash"])
recs = m4_evidence.repository_records_by_id(world.repository); thin = m4_evidence.thin_topics_for(recs)
fleet = load_fleet_records()
out = {"system_prompt": world.prompt_text, "probes": {}}
for seal in protocol.battery():
    pid = seal["probe_id"]; text = sealed_probes.read_probe(pid)["text"]
    te = m4_evidence.assemble_evidence(message=text, asks=None, canon_questions=fleet, coverage=world.coverage, repository_records=recs, thin_topics=thin)
    if world.frame.get("story_placement"):
        te = with_placeable_stories(te, recs)
    block = m4_evidence.render_evidence_block(te)
    out["probes"][pid] = {"a": f"{block}\n{text}" if te["candidates"] else text, "a_offered": [c["id"] for c in te["candidates"]]}
(OUT / f"{W}.a.json").write_text(json.dumps(out, indent=1))
