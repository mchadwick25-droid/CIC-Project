"""Arm NL (test only): today's compiled prompt, with the old app's in-world voice and stance passages inserted above the record line.
The excerpt is the old permanent prompt from its first line up to, not including, the first line that starts
"You draw only on" (its knowledge rule) or "Every word" (its word list). The word list, the example exchanges and the
closing rules are left out; N's grounding, citations, horizon guard and checks are unchanged.
Lprompts/ holds the three files from branch build/phase-1, cic-poc/backend/data/<world>_world/ (alexandria_world, syriac_world, pahc_world),
copied into the scratch working set; their sha256 prefixes are checked on load."""
import dataclasses, hashlib
from pathlib import Path
LDIR = Path(__file__).resolve().parent / "Lprompts"
FILES = {"alx": ("alex_Representative_Permanent_Prompt_Theon.txt", "20c7ad29"),
         "syr": ("syr_Representative_Permanent_Prompt_Yausep.txt", "5f0f663a"),
         "pahc": ("pahc_Representative_Permanent_Prompt_Chloe.txt", "d01d960f")}
ANCHOR = "## Below this line is our world's own record"
HEAD = ("## Our own voice and stance\n\n"
        "The passage below is how we speak and where we stand, in our own words. It is standing instruction, like everything "
        "above this line: how we speak, not a record of anything, and it carries no record id. Where it differs from what is "
        "written above, what is written above governs.\n\n")
def excerpt(world):
    name, sha = FILES[world]; raw = (LDIR / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest().startswith(sha), world
    out = []
    for line in raw.decode("utf-8").splitlines():
        if line.startswith("You draw only on") or line.startswith("Every word"): break
        out.append(line)
    return "\n".join(out).strip()
def nl_prompt(world, prompt):
    assert prompt.count(ANCHOR) == 1
    return prompt.replace(ANCHOR, HEAD + excerpt(world) + "\n\n" + ANCHOR, 1)
def patch():
    from engine.m4 import world_loader
    orig = world_loader.LazyWorldLoader.load
    def load(self, world_key, *a, **k):
        loaded, timing = orig(self, world_key, *a, **k)
        return dataclasses.replace(loaded, prompt_text=nl_prompt(world_key, loaded.prompt_text)), timing
    world_loader.LazyWorldLoader.load = load
if __name__ == "__main__":
    for w in FILES: e = excerpt(w); print(w, len(e.split()), "words;", e.splitlines()[-1][:80])
