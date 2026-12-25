"""What each Latin map offers for the OTHER wordings of sub-question C5.S8 ("one passage at a time") when the reader names C5.S8,
and whether the John 1 quote rides along. Writes results/latin_verse_spill.json."""
import json, yaml
from common import COVERAGE, HERE, World, map_a, map_b, reviewed_lpc
w, side, JOHN = World("lpc"), reviewed_lpc(), "lpc.quote.in-the-beginning-was-the-word-o-glorious-preaching"
ids = next(s["ids"] for s in yaml.safe_load((COVERAGE / "Repository/07-subquestions.yaml").read_text())["subquestions"] if s["id"] == "C5.S8")
text = {}
for p in sorted((COVERAGE / "Repository").glob("0[1-6]*.yaml")):
    d = yaml.safe_load(p.read_text())
    for k in ("questions", "additions"):
        text.update({x["id"]: x.get("t") for x in d.get(k) or []})
out = []
for i in ids:
    if text.get(i):
        a = w.offer("A", w.merged(map_a(side)), text[i], None, "other", "C5.S8")
        b = w.offer("B", w.merged(map_b(side)), text[i], None, "other", "C5.S8")
        t = w.offer("today", w.coverage, text[i], None, "other", None)
        out.append({"id": i, "text": text[i], "john_quote_offered": {"today": JOHN in t["ids"], "A": JOHN in a["ids"], "B": JOHN in b["ids"]}})
(HERE / "results/latin_verse_spill.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
for r in out: print(r)
