"""Cost per turn, offline: world prompt size with and without the section, whether the section sits in a cached system block, and voice calls per turn."""
import json, os, sys, glob, statistics as st
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1]); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine.m1.registry import load_registry
from engine.m4.world_loader import LazyWorldLoader
from engine.m4.voice_request import build_voice_request
from engine.shape import shape_text
import vs_prompt
T = os.path.dirname(os.path.abspath(__file__)); reg = load_registry(); out = {}
for w in sys.argv[2].split(","):
    e = reg[w]; loaded, _ = LazyWorldLoader().load(w, package_dir=__import__("pathlib").Path(sys.argv[1]) / e["package"]["location"], expected_manifest_hash=e["package"]["manifest_hash"])
    b = loaded.prompt_text; v = vs_prompt.vs_prompt(w, b)
    system, _m = build_voice_request(system_prompt=v, message="x", turn_directive="d")
    cached = [i for i, blk in enumerate(system) if "Our own voice and stance" in blk["text"]]
    calls = {a: [json.load(open(f)).get("voice_call_count", 0) for f in sorted(glob.glob(f"{T}/work/{a}/{w}/answers/*.json"))] for a in "BV"}
    est = lambda s: round(len(s) / 3.8)
    out[w] = {"shape_tokens_est": est(shape_text()), "world_prompt_tokens_est": {"B": est(b), "V": est(v)}, "added_tokens_est": est(v) - est(b),
              "section_in_block": cached, "block_has_cache_control": [bool(system[i].get("cache_control")) for i in cached],
              "voice_calls_per_turn": {a: round(st.mean(c), 2) for a, c in calls.items() if c}, "turns_with_redraft": {a: sum(1 for x in c if x > 1) for a, c in calls.items()},
              "n": {a: len(c) for a, c in calls.items()}}
print(json.dumps(out, indent=1))
