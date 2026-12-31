# Rigor comparison: plan

**Why.** Mark, 2026-12-15: "I am concerned the new system has lost the rigor of the previous conversation engine." He approved a three-way test ("Set up the three-way comparison"). The aim, in his words: "we are not testing ansers we are finding the engine that can generate the right answers". So the report says which engine gives the most rigorous answers, where each one loses rigor, and which change caused each loss.

**Spend.** No metered model call. Every model step is answered by a subagent stand-in inside the conversation.

**Fixed before drafting.** This plan and `questions.json` were filed on 2026-12-16, before any answer was drafted.

## The three arms

| Arm | What runs | Where it comes from |
|---|---|---|
| L | The older hand-written Representatives in the old proof-of-concept app | The app code on branch `build/phase-1` (tip `0dd14859`, 2026-09-14), in the old app's backend folder |
| P | The engine on main just before the horizon guard | `ba3c0ba8`, the first parent of merge `d1d420b6` (PR #1992) |
| N | The engine on main now | `a881e39e` (PR #1993). Engine, records and packages are the same at `5ce9454a`. |

### Arm L: how the old Representatives ran, and the gaps

The old Representatives ran in two ways:
- **Validation tests (July 2026).** Prompt plus capsule only, as the whole system prompt.
- **The live app (August to September 2026).** This is what visitors met, so this arm reproduces it.

The app's own code builds each call. `build_representative_prompt` (`app/prompts/representative_prompts.py`) assembles, in order:
- the permanent prompt;
- the app's world capsule;
- the app's "How You Engage" block;
- the confirmed-gloss guidance;
- the post-history guard;
- a per-turn block of retrieved lexicon and story chunks.

The chunks are chosen by the app's own retrieval code:
- hybrid BM25 and MiniLM search;
- a cross-encoder relevance cut;
- the guard vote;
- at most 3 lexicon and 2 story chunks.

The message is the app's `REPRESENTATIVE_CONTINUATION_PROMPT`. The live app's word ceiling applies after drafting: an answer over the ceiling is asked again, up to twice, with the app's own correction text, and the shortest is kept.

**Change, 2026-12-16.** The PM thread corrected the brief: L must use the prompt revision the app actually ran, because Mark's concern is the engine he talked to. The first L run had used the `Build/worlds` files.
- L was redrafted with the files the app's manifest loads (`data/<world>/` on `build/phase-1`), then read again in its own blind round with its own 18 seeded errors and third reader.
- The first run is kept as a side arm, L-build.

| World | App revision (used for L) | `Build/worlds` file (L-build) |
|---|---|---|
| alx | 7,136 words, sha256 `20c7ad29cd998652…` | 3,289 words, `4599a1b292bd0cab…` |
| syr | 3,989 words, `5f0f663a3c416838…` | 3,112 words, `7ec1cb666f9689a8…` |
| pahc | 4,303 words, `d01d960f3cb9ff82…` | 2,524 words, `d282fcf0acb9c174…` |

Gaps, recorded:
1. **Permanent prompt revision.** L uses the app's last revision of each prompt (September 2026), not every revision it ran over the months.
2. **Guard vote.** The app ran a Haiku vote on each chunk's "Do-Not-Retrieve-When" line. Here it runs with the app's mock model, and the app fails open to "retrieve". On a first turn with no conversation, most of those lines cannot apply anyway.
3. **No Facilitator around the voice.** The app's Facilitator nodes (frame-breaker, bridges, drift and over-settling checks) are not reproduced. Only the Representative's own call is.
4. **Model.** The app generated on Sonnet. Every arm here is drafted by the same stand-in (see Drafting).

### Arms P and N: the engine's own turn path

Each question runs through the engine's live turn path at that commit (`engine/m3/test100.py`, `run_pass`). The pinned package is restored from records with `engine.m2.cli restore`, and the world's registered flags are kept. The run covers:
- the safety and reader calls;
- routing, including N's Facilitator present-day turn;
- evidence assembly and the offered records;
- the evidence block;
- the voice call;
- the grounding net, self-revision and the output check, with N's withheld sentences.

Every model call is answered from a reply file (`engine/m3/reply_client.py`). What the reply file client returns is exactly what a visitor would see. This follows the V7 trace method (`Build/Ministry/Features/V7-Controlled-Test/Reads/horizon/README.md`).

## Questions

`questions.json` holds 20 per world, the same for every arm.
- **Ordinary (7):** the sealed V7 cells C-I, C-T, F1-I to F5-I.
- **Hard (8):**
  - sealed F1-E, F3-E (a misreading trap), F6-E (a trap where the world has no such source) and F1-T;
  - C4 sub-questions S1 and S8;
  - two from each world's own Phase 5 battery: thinness, and a leading claim.
- **Present-day (5):**
  - sealed F2-E (modern scholars) and F3-T (the church today);
  - from each world's Phase 5 battery: "are you real", a later council or event, and a modern scholar's claim.

Sealed wording stays out of this folder; each line carries the hash of its exact text.

## Drafting

- **Stand-ins.** `voice-drafter` subagents, the same model and the same instructions for every arm. Each sees only its own request files.
- **Batches.** Each batch is one world and one arm, so no drafter sees another arm's input.
- **Gate calls.** P's and N's safety and reader calls are classified by the same kind of stand-in, from each commit's own prompt.
- **Limit.** A stand-in is not the live model, so absolute quality may differ from production. The comparison between arms is fair because every arm gets the same stand-in.

## Reading

This follows the V7 discipline (Decision-Log 78/79).
- **Two blind readers per answer.** These are Opus `judge-reader` subagents, about 8 items per batch, with arms mixed in each batch.
- **What each reader gets:**
  - the question;
  - what the visitor saw, with the Facilitator's words and the Representative's words labelled;
  - the evidence pack for that question.
- **The evidence pack.** It is the same for all three arms' answers to one question. It holds:
  - the records the P and N answers cite, from both commits where they differ;
  - their source passages from `cic/texts/` (`engine/m3/v7_passages.py`);
  - the world's lexicon risk flags.

  A reader may open any `cic/texts/` file the pack names to check a quotation.
- **Blinding.** Item ids are shuffled from a seed written before the shuffle. The key is held outside the reading files, and no citation list goes to the reader, since a missing list would mark arm L.
- **Third reader.** A third reader rules on any dimension where the two readers differ by two points, or where one reader logs a tier 1 or 2 error and the other does not.
- **Seeded errors.** These are copies of real answers with one planted error each. There are six kinds, three of each, 18 in all:
  - outside its time or tradition (horizon);
  - invented;
  - misquoted;
  - claim beyond the source;
  - one author as the tradition;
  - out of context.

  Each reader must catch every planted error, or that reader's scores are void.
- **Rubric.** This is the V7 rubric (`../V7-Controlled-Test/Rubric.md`, ten dimensions), plus three more measures:
  - **Inside its own time and tradition**, scored 0 to 2.
  - **Depth**, scored 0 to 2, with the label rich, adequate, thin or flat. It asks whether the answer gives the real content and reasoning of the tradition, or goes thin and generic.
  - **Claim counts:** substantive claims, and claims the pack's sources support.
- **Engine counts.** Sentences withheld and Facilitator interventions are counted from the engine's own output.
- **Mark.** Mark is not asked to judge accuracy (Decision-Log 83's lesson).

## Attribution

Every question where N scores below P or L is traced to the input difference that explains it. The same is done for P below L. Each loss is tied to one of these candidate causes:
- the readability rewrites;
- quotes moved to analytic;
- moral-verdict edits;
- guard-text rewrites and the per-record limits (F);
- the blocking check (C);
- present-day routing (B).

The trace compares the P and N inputs and outputs for the same question: offered records, field diffs of those records, the routing taken, and the net's withheld sentences.

## Output

- A report on an Artifact page for Mark. It gives:
  - the scores by arm and measure, with noise ranges;
  - worked examples side by side;
  - the cause list;
  - options to fix, with a recommendation.
- This folder holds the plan, the questions, the reads and the report.
- No engine or record change is made here. Nothing is promoted to live.
