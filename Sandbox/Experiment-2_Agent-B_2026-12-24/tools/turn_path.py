"""Runs the 20 questions through the engine's real turn path (engine.m3.test100.run_pass, December's settings) up to the
voice call, and records what the voice would have been sent. No model call: the reader and safety replies are rebuilt
from each question's saved December gate, and the run stops, pending, at the voice request.

The reader's sub-question id is NOT a saved model output: with --routed it is the question's own label from
questions.json, added to the rebuilt reader reply.

usage: turn_path.py <checkout to run> <work dir outside the repo> <out.json> [--routed]
For --routed the checkout must hold the proposed patch and the extended sidecar (see README.md)."""
import json
import os
import sys
from pathlib import Path

tree, work, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
routed = "--routed" in sys.argv
sys.path.insert(0, str(tree))
os.chdir(tree)
from engine.m3 import test100  # noqa: E402
from engine.m3.reply_client import ids_in  # noqa: E402

TEST = tree / "Build/Ministry/Features/Passage-Finding/answer-test/lpc"
questions = json.loads((TEST / "questions.json").read_text())["questions"]
(work / "replies").mkdir(parents=True, exist_ok=True)
for q in questions:
    gate = json.loads((TEST / "answers/after" / f"{q['id']}.json").read_text())["gate"]
    directive = gate["directive"]
    reader = {"asks": gate["asks"], "register": gate["register"], "kind": directive["kind"], "clarity": "clear",
              "ambiguity_options": directive["ambiguity_options"], "out_of_scope": gate["out_of_scope"], "modern_terms": gate["modern_terms"]}
    if routed:
        reader["sub_question"] = q["subquestion"]
    (work / "replies" / f"{q['id']}.submit_reader_output.1.json").write_text(json.dumps(reader))
    (work / "replies" / f"{q['id']}.submit_safety_classification.1.json").write_text(json.dumps(gate["safety"]))
    q["group"], q["wording"] = "X", q["text"]
summary = test100.run_pass(questions=questions, world_key="lpc", work=work, worktree=tree, story_placement=False,
                           context_blocks=False, sub_question_routing=routed)
rows = {}
for q in questions:
    path = work / "pending" / f"{q['id']}.voice.1.request.json"
    if not path.exists():
        rows[q["id"]] = {"reached_voice": False}
        continue
    request = json.loads(path.read_text())
    text = "\n".join(m["text"] for m in request["messages"])
    rows[q["id"]] = {"reached_voice": True, "offered": ids_in(text), "message_chars": len(text),
                     "system_chars": sum(len(Path(f).read_text()) for f in request["system_files"])}
out.write_text(json.dumps(rows, indent=1))
print(json.dumps({"reached_voice": sum(r["reached_voice"] for r in rows.values()), "pending": summary["pending"],
                  "message_chars": sum(r.get("message_chars", 0) for r in rows.values()), "system_chars": {r.get("system_chars") for r in rows.values()} and sorted({r.get("system_chars") for r in rows.values()})}))
