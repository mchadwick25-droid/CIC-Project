# Overnight research and quality operation, 2026-12-25: shared brief

Mark authorized this operation on 2026-12-24. One session coordinates; each worker has one assignment file in this folder, one branch and one output folder. Everything produced is proposed work for Mark's review. Nothing here is approved, ready or Frozen.

## Purpose

Get more value from work already done: check history against sources, repair what is wrong, connect evidence to questions, and diagnose retrieval. The results must stay useful if the architecture, database or model provider changes. Make no architectural commitments and design no new system.

## Principles

1. **Rigor.** Accurate history, faithful to sources, with honest confidence. Never invent details, motives, causes, consensus or synthesis.
2. **Craft and accessibility.** Clear, human, grades 8-10 for anything a participant would read or hear.
3. **Witness.** Not a recruiter or an advocate.
4. **Historical integrity.** Each tradition within its own time, with its disagreements, development, strengths and failures.
5. **Personal criticism** needs two independent witnesses before it is stated as fact.
6. **Conversation.** Evidence must answer the question actually asked.
7. **Simplicity.** Reuse existing tools and schemas.

An accurate quotation does not prove the interpretation around it. Read the passage in context. Say when a source is known only through an opponent, a translation or a later copy. When the original is right, say so and leave it alone.

## Read before starting

`CLAUDE.md`, `README.md` (map of the tree), your assignment file, and the existing audits it names. Previous audits are leads, not proof: do not repeat them, and do not trust a "verified" label without opening the source. Check each world's `Open_Gaps_Tracking.md` before calling a finding new, and mark known items `known`.

## Hard limits

- Write only inside your own output folder, on your own branch. Scratch files go in your session's scratchpad.
- Never change `main`, `live`, another branch, canonical records, packages, engine code, Library files, governance, locked Engine documents, published sites, recordings, settings or project memory. No pull requests or merges.
- No metered or paid services: no model API, AWS, Bedrock, ElevenLabs or R2. Keys are present in the environment; do not use them. Run Python with `ANTHROPIC_API_KEY`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` and `ELEVENLABS_API_KEY` unset. No live tests.
- No external communication. Free public web pages may be read for a citation; do not send project content to any site. Never claim to have consulted a work you did not open.
- Launch no subagents or sessions. If you need one, tell the coordinator.
- Leave every Equivice session and project alone.

## Blind reviews in progress

Mark is judging these blind. Do not open, assess or mention them in reports:
- Records `syr.term.qyama`, `alx.dw.original-sin`, `alx.dw.empire`, and their drafts on either experiment branch.
- The second-century Easter controversy story (any version), and the Experiment 3 folders on either experiment branch.
- The sessions or pages holding their reviews.

If a finding elsewhere depends on one of them, write "depends on a record under blind review" and move on.

## Nobody is awake to answer a prompt

A permission prompt stops you for the night. Avoid what triggers one:
- No `rm -rf` in any form. Leave scratch files, or use a new folder name.
- Push only with `git push -u origin <your branch>`. No `:` or `+` in the push, no force, no `git reset --hard`.
- Write longer scripts to a file with the Write tool, then run the file. Avoid large inline scripts with nested quotes and braces.
- Do not fetch all branches; the clone is shallow and a full fetch is very slow. Read other branches with `gh api`.
- Never ask Mark a question. Record a blocker in your progress file and take the next item.

## Status words

Use exactly one per item: `screened` (script only), `examined` (read with judgment), `source_verified` (source opened in context and line recorded), `candidate_prepared` (corrected wording or record exists), `independently_checked` (reviewer only), `unresolved`, `not_examined`. Never call a collection verified because a script passed.

Severity: `blocking` (false, invented, or misleading in a way that changes the meaning), `major` (material overstatement or omission), `minor`. Taste is not a defect: label it `editorial` and keep it apart.

Confidence uses the project's five levels only: Documented, Widely Accepted, Dominant Modern Reconstruction, Contested, Inferential-Thin.

## Findings format

One JSON object per line in `findings.jsonl`:
`id` (e.g. W1a-001), `world`, `record_id` or `item`, `original_claim` (exact words), `problem`, `defect_type`, `severity`, `source_file`, `source_lines`, `source_passage` (short and exact), `supporting_evidence`, `conflicting_evidence`, `proposed_wording`, `confidence`, `remaining_uncertainty`, `dependencies`, `known_or_new`, `status`, `candidate_file`.

Also list items examined and found **correct** in `examined-correct.jsonl` (`item`, `claims_checked`, `source_file`, `source_lines`, `note`). The reviewer uses them as controls.

## Candidate records

Complete files in the existing schema at `candidates/<world>/<record_id>.md`. Set `status: draft`; never carry over ready, reviewed or approved status. State `verification_state` honestly. Change only what the evidence requires. Validate with the existing gates by laying candidates over a scratch copy of `records/`, compare against the unchanged baseline, and save the command and result.

## Persistence

- Commit and push after every batch, at least every 45 minutes.
- Keep `progress.json`: `workstream`, `updated_utc`, `done`, `in_progress`, `remaining`, `blockers`, `counts` by status word, `paths`.
- Keep `SUMMARY.md` to one page, current from the first batch: what was examined, what was not, the most serious findings first, limits.

## Pace and stopping

Finish a small number of complete, checkable repairs before widening. Work in batches in priority order until your assignment is done or time is up. Do not create work to fill time, and do not revise endlessly.

**Final commit by 16:30 UTC (9:30 AM Mountain) on 2026-12-25.** If a usage limit warning appears, commit and push at once.

When your first substantive batch is pushed, send the coordinator one short message (`send_message`, session_id `@parent`) with the commit and counts, then keep working without waiting for a reply. Send one more when finished. Send nothing in between unless blocked entirely.
