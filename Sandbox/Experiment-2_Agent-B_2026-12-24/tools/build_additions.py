"""Writes proposed/sidecar_additions.yaml. The 19 pairings are read back from the December finder's own gated output
(runs/lpc/final.json): the record whose quoted text is the passed proposal's quote, under the sub-question it was
found for. The two others are hand-written with their reasons."""
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))
from engine.m1.loader import parse_record_text  # noqa: E402


def plain(text):
    return re.sub(r"[^a-z]+", " ", re.sub(r"<[^>]+>", " ", text).lower()).strip()


records = {}
for path in sorted((REPO / "records/lpc/quote").glob("*.md")):
    record = parse_record_text(path.read_text(encoding="utf-8"), str(path))
    records[record["id"]] = plain(record["text"])
final = json.loads((REPO / "Build/Ministry/Features/Passage-Finding/runs/lpc/final.json").read_text())
rows = []
for sub_question, entry in final.items():
    if entry["outcome"] != "pass":
        continue
    quote = plain(entry["proposal"]["quote"])
    held = [rid for rid, text in records.items() if text and (text in quote or quote in text)]
    if len(held) != 1:
        raise SystemExit(f"{sub_question}: {len(held)} records hold the passed quote {held}")
    rows.append({"sub_question": sub_question, "record": held[0], "from": "passage-finding",
                 "reason": f"found for and passed by the blind gate under {sub_question} (runs/lpc/final.json, {entry['proposal']['proposal_id']})"})
rows += [
    {"sub_question": "C8.S1", "record": "lpc.witness.remembered-at-the-altar", "from": "experiment-2",
     "reason": "Carries Monica's spoken request, set down by her son. Only with lpc.limit.womens-own-voice, which the same sub-question holds and which bars calling a woman's words set down by a man her own writing."},
    {"sub_question": "C8.S1", "record": "lpc.story.celerinus-writes-to-lucian", "from": "experiment-2",
     "reason": "Three women in the crisis of 250, known only through two men's letters: what the limit record itself names (Numeria, Candida). The story's guards bar giving any of the three words."},
]
(HERE / "proposed/sidecar_additions.yaml").write_text(yaml.safe_dump(
    {"world": "lpc", "reviewed": False, "target": "Build/worlds/lpc/build/lpc_Answers_Sidecar.yaml", "additions": rows},
    sort_keys=False, allow_unicode=True, width=140), encoding="utf-8")
print(len(rows), "additions")
