"""How much of the text can a question reach? Random passages that nobody chose, and whether each way of searching finds them again.

python evaluation/reach.py pick  --work DIR --db FULL.db --inventory files.csv     in/<n>.txt, 20 passages each, for a question writer
python evaluation/reach.py blind --work DIR                                         asked/<n>.json -> restate/<n>.json, with no passage shown
python evaluation/reach.py find  --work DIR --db FULL.db [--cards CARDS.db] [--meaning DIR] [--part 0 --parts 4]
python evaluation/reach.py score --work DIR --inventory files.csv
A passage counts as reached when it, or the passage just before or after it, is in the list.
"""
import argparse
import csv
import json
import random
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hl.ingest import clean  # noqa: E402
from hl.store import TEXTS  # noqa: E402

GROUPS = {"English": (80, {"eng", "enm", "ang", "sco"}), "Latin": (60, {"lat"}), "French": (40, {"fra", "frm", "fro"}),
          "Greek": (40, {"grc", "ell"}), "German": (30, {"deu", "gmh", "nds"}), "other languages": (50, None)}
ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["pick", "blind", "find", "score"])
ap.add_argument("--work", type=Path, required=True)
ap.add_argument("--db", type=Path)
ap.add_argument("--inventory", type=Path)
ap.add_argument("--cards", type=Path)
ap.add_argument("--meaning", type=Path)
ap.add_argument("--part", type=int, default=0)
ap.add_argument("--parts", type=int, default=1)
ap.add_argument("--depth", type=int, default=100)
a = ap.parse_args()
for d in ("in", "asked", "restate", "restated"):
    (a.work / d).mkdir(parents=True, exist_ok=True)


def group(lang: str) -> str:
    return next((g for g, (_, codes) in GROUPS.items() if codes and lang in codes), "other languages")


if a.cmd == "pick":
    con, rng = sqlite3.connect(a.db), random.Random(1517)
    lang = {Path(r["path"]).name: r["languages"].split("+")[0] for r in csv.DictReader(a.inventory.open())}
    spans, total = defaultdict(list), defaultdict(int)
    for fid, name, lo, hi in con.execute("SELECT f.fid,f.name,min(pid),max(pid) FROM passages p JOIN files f USING(fid) GROUP BY f.fid"):
        g = group(lang[name])
        spans[g].append((lo, hi, name))
        total[g] += hi - lo + 1
    picked = []
    for g, (n, _) in GROUPS.items():
        for lo, hi, name in rng.choices(spans[g], weights=[h - l + 1 for l, h, _ in spans[g]], k=n):
            picked.append({"pid": rng.randint(lo, hi), "group": g, "file": name, "lang": lang[name]})
    rng.shuffle(picked)
    (a.work / "picked.json").write_text(json.dumps({"share": {g: t / sum(total.values()) for g, t in total.items()}, "passages": picked}))
    for i in range(0, len(picked), 20):
        out = []
        for n, p in enumerate(picked[i:i + 20], i):
            title, fmt = con.execute("SELECT title,format FROM files WHERE name=?", (p["file"],)).fetchone()
            raw = (TEXTS / p["file"]).read_text(encoding="utf-8", errors="replace", newline="")
            out.append(f"PASSAGE {n} | {title[:140]} | {p['lang']}")
            for q, s, e in con.execute('SELECT p.pid,p.start,p."end" FROM passages p JOIN files f USING(fid) WHERE f.name=? AND pid BETWEEN ? AND ?', (p["file"], p["pid"] - 1, p["pid"] + 1)):
                out.append(f"{'THE PASSAGE' if q == p['pid'] else 'before' if q < p['pid'] else 'after'}: {clean(raw[s:e], fmt != 'plain')}")
            out.append("")
        (a.work / "in" / f"{i // 20}.txt").write_text("\n".join(out))
    print(len(picked), dict(total))
    sys.exit()

asked = {k: v for f in (a.work / "asked").glob("*.json") for k, v in json.loads(f.read_text()).items()}
good = sorted((k for k, v in asked.items() if v.get("question")), key=int)
if a.cmd == "blind":
    for i in range(0, len(good), 15):
        (a.work / "restate" / f"{i // 15}.json").write_text(json.dumps([{"id": k, "earlier_turns": [], "question": asked[k]["question"]} for k in good[i:i + 15]], ensure_ascii=False, indent=1))
    print(len(good), "questions;", len(asked) - len(good), "passages held nothing to ask about")
    sys.exit()

picked = json.loads((a.work / "picked.json").read_text())
if a.cmd == "find":
    from hl.reach import Library  # noqa: E402
    lib = Library(a.db, a.cards, a.meaning)
    restated = {k: v for f in (a.work / "restated").glob("*.json") for k, v in json.loads(f.read_text()).items()}
    lib.prepare([(asked[k]["question"], restated[k]) for k in good[a.part::a.parts]], a.depth)
    ranks = {}
    for k in good[a.part::a.parts]:
        pid = picked["passages"][int(k)]["pid"]
        ranks[k] = {name: next((n for n, x in enumerate(order[:a.depth], 1) if abs(x - pid) <= 1), None)
                    for name, order in lib.every_way(asked[k]["question"], restated[k], a.depth).items()}
    (a.work / f"ranks{a.part}.json").write_text(json.dumps(ranks))
    print(len(ranks), "asked")
else:
    ranks = {k: v for f in a.work.glob("ranks*.json") for k, v in json.loads(f.read_text()).items()}
    ways = list(next(iter(ranks.values())))
    for depth in (25, 100):
        print(f"\nreached in the first {depth}")
        print(f"{'':30}" + "".join(f"{g[:8]:>10}" for g in GROUPS) + f"{'whole':>10}")
        for w in ways:
            row = {}
            for g in GROUPS:
                ks = [k for k in ranks if picked["passages"][int(k)]["group"] == g]
                row[g] = sum((ranks[k][w] or 999) <= depth for k in ks) / max(1, len(ks))
            print(f"{w:30}" + "".join(f"{100 * row[g]:>9.0f}%" for g in GROUPS) + f"{100 * sum(row[g] * picked['share'][g] for g in GROUPS):>9.0f}%")
    empty = {g: sum(1 for k, v in asked.items() if not v.get("question") and picked["passages"][int(k)]["group"] == g) / n for g, (n, _) in GROUPS.items()}
    print("\nheld nothing to ask about:", {g: f"{100 * x:.0f}%" for g, x in empty.items()}, "whole:", f"{100 * sum(x * picked['share'][g] for g, x in empty.items()):.0f}%")
