"""Two additions to the repaired method, tried one at a time.

python evaluation/context_and_languages.py --work DIR
N1  a passage gains from its neighbours' scores
N2  the best sections first, then the best passages in each
L1  the question also restated in the sources' languages; eight of the reader's 25 places kept for what that finds
Writes DIR/rerank_context.json, which `evaluate.py run` and `pool` read. L1 needs DIR/languages.json.
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import embed_queries  # noqa: E402
from hl.search import Library, rrf  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--kept", type=int, default=8)
a = ap.parse_args()
lib = Library(a.work / "lib.db", {"head": a.work / "bge_head"})
base = json.loads((a.work / "runs.json").read_text())["Q8 restated + own words, nothing hidden"]
section = dict(lib.con.execute("SELECT pid, file_id||'#'||section FROM passages"))
out = defaultdict(dict)
for qid, pids in base.items():
    s = {p: 1 / (10 + r) for r, p in enumerate(pids)}
    near = {p: s[p] + 0.5 * sum(s.get(n, 0) for n in lib.around(p) if n != p) for p in pids}
    out["N1 neighbours lend weight"][qid] = sorted(pids, key=lambda p: -near[p])
    by = defaultdict(list)
    for p in pids:
        by[section[p]].append(p)
    ranked = sorted(by.values(), key=lambda ps: -sum(sorted((s[p] for p in ps), reverse=True)[:3]))
    out["N2 best sections first"][qid] = [p for ps in ranked for p in ps[:2]] + [p for ps in ranked for p in ps[2:]]
f = a.work / "languages.json"
if f.exists():
    bait = json.loads(f.read_text())
    texts = {(q, l): [v["passage"], *v["phrasings"]] for q, ls in bait.items() for l, v in ls.items()}
    V = embed_queries(a.work, [t for ts in texts.values() for t in ts], "BAAI/bge-m3")
    found = {}
    for qid, ls in bait.items():
        lists = []
        for l in ls:
            shelf = {x for m in lib.meta.values() for x in [m[5]] if l in x.split("-")}
            for t in texts[qid, l]:
                lists.append(lib.dense(V[t], "head", n=40, langs=shelf))
                lists.append([p for p in lib.bm25(t, n=200) if lib.meta[p][5] in shelf][:40])
        extra = [p for p in rrf([x for x in lists if x]) if p not in base[qid][:25 - a.kept]][:a.kept]
        found[qid] = base[qid][:25 - a.kept] + extra + [p for p in base[qid][25 - a.kept:] if p not in extra]
    out["L1 repaired + sources' languages"] = found
(a.work / "rerank_context.json").write_text(json.dumps(out))
print({k: len(v) for k, v in out.items()})
