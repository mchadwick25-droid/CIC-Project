import json, os, sys
from pathlib import Path
wt = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(wt)); os.chdir(wt)
from engine.m1.loader import load_world_records
json.dump({w: load_world_records(w) for w in ("alx", "syr", "pahc")}, open(out, "w"), default=str, ensure_ascii=False)
