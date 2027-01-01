"""The evaluation: resolve evidence, run every search route, pool, judge blind, score.

  python evaluation/evaluate.py resolve   --work DIR      quotes in the questions -> passages
  python evaluation/evaluate.py run       --work DIR      every route on every question
  python evaluation/evaluate.py pool      --work DIR [--split dev|heldout] [--only H1 Q2]      unlabelled judging sheets
  python evaluation/evaluate.py score     --work DIR [--split dev|heldout]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import sqlite3
import sys
import time
from functools import partial
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from hl.records import load as load_records  # noqa: E402
from hl.search import Library, rrf, words  # noqa: E402

norm = lambda s: re.sub(r"[\W_]+", "", s.lower())
DEPTH = 100
POOL = 5


def questions() -> list[dict]:
    out = []
    for split in ("dev", "heldout"):
        for f in sorted(HERE.glob(f"{split}_*.yaml")):
            for q in yaml.safe_load(f.read_text()):
                out.append({**q, "split": split})
    ids = [q["id"] for q in out]
    assert len(ids) == len(set(ids)), "two questions share an id"
    return out


def resolve(work: Path) -> None:
    con = sqlite3.connect(work / "lib.db")
    text: dict[str, list] = {}
    for name, pid, t in con.execute("SELECT f.name,p.pid,p.text FROM passages p JOIN files f USING(file_id) ORDER BY pid"):
        text.setdefault(name, []).append((pid, norm(t)))
    gold, lost = {}, []
    for q in questions():
        for kind in ("evidence", "misleading"):
            for e in q.get(kind) or []:
                rows, n = text.get(e["file"], []), norm(e["quote"])
                pids = [p for p, t in rows if n in t]
                if not pids:  # a quotation that runs over a passage break
                    for a, b in zip(rows, rows[1:]):
                        if n in a[1] + b[1]:
                            pids = [a[0], b[0]]
                            break
                if not pids:
                    half = n[: len(n) // 2], n[len(n) // 2:]
                    pids = [p for p, t in rows if len(half[0]) > 20 and (half[0] in t or half[1] in t)][:2]
                if not pids:
                    lost.append((q["id"], kind, e["file"], e["quote"][:80]))
                gold.setdefault(q["id"], {}).setdefault(kind, []).append({"pids": pids, "grade": e.get("grade")})
    (work / "gold.json").write_text(json.dumps(gold))
    n = sum(len(v) for g in gold.values() for v in g.values())
    print(len(questions()), "questions;", n, "quotations;", len(lost), "not found in a passage")
    for x in lost:
        print("  LOST", *x)


def embed_queries(work: Path, texts: list[str], model: str) -> dict[str, np.ndarray]:
    f = work / f"qv_{model.split('/')[-1]}.npz"
    have = dict(np.load(f)) if f.exists() else {}
    key = lambda t: hashlib.md5(t.encode()).hexdigest()
    new = [t for t in dict.fromkeys(texts) if key(t) not in have]
    if new:
        from hl.embed import PREFIX, load
        m = load(model, 3)
        v = m.encode([PREFIX.get(model, ("", ""))[0] + t for t in new], batch_size=8, normalize_embeddings=True)
        have.update({key(t): x for t, x in zip(new, v.astype(np.float32))})
        np.savez(f, **have)
    return {t: have[key(t)] for t in texts}


def run(work: Path) -> None:
    """Every route sees the same questions. H and K routes use only the person's own words.

    Routes up to Q7 leave out passages under editorial headings; Q8 and Q9 search everything.
    """
    views = {n: work / d for n, d in (("raw", "bge_raw"), ("head", "bge_head"), ("e5", "e5")) if (work / d / "all.npz").exists()}
    lib = Library(work / "lib.db", views)
    bm25, dense = partial(lib.bm25, source_only=True), partial(lib.dense, source_only=True)
    qs = questions()
    interp = json.loads((work / "interpretations.json").read_text())
    f = work / "interpretations_cheap.json"
    cheap = json.loads(f.read_text()) if f.exists() else {}
    recs = load_records(lib.con)
    rec_db = sqlite3.connect(":memory:")
    rec_db.execute("CREATE VIRTUAL TABLE r USING fts5(t, tokenize='porter unicode61 remove_diacritics 2')")
    rec_db.executemany("INSERT INTO r(rowid,t) VALUES(?,?)", [(i + 1, r["text"]) for i, r in enumerate(recs)])
    need = []
    for q in qs:
        i = interp[q["id"]]
        need += [q["question"], i["standalone"], i["passage"], *i["phrasings"]]
        if c := cheap.get(q["id"]):
            need += [c["standalone"], c["passage"], *c["phrasings"]]
    V = embed_queries(work, need, "BAAI/bge-m3")
    E = embed_queries(work, [q["question"] for q in qs], "intfloat/multilingual-e5-small") if "e5" in views else {}
    RV = embed_queries(work, [r["text"][:1500] for r in recs], "BAAI/bge-m3")
    rmat = np.stack([RV[r["text"][:1500]] for r in recs])
    runs: dict[str, dict] = {}
    cost: dict[str, float] = {}

    def put(name, qid, fn):
        t = time.time()
        runs.setdefault(name, {})[qid] = fn()[:DEPTH]
        cost[name] = cost.get(name, 0) + time.time() - t

    for q in qs:
        qid, text, i = q["id"], q["question"], interp[q["id"]]
        lim = i.get("limits")
        bm = {}
        put("K0 keyword, plain", qid, lambda: lib.bm25(text, table="fts", head=0))
        put("K1 keyword, stemmed+headings", qid, lambda: bm.setdefault("t", bm25(text)))
        if "e5" in views:
            put("M0 meaning, old small model", qid, lambda: dense(E[text], "e5"))
        if "raw" in views:
            put("M1 meaning, passage only", qid, lambda: dense(V[text], "raw"))
        put("M2 meaning, with heading line", qid, lambda: dense(V[text], "head"))
        put("H1 hybrid", qid, lambda: rrf([bm25(text), dense(V[text], "head")]))

        def by_records():
            w = words(text)
            kw = [r - 1 for (r,) in rec_db.execute("SELECT rowid FROM r WHERE r MATCH ? ORDER BY bm25(r) LIMIT 30",
                                                   (" OR ".join(f'"{x}"' for x in w) or '"zzz"',))]
            dn = [int(x) for x in np.argsort(-(rmat @ V[text]))[:30]]
            return list(dict.fromkeys(p for r in rrf([kw, dn]) for p in recs[r]["pids"]))

        put("R1 existing records only", qid, by_records)
        put("R2 records + hybrid", qid, lambda: rrf([by_records()[:20], runs["H1 hybrid"][qid]], weights=[0.5, 1]))
        put("Q1 interpreted question, one form", qid, lambda: rrf([bm25(i["standalone"]), dense(V[i["standalone"]], "head")]))

        def expanded(limits=None, texts=None):
            ls = []
            for t in texts or [i["standalone"], i["passage"], *i["phrasings"]]:
                ls += [bm25(t, limits=limits), dense(V[t], "head", limits=limits)]
            return rrf(ls)

        put("Q2 interpreted, several searches", qid, expanded)
        put("Q3 interpreted + date/voice limits", qid, lambda: expanded(lim))
        put("Q4 interpreted, keyword only", qid, lambda: rrf([bm25(t) for t in [i["standalone"], i["passage"], *i["phrasings"]]]))
        put("Q5 interpreted, meaning only", qid, lambda: rrf([dense(V[t], "head") for t in [i["standalone"], i["passage"], *i["phrasings"]]]))

        put("Q6 interpreted, no imagined passage", qid, lambda: expanded(texts=[i["standalone"], *i["phrasings"]]))
        put("Q7 imagined passage only", qid, lambda: expanded(texts=[i["passage"]]))

        def foreign():
            other = {m[5] for m in lib.meta.values()} - {"eng"}
            return rrf([dense(V[t], "head", n=40, langs=other) for t in [i["standalone"], i["passage"], *i["phrasings"]]])

        def everything(x):
            texts = [text, x["standalone"], x["passage"], *x["phrasings"]]
            return rrf([l for t in texts for l in (lib.bm25(t), lib.dense(V[t], "head"))])

        put("Q8 restated + own words, nothing hidden", qid, lambda: everything(i))
        if qid in cheap:
            put("Q9 as Q8, restated by a cheap model", qid, lambda: everything(cheap[qid]))
        put("X1 other-language shelf", qid, foreign)
    for f in sorted(work.glob("rerank_*.json")):
        runs.update(json.loads(f.read_text()))
    (work / "runs.json").write_text(json.dumps(runs))
    (work / "timing.json").write_text(json.dumps({k: round(v / len(qs) * 1000) for k, v in cost.items()}))
    print({k: f"{round(v / len(qs) * 1000)} ms" for k, v in cost.items()})


def pool(work: Path, split: str | None = None, only: list[str] | None = None) -> None:
    """Top results of every route (or of the routes named in `only`), plus the authors' own evidence and decoys, shuffled and unmarked."""
    runs = {k: v for k, v in json.loads((work / "runs.json").read_text()).items() if not only or k.split()[0] in only or k in only}
    gold = json.loads((work / "gold.json").read_text())
    done = json.loads((work / "judged.json").read_text()) if (work / "judged.json").exists() else {}
    lib = Library(work / "lib.db")
    out = work / "judge"
    (out / "in").mkdir(parents=True, exist_ok=True)
    (out / "out").mkdir(exist_ok=True)
    tag = str(len(list((out / "in").glob("*"))) and int(time.time()))
    total, manifest = 0, []
    for q in [q for q in questions() if not split or q["split"] == split]:
        want = {p for r in runs.values() for p in r.get(q["id"], [])[:POOL]}
        want |= {p for kind in gold.get(q["id"], {}).values() for e in kind for p in e["pids"]}
        want -= {int(p) for p in done.get(q["id"], {})}
        pids = sorted(want)
        random.Random(q["id"]).shuffle(pids)
        for part in range(0, len(pids), 24):
            chunk = pids[part:part + 24]
            total += len(chunk)
            lim = q.get("limits") or {}
            lines = [f"QUESTION: {q['question']}"]
            if q.get("context"):
                lines.append("EARLIER IN THE CONVERSATION: " + " / ".join(map(str, q["context"])))
            lines += [f"WHAT THE PERSON WANTS: {q['seeking']}", f"WHAT COUNTS AS AN ANSWER: {q['responsive_answer']}",
                      f"LIMITS SET BY THE QUESTION: {json.dumps(lim, ensure_ascii=False)}", ""]
            for n, pid in enumerate(chunk, 1):
                r = lib.row(pid)
                lines += [f"[{n}] {r['author']}, {r['year_from']}-{r['year_to']}, {r['place']} ({r['stance']}; {r['lang']}) {r['section'][-120:]}",
                          r["text"][:2200], ""]
            name = f"{q['id']}.{part // 24}{'.' + tag if tag != '0' else ''}"
            (out / "in" / f"{name}.txt").write_text("\n".join(lines))
            manifest.append({"name": name, "qid": q["id"], "pids": chunk})
    old = json.loads((out / "manifest.json").read_text()) if (out / "manifest.json").exists() else []
    (out / "manifest.json").write_text(json.dumps(old + manifest))
    print(len(manifest), "sheets;", total, "question-passage pairs")


def collect(work: Path) -> dict:
    judged: dict[str, dict] = {}
    missing = []
    for m in json.loads((work / "judge" / "manifest.json").read_text()):
        f = work / "judge" / "out" / f"{m['name']}.json"
        if not f.exists():
            missing.append(m["name"])
            continue
        g = json.loads(f.read_text())
        for n, pid in enumerate(m["pids"], 1):
            v = g.get(str(n))
            if v is None:
                missing.append(f"{m['name']}[{n}]")
            else:
                judged.setdefault(m["qid"], {})[str(pid)] = v if isinstance(v, dict) else {"g": v}
    (work / "judged.json").write_text(json.dumps(judged))
    if missing:
        print("missing judgments:", len(missing), missing[:10])
    return judged


def metrics(ranked: list[int], g: dict[int, int], k=10) -> dict:
    best = sorted(g.values(), reverse=True)[:k]
    gain = lambda xs: sum((2 ** x - 1) / math.log2(i + 2) for i, x in enumerate(xs))
    got = [g.get(p, 0) for p in ranked[:k]]
    rel3 = {p for p, x in g.items() if x == 3}
    return {"ndcg10": gain(got) / gain(best) if gain(best) else 0,
            "direct_top5": float(any(x == 3 for x in got[:5])), "useful_top5": float(any(x >= 2 for x in got[:5])),
            "first_direct": float(got[:1] == [3]), "useful_of_10": sum(x >= 2 for x in got) / k,
            "topical_only_of_5": sum(x == 1 for x in got[:5]) / 5,
            "recall50_direct": len(rel3 & set(ranked[:50])) / len(rel3) if rel3 else float("nan"),
            "unjudged_of_10": sum(p not in g for p in ranked[:k]) / k}


def score(work: Path, split: str | None) -> None:
    judged = collect(work)
    runs = json.loads((work / "runs.json").read_text())
    qs = [q for q in questions() if not split or q["split"] == split]
    G = {q["id"]: {int(p): v["g"] for p, v in judged.get(q["id"], {}).items()} for q in qs}
    ok = [q["id"] for q in qs if any(x >= 2 for x in G[q["id"]].values())]
    print(f"\n{split or 'all'}: {len(qs)} questions, {len(ok)} with at least one useful passage found by anyone")
    cols = ["direct_top5", "useful_top5", "first_direct", "ndcg10", "useful_of_10", "topical_only_of_5", "recall50_direct", "unjudged_of_10"]
    print("route".ljust(40), *[c[:12].rjust(13) for c in cols])
    table = {}
    for name in sorted(runs):
        per = {i: metrics(runs[name][i], G[i]) for i in ok if i in runs[name]}
        if not per:
            continue
        table[name] = {c: float(np.nanmean([m[c] for m in per.values()])) for c in cols}
        table[name]["n"] = len(per)
        table[name]["per"] = per
        print(name.ljust(40), *[f"{table[name][c]:13.2f}" for c in cols], f"n={len(per)}")
    (work / f"score_{split or 'all'}.json").write_text(json.dumps(table))


def compare(work: Path, split: str, base: str, other: str) -> None:
    """Paired difference on the same questions, resampling whole families because questions in one family are alike."""
    t = json.loads((work / f"score_{split}.json").read_text())
    fam = {q["id"]: q["family"] for q in questions()}
    pick = lambda start: next(k for k in sorted(t) if k.startswith(start))
    a, b = pick(base), pick(other)
    ids = [i for i in t[a]["per"] if i in t[b]["per"]]
    groups: dict[str, list[str]] = {}
    for i in ids:
        groups.setdefault(fam[i], []).append(i)
    rng = random.Random(1)
    print(f"{b}  minus  {a}   ({len(ids)} questions, {len(groups)} families)")
    for c in ("direct_top5", "useful_top5", "ndcg10"):
        d = {i: t[b]["per"][i][c] - t[a]["per"][i][c] for i in ids}
        means = []
        for _ in range(5000):
            s = [d[i] for g in rng.choices(list(groups), k=len(groups)) for i in groups[g]]
            means.append(sum(s) / len(s))
        means.sort()
        print(f"  {c:12s} {sum(d.values()) / len(d):+.2f}   95% range {means[125]:+.2f} to {means[4875]:+.2f}"
              f"   better on {sum(x > 1e-9 for x in d.values())}, worse on {sum(x < -1e-9 for x in d.values())}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["resolve", "run", "pool", "score", "compare"])
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--split")
    ap.add_argument("--only", nargs="*", help="pool: routes to judge, by short name (H1 Q2) or full name; default all")
    ap.add_argument("--routes", nargs=2, help="compare: the start of two route names, the baseline first")
    a = ap.parse_args()
    if a.cmd == "score":
        score(a.work, a.split)
    elif a.cmd == "compare":
        compare(a.work, a.split, *a.routes)
    else:
        {"resolve": resolve, "run": run, "pool": lambda w: pool(w, a.split, a.only)}[a.cmd](a.work)
