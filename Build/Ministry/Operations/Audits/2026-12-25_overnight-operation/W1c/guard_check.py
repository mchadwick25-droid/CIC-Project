"""List every original guard (use_note.not_for, claim_guards) that a candidate no longer carries word for word, and every guard it adds.
Run from the repository root: python3 <this folder>/guard_check.py"""
import pathlib

import yaml

HERE = pathlib.Path(__file__).parent


def guards(path):
    rec = yaml.safe_load(path.read_text(encoding="utf-8")[4:].split("\n---", 1)[0])
    return ((rec.get("use_note") or {}).get("not_for") or []) + (rec.get("claim_guards") or [])


for cand in sorted((HERE / "candidates").glob("*/*.md")):
    orig = next(pathlib.Path("records", cand.parent.name).glob(f"*/{cand.name}"), None)
    old, new = guards(orig) if orig else [], guards(cand)
    lines = [f"  - {g}" for g in old if g not in new] + [f"  + {g}" for g in new if g not in old]
    if lines:
        print(cand.stem + ("" if orig else " (new record)"), *lines, sep="\n")
