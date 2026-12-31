"""Arm L post-step: the app's word-ceiling retry (nodes.py stream path), then the shipped text.
Writes retry requests to pending/ when needed; writes answers/<qid>.json when a question is settled."""
import json, sys
from pathlib import Path
work = Path(sys.argv[1]).resolve(); world = sys.argv[2]
meta = json.loads((work / f"L_meta_{world}.json").read_text())
rep, pen, ans = work / "replies", work / "pending", work / "answers"
ans.mkdir(exist_ok=True)
MAX_RETRIES = 2
pending = done = 0
for qid, m in meta.items():
    ceiling = m["ceiling_words"]
    first = rep / f"{qid}.voice.1.txt"
    if not first.exists():
        pending += 1; continue
    drafts = [first.read_text(encoding="utf-8").strip()]
    best = drafts[0]; settled = len(best.split()) <= ceiling
    n = 1
    while not settled and n <= MAX_RETRIES:
        path = rep / f"{qid}.voice.{n+1}.txt"
        if not path.exists():
            base = json.loads((pen / f"{qid}.voice.1.request.json").read_text())
            user = base["messages"][0]["text"]
            corrective = (f"Your answer just now ran to {len(best.split())} words; your own "
                          f"measure holds at most {ceiling}. Say the same thing again, holding to "
                          "it - fewer sentences, not less said.")
            msgs = [{"role": "user", "text": user}, {"role": "assistant", "text": best}, {"role": "user", "text": corrective}]
            key = f"{qid}.voice.{n+1}"
            (pen / f"{key}.request.json").write_text(json.dumps({**base, "messages": msgs}, ensure_ascii=False, indent=1))
            (pen / f"{key}.prompt.txt").write_text("The system prompt for this call is in these files, read in order:\n" + "\n".join(base["system_files"]) + "\n\n--- messages ---\n\n" + "\n\n".join(f"[{x['role']}]\n{x['text']}" for x in msgs), encoding="utf-8")
            pending += 1; break
        retry = path.read_text(encoding="utf-8").strip(); drafts.append(retry)
        if len(retry.split()) < len(best.split()): best = retry
        if len(retry.split()) <= ceiling: settled = True
        n += 1
    else:
        (ans / f"{qid}.json").write_text(json.dumps({"id": qid, "text": best, "drafts": drafts, "ceiling_words": ceiling,
            "retrieved_chunks": m["retrieved"], "facilitator_events": [], "routing_action": "representative_engages"}, ensure_ascii=False, indent=1))
        done += 1
print(world, "done", done, "pending", pending)
