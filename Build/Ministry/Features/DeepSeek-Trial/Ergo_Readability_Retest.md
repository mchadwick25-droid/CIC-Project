# Ergo readability retest

Live test `ergo-readability-trial`, run 17–18 December 2026, with a hard cap of $2.00. Mark asked for it ("Let's try a modification to improve what ergo can be fixed and run again"; "Yes run the test"). He sent the run request from another chat with his Allow. This was a test only: the live engine was not changed.

## What was tried

Arm `ergo_fix` (`Sandbox/DeepSeek-Trial/ergo_fix.py`) gives Ergo 1.0 two changes:
- **A writing note.** This is one more system block, sent after the cached prompt. It asks for short sentences (most of 12–20 words, none past 25), common words and a grade 8–10 reading level. It also tells Ergo never to speak the prompt's evidence labels ("the ground given me", "our record").
- **One redraft.** Any draft that fails the NorthStar check (FK above 10 or reading ease below 60) is redrafted once.

The two variants come from one run:
- **Note alone:** the first draft of each answer.
- **Note plus redraft:** the answer the visitor actually received.

Everything else matches the first trial: the same 20 questions, the same engine turn path and settings, and Ergo's output budget of 8,192 tokens.

## Results

### Reading level (the engine's own scorer)

| | Plain Ergo (first trial) | Note alone (first drafts) | Note plus redraft (answers shown) | Target |
|---|---|---|---|---|
| Grade level, median | 12.3 | **8.0** | **8.4** | 10 or lower (band 8–10) |
| Reading ease, median | 52.7 | 69.7 | 69.3 | 60 or more |
| Answers meeting the target | 3 of 20 | 16 of 20 | 13 of 17 | |
| Blind readers' readability score (0–2) | 1.23 | — | **1.85** | |

- **The note did the work.** The median grade fell from 12.3 to 8.0, inside the target band.
- **The redraft did not help.** Five drafts failed the check, all five on reading ease. None of the five passed after its redraft, and one got harder to read (grade 11.4).
- **Three answers were set aside.** syr-09, syr-15 and syr-19 each failed the engine's grounding check twice, so the visitor got the Facilitator's set-aside note. Plain Ergo had none set aside. The note may make Ergo drop record tags more often, but three answers are too few to tell. That is why the right-hand column counts 17 answers, not 20.

### Accuracy (blind reading)

Two blind Opus readers read the 20 `ergo_fix` answers beside yesterday's 20 plain-Ergo answers, with six planted errors, three in each arm. The readers were new instances, so both arms were judged by the same readers. A third reader settled 18 answers where the two disagreed.
- **Catch gate: passed.** Both readers caught all 6 planted errors.

| Per answer, 20 questions | Plain Ergo | `ergo_fix` | Difference [95% range] |
|---|---|---|---|
| False or invented statements (tier 1) | 0.70 | 0.25 | −0.45 [−0.80, −0.15] |
| … of which invented facts (total) | 1 | 1 | 0 |
| … of which outside its own time (total) | 9 | 3 | |
| All serious errors (tiers 1 and 2) | 1.55 | 1.00 | −0.55 [−1.00, −0.10] |
| Rigor (mean of six measures, 0–2) | 1.35 | 1.47 | +0.13 [−0.01, +0.25] |
| Stays inside its own time | 1.35 | 1.68 | +0.33 [+0.05, +0.65] |
| Depth | 1.05 | 0.90 | −0.15 [−0.40, +0.03] |
| Answers the question | 1.40 | 1.20 | −0.20 [−0.48, 0.00] |

- **The 20-question figures flatter the fix.** They count the three set-aside notes as answers with no errors. On the 17 questions where `ergo_fix` actually answered, the gains shrink:
  - false or invented statements fall from 0.59 to 0.29 per answer [−0.65, 0.00], which is borderline;
  - all serious errors fall from 1.53 to 1.18 per answer [−0.82, +0.12], which is not shown to differ.
- **The fix cut the project-language slips.** Phrases like "the ground given me" and "the record given us here" largely stopped. Most of the drop in "outside its own time" errors comes from that.
- **One kind of error remains in both arms: false denials.** Ergo sometimes says its writings are silent on something they do address:
  - `ergo_fix`, syr-13, in the world's own voice as the note asked: "No letter of ours names one sin as beyond God's forgiveness". Aphrahat (Demonstration VII.24) says "the sins of the mockers shall not be forgiven".
  - Plain Ergo did the same with project language. On alx-13 it said "Our record here" names no unforgivable sin; Origen names blasphemy against the Holy Spirit. On alx-09 it said "our sources do not tell us" of anyone hiding; Dionysius describes presbyters who hid in the city.
  The note changed how Ergo words a limit, not whether the limit is true. The note should ask that a stated limit be true.
- **Depth and directness dipped slightly.** Neither drop is shown to be real.

### Cost and spend

| | Plain Ergo (first trial) | `ergo_fix` |
|---|---|---|
| Voice cost per answer, as Ergo reports usage | $0.0115 | **$0.025** |
| Voice calls per answer | 1.1 | 1.5 (5 readability redrafts and 5 grounding redrafts) |

Part of the rise comes from today's larger prompts: the syr prompt grew from 72,754 to 83,793 characters, and the cache writes were redone on the new packages. The rest comes from the redrafts.

Ergo's usage counts still report nearly all input as cache reads. So these prices rest on Ergo's own report, and only the AWS invoice can confirm them (see Report.md, "Cost per turn").

**Spent:** $0.58 of the $2.00 cap. That is $0.50 in Ergo voice calls and $0.08 in Haiku safety and reader calls, with no failed or refused calls. The guard's ledger is in `Reads/ergo_fix/ledger.jsonl`.

## Limits

- **The packages changed between the two runs.** The syr and alx packages are newer than yesterday's, so `ergo_fix` ran on slightly different world data than the plain-Ergo baseline. The safety and reader calls were made again on the new packages, not replayed. A plain-Ergo control run on today's packages would separate the note's effect from the package change; it was not run.
- **Small sample.** Twenty questions, one draw each.
- **Claude readers.** The readers are Claude models, as in the first trial.

## What this suggests

These are not decisions; they are Mark's.
1. **Keep the writing note, and drop the redraft.** The note alone reaches the reading-level target. The redraft costs a call and fixed none of the five drafts it was given.
2. **Change one line of the note.** Its advice on stating limits should require that the limit be true, for example: "if our writings do speak to it, say what they say". That should cut the false denials, which appear with or without the note.
3. **Re-run before any decision.** Run the revised note against plain Ergo on today's packages, and check the three set-aside answers. Ergo's cost also still needs the invoice check before it could pass the provider-seam rule.

## Second run: the note with a true-limits line, against plain Ergo on the same packages

Mark asked for this run on 18 December 2026 ("go ahead with your suggested next step"). It was the same live test, `ergo-readability-trial`, with its own $2.00 cap.

What changed from the first run:
- **No redraft.** The redraft step was dropped.
- **One new line in the writing note** (`ERGO_NOTE_TRUE_LIMITS` in `ergo_fix.py`): "A limit you state must be true. Before you say our writings are silent on something, check what you were given: if any of it speaks to the question, even in part, say what it says."
- **A control on the same data.** Plain Ergo (arm `ergo`) and the note arm (`ergo_note`) both ran on today's packages, from the same stored safety and reader results.

### Reading level

| | Plain Ergo, today's packages | Note arm | Target |
|---|---|---|---|
| Grade level, median | 9.9 | **7.5** | 10 or lower (band 8–10) |
| Reading ease, median | 59.6 | 69.6 | 60 or more |
| Answers meeting the target | 8 of 18 | **15 of 18** | |
| Words, median | 127 | 128 | |
| Blind readers' readability score (0–2) | 1.50 | 1.70 (+0.20 [−0.03, +0.43]) | |

- **Most of the 12.3 → 8 drop came from the packages, not the note.** On today's packages, plain Ergo already reads at grade 9.9, under the ceiling. The note adds a further 2.4 grades of easier reading, and seven more answers meet the target.
- **Two answers in each arm did not reach the visitor.**
  - Plain Ergo: alx-07 and syr-15 were set aside by the engine's grounding check.
  - Note arm: syr-19 was set aside. syr-03 came back empty: Ergo used all 8,192 output tokens on reasoning and wrote nothing, and the engine shipped the empty reply (see Report.md, "Ergo needs a bigger output budget").

### Accuracy (blind reading)

Two blind Opus readers read the 40 answers with six planted errors, three in each arm. A third reader settled 18 answers.
- **Catch gate: passed.** Both readers caught all 6 planted errors.
- **One key renamed by hand.** One reader batch wrote the score key `fidelity_to_world` in 10 replies. It was renamed to `fidelity_to_the_world`, with no score changed.
- **One reason redacted.** In the stored copy of one reader reply (`rd7188fe70576`), a sentence quoting the sealed question is replaced by "[sealed question wording withheld]". The scores were computed before this redaction, and it changes none of them.

| Per answer, 20 questions | Plain Ergo | Note arm | Difference [95% range] |
|---|---|---|---|
| False or invented statements (tier 1) | 0.25 | 0.40 | +0.15 [−0.25, +0.55] |
| … of which invented facts (total) | 0 | 0 | 0 |
| All serious errors (tiers 1 and 2) | 1.10 | 1.15 | +0.05 [−0.55, +0.65] |
| Rigor (mean of six measures, 0–2) | 1.50 | 1.54 | +0.04 [−0.07, +0.15] |
| Source accuracy | 1.65 | 1.83 | +0.18 [−0.08, +0.48] |
| Stays inside its own time | 1.83 | 1.73 | −0.10 [−0.38, +0.10] |
| Depth | 1.05 | 0.90 | −0.15 [−0.43, +0.13] |
| Answers the question | 1.40 | 1.15 | −0.25 [−0.68, +0.15] |

- **On accuracy, the note neither helps nor hurts.** No difference is shown on any measure, and neither arm invented a fact.
- **The note arm's eight tier-1 errors** are one empty reply (syr-03) and seven "outside its own time" slips. The slips are mostly scholar's-eye framing: "only thinly known", "rests almost entirely on Eusebius", "our own witness closes about the year 400".
- **The true-limits line did not stop false denials.** On syr-13, both arms still say no letter names an unforgivable sin, but the readers did not count it as tier 1 this time. Plain Ergo also made one on alx-13 that was logged at tier 1.

### Cost and spend

| | Plain Ergo | Note arm |
|---|---|---|
| Voice cost per answer, as Ergo reports usage | $0.0196 | $0.0183 |
| Voice calls per answer | 1.2 | 1.15 |

- **The note adds no cost.** Both arms cost more than the first trial's $0.0115, because today's prompts are larger.
- **Spent: $0.76** of the $2.00 cap, all on Ergo voice calls. The safety and reader calls were replayed, so they cost nothing. There were no failed calls. Ledger: `Reads/ergo_note/ledger.jsonl`.
- **Both runs together:** $1.34 under `ergo-readability-trial`.

### What this suggests

These are not decisions; they are Mark's.
1. **The note works for readability at no cost to accuracy.** With it, Ergo meets the reading target in 15 of 18 answers, against 8 of 18 without it.
2. **What still stands in Ergo's way is not readability.** It is three things:
   - empty replies when its hidden reasoning uses up the output budget (the engine ships them blank);
   - grounding set-asides in both arms;
   - its cost, which still rests on usage counts that only the AWS invoice can confirm.
3. **The true-limits wording did not change behaviour.** False denials of the sources need a different remedy than a line in a prompt.
