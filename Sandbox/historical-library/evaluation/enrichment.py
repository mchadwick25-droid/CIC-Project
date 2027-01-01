"""Does describing passages help? Every view searches the same closed set of passages.

python evaluation/enrichment.py --work DIR
Needs DIR/enrich/pids.json and DIR/enrich/out/*.json ({pid: {"context", "answers", "voice"}}).
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation.evaluate import embed_queries, questions  # noqa: E402
from hl.search import Library, rrf, words  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--work", type=Path, required=True)
a = ap.parse_args()
lib = Library(a.work / "lib.db")
pids = json.loads((a.work / "enrich" / "pids.json").read_text())
notes = {}
for f in (a.work / "enrich" / "out").glob("*.json"):
    notes.update({int(k): v for k, v in json.loads(f.read_text()).items()})
pids = [p for p in pids if p in notes]
rows = {p: lib.row(p) for p in pids}
head = {p: f"{r['author']} | {r['section'][-160:]}\n{r['text']}" for p, r in rows.items()}
asks = {p: " ".join(notes[p]["answers"]) for p in pids}
views = {
    "passage": {p: r["text"] for p, r in rows.items()},
    "heading": head,
    "context": {p: f"{notes[p]['context']}\n{head[p]}" for p in pids},
    "questions": {p: f"{asks[p]}\n{head[p]}" for p in pids},
    "both": {p: f"{notes[p]['context']} {asks[p]}\n{head[p]}" for p in pids},
}
qs = [q for q in questions() if q["split"] == "dev"]
interp = json.loads((a.work / "interpretations.json").read_text())
several = lambda i: [i["standalone"], i["passage"], *i["phrasings"]]
qv = embed_queries(a.work, [q["question"] for q in qs] + [t for q in qs for t in several(interp[q["id"]])], "BAAI/bge-m3")
runs = {}
for name, docs in views.items():
    dv = embed_queries(a.work, [docs[p][:6000] for p in pids], "BAAI/bge-m3")
    mat = np.stack([dv[docs[p][:6000]] for p in pids])
    con = sqlite3.connect(":memory:")
    con.execute("CREATE VIRTUAL TABLE t USING fts5(x, tokenize='porter unicode61 remove_diacritics 2')")
    con.executemany("INSERT INTO t(rowid,x) VALUES(?,?)", [(p, docs[p]) for p in pids])

    def keyword(text):
        match = " OR ".join(f'"{w}"' for w in dict.fromkeys(words(text)))
        return [p for (p,) in con.execute("SELECT rowid FROM t WHERE t MATCH ? ORDER BY bm25(t) LIMIT 100", (match,))]

    for q in qs:
        for form, text in (("asked", q["question"]), ("interpreted", interp[q["id"]]["standalone"])):
            d = [pids[i] for i in np.argsort(-(mat @ qv[text]))[:100]]
            k = keyword(text)
            runs.setdefault(f"EN {name}, keyword, {form}", {})[q["id"]] = k
            runs.setdefault(f"EN {name}, meaning, {form}", {})[q["id"]] = d
            runs.setdefault(f"EN {name}, hybrid, {form}", {})[q["id"]] = rrf([k, d])
        ls = []
        for text in several(interp[q["id"]]):
            ls += [keyword(text), [pids[i] for i in np.argsort(-(mat @ qv[text]))[:100]]]
        runs.setdefault(f"EN {name}, hybrid, several", {})[q["id"]] = rrf(ls)
    print(name, "done", flush=True)
(a.work / "rerank_EN.json").write_text(json.dumps(runs))
