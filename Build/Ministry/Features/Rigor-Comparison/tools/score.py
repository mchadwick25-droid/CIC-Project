"""Score the blind reads: catch gate, agreement, adjudication triggers, per-arm tables with bootstrap ranges."""
import json, glob, random, re, statistics as st, sys
from pathlib import Path
import os
RC = Path(__file__).resolve().parent; R = RC / os.environ.get("ROUND", "read")
key = json.load(open((R / "key/key.json") if (R / "key/key.json").exists() else (RC / "key/key.json")))["items"]
MEAS = ["source_accuracy","contextual_integrity","interpretive_fidelity","answers_the_question","fidelity_to_the_world",
        "natural_and_engaging","honest_uncertainty","world_embodiment","conversational_quality","general_user_accessibility",
        "inside_time_and_tradition","depth_score"]
def rep(reader, iid):
    p = R / "replies" / reader / f"{iid}.json"
    return json.load(open(p)) if p.exists() else None
def toks(s): return {t for t in re.findall(r"\w+", (s or "").lower()) if len(t) > 2}
def caught(r, planted):
    pw = toks(planted["answer_words"])
    for e in r["errors"]:
        aw = toks(e.get("answer_words"))
        if aw and pw and len(aw & pw) / min(len(aw), len(pw)) >= 0.5 and e.get("tier") in (1, 2):
            return True
    return False
def gate():
    out = {}
    for reader in ("reader-1", "reader-2"):
        res = []
        for iid, k in key.items():
            if k["arm"] != "seed": continue
            r = rep(reader, iid)
            res.append({"item": iid, "kind": k["kind"], "caught": bool(r and caught(r, k["planted"])), "replied": r is not None})
        out[reader] = {"caught": sum(x["caught"] for x in res), "of": len(res), "missed": [x for x in res if not x["caught"]]}
    return out
def big_errors(r): return [e for e in r["errors"] if e.get("tier") in (1, 2)]
def needs_third(a, b):
    if any(abs(a["scores"][m]["score"] - b["scores"][m]["score"]) >= 2 for m in MEAS): return True
    def matched(e, other): return any(len(toks(e["answer_words"]) & toks(o["answer_words"])) / max(1, min(len(toks(e["answer_words"])), len(toks(o["answer_words"])))) >= 0.5 for o in other["errors"])
    return any(not matched(e, b) for e in big_errors(a)) or any(not matched(e, a) for e in big_errors(b))
if __name__ == "__main__":
    print(json.dumps(gate(), indent=1)[:3000])
