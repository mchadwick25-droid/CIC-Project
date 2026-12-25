"""Builds the blind judging sheet: for each question, every record any arm offered, every record a map lists for the
question's sub-question, and the ten best by an independent text search. Shuffled; nothing says where a record came from.
Usage: pool.py latin | others"""
import json, math, random, re, sys
from collections import Counter
from pathlib import Path
import os
from common import HERE, World, held, map_a, map_b, reviewed_lpc, built_map
from engine.m4.evidence import _FLOOR_TYPES, _fallback_search_text, _head_text
from engine.prose import content_words

OFFERABLE = {*_FLOOR_TYPES, "honest_limit"}
SHEETS = Path(os.environ["W3_SCRATCH"])


def tokens(text):
    return [re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 5 else w for w in re.findall(r"[a-z]+", text.lower()) if w in content_words(w)]


def search(world, text, k=10):
    """BM25 over a record's speakable text, meaning and hints; no engine ranking involved."""
    if not hasattr(world, "bm"):
        docs = {}
        for rid, r in world.records.items():
            if r.get("record_type") in OFFERABLE:
                hints = " ".join((r.get("retrieval") or {}).get("retrieve_when") or [])
                docs[rid] = Counter(tokens(" ".join([_fallback_search_text(r), hints, (r.get("use_note") or {}).get("means") or ""])))
        world.bm = docs, Counter(t for d in docs.values() for t in d), sum(sum(d.values()) for d in docs.values()) / len(docs)
    docs, df, avg = world.bm
    def score(d):
        n = sum(d.values())
        return sum(math.log(1 + (len(docs) - df[t] + .5) / (df[t] + .5)) * d[t] * 2.2 / (d[t] + 1.2 * (.25 + .75 * n / avg)) for t in set(tokens(text)) if t in d)
    return [rid for rid in sorted(docs, key=lambda i: (-score(docs[i]), i))[:k] if score(docs[rid]) > 0]


def clip(s, n):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def line(world, rid, short=False):
    r = world.records[rid]
    note = r.get("use_note") or {}
    guards = list(r.get("claim_guards") or []) + list(note.get("not_for") or [])
    out = f"{clip(_head_text(r), 250)}"
    if note.get("means"):
        out += f" | MEANS {clip(note['means'], 165)}"
    if short:
        out = clip(_head_text(r), 170) + (f" | MEANS {clip(note['means'], 150)}" if note.get("means") else "")
    elif guards:
        out += f" | NOT {clip('; '.join(map(str, guards)), 95)}"
    return out


def write(name, items):
    """items: (key, world, question text, set of record ids)"""
    rng, sheet, rows = random.Random(f"w3-{name}-2026-12-25"), [], []
    for key, world, text, ids in items:
        ids = sorted(i for i in ids if not held(i) and world.records[i].get("record_type") in OFFERABLE)
        rng.shuffle(ids)
        sheet.append(f"\n### {key} | {text}")
        for n, rid in enumerate(ids, 1):
            rows.append([key, n, rid])
            sheet.append(f"{n}. [{rid.split('.', 1)[1]}] {line(world, rid, name == 'others')}")
    (SHEETS / f"sheet_{name}.txt").write_text("\n".join(sheet) + "\n")
    (SHEETS / f"key_{name}.json").write_text(json.dumps(rows))
    print(name, "questions", len(items), "pairs", len(rows), "characters", len("\n".join(sheet)))


if __name__ == "__main__" and sys.argv[1] == "latin":
    w, side = World("lpc"), reviewed_lpc()
    a, b = map_a(side)["subquestions"], map_b(side)["subquestions"]
    items = []
    for qid, e in json.loads((HERE / "results/latin_offers.json").read_text()).items():
        ids = {i for arm in e["arms"].values() for i in arm["ids"]}
        for m in (a, b):
            ids |= set(m[e["sub"]].get("records") or [])
        ids |= set(search(w, e["text"]))
        items.append((qid[-2:], w, e["text"], {i for i in ids if i in w.records}))
    write("latin", items)

if __name__ == "__main__" and sys.argv[1] == "others":
    from common import WORLDS
    offers = json.loads((HERE / "results/worlds_offers.json").read_text())
    rng = random.Random("w3-design-2026-12-25")
    deck = []
    while len(deck) < 4 * len(WORLDS):               # balanced: every question is used before any is used again
        deal = [f"{i:02d}" for i in range(1, 21)]
        rng.shuffle(deal)
        deck += deal
    items, withheld = [], 0
    for n, code in enumerate(WORLDS):
        w = World(code)
        for q in sorted(deck[4 * n:4 * n + 4]):
            e = offers[code]["questions"][q]
            ids = {i for a in e["arms"].values() for i in a["ids"]} | set(e["mapped_fixed"]) | set(search(w, e["text"], 5))
            withheld += sum(map(held, ids))
            items.append((f"{code}-{q}", w, e["text"], {i for i in ids if i in w.records}))
    print("records under blind review left out of the sheet:", withheld)
    write("others", items)
