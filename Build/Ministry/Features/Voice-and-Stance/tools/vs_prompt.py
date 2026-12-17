"""Arm V (test only): today's compiled prompt with the world's voice-and-stance passage, placed exactly as
engine.m2.builders.build_prompt compiles voice_craft.voice_and_stance (checked byte-equal on alx, syr, pahc).
The passage is read from VS_DIR/<world>.txt."""
import dataclasses, os
from pathlib import Path
ANCHOR = "## Below this line is our world's own record"
VOICE_AND_STANCE_HEADER = "Our own voice and stance"
VOICE_AND_STANCE_PREFACE = (
    "The passage below is how we speak and where we stand, in our own words. It is standing instruction, like everything "
    "above this line: how we speak, not a record of anything, and it carries no record id. Where it differs from what is "
    "written above, what is written above governs."
)
def vs_prompt(world, prompt):
    stance = (Path(os.environ["VS_DIR"]) / f"{world}.txt").read_text(encoding="utf-8").strip()
    assert prompt.count(ANCHOR) == 1 and VOICE_AND_STANCE_HEADER not in prompt
    return prompt.replace(ANCHOR, f"## {VOICE_AND_STANCE_HEADER}\n\n{VOICE_AND_STANCE_PREFACE}\n\n{stance}\n\n" + ANCHOR, 1)
def patch():
    from engine.m4 import world_loader
    orig = world_loader.LazyWorldLoader.load
    def load(self, world_key, *a, **k):
        loaded, timing = orig(self, world_key, *a, **k)
        return dataclasses.replace(loaded, prompt_text=vs_prompt(world_key, loaded.prompt_text)), timing
    world_loader.LazyWorldLoader.load = load
