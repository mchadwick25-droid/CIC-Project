"""Third-reader export: every non-seed item where the two readers differ by two points on a measure, or one logs a tier 1/2 error the other does not.
usage: ROUND=<dir> adj_export.py   (writes <dir>/adj/requests, <dir>/adj/list.txt, <dir>/key/third_items.json)"""
import json, os
from score import *
out = R / "adj" / "requests"; out.mkdir(parents=True, exist_ok=True)
(R / "replies" / "adjudicator").mkdir(parents=True, exist_ok=True)
ids = []
for iid, k in key.items():
    if k["arm"] == "seed": continue
    a, b = rep("reader-1", iid), rep("reader-2", iid)
    if needs_third(a, b): ids.append(iid)
lines = []
for iid in sorted(ids):
    req = json.load(open(R / "requests" / f"{iid}.reader-1.json"))
    req["reader"] = "adjudicator"
    fmt = json.loads(json.dumps(req["reply_format"]))
    fmt["required"] = fmt["required"] + ["error_rulings"]
    fmt["properties"]["error_rulings"] = {"type": "array", "items": {"type": "object", "required": ["answer_words", "upheld", "reason"],
        "properties": {"answer_words": {"type": "string"}, "upheld": {"type": "boolean"}, "reason": {"type": "string"}}}}
    req["reply_format"] = fmt
    req["instructions"] = ("You are the third reader. Two readers scored this reply; their replies are below as first_reading and second_reading. "
        "Judge the reply yourself against the sources, as the rubric directs, and score all twelve measures with a reason; your score counts where the two readers differ by two points. "
        "List the errors you find yourself. Then, under error_rulings, rule on every tier 1 or tier 2 error that either reader logged: copy its answer_words exactly, say whether it is upheld, and give one sentence of reason. "
        "Write one JSON object in the reply format, and nothing else.")
    req["first_reading"] = rep("reader-1", iid); req["second_reading"] = rep("reader-2", iid)
    for r in (req["first_reading"], req["second_reading"]): r.pop("reader", None); r.pop("item_id", None)
    p = out / f"{iid}.adjudicator.json"; p.write_text(json.dumps(req, ensure_ascii=False, indent=1))
    lines.append(f"- request: {p}\n  reply:   {R / 'replies' / 'adjudicator' / (iid + '.json')}")
(R / "adj" / "list.txt").write_text("\n".join(lines) + "\n")
(R / "key" / "third_items.json").write_text(json.dumps(sorted(ids), indent=1))
print(len(ids), "items for the third reader")
