"""Run questions through one engine snapshot's live turn path, offline (reply files)."""
import sys as _s; from pathlib import Path as _P; _s.path.insert(0, str(_P(__file__).resolve().parent))
import json, os, sys
from pathlib import Path
wt, world, qfile, work = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve()
sys.path.insert(0, str(wt)); os.chdir(wt)
import vs_prompt; vs_prompt.patch()
from engine.m3 import test100
_orig_row = test100._row
def _row(question, result, *a, **k):
    row = _orig_row(question, result, *a, **k)
    lt = result.live_turn
    row["facilitator_events"] = [{kk: e.get(kk) for kk in ("kind", "template", "text") if kk in e} | {"text": e.get("text")} for e in (lt.facilitator_events or [])]
    ve = lt.voice_event or {}
    row["voice_event"] = json.loads(json.dumps(ve, default=str))
    row["gate"] = json.loads(json.dumps(lt.gate, default=str))
    row["voice_call_count"] = len(lt.voice_calls)
    return row
test100._row = _row
qs = [q for q in json.loads(qfile.read_text())["questions"] if q["world"] == world]
for q in qs:
    q.setdefault("group", "A" if q.get("probe_id") else "X"); q.setdefault("wording", q.get("text"))
print(json.dumps(test100.run_pass(questions=qs, world_key=world, work=work, worktree=wt,
                                  story_placement=False, context_blocks=False), indent=1))
