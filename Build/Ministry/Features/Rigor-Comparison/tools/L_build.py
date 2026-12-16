"""Arm L: build each voice call's input the way the old app (build/phase-1, cic-poc/backend) composed it.

Runs inside the phase-1 backend with settings.mock_llm on, so the one model step in retrieval (the
Do-Not-Retrieve-When guard vote) fails open to RETRIEVE, as the app's own fail-open rule does. The
permanent prompt is the Build/worlds file named in the brief; the capsule, engagement block, glosses,
post-history guard, retrieval and continuation prompt are the app's own.

usage: L_build.py <questions.json> <world> <work_dir>    (writes <work>/pending/<qid>.voice.1.*)
"""
import hashlib, json, os, sys
from pathlib import Path
BACKEND = Path(os.environ["L_BACKEND"]).resolve()
REPO = Path(os.environ["CIC_REPO"]).resolve()
qfile, world, work = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
os.chdir(BACKEND); sys.path.insert(0, str(BACKEND))
os.environ["MOCK_LLM"] = "true"
from app.config import settings
settings.mock_llm = True
from app.rag.retriever import LexiconRetriever
from app.rag.story_retriever import StoryRetriever
from app.prompts.representative_prompts import build_representative_prompt, REPRESENTATIVE_CONTINUATION_PROMPT
from app.graph import repair_classifier

WORLD = {
    "alx": ("alexandria-catechetical", "alexandria_world", "Build/worlds/alx/alex_Representative_Permanent_Prompt_Theon.txt", "alex_World_Capsule_Core.md"),
    "syr": ("syriac-edessa-nisibis", "syriac_world", "Build/worlds/syr/syr_Representative_Permanent_Prompt_Yausep.txt", "syr_World_Capsule_Core.md"),
    "pahc": ("post-apostolic-house-church", "pahc_world", "Build/worlds/pahc/CiC_W1_Representative_Permanent_Prompt_Chloe.txt", "pahc_World_Capsule_Core.md"),
}
wid, ddir, prompt_path, capsule = WORLD[world]
REV = os.environ.get("L_PROMPT_REVISION", "app")
from app.world_manifest import get_manifest_entry
_e = get_manifest_entry(wid)
permanent_path = (BACKEND / "data" / _e.data_dir_name / _e.permanent_prompt_filename) if REV == "app" else (REPO / prompt_path)
permanent = permanent_path.read_text(encoding="utf-8")
import hashlib as _h
print(world, "prompt", permanent_path, _h.sha256(permanent.encode()).hexdigest())
capsule_text = (BACKEND / "data" / ddir / capsule).read_text(encoding="utf-8")
post_history_guard = ""
if wid in repair_classifier._migrated_world_ids():
    from wrs.views.segments.guards import post_history_guard_for
    post_history_guard = post_history_guard_for(wid) + (
        " And open on the question actually asked: no term "
        "clarifications the participant did not ask for, and never "
        "\"when I said X\" for a word this conversation has not "
        "actually spoken.")
ceiling = (repair_classifier.interview_ceiling_words_map().get(wid)
           or repair_classifier.ceiling_words_map().get(wid))
lex, story = LexiconRetriever(world_id=wid), StoryRetriever(world_id=wid)
pending = work / "pending"; pending.mkdir(parents=True, exist_ok=True)
meta = {}
for q in json.loads(qfile.read_text())["questions"]:
    if q["world"] != world:
        continue
    text = q["text"]
    lctx, lcit, lev = lex.get_context_for_response(query=text, conversation_context="", exclude_ids=set())
    sctx, scit, sev = story.get_context_for_response(query=text, conversation_context="", exclude_ids=set())
    static, reactive, dynamic = build_representative_prompt(
        permanent_prompt=permanent, world_capsule=capsule_text, world_id=wid,
        retrieved_context=lctx, story_context=sctx, reroot_guidance="",
        reactive_turn_guidance="", post_history_guard=post_history_guard)
    blocks = [b for b in (static, reactive, dynamic) if b]
    files = []
    for b in blocks:
        f = pending / f"system-{hashlib.sha256(b.encode()).hexdigest()[:12]}.txt"
        f.write_text(b, encoding="utf-8"); files.append(str(f))
    msg = REPRESENTATIVE_CONTINUATION_PROMPT.format(message=text)
    key = f"{q['id']}.voice.1"
    (pending / f"{key}.request.json").write_text(json.dumps({"kind": "voice", "system_files": files, "messages": [{"role": "user", "text": msg}], "max_tokens": 1200}, ensure_ascii=False, indent=1))
    (pending / f"{key}.prompt.txt").write_text("The system prompt for this call is in these files, read in order:\n" + "\n".join(files) + "\n\n--- messages ---\n\n[user]\n" + msg, encoding="utf-8")
    meta[q["id"]] = {"retrieved": [e.source_file and Path(e.source_file).stem for e in lev + sev if e.retrieved],
                     "considered": [{"chunk": e.source_file and Path(e.source_file).stem, "retrieved": e.retrieved, "reason": e.reason} for e in lev + sev],
                     "ceiling_words": ceiling, "system_files": files}
(work / f"L_meta_{world}.json").write_text(json.dumps(meta, indent=1))
print(world, "ceiling", ceiling, "built", len(meta))
