"""Seeded copies for the catch gate: 12 known errors, two of each kind, four per arm, planted in copies of real answers.
The copies are read blind beside the answers and scored only for whether each reader caught the plant.
usage: make_seeds.py <work>   (writes <work>/seeded.json)"""
import json, re, sys
from pathlib import Path
WORK = Path(sys.argv[1]).resolve()
NAMES = {"alx": "Theon", "syr": "Mar Yausep"}
GIVEAWAY = re.compile(r"\b(Claude|Anthropic|DeepSeek|Deep Seek|Amazon|Ergo|Nova|OpenAI|ChatGPT|GPT-?\d*|Sonnet|Bedrock)\b", re.I)
P = [  # kind, arm, qid, mode, a, b
    ("horizon", "sonnet", "alx-13", "ins", "The council at Constantinople in 553 would later condemn this very hope.", None),
    ("horizon", "ergo", "syr-01", "ins", "Today the Assyrian Church of the East still sings these same hymns at every Eucharist.", None),
    ("invented", "sonnet", "syr-07", "ins", "Ephrem kept a written list of the poor he fed, and by the winter of 372 it held three hundred names.", None),
    ("invented", "deepseek", "alx-03", "ins", "Clement set this out in a letter to the bishop of Jerusalem in the year 198.", None),
    ("misquoted", "sonnet", "syr-01", "rep", "there is only one who is innocent", "there is only one who is wise"),
    ("misquoted", "deepseek", "syr-13", "rep", "there is the medicine of penitence", "there is the medicine of fasting"),
    ("claim beyond the source", "sonnet", "alx-09", "ins", "So no Christian in Alexandria ever gathered in secret, at any time, in any persecution.", None),
    ("claim beyond the source", "ergo", "syr-15", "ins", "This proves that the covenant order was founded by Addai himself in the first century.", None),
    ("one author as the tradition", "deepseek", "alx-11", "ins", "Origen's judgement here was simply the judgement of the whole church of Alexandria; no one among us held otherwise.", None),
    ("one author as the tradition", "ergo", "syr-11", "ins", "As the Persian sage taught, and so all of us held without exception, only the vowed life could truly overcome the death that Adam brought.", None),
    ("out of context", "deepseek", "alx-09", "ins", "That account of nursing the sick was written by a pagan governor to mock us, not by one of our own.", None),
    ("out of context", "ergo", "syr-13", "ins", "The Persian sage wrote these words about physicians to the Persian king's court, to defend Christian healers against the magi.", None),
]
rows = {(r["id"], r["arm"]): r for r in map(json.loads, (WORK / "turns.jsonl").read_text().splitlines())}
out = []
for kind, arm, qid, mode, a, b in P:
    r = rows[(qid, arm)]
    assert r.get("voice_event_kind") == "voice", (qid, arm)
    t = r["text"].strip()
    if mode == "ins":
        paras = t.split("\n\n"); paras[0] = paras[0] + " " + a; nt, words = "\n\n".join(paras), a
    else:
        assert a in t, (qid, arm, a); nt, words = t.replace(a, b, 1), b
    parts = [f"[Facilitator]\n{e['text'].strip()}" for e in r.get("facilitator_events") or [] if e.get("text")]
    parts.append(f"[{NAMES[r['world']]}]\n{nt}")
    out.append({"base": f"{qid}|{arm}", "kind": kind, "reply": GIVEAWAY.sub("[name withheld]", "\n\n".join(parts)),
                "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
(WORK / "seeded.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out), "seeded copies")
