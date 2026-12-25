"""Rebuild outputs, then write progress.json counts. Run from the repository root: python3 finish.py '<json with done, in_progress, remaining, blockers>'"""
import csv, datetime, json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
subprocess.run([sys.executable, str(H / "build_outputs.py")], check=True)
F = [json.loads(x) for x in open(H / "findings.jsonl", encoding="utf-8")]
C = [json.loads(x) for x in open(H / "examined-correct.jsonl", encoding="utf-8")]
st = {}
for r in F:
    st[r["status"]] = st.get(r["status"], 0) + 1
rows = list(csv.DictReader(open(H / "screening.csv", encoding="utf-8")))
state = json.loads(sys.argv[1])
out = {"workstream": "W1c", "updated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), **state,
       "counts": {"screened": len(rows), "findings": len(F), "findings_by_status": st,
                  "findings_by_severity": {s: sum(r["severity"] == s for r in F) for s in ("blocking", "major", "minor")},
                  "candidate_files": len(list((H / "candidates").glob("*/*.md"))), "examined_correct": len(C)},
       "paths": sorted(p.name for p in H.iterdir() if p.name != "__pycache__")}
(H / "progress.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out["counts"]))
