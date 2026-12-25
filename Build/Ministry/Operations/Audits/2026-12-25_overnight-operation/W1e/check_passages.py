"""Check that each quoted source_passage in findings.jsonl is in the file it names, near the lines it names. Run from the repository root."""
import json, pathlib, re, unicodedata
H = pathlib.Path(__file__).parent
def n(s): return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s).lower())
bad = 0
for l in open(H / "findings.jsonl", encoding="utf-8"):
    r = json.loads(l); p = r["source_passage"]
    if not p or p.startswith("See "): continue
    f = pathlib.Path(r["source_file"].split(";")[0]); L = f.read_text(encoding="utf-8", errors="ignore").split("\n")
    near = "".join(L[max(0, int(a) - 25): int(b or a) + 40][i] + "\n" for a, b in re.findall(r"(\d+)(?:-(\d+))?", r["source_lines"]) for i in range(len(L[max(0, int(a) - 25): int(b or a) + 40])))
    near, whole = n(re.sub(r"-\s*\n", "", near)), None
    for part in p.split("..."):
        if n(part) and n(part) not in near:
            whole = whole or n(re.sub(r"-\s*\n", "", "\n".join(L)))
            bad += 1; print(r["id"], r["record_id"], "elsewhere in file" if n(part) in whole else "NOT FOUND", "|", part.strip()[:110])
print("problems", bad)
