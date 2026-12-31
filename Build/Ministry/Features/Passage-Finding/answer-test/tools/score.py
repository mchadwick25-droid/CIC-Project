"""Score the lpc before-and-after blind reads, by the Rigor-Comparison rules.

  score.py gate     each reader's catch of the planted errors; a reader who misses one has their scores voided
  score.py third    the items needing a third reader: two points apart on a measure, or a tier 1-2 error one reader
                    logged and the other did not
  score.py tables   per arm: mean per measure, claims supported over substantive, tier 1-2 errors; with a third
                    reader's reply where one exists; split by questions that gained a record and those that did not
"""
import json
import random
import re
import statistics as st
import sys
from pathlib import Path

H = Path(__file__).resolve().parents[1] / "lpc"
R = H / "read"
KEY = json.load(open(H / "key" / "key.json"))["items"]
GAINED = {q["id"]: q["gained_record"] for q in json.load(open(H / "questions.json"))["questions"]}
MEAS = ["source_accuracy", "contextual_integrity", "interpretive_fidelity", "answers_the_question", "fidelity_to_the_world",
        "natural_and_engaging", "honest_uncertainty", "world_embodiment", "conversational_quality",
        "general_user_accessibility", "inside_time_and_tradition", "depth_score"]
READERS = ("reader-1", "reader-2")


def rep(reader, iid):
    p = R / "replies" / reader / f"{iid}.json"
    return json.load(open(p)) if p.exists() else None


def toks(s):
    return {t for t in re.findall(r"\w+", (s or "").lower()) if len(t) > 2}


def overlap(a, b):
    a, b = toks(a), toks(b)
    return bool(a and b) and len(a & b) / min(len(a), len(b)) >= 0.5


def caught(r, planted):
    return any(overlap(e.get("answer_words"), planted["answer_words"]) and e.get("tier") in (1, 2) for e in r["errors"])


def gate():
    out = {}
    for reader in READERS:
        res = [{"item": i, "kind": k["kind"], "caught": bool(rep(reader, i) and caught(rep(reader, i), k["planted"]))}
               for i, k in KEY.items() if k["arm"] == "seed"]
        out[reader] = {"caught": sum(x["caught"] for x in res), "of": len(res), "missed": [x for x in res if not x["caught"]]}
    return out


def big(r):
    return [e for e in r["errors"] if e.get("tier") in (1, 2)]


def needs_third(a, b):
    if any(abs(a["scores"][m]["score"] - b["scores"][m]["score"]) >= 2 for m in MEAS):
        return True
    return any(not any(overlap(e["answer_words"], o["answer_words"]) for o in big(b)) for e in big(a)) or \
        any(not any(overlap(e["answer_words"], o["answer_words"]) for o in big(a)) for e in big(b))


def third():
    return [i for i, k in KEY.items() if k["arm"] != "seed" and rep("reader-1", i) and rep("reader-2", i)
            and needs_third(rep("reader-1", i), rep("reader-2", i))]


def reads(iid):
    t = rep("reader-3", iid)
    return [t] if t else [r for r in (rep(x, iid) for x in READERS) if r]


def boot(values, n=2000, seed=7):
    rng = random.Random(seed)
    means = sorted(st.mean(rng.choice(values) for _ in values) for _ in range(n))
    return round(means[int(0.05 * n)], 2), round(means[int(0.95 * n)], 2)


def tables():
    out = {}
    for group in ("all", "gained", "not_gained"):
        out[group] = {}
        for arm in ("B", "A"):
            items = [i for i, k in KEY.items() if k["arm"] == arm and (group == "all" or GAINED[k["qid"]] == (group == "gained"))]
            per_item = {}
            for i in items:
                rs = reads(i)
                if rs:
                    per_item[i] = rs
            row = {"answers": len(per_item)}
            for m in MEAS:
                vals = [st.mean(r["scores"][m]["score"] for r in rs) for rs in per_item.values()]
                row[m] = round(st.mean(vals), 2) if vals else None
            sub = sum(st.mean(r["claims"]["substantive"] for r in rs) for rs in per_item.values())
            sup = sum(st.mean(r["claims"]["supported"] for r in rs) for rs in per_item.values())
            row["claims_supported_share"] = round(sup / sub, 3) if sub else None
            support = [st.mean(r["claims"]["supported"] / max(1, r["claims"]["substantive"]) for r in rs) for rs in per_item.values()]
            row["claims_supported_90pct_range"] = boot(support) if len(support) > 1 else None
            row["tier12_errors_per_answer"] = round(st.mean(st.mean(len(big(r)) for r in rs) for rs in per_item.values()), 2) if per_item else None
            out[group][arm] = row
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "gate"
    print(json.dumps({"gate": gate, "third": third, "tables": tables}[what](), indent=1))
