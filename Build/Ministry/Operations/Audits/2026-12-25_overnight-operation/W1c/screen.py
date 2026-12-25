"""Screen participant-facing claim records for risk signals. Read-only. Usage: python3 screen.py > screening.csv"""
import csv, glob, re, sys, yaml
WORLDS = {"ijc": (312, 452), "hal": (382, 420), "pahc": (70, 200), "rzg": (1519, 1650), "witt": (1517, 1580)}
TYPES = "doctrinal_witness contested_claim story figure force gravity term honest_limit world_core demonstration".split()
SPOKEN = ("text telling claim held_against concedes positions tensions description manifestations bridge_line statement "
          "why_sources_cannot_answer plain_meaning quick_meaning senses exchange horizon formation_logic thinness absent_detail").split()
SIGNALS = {
    "collective": r"\b(we|our|us)\b (all|always|never|every)|\b(everyone|nobody|no one|none|all of us|always|never|every (?:church|bishop|house))\b",
    "causal": r"\b(because|therefore|caused|led to|so that|which is why|made (?:him|her|them|us))\b",
    "absence": r"\b(no (?:record|source|text|writing|evidence)|does not survive|cannot (?:give|tell|say|show)|silent|nothing (?:survives|of ours))\b",
    "superlative": r"\b(first|only|earliest|sole|richest|oldest)\b",
    "sensitive": r"\b(jew\w*|synagogue\w*|slave\w*|enslaved|wom[ae]n|widow\w*|virgin\w*|tortur\w*|kill\w*|burn\w*|execut\w*|hell|poor)\b",
    "accusation": r"\b(accus\w+|cruel\w*|corrupt\w*|jealous\w*|greed\w*|adulter\w*|murder\w*|brib\w*|fraud\w*)\b",
}
def flat(v):
    if isinstance(v, dict): return " ".join(flat(x) for x in v.values())
    if isinstance(v, list): return " ".join(flat(x) for x in v)
    return "" if v is None else str(v)
out = csv.writer(sys.stdout)
out.writerow(["world", "record_id", "record_type", "formation_confidence", "verification_state", "n_sources", "loci_without_number", "dates_outside_window"] + list(SIGNALS) + ["risk"])
rows = []
for w, (a, b) in WORLDS.items():
    for t in TYPES:
        for f in sorted(glob.glob(f"records/{w}/{t}/*.md")):
            d = yaml.safe_load(open(f, encoding="utf-8").read().split("\n---", 1)[0][3:])
            txt = " ".join(flat(d.get(k)) for k in SPOKEN)
            src, c = d.get("sources") or [], d.get("confidence") or {}
            vague = sum(1 for s in src if not re.search(r"\d", str(s.get("locus", ""))))
            years = sorted({int(y) for y in re.findall(r"\b(\d{2,4})\b(?= ?(?:CE|AD)|(?<=\d{4}))", txt)})
            outside = [y for y in years if y > b or y < a - 60]
            hits = {k: len(re.findall(r, txt, re.I)) for k, r in SIGNALS.items()}
            high, via = c.get("formation_confidence") in ("Documented", "Widely Accepted"), c.get("verification_state") != "verified-direct"
            risk = min(hits["collective"], 3) + min(hits["causal"], 2) + min(hits["absence"], 2) + min(hits["superlative"], 2) + 2 * min(hits["sensitive"], 2) + 2 * min(hits["accusation"], 2)
            risk += 2 * (high and len(src) <= 1) + 2 * (high and via) + (vague > 0) + (len(outside) > 0) + 3 * (t in ("doctrinal_witness", "contested_claim"))
            rows.append([w, d["id"], t, c.get("formation_confidence"), c.get("verification_state"), len(src), vague, " ".join(map(str, outside))] + list(hits.values()) + [risk])
out.writerows(sorted(rows, key=lambda r: (r[0], -r[-1])))
