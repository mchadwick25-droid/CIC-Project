"""Every arm on the 20 December questions, same commit, same saved reader inputs. Writes results/latin_offers.json."""
import json
from common import HERE, World, december, map_a, map_b, reviewed_lpc

w, rows, side = World("lpc"), december(), reviewed_lpc()
MAPS = {"none": w.coverage, "reviewed": w.merged(side), "A": w.merged(map_a(side)), "A19": w.merged(map_a(side, judged=False)), "B": w.merged(map_b(side))}
ARMS = {  # arm: (engine, map)
    "T_today": ("today", "none"),
    "R_router_only": ("today", "reviewed"),
    "A_solution": ("A", "A"),
    "AF_strict_option": ("AF", "A"),
    "B_solution": ("B", "B"),
    "X_mapA_engineB": ("B", "A"),
    "X_mapB_engineA": ("A", "B"),
    "X_reviewed_engineA": ("A", "reviewed"),
    "X_reviewed_engineB": ("B", "reviewed"),
}
out, same = {}, 0
for q in rows:
    entry = {"text": q["text"], "sub": q["sub"], "arms": {}}
    for arm, (engine, m) in ARMS.items():
        sub = None if m == "none" else "C5.S8a" if m == "A" and q["id"] == "lpc-pf-12" else q["sub"]
        entry["arms"][arm] = w.offer(engine, MAPS[m], q["text"], q["asks"], q["kind"], sub)
    entry["arms"]["A_parent_label"] = w.offer("A", MAPS["A"], q["text"], q["asks"], q["kind"], q["sub"])
    entry["baseline_equals_december"] = entry["arms"]["T_today"]["ids"] == q["saved"]
    same += entry["baseline_equals_december"]
    out[q["id"]] = entry
(HERE / "results/latin_offers.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print("today equals December's saved offer:", same, "of", len(rows))
for arm in next(iter(out.values()))["arms"]:
    a = [e["arms"][arm] for e in out.values()]
    print(f"{arm:22} records {sum(len(x['ids']) for x in a):4} max {max(len(x['ids']) for x in a):3} chars {sum(x['chars'] for x in a):7} filled {sum(len(x['filled']) for x in a)}")
