import sys
from pathlib import Path
d = Path(sys.argv[1]).resolve(); kind = sys.argv[2]  # gate|voice
for p in sorted((d/"pending").glob("*.prompt.txt")):
    key = p.name[:-len(".prompt.txt")]
    isvoice = ".voice." in key
    if (kind == "voice") != isvoice: continue
    ext = "txt" if isvoice else "json"
    print(f"- request: {p}\n  reply:   {d}/replies/{key}.{ext}")
