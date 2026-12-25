"""Lists, per question, what bears on its failure: coverage layer, records mapped, relevant records left out and why. Printed for the reader who assigns causes."""
import csv, json, re
from collections import defaultdict
from common import COVERAGE, HERE, WORLDS, World, built_map, december, map_a, reviewed_lpc
subs = {q["id"][-2:]: q["sub"] for q in december()}
layers = {c: json.loads((COVERAGE / f"Coverage-Maps/C{c}-coverage.json").read_text()).get("worlds") or {} for c in range(1, 17)}
J = defaultdict(dict)
for f in ("latin", "others"):
    for r in csv.DictReader(open(HERE / f"results/{f}_judgments.csv")):
        J[r["question"] if f == "others" else f"lpc-{r['question']}"][r["record_id"]] = r["judgment"]
lat, oth = (json.loads((HERE / f"results/{f}_offers.json").read_text()) for f in ("latin", "worlds"))
maps = {"lpc": reviewed_lpc()["subquestions"]} | {c: built_map(c, World(c).records, True)["subquestions"] for c in WORLDS}
for key, j in sorted(J.items()):
    code, q = key.rsplit("-", 1)
    c, s = subs[q].split(".")
    arms = lat[f"lpc-pf-{q}"]["arms"] if code == "lpc" else oth[code]["questions"][q]["arms"]
    today, best = arms["T_today"]["ids"], arms["A_solution" if code == "lpc" else "A_fixed"]["ids"]
    layer = ((layers[int(c[1:])].get(code) or {}).get(s) or {}).get("layer")
    mapped = maps[code][subs[q]]["records"]
    rel = [r for r, v in j.items() if v != "I"]
    n = lambda ids, v: sum(j.get(r) == v for r in ids)
    show = lambda ids: ",".join(f"{r.split('.', 1)[1]}({j[r]}{'m' if r in mapped else ''})" for r in ids)
    print(f"{key} {subs[q]} layer={layer} mapped={len(mapped)} today D{n(today,'D')} C{n(today,'C')} L{n(today,'L')} I{n(today,'I')} best D{n(best,'D')} I{n(best,'I')} | left out today: {show([r for r in rel if r not in today])} | still out: {show([r for r in rel if r not in best])}")
