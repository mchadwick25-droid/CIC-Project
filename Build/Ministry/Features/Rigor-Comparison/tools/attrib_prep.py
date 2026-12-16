import json, glob
P = json.load(open("records_P.json")); N = json.load(open("records_N.json"))
out = {}
for f in sorted(glob.glob("work/N/*/answers/*.json")):
    n = json.load(open(f)); w = n["id"].split("-")[0]
    p = json.load(open(f.replace("/N/", "/P/")))
    oP, oN = p.get("offered", []), n.get("offered", [])
    changed = []
    for rid in sorted(set(oP) | set(oN)):
        a, b = P[w].get(rid), N[w].get(rid)
        if a and b and a != b:
            changed.append({"id": rid, "fields": sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)), "analytic_now": b.get("voice") == "analytic"})
    out[n["id"]] = {
        "routing": [p["routing_action"], n["routing_action"]],
        "set_aside": [bool((p.get("voice_event") or {}).get("r27_enforcement_exhausted")), bool((n.get("voice_event") or {}).get("r27_enforcement_exhausted"))],
        "withheld": [sum(s.get("verdict") == "withhold" for s in p.get("net_sentences", [])), sum(s.get("verdict") == "withhold" for s in n.get("net_sentences", []))],
        "offered_only_P": [i for i in oP if i not in oN], "offered_only_N": [i for i in oN if i not in oP],
        "offered_changed": changed, "voice_calls": [p.get("voice_call_count"), n.get("voice_call_count")],
        "words": [len(p["text"].split()), len(n["text"].split())],
    }
json.dump(out, open("attrib_inputs.json", "w"), indent=1)
import collections
print(sum(1 for v in out.values() if v["offered_only_P"] or v["offered_only_N"]), "questions with different offers;",
      sum(len(v["offered_changed"]) for v in out.values()), "changed offered records")
print(collections.Counter(f for v in out.values() for c in v["offered_changed"] for f in c["fields"]).most_common(12))
