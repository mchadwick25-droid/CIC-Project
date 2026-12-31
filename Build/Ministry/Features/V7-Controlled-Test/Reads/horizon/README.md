# Speaking past the horizon: the evidence

Mark, reviewing the V9 answers on 2026-12-14: "the representitive does not speak from their future, they speak only within their tradition." This folder holds the evidence for that finding. It covers both arms in all three worlds.

## What is here

- `answers.jsonl`: all 210 answers, one per line, with the item id, world, arm, run and probe cell. Question wording is withheld as in `../replies/`.
  - `horizon_case` is true for the 35 answers traced here.
  - `horizon_quotes` holds the sentences that speak past the horizon or outside the world.
  - `traced_to` says where each one's later or outside content entered the input.

## How the cases were found

- **Search, then reading.** A word search ran over all 210 answers: later councils and people, "today", "modern", "later", "after us", scholars, named churches. Each hit was read in context.
- **Not exhaustive.** A case with none of the searched words would be missed.
- **The engine's own reply check** (`engine/m4/output_check.py`, `check_horizon`) found none of the 35.

## How the inputs were rebuilt (Verified)

Every voice call's exact input was rebuilt offline, with no model call.

- **B.** Rebuilt from its run commit `cb585b75` and the reading data at `974314241`.
  - The package hashes equal the run's.
  - The reading hashes equal the run's in all three worlds.
  - All 126 B answers match the run on offered records and added characters.
- **A.** Rebuilt from each world's own A commit (`c7a64ffd`, `3c69d7bf`, `045a70b9`), with the same package hashes. A's run did not save its offered records, so that part cannot be checked against it.
- **Kept off the branch.** The rebuild scripts and the per-case trace are on the backup branch `claude/v9-reads-backup-s9wsjbkr`, under `analysis/horizon/`.

## Where it entered (Verified)

| Where | Cases |
|---|---|
| The voice prompt only | 17 |
| The voice prompt, and an offered record or card line | 13 |
| An offered record line only | 1 |
| Nothing in the input: the model's own knowledge | 4 |

- **The voice prompt carries the whole world record.** Below "Below this line is our world's own record" it holds every term and every witness and limit record, with the cautions and "Not for" lines. Much of that text is written from after the world's window. Examples:
  - `pahc.witness.outsider-view`: Constantine, the catacombs, "people who came generations after us".
  - `pahc.witness.god-and-argument`: "later councils".
  - `pahc.witness.reading-scripture`: "what your people would later call the Old Testament".
  - `alx.dw.one-church`: "before the splits that made today's map".
- **Guards that name the thing they forbid.** The voice turns "do not say X" into "X came after us". Examples: pahc caution 8 ("the catacombs ... do not exist for its voice") and syr caution 7 ("'Catholicos' is too late a title").
- **Project language in the Representative's own prompt.** syr's "Who we are" says "His name and role are the only sanctioned fabrications here". The voice repeated it to a question about modern scholarship.
- **The model's own knowledge.** These are the four syr cases, among them the named modern churches. They break the prompt's rule against speaking of what came after.

## B's reading context (Verified)

- **Editors' notes reach the input.** 36 of B's 72 distinct context windows carry editors' or translators' notes, some of them modern scholarship (Harnack; Jacobson; "very likely forged ... Compare Cureton's ... 1864").
- **None reached an answer.** No B answer repeats an editor's words. Only two B answers share a five-word run with a window alone, and both quote the primary text.
- **The reading cards do reach answers.** 11 B answers reuse runs found only in a card line, and 68 of the 213 card lines use modern or later framing. Two answers carry that framing into the voice:
  - "a chronicler three centuries later copied it out", from a "Reads differently today" line;
  - "the way a modern wedding requires an officiant".

## What should have stopped it

| Part | Exists | What it does here |
|---|---|---|
| Record horizon gate (`engine/m1/horizon.py`) | Yes | Finds only dated events, later years and centuries. It does not flag Constantine, the modern churches, the catacombs or "came after us". |
| Compiler (`engine/m2`) | No separation | Guard text (cautions, "Not for", "MUST NOT ASSERT") reaches the voice with the speakable text. |
| Reply check (`check_horizon`) | Yes, report-only | Uses the same scanner as the gate and found 0 of 35. The V7 B grader does not run it. |
| A check for project language in replies | No | Nothing looks for "fleet", "window's end" or "confidence ratings". |
| The rubric | No line | None of its ten dimensions asks whether the voice speaks from inside its own time. |

The per-world detail is in each world's gaps tracker: alx OG-48, pahc OG-53 and syr entry 50.
