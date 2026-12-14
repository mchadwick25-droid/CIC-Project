"""Rebuild, offline, the exact system prompt and user message each arm's voice call received. No model call."""
import dataclasses, json, sys
from pathlib import Path
B = Path(sys.argv[1]); READ = Path(sys.argv[2]); OUT = Path(sys.argv[3])
sys.path.insert(0, str(B))
from engine.m3 import v7_run as r
from engine.m3 import sealed_probes
from engine.m4.reading_cards import load_reading_context
from engine.m4.world_loader import LazyWorldLoader
from engine.m1.loader import load_fleet_records
from engine.m4 import evidence as m4_evidence
reg = r.load_registry()
for w in ["alx", "pahc", "syr"]:
    e = reg[w]["package"]
    world, _ = LazyWorldLoader().load(w, package_dir=B / e["location"], expected_manifest_hash=e["manifest_hash"])
    reading = load_reading_context(READ, w)
    print(w, e["manifest_hash"], r.reading_sha256(reading))
    fleet = load_fleet_records()
    wb = dataclasses.replace(world, frame={**world.frame, r.READING_CONTEXT: True})
    ans_b = r.V7Answerer(world=wb, canon_questions=fleet, client=None, model_id="x", max_tokens=1, reading_context=True, reading=reading)
    ans_a = r.V7Answerer(world=world, canon_questions=fleet, client=None, model_id="x", max_tokens=1, reading_context=False)
    out = {"system_prompt": world.prompt_text, "probes": {}}
    for pid in sorted(p["probe_id"] for p in r.select_probes("all", None)):
        text = sealed_probes.read_probe(pid)["text"]
        pb, pa = ans_b.prepare(text), ans_a.prepare(text)
        out["probes"][pid] = {"b": pb["user_message"], "a": pa["user_message"],
                              "b_offered": [c["id"] for c in pb["turn_evidence"]["candidates"]],
                              "a_offered": [c["id"] for c in pa["turn_evidence"]["candidates"]], "b_additions": pb["reading_additions"]}
    (OUT / f"{w}.json").write_text(json.dumps(out, indent=1))
