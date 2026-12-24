"""Joins results/offers.json with relevance/labels.yaml. Writes results/table.md and results/summary.json. No engine import."""
import json
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
offers = json.loads((HERE / "results/offers.json").read_text())
labels = yaml.safe_load((HERE / "relevance/labels.yaml").read_text())
KINDS = ("direct", "complementary", "qualification")
short = lambda rid: rid.removeprefix("lpc.")


def judged(qid, ids):
    kind = {r: k for k in KINDS for r in labels[qid].get(k) or []}
    return {r: kind.get(short(r), "irrelevant") for r in ids}


summary, detail = {}, {}
for arm in next(iter(offers.values()))["arms"]:
    total = Counter()
    for qid, o in offers.items():
        ids, base = o["arms"][arm]["offered"], o["arms"]["A0_baseline"]["offered"]
        got, was = judged(qid, ids), judged(qid, base)
        count = Counter(got.values())
        direct = labels[qid].get("direct") or []
        ranks = [i + 1 for i, r in enumerate(ids) if got[r] == "direct"]
        row = {**{k: count[k] for k in (*KINDS, "irrelevant")}, "direct_known": len(direct), "first_direct_rank": min(ranks, default=None),
               "relevant_lost": [short(r) for r in base if was[r] != "irrelevant" and r not in ids],
               "relevant_gained": [short(r) for r in ids if got[r] != "irrelevant" and r not in base],
               "irrelevant_gained": sum(got[r] == "irrelevant" and r not in base for r in ids),
               "records": len(ids), "block_chars": o["arms"][arm]["block_chars"]}
        detail.setdefault(qid, {})[arm] = row
        total.update({k: count[k] for k in (*KINDS, "irrelevant")})
        total["questions_with_a_direct_record"] += bool(count["direct"])
        total["direct_first"] += row["first_direct_rank"] == 1
        total["relevant_lost"] += len(row["relevant_lost"])
        total["relevant_gained"] += len(row["relevant_gained"])
        total["irrelevant_gained"] += row["irrelevant_gained"]
        total["records"] += len(ids)
        total["block_chars"] += row["block_chars"]
    summary[arm] = dict(total) | {"relevant_share": round(1 - total["irrelevant"] / total["records"], 3)}
known = {k: sum(len(l.get(k) or []) for l in labels.values()) for k in KINDS}

wrong = json.loads((HERE / "results/misroute.json").read_text())
kept = had = direct_kept = direct_had = 0
for w in wrong:
    base = offers[w["id"]]["arms"]["A0_baseline"]["offered"]
    relevant = [r for r, k in judged(w["id"], base).items() if k != "irrelevant"]
    direct = [r for r, k in judged(w["id"], base).items() if k == "direct"]
    had, kept = had + len(relevant), kept + sum(r in w["offered"] for r in relevant)
    direct_had, direct_kept = direct_had + len(direct), direct_kept + sum(r in w["offered"] for r in direct)
summary["misrouted"] = {"runs": len(wrong), "baseline_relevant_kept": f"{kept}/{had}", "baseline_direct_kept": f"{direct_kept}/{direct_had}"}
summary["labelled"] = known
(HERE / "results/summary.json").write_text(json.dumps({"summary": summary, "by_question": detail}, indent=1))

lines = ["| Q | Question | Direct: base → proposed | Complementary | Qualification | Not relevant | Relevant gained | Relevant lost | Chars |",
         "|---|---|---|---|---|---|---|---|---|"]
for qid, arms in detail.items():
    a, b = arms["A0_baseline"], arms["B_proposed"]
    pair = lambda k: f"{a[k]} → {b[k]}"
    lines.append(f"| {qid[-2:]}{'' if offers[qid]['gained_record'] else ' (control)'} | {offers[qid]['question']} | {pair('direct')} of {a['direct_known']} | {pair('complementary')} | "
                 f"{pair('qualification')} | {pair('irrelevant')} | {', '.join(b['relevant_gained']) or '–'} | {', '.join(b['relevant_lost']) or '–'} | {a['block_chars']} → {b['block_chars']} |")
(HERE / "results/table.md").write_text("\n".join(lines) + "\n")
print(json.dumps(summary, indent=0))
print("\n".join(lines))
