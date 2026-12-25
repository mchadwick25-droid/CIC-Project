"""The same 20 questions, with the same saved reader inputs, in the eleven other constructed worlds. Writes results/worlds_offers.json.
Maps: as_built = what tools/build_answers_sidecar.py makes today; fixed = the same tool accepting every rendered layer code.
The label is the question's own sub-question (a best case, not observed reader behavior)."""
import json
from multiprocessing import get_context
from common import HERE, WORLDS, World, built_map, december
ROWS = december()

def one(code):
    w = World(code)
    m0, m1 = built_map(code, w.records, False), built_map(code, w.records, True)
    c0, c1 = w.merged(m0), w.merged(m1)
    n = lambda m: (sum(bool(s["records"]) for s in m["subquestions"].values()), sum(len(s["records"]) for s in m["subquestions"].values()))
    out = {"maps": {"as_built": n(m0), "fixed": n(m1)}, "questions": {}}
    for q in ROWS:
        a = {"T_today": w.offer("today", w.coverage, q["text"], q["asks"], q["kind"], None)}
        for engine in "AB":
            a[f"{engine}_as_built"] = w.offer(engine, c0, q["text"], q["asks"], q["kind"], q["sub"])
            a[f"{engine}_fixed"] = w.offer(engine, c1, q["text"], q["asks"], q["kind"], q["sub"])
        out["questions"][q["id"][-2:]] = {"text": q["text"], "sub": q["sub"], "mapped_as_built": m0["subquestions"][q["sub"]]["records"], "mapped_fixed": m1["subquestions"][q["sub"]]["records"], "arms": a}
    return code, out

if __name__ == "__main__":
    with get_context("fork").Pool(4) as p:
        res = dict(p.map(one, WORLDS, chunksize=1))
    (HERE / "results/worlds_offers.json").write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    print("world: sub-questions mapped (records) as built -> fixed | of 20 questions, mapped as built -> fixed | mapped but not offered today | mean chars today, B as built, B fixed, A fixed")
    for code, r in res.items():
        qs = r["questions"].values()
        miss = sum(len(set(q["mapped_fixed"]) - set(q["arms"]["T_today"]["ids"])) for q in qs)
        ch = [round(sum(q["arms"][a]["chars"] for q in qs) / 20) for a in ("T_today", "B_as_built", "B_fixed", "A_fixed")]
        print(code, r["maps"]["as_built"], "->", r["maps"]["fixed"], "|", sum(bool(q["mapped_as_built"]) for q in qs), "->", sum(bool(q["mapped_fixed"]) for q in qs), "|", miss, "|", ch)
