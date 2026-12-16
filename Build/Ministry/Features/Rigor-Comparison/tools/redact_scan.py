"""Withhold sealed question wording from filed reads, then scan for leaks.
usage: redact_scan.py redact <file...>   rewrite each JSON/JSONL file, replacing any run of five or more words of a sealed question
       redact_scan.py scan <file...>     report every five-word run of a sealed question still present (exit 1 if any)"""
import json, re, sys
from pathlib import Path
RC = Path(__file__).resolve().parent
SEALED = {q["text"] for q in json.load(open(RC / "questions_full.json"))["questions"] if q["sealed"]}
MARK = "[question wording withheld]"
W = re.compile(r"[\w']+")
def grams(t):
    w = [m.group().lower() for m in W.finditer(t)]
    return {tuple(w[i:i + 5]) for i in range(len(w) - 4)}
G = set().union(*(grams(t) for t in SEALED))
def spans(s):
    toks = list(W.finditer(s)); low = [m.group().lower() for m in toks]; hit = [False] * len(toks)
    for i in range(len(toks) - 4):
        if tuple(low[i:i + 5]) in G:
            for j in range(i, i + 5): hit[j] = True
    out, i = [], 0
    while i < len(toks):
        if hit[i]:
            j = i
            while j + 1 < len(toks) and hit[j + 1]: j += 1
            out.append((toks[i].start(), toks[j].end())); i = j + 1
        else: i += 1
    return out
def redact_str(s):
    for a, b in reversed(spans(s)): s = s[:a] + MARK + s[b:]
    return s
def walk(x, f):
    if isinstance(x, str): return f(x)
    if isinstance(x, list): return [walk(v, f) for v in x]
    if isinstance(x, dict): return {k: walk(v, f) for k, v in x.items()}
    return x
def load(p):
    t = Path(p).read_text(encoding="utf-8")
    return [json.loads(l) for l in t.splitlines() if l.strip()] if p.endswith(".jsonl") else json.loads(t)
mode, files = sys.argv[1], sys.argv[2:]
if mode == "redact":
    n = 0
    for p in files:
        d = load(p); r = walk(d, redact_str)
        if r != d:
            n += 1
            Path(p).write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in r) + "\n" if p.endswith(".jsonl") else json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"redacted {n} of {len(files)} files")
else:
    leaks = []
    for p in files:
        text = Path(p).read_text(encoding="utf-8")
        for a, b in spans(text): leaks.append((p, text[a:b][:80]))
    print(f"scanned {len(files)} files against {len(SEALED)} sealed questions: {len(leaks)} five-word runs found")
    for l in leaks: print(" ", l)
    sys.exit(1 if leaks else 0)
