"""List every guard a W1e candidate drops, rewords or adds, against the original record. Run from the repository root."""
import pathlib, sys
sys.path.insert(0, ".")
from engine.m1 import loader
H = pathlib.Path(__file__).resolve().parent
def guards(r):
    u = r.get("use_note") or {}
    return set(map(str, u.get("not_for") or [])) | set(map(str, r.get("claim_guards") or []))
for p in sorted((H / "candidates").glob("*/*.md")):
    o = next(iter((pathlib.Path("records", p.parent.name).resolve()).glob(f"*/{p.name}")), None)
    if not o: continue
    a, b = guards(loader.parse_record_file(o)), guards(loader.parse_record_file(p))
    for x in sorted(a - b): print(p.stem, "- ", x)
    for x in sorted(b - a): print(p.stem, "+ ", x)
