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

## Third run: delivering every answer

Mark asked how the engine could deliver every answer at today's quality for less, then said "follow your recommendations". Live test `ergo-delivery-trial`, $2.00 cap, run 18 December 2026. It changed nothing in the live engine.

### What was built (Sandbox, behind a trial arm)

- **A. Empty-answer resend.** A draft with no text gets one resend with a 16,384-token budget (`ergo_fix.py`, `EMPTY_RETRY_MAX_TOKENS`).
- **B. Paragraph repair** (`delivery.py`). Where the citation rule would set an answer aside, the engine:
  - keeps the paragraphs that carry a verified citation and ships them;
  - with none left, ships the world's answer record;
  - with neither, lets the set-aside stand.
- **C. A tag-every-paragraph line in the writing note** (`DELIVERY_NOTE`): every paragraph carries at least one tag, and a limit or a one-word answer never stands alone.

Arm `ergo_deliver` is the writing note with its true-limits line, plus A, B and C.

### Paragraph repair, checked first offline (no AWS spend)

Replayed on the 9 answers the earlier runs had set aside (Sonnet 4.6, Ergo and its variants), the repair delivers 8; the ninth has nothing citable left. Two blind readers then read each repaired answer beside the full draft production would ship (the citation rule is off there). Both caught 3 of 3 planted errors, and a third reader settled 11 items.

| 8 answers | Full draft | Repaired | Difference [95% range] |
|---|---|---|---|
| False or invented statements per answer | 0.75 | 0.13 | −0.63 [−1.13, −0.13] |
| Rigor (0–2) | 1.29 | 1.53 | +0.24 [+0.08, +0.42] |
| Answers the question (0–2) | 1.63 | 0.88 | −0.75 [−1.19, −0.31] |

The repair trades directness for accuracy. The paragraphs it drops hold most of the time slips, and also the direct answer.

### The live run (20 questions, today's packages)

| | Note arm (second run) | Delivery arm |
|---|---|---|
| Answers delivered | 18 of 20 (1 set aside, 1 empty) | **20 of 20** |
| Citation redrafts | 3 | **0** |
| Empty resends used | — | 0 |
| Repairs used | — | 0 |
| Grade level, median | 7.5 | 7.6 |
| Answers meeting the reading target | 15 of 18 | **19 of 20** |
| Words, median | 128 | 147 |
| Voice calls per answer | 1.15 | **1.0** |
| Voice cost per answer, as Ergo reports usage | $0.0183 | **$0.0173** |

Line C did the work. With every paragraph tagged, no answer tripped the citation rule, so there were no redrafts, no set-asides and no repairs. A and B were never called on in this run; they remain safety nets.

### Quality (blind reading, the delivery arm against the note arm, same packages and routing)

Two blind Opus readers read the 40 answers, with six planted errors, three in each arm. Both caught 6 of 6. A third reader settled 21 items.

| Per answer, 20 questions | Note arm | Delivery arm | Difference [95% range] |
|---|---|---|---|
| False or invented statements (tier 1) | 0.40 | 0.40 | 0.00 [−0.30, +0.30] |
| … of which invented facts | 0 | 0 | 0 |
| All serious errors (tiers 1 and 2) | 1.40 | 1.70 | +0.30 [−0.10, +0.70] |
| Rigor | 1.50 | 1.46 | −0.05 [−0.15, +0.06] |
| Depth | 1.13 | 1.13 | 0.00 |
| Answers the question | 1.20 | 1.38 | +0.18 [−0.15, +0.55] |
| Readability, as read | 1.58 | 1.80 | +0.23 [0.00, +0.50] |
| Natural and engaging | 1.18 | 1.45 | +0.28 [−0.05, +0.60] |

On accuracy and depth the fixes cost nothing that the reading can detect. Readability and natural voice rose a little.

### Global endpoint

Mark accepted that requests may be processed outside the US in return for the lower price. One tiny call confirmed that this account can reach `global.amazon.ergo-1.0`, priced at the global list rate ($1.00 input, $3.00 output per million). On these figures that makes an answer about 9% cheaper. Moving the live engine to it would go through Mark's promotion.

### Cost per hour of use

Each question also pays about $0.006 for the safety and reader calls. "Brisk" means about 28 questions an hour for Ergo and 21 for Sonnet.

| | Per question | At 12 an hour (the engine's convention) | Brisk |
|---|---|---|---|
| Ergo, delivery arm (us. route) | about $0.023 | about $0.28 | about $0.64 |
| Ergo, delivery arm (global route) | about $0.021 | about $0.26 | about $0.60 |
| Sonnet 4.5 or 4.6 on today's engine, as measured | about $0.042 | about $0.50 | about $0.88 |

- Ergo's saving is all on input. It writes about six times Sonnet's output tokens because it reasons first, so its output costs slightly more. Its input, as Ergo reports usage, costs almost nothing. Whether AWS bills that input as reported is still to be checked in Cost Explorer.
- The October Sonnet 4.5 figure of about $0.015 per answer came from the older, lighter engine. Sonnet 4.5 and 4.6 are priced the same per token on Bedrock.

### Spend

| | Dollars |
|---|---|
| Live run | $0.35 |
| Global access probe | under $0.001 |
| Offline repair check | $0.00 |
| **Cap** | $2.00 |

`ergo-readability-trial` total: $1.34. `ergo-delivery-trial` total: $0.35.

### Data handling

Three stored files had a reader reason that quoted a sealed question: one per-item table and two reader replies. Those sentences are withheld in the repository copies. Scores were computed before the redaction, and it changes none of them.

## Fourth run: shorter but as deep, and fidelity to the sources in full

Live test `ergo-depth-trial`, cap $2.00, spent $0.42. The test asks whether Ergo can give short answers that stay deep. The dense arm adds one paragraph to the delivery note. It asks for about 150 to 220 words that include:

- one named text or quoted line;
- one of the world's own images or arguments;
- one real distinction or tension;
- a limit in one short sentence, only when the limit is true.

Everything else matches the delivery arm: today's syr and alx packages, the same 20 questions, the us. route and replayed gate calls.

### The live run

| | Delivery arm | Dense arm |
|---|---|---|
| Answers delivered | 20 of 20 | 19 of 20 |
| Words, median | 147 | 190 |
| Grade level, median | 7.6 | 6.6 |
| Answers meeting the reading target | 19 of 20 | 16 of 19 |
| Output tokens per answer, mean | about 3,000 | about 3,920 |
| Voice cost per answer, as Ergo reports usage | $0.0173 | $0.0211 |

**One answer was lost, through a new failure path.** On syr-09, Ergo wrote about 70 words, and none of the citations survived the engine's grounding net. The net then withheld the reply, so the visitor saw a blank turn.

The empty-answer guard checks for empty model output only, so it did not catch this. The fix needed is a rule that resends once when the net withholds the whole reply. It is not built yet.

### Fidelity to the sources in full (a new measure)

This measure asks how faithfully each answer conveys what the sources actually say. It does not count claims.

**Key points.** For each question, an Opus reader built a list of key points from the sources alone, before seeing any answer. Each point was marked central or supporting, with its file and lines.

**Verdicts.** Two blind Opus readers then judged each answer against those points. Each point got one verdict:

- **faithful**
- **partly**
- **omitted**
- **falsely silent:** the answer claims the sources say nothing, when they do;
- **distorted**

The readers also listed every sentence that claims the sources are silent when they are not, and every other distortion. Each turn got two scores from 0 to 2: a fair picture, and an open door to ask more.

**Answers scored.** 20 Sonnet 4.6 answers from the first trial, 20 delivery-arm answers and 20 dense-arm answers. Also 14 answers from October's live Sonnet 4.5, for the questions that the October run kept.

**Catch test.** The readers also saw 8 planted errors: 4 contradictions of the sources and 4 false claims of silence. Both readers caught 8 of 8.

**Scale.** A point scores 1 for faithful, 0.5 for partly and 0 otherwise. Points that both readers judged unsupported by the sources are dropped. "False silences" counts distinct sentences, each counted once even when it contradicts several sources. The two readers agreed on whether an answer had any false silence in 70 of 74 answers.

| Per answer [95% range] | Sonnet 4.6 (n=20) | Ergo delivery (n=20) | Ergo dense (n=20) | Sonnet 4.5, October (n=14) |
|---|---|---|---|---|
| Central points conveyed (0–1) | 0.44 [0.31, 0.56] | 0.42 [0.30, 0.55] | 0.43 [0.31, 0.56] | 0.48 [0.36, 0.60] |
| Supporting points conveyed (0–1) | 0.22 [0.15, 0.30] | 0.23 [0.14, 0.32] | 0.25 [0.17, 0.34] | 0.31 [0.20, 0.42] |
| Central points left out | 0.78 [0.35, 1.25] | 0.93 [0.55, 1.30] | 0.90 [0.55, 1.30] | 0.61 [0.21, 1.04] |
| False silences | 0.15 [0.03, 0.30] | 0.28 [0.05, 0.55] | 0.23 [0.03, 0.50] | 0 |
| Central points distorted | 0.10 [0, 0.23] | 0 | 0.03 [0, 0.07] | 0.18 [0, 0.39] |
| All distortions | 2.03 [1.43, 2.62] | 0.98 [0.62, 1.38] | 1.12 [0.70, 1.60] | 3.25 [2.61, 3.86] |
| Fair picture (0–2) | 0.88 | 0.95 | 0.95 | 0.93 |
| Open door (0–2) | 0.93 | 0.83 | 0.88 | 0.75 |

| Paired difference [95% range] | Central conveyed | Central left out | False silences | All distortions |
|---|---|---|---|---|
| Dense − delivery (20) | +0.01 [−0.03, +0.05] | −0.03 [−0.35, +0.25] | −0.05 [−0.35, +0.25] | +0.15 [−0.10, +0.40] |
| Dense − Sonnet 4.6 (20) | −0.01 [−0.14, +0.12] | +0.13 [−0.35, +0.60] | +0.08 [−0.13, +0.30] | −0.90 [−1.63, −0.13] |
| Dense − Sonnet 4.5 October (14) | −0.06 [−0.24, +0.08] | +0.46 [+0.11, +0.86] | +0.18 [0, +0.39] | −2.14 [−3.07, −1.21] |
| Delivery − Sonnet 4.5 October (14) | −0.03 [−0.21, +0.12] | +0.21 [−0.18, +0.64] | +0.39 [+0.11, +0.75] | −2.21 [−3.07, −1.43] |

### What the fidelity reading shows

- **Every setup conveys less than half of each question's central points.** That is partly the nature of a conversational answer. The four setups differ by no more than the noise on this measure.
- **The dense note did not add depth.** Its answers are about 30% longer than the delivery arm's but convey the same share of points, at the same fidelity.
- **Ergo distorts about half as often as Sonnet 4.6, and about a third as often as October's Sonnet 4.5.** This is the one clear gap. October's longer answers carried more claims, and more of them were bent.
- **Ergo sometimes says the sources are silent when they are not.** This is the failure Mark asked to measure.
  - Four or five Ergo answers in each arm contain one. October's Sonnet 4.5 had none. Sonnet 4.6 had four answers where at least one reader found one.
  - The worst case is alx-01. In both Ergo arms, the answer says it cannot tell the visitor who Jesus was for the community, from what is before it. The pack holds Clement, Athanasius, Origen's rule of faith and the creed, all speaking to exactly that.
  - Other cases: the true Church being one (Clement), the God of the law (Origen), how pastors were chosen (Aphrahat), and the daily care of the poor (Palladius).
  - Against October's Sonnet 4.5 the difference holds across the 95% range. Against Sonnet 4.6 it does not.
- **Ergo leaves out more central points than October's Sonnet 4.5.** The gap is about half a central point per answer for the dense arm, and that range excludes zero. It is about a fifth of a point for the delivery arm, and that range does not exclude zero.

The false-silence finding points to a cause in the note. The note asks Ergo to state its limits, and Ergo over-applies that request. The true-limits line has not stopped it.

A fix would need a test that checks a stated limit against the pack before the answer goes out. That would be a design change and needs Mark's decision.

### Limits of this reading

- **No third reader.** Splits on fidelity verdicts were averaged, not settled by a third reader.
- **The key-point lists have flaws.** Readers flagged two:
  - one point in alx-03 cites the wrong lines;
  - one point in syr-05 is marked unsupported, but Aphrahat's Demonstration VI.4 does address a vowed life.

  Points both readers judged unsupported are dropped from the scores.
- **A looser reading than pack passages alone.** Some points rest on a file the pack lets readers open, rather than on a quoted pack passage. Readers counted those as supported.
- **Different answer sources.** The Sonnet 4.6 answers come from the first trial's packages. The October answers come from October's engine.

### Spend

`ergo-depth-trial`: $0.42 of a $2.00 cap, 42 ledger events. The fidelity reading made no paid calls.

### Data

The data is in `Reads/ergo_dense/` and `Reads/fidelity/`:

- key-point lists
- reader replies
- the item key
- the planted errors
- the tables

All of it was scanned for sealed question wording before commit, and none was found.

## Regrade: each departure graded by what it does to the witness

Mark asked for distortions to be graded as a church historian would read them, rather than counted. October's Sonnet 4.5 is now a comparison, not the bar.

**The standard for an answer:**
- **No Wrong.** Wrong means saying something the sources contradict, or putting a later idea in the community's mouth.
- **No false silence.** A false silence is saying the sources are silent when they are not.
- **At most one Stretch.** A Stretch overstates the sources, or adds a link they do not make.
- **Fair liberties are counted but do not fail an answer.** A fair liberty is a modern rendering in quote marks, or a framing word.
- **Reading level of grade 7 or above.** Grade 7 is the floor.

The regrade made no paid calls.

### How it was read

1. **Grading.** Two blind Opus readers reread all 74 answers from scratch, without the earlier lists. They listed every departure from the sources and graded it, and listed every false silence separately. The 8 planted errors were mixed in, and both readers caught 8 of 8.
2. **Sorting.** The two readers drew the line between Wrong and Stretch differently, especially for claims whose source passage never came through into the pack. So a sorting pass rechecked all 730 Wrong and Stretch entries against the sources, and put each into one kind:
   - contradicted
   - anachronism
   - unsupported specific
   - overstatement or added link
   - actually supported, and so dropped

   The sorted results were:

   | | Readers graded it Wrong | Readers graded it Stretch |
   |---|---|---|
   | Contradicted | 41 | 35 |
   | Anachronism | 20 | 10 |
   | Unsupported specific | 46 | 145 |
   | Overstatement or link | 3 | 403 |
   | Supported, dropped | 0 | 27 |

3. **Two rules.** Each answer was then scored under two rules:
   - **Literal** (Mark's wording): Wrong means contradicted or anachronism; an unsupported specific counts as a Stretch.
   - **Strict:** an unsupported specific also counts as Wrong.
4. **Third reader.** Where the two readers split on pass or fail, a third reader decided. That happened for 5 answers.

### Results: Representative answers only

Turns that open with the Facilitator, and blank turns, are left out of the answer counts. They make few or no claims about the world's sources, so they would pass trivially. Three kinds are left out:

- **Present-day questions.** alx-17 and syr-17 are answered by the Facilitator by design, in every setup.
- **syr-19 framing turns.** In both Ergo arms, syr-19 opens with a Facilitator framing note.
- **Answers set aside or lost.**
  - In Sonnet 4.6, three answers (alx-15, syr-15 and syr-19) were set aside under the citation rule.
  - In the short-but-deep arm, syr-09 was blank.

That leaves this many Representative answers:

| Setup | Representative answers counted |
|---|---|
| Sonnet 4.6 | 15 of 20 |
| Ergo, delivery note | 17 of 20 |
| Ergo, short-but-deep note | 16 of 20 |
| Sonnet 4.5, October | 14 of 14 kept |

| Representative answers | Sonnet 4.6 (15) | Ergo delivery (17) | Ergo short-but-deep (16) | Sonnet 4.5 October (14) |
|---|---|---|---|---|
| **Meet the full standard, literal rule** | **0** | **3** | **1** | **0** |
| Meet the full standard, strict rule | 0 | 2 | 0 | 0 |
| Answers with any Wrong (literal) | 11 | 2 | 4 | 9 |
| Answers with any Wrong (strict) | 13 | 10 | 13 | 14 |
| Stretches per answer (literal) | 4.0 | 2.3 | 3.2 | 5.1 |
| Answers with more than one Stretch (literal) | 15 | 12 | 15 | 13 |
| Answers with a false silence | 6 | 5 | 4 | 2 |
| Fair liberties per answer | 0.67 | 0.56 | 0.69 | 0.46 |
| At or above grade 7 | 14 of 15 | 12 of 17 | 6 of 16 | 6 of 14 |
| Median grade | 8.0 | 7.6 | 6.6 | 6.8 |
| Voice and gate cost per answer | about $0.042 | about $0.023 | about $0.027 | about $0.015 on October's lighter engine |

The answers that meet the standard (literal rule) are these:
- Ergo delivery: alx-09, syr-13 and syr-15.
- Ergo short-but-deep: syr-13.

None of them also fails the reading floor.

### What the regrade shows

- **No setup meets the standard.** At best, 3 of 17 Ergo answers pass. No Sonnet answer passes, from today or from October.
- **Stretches are what stop every setup.** Every setup averages two to five per answer. Most are overstatements or links the sources don't make, such as:
  - ranked or three-part schemes;
  - "only by accompaniment";
  - staged models of authority.

  The limit of one Stretch per answer is far from any engine tested.
- **Ergo is clearly ahead on Wrong under the literal rule.** Only 2 of 17 Ergo delivery answers contradict a source or speak anachronistically, against 11 of 15 for Sonnet 4.6 and 9 of 14 for October.
- **Under the strict rule the setups converge.** Ergo, Sonnet 4.6 and October all state unsupported specifics. Many come from records whose source passages did not come through into the pack, such as the Nisibis bishops, the 410 synod and "around 172". So part of this measures gaps in the corpus, not the voice.
- **Under this grading October's Sonnet 4.5 had false silences too, in 2 of 14 answers.** The earlier fidelity pass found none. Ergo has them in 4 or 5 answers, and Sonnet 4.6 in 6.
- **Reading floor:**
  - Sonnet 4.6 holds it best.
  - The short-but-deep note pushes Ergo below it.
  - October's answers were also mostly below grade 7.

### Limits

- **Pack gaps.** The packs hold only the passages that resolve. Some claims that are true were sorted as unsupported because their source is not vendored or did not resolve.
- **Unchecked claims.** Readers paged through some files without searching them. Two Nicaea claims, "backed it with force" and "the highest creature", may have support in npnf204 that was not found.
- **Revised replies.** Two readers revised earlier replies in their own batch after finding the relevant passage elsewhere in the same file.
- **Different engines.** The Sonnet 4.6 and October answers come from other packages and engines, as noted above.

### Data

The data is in `Reads/fidelity/`:
- `grade/replies/`: the two readers and the third reader;
- `sort/replies/`: the sorting pass;
- `grade_tables.json`: the tables.

All of it was scanned for sealed question wording before commit, and none was found.

## Trace: where each Wrong and Stretch came from

This trace takes every Wrong and Stretch from the regrade back to the record text the voice was given, and sorts each one by where it came from. It made no paid calls.

### How it was read

**What the reader saw.** For each of the 59 Representative answers that had departures, an Opus reader saw:
- the answer;
- its sorted departures;
- the full text of the records the voice was handed;
- the world prompt the voice carried.

**Where that text came from.** The records were taken from the package or commit each answer actually ran on:
- **Sonnet 4.6:** the 16 Dec syr package and the 15 Dec alx package.
- **Both Ergo arms:** the 17 Dec packages.
- **October:** the records at the run's own commit, `f6ba69f2`.

All 492 records were found there.

**How each departure was sorted.** Each one went into one of three groups:
- **The record already stretched the source:** a record or the world prompt states the claim, and the voice repeated it.
- **The voice stretched the record:** the record says something narrower or different, and the voice went past it.
- **No record:** nothing the voice was given speaks to the claim.

**Unresolved sources.** Whether the record a departure rests on has a source that never resolved in the library was read mechanically from the evidence packs.

Counts are departures averaged over the two readers, under the literal rule.

### By setup

| | Wrong: from the record / from the voice / no record | Stretch: from the record / from the voice / no record | Stretches resting on an unresolved record |
|---|---|---|---|
| Sonnet 4.6 | 7.5 / 4.5 / 0 | 39.5 (65%) / 19 (31%) / 2 | 12.5 (21%) |
| Ergo, delivery note | 1 / 0.5 / 0 | 36 (91%) / 3.5 (9%) / 0 | 7 (18%) |
| Ergo, short-but-deep note | 2.5 / 2 / 0 | 44.5 (88%) / 6 (12%) / 0 | 9 (18%) |
| Sonnet 4.5, October | 8 / 12 / 2 | 42 (60%) / 16.5 (23%) / 12 (17%) | 13 (18%) |

### By world (all setups together)

| | Wrong: from the record / from the voice / no record | Stretch: from the record / from the voice / no record | Stretches resting on an unresolved record |
|---|---|---|---|
| alx | 13 / 9 / 0 | 79 (68%) / 27.5 (24%) / 10 (9%) | 23.5 (20%) |
| syr | 6 / 10 / 2 | 83 (79%) / 17.5 (17%) / 4 (4%) | 18 (17%) |

### What the trace shows

- **Most Stretches start in the records.** About two-thirds of Sonnet's and nine-tenths of Ergo's Stretches repeat something a record or the world prompt already says.
  - Ergo almost never stretches past its records.
  - Sonnet adds about a third of its own.
  - October's Sonnet 4.5 also brought in claims no record gave it, about one Stretch in six.
- **A few records carry most of it.** 70 records lie behind the record-borne Stretches, and 15 of them account for 60%. Every setup repeats the same ones. The top records are:
  - `alx.dw.councils`
  - `alx.dw.original-sin` ("The doctor's imagery outweighed the courtroom's")
  - `syr.term.qyama`
  - `alx.dw.god` ("Our deepest habit was to speak of God as a teacher")
  - `syr.dw.adam-grace`
  - `syr.dw.authority-lived`
  - `syr.dw.god`
  - `alx.dw.suffering`
  - `alx.force.post-nicene-authority-shift`

  Most are doctrinal-witness records written in the world's voice, with ranked or summarising claims the sources do not make. Some of the record-borne Stretches come from the world prompt, which carries the whole world record, rather than from the records offered on the turn.
- **Wrong is split between record and voice.**
  - For Sonnet 4.6 and Ergo, most Wrongs repeat a record.
  - For October's Sonnet 4.5, most Wrongs are the voice's own.
- **About a fifth of the Stretches rest on a record whose source never resolved in the library.** These can't be checked against a primary text at all. The same holds in both worlds.

### What it means

Holding answers to at most one Stretch is mainly a records problem, not a model problem. A writing note can stop a voice adding its own Stretches; Sonnet would need that more than Ergo. But a voice that follows its records faithfully, as Ergo does, still carries the records' Stretches into every answer that uses them.

The fix with the most effect is to revise the doctrinal-witness records at the top of the list against their sources, and to vendor or repair the sources that don't resolve. That is records work under the build cycle, not a voice-model choice.

### Limits

- **Offered records missing for two runs.** The first Sonnet 4.6 run and the October run did not save the records the engine offered. For those answers, a Stretch from an offered but uncited record may have been sorted as "no record" or as "from the voice".
- **No October prompt.** October's world prompt could not be rebuilt, so October's prompt-borne claims may also be sorted as "no record".
- **One reader per answer.** Each answer's trace was read once, by one reader. One reader noted a close call between "from the record" and "from the voice" on the debt-and-guilt entries.

### Data

The data is in `Reads/fidelity/`:
- `trace/replies/`: the trace replies;
- `trace_tables.json`: the tables.

The requests are not stored, because they quote the sealed questions. The replies were scanned for sealed question wording before commit, and none was found.

## Reread under Mark's synthesis standard

Mark's standard for the voice, in his words: "The conversation should be able to summarize or piece together, it's not a legalistic quote machine, but it must stay true and consistent."

Under this standard, a summary or synthesis counts as fair liberty when two things hold:
- every part of it stands on the sources;
- nothing in the sources contradicts it.

It is a Stretch only when it claims more than the sources support. Examples are a ranking, a frequency, a "deepest habit", or a link no source makes.

### How it was read

- **What was reread.** All 371 departures the sorting pass had put down as "overstatement or added link" were reread against the sources, under the new standard. Each was judged either fair synthesis or Stretch.
- **What was not reread.**
  - Unsupported specifics stay Stretches, because a fact with nothing behind it is not a synthesis.
  - Wrongs stay Wrong.
- **Third reader.** Three answers split the two readers under the new standard, so a third reader graded them. The third reader's entries went through the same sorting and reread passes.
- **Cost.** No paid calls were made.

### What moved

Only 64 of the 371 became fair synthesis, about one in six. The other 307 still claim more than the sources support.

### Results: Representative answers

| | Sonnet 4.6 (15) | Ergo, delivery note (17) | Ergo, short-but-deep note (16) | Sonnet 4.5, October (14) |
|---|---|---|---|---|
| Meet the full standard: before → after | 0 → **1** | 3 → **6** | 1 → **4** | 0 → **0** |
| Stretches per answer: before → after | 4.0 → 3.4 | 2.3 → 2.0 | 3.2 → 2.7 | 5.1 → 4.8 |
| Answers with at most one Stretch: before → after | 0 → 1 | 5 → 9 | 1 → 2 | 1 → 2 |
| Answers with any Wrong (unchanged) | 11 | 2 | 4 | 9 |
| Answers with a false silence (unchanged) | 6 | 5 | 4 | 2 |

The answers that now pass:
- **Ergo, delivery note:** alx-09, alx-15, alx-19, syr-11, syr-13 and syr-15.
- **Ergo, short-but-deep note:** alx-19, syr-01, syr-11 and syr-13.
- **Sonnet 4.6:** alx-19.

### Trace under the new standard

| Stretches | From the record | From the voice | No record | On an unresolved record |
|---|---|---|---|---|
| Sonnet 4.6 (51.5) | 64% | 32% | 4% | 21% |
| Ergo, delivery note (34) | 94% | 6% | 0% | 19% |
| Ergo, short-but-deep note (43.5) | 90% | 10% | 0% | 21% |
| Sonnet 4.5, October (66.5) | 59% | 25% | 16% | 20% |
| alx, all setups (98) | 66% | 25% | 9% | 22% |
| syr, all setups (97.5) | 81% | 15% | 4% | 18% |

### Records that still carry Stretches

58 records still carry at least one Stretch. These are the top ones, with the words the voice repeated:

| Record | Stretches | The record's words behind them |
|---|---|---|
| `syr.term.qyama` | 11 | "They stayed in town, among their own kin, and served the congregation: the fast, the watch, the vigil, the singing." |
| `alx.dw.councils` | 8.5 | "first the teachers, then the bishop, and at the end the council"; "The emperor called it. He backed it with force." |
| `alx.dw.god` | 8.5 | "Our deepest habit was to speak of God as a teacher." |
| `syr.dw.authority-lived` | 8 | "The covenant's vowed men and women carried a standing of their own." |
| `syr.dw.god` | 7.5 | "We believed in one God… and we believed this out loud, against neighbors who taught o[therwise]" |
| `alx.dw.original-sin` | 6 | "[The doctor's] imagery outweighed the courtroom's." |
| `syr.dw.adam-grace` | 5.5 | "death's rule and sin's wounding, a sickness in the human race" |
| `alx.force.post-nicene-authority-shift` | 5 | "made the bishop of Alexandria the enforcer of conciliar orthodoxy across Egypt" |
| `syr.dw.gospel-harmony` | 4.5 | |
| `syr.term.catholicos` | 4.5 | |
| `syr.dw.outsiders-empire` | 4 | |
| `syr.gravity.covenant-life` | 3.5 | |
| `syr.dw.unsettled` | 3.5 | |
| `alx.term.psyche` | 3 | |
| `alx.dw.empire` | 3 | |

The full list is in `Reads/fidelity/trace_tables.json`, under `rules.synthesis.records_carrying_stretches`.

### What changes

- **The ranking of setups doesn't change, but the gap widens.** Ergo with the delivery note now passes 6 of 17 answers, against 1 of 15 for Sonnet 4.6 and 0 of 14 for October.
- **Ergo with the delivery note is the setup closest to the standard.** More than half its answers (9 of 17) now have at most one Stretch.
- **Still no setup meets the standard in most answers.** Two things keep failing them:
  - Stretches, which still average two or more per answer for every setup;
  - for Ergo, false silences, in 5 of 17 answers.
- **The records remain the main source of Stretches.** About nine in ten of Ergo's Stretches repeat a record, and so do two in three of Sonnet's. Most of those records are summaries in the world's own voice. Their rankings ("deepest habit", "outweighed"), staged schemes ("first the teachers, then the bishop, then the council") and sweeping claims ("stayed in town… served the congregation") go past what their sources set out.

### Limits

- **One reread per departure.** Each departure was reread once, by one reader. Close calls were noted, for example "staked everything" and "not the blame… laid upon a newborn".
- **Earlier limits still apply.** The limits listed for the regrade and the trace above also apply here.

### Data

The data is in `Reads/fidelity/`:
- `synth/replies/`: the synthesis reread;
- the third reader's added files, under `grade/` and `sort/`;
- `grade_tables.json` and `trace_tables.json`, both with a `synthesis` rule.

All of it was scanned for sealed question wording before commit, and none was found.

## Follow-up: the records list and Ergo's false silences

Both readings were done by Opus readers inside the session, with no paid calls.

### (a) Records-revision list

For each of the 15 records that carry the most Stretches, a reader saw:
- the record as it stands now;
- the sentences answers repeated from it;
- the record's own source passages, resolved from the library.

For each stretching sentence, the reader gave the source line it goes past, what that source supports, and a suggested wording within it.

The list was rendered for review as an artifact, and the readers' replies are in `Reads/fidelity/records_list/replies/`. The suggested wordings are drafts for the build cycle, which revises records. No record was edited.

| Record | Stretches | Sources | Main problems |
|---|---|---|---|
| `syr.term.qyama` | 11 | partly resolved (Aphrahat VI only) | "stayed in town… served the congregation", "did not leave for the desert", "for good": Aphrahat says "dwell alone", "be a stranger to men" |
| `alx.dw.councils` | 8.5 | partly (De Decretis unresolved) | the staged "teachers, then bishop, then council" scheme; Nicaea claims unchecked |
| `alx.dw.god` | 8.5 | resolved | "Our deepest habit" (a ranking); "creation is his school, scripture his main lesson"; "the slow healing of a soul" not found |
| `syr.dw.authority-lived` | 8 | partly | "a standing of their own"; the three-path scheme; a synodal letter, the rank and the precedence quarrel unsourced |
| `syr.dw.god` | 7.5 | partly (Prose Refutations, Laws of Countries unresolved) | most anti-Marcion, anti-Mani and Bardaisan claims unchecked |
| `alx.dw.original-sin` | 6 | partly (De Principiis unresolved) | "The doctor's imagery outweighed the courtroom's"; "We did not speak of guilt at birth" (contradicted by Origen on Romans) |
| `syr.dw.adam-grace` | 5.5 | partly | "sin's wounding, a sickness"; "nailed it to his cross" unsourced |
| `alx.force.post-nicene-authority-shift` | 5 | none resolved | nothing checkable |
| `syr.dw.gospel-harmony` | 4.5 | partly | harmony-in-worship and Sheol-pledge claims unchecked |
| `syr.term.catholicos` | 4.5 | none (GEDSH not vendored) | nothing checkable |
| `syr.dw.outsiders-empire` | 4 | partly | the Edessa flood and first-day claims unchecked; "We were not hiding" against Sozomen II.11 |
| `syr.gravity.covenant-life` | 3.5 | partly | "ihidaya" naming both the vowed and Christ not shown in the vendored English |
| `syr.dw.unsettled` | 3.5 | none resolved | nothing checkable |
| `alx.term.psyche` | 3 | partly | "acting through the body" adds a link |
| `alx.dw.empire` | 3 | none resolved | "exiled him five times" and "fathers were beheaded" unchecked |

**Two cross-cutting findings**
- **Four records have no source that resolves at all, and most of the others only partly resolve.** For those records the build cycle can't check the claims until the sources are vendored or the loci repaired. This is also why about a fifth of all Stretches rest on unresolved records.
- **Readers found process commentary in the body of three records:** `syr.term.qyama`, `alx.dw.councils` and `alx.dw.god`. The project's rules treat that as corruption to remove. It is noted here for the records' owners, and not touched.

### (b) Ergo's false silences

**How it was read.** A reader looked at every Representative answer from five setups:
- plain Ergo with no writing note;
- Ergo with the writing note;
- the delivery and dense arms;
- Sonnet 4.6.

It listed every sentence that states a limit of what the world's writings say, and judged each a true limit or a false silence against the evidence pack. It also said whether the records given to the voice spoke to the point.

**About the setups.** Plain Ergo and the note arm ran on the same 17 Dec packages, with the same replayed gate, as the delivery arm. So their offered records are taken from the delivery arm's saved offer. Each answer was read once.

| | Answers | Limit sentences | Answers with a false silence | False silences | In the records given: yes / partly / no |
|---|---|---|---|---|---|
| Ergo, no note | 15 | 15 | **3** | 4 | 0 / 1 / 3 |
| Ergo, writing note (with the true-limits line) | 16 | 20 | **7** | 8 | 0 / 5 / 3 |
| Ergo, delivery note | 17 | 27 | **6** | 8 | 1 / 5 / 2 |
| Ergo, short-but-deep note | 16 | 35 | **7** | 12 | 0 / 4 / 8 |
| Sonnet 4.6 | 15 | 26 | **7** | 14 | 3 / 4 / 7 |

**What it shows**
- **The writing note raises Ergo's false silences.**
  - Without it, Ergo made 15 limit statements across 15 answers, and 3 answers had a false silence.
  - With it, limit statements rose to 20, 27 and 35 as the note grew, and 6 or 7 answers had a false silence.
  - The note itself models limit phrasing ("say a limit the way our own people would: 'we did not write that down'"). The short-but-deep note adds "say a limit in one short sentence".
  - The "a limit you state must be true" line did not hold this back.
  - The numbers are small (15 to 17 answers per setup), so the direction is clear but the size is not settled.
- **Most false silences are about something the voice was not handed.**
  - The passage that speaks is mostly in the library, not in the records offered on the turn: "no" or only "partly" in the records given, in 42 of 46 cases.
  - So the voice states a limit of what it was given as though it were a limit of the world's writings.
  - Examples: Origen on Romans on inborn sin, Sozomen II.11 on concealment in Persia, Palladius on Ephrem's famine work, and Constantinople 381.
- **Some false silences start in the records themselves.**
  - `alx.dw.original-sin` says "We did not speak of guilt at birth", and four answers repeated it.
  - The Ephrem famine record's absent-detail note says the day-to-day organization is not told. Palladius tells part of it.
  - The records most often named on false silences are `syr.dw.penitence-prayer`, `alx.dw.original-sin`, `alx.gravity.soul-transformation` and `syr.dw.cost-distance`.
- **Sonnet 4.6 has as many as Ergo with the notes**, and in 3 cases the records it was given did speak.

**What would fix it**
- **The note.** Drop the modelled limit phrases, and limit-stating, from the Ergo note. Instead, say that what the voice was not given is not a silence of the world's writings: a limit is stated only when the records given say the matter is unknown. That is a note change for a trial arm.
- **The records.** Correct the records whose own limit lines are false, starting with `alx.dw.original-sin` and the Ephrem famine record. That is records work.

**Limits:** one reader per answer; readers could open but not search the large library files; the plain-Ergo and note arms' offered records are inferred from the delivery arm's.

## The limits-note arm, built for the side-by-side

Mark asked for an arm with a revised note to join the Plan A side-by-side. It is built in the trial harness, and nothing has run.

**What the note says.** The note is `LIMITS_NOTE` in `Sandbox/DeepSeek-Trial/ergo_fix.py`. It keeps:
- the reading-level lines;
- the line that tells the voice not to say the prompt's own labels;
- the line asking that every paragraph carry a tag.

It drops the modelled limit phrases ("we did not write that down", "no letter of ours tells it") and the push to state limits. In their place it says:
- what the voice was not given this turn is not a silence of the world's writings;
- answer from what was given, and do not tell the visitor what the writings leave out;
- say that something is unknown only when what was given says so, and then say exactly what is unknown, once.

**The two arms.**
- `ergo_limits` puts the note on Ergo.
- `planA_limits` puts it on Plan A: Sonnet 5.5 as the voice, with Haiku 5.5 doing the safety, reader and turn-picker checks.

Both arms keep the delivery arm's resend on an empty draft and its paragraph repair. The plain `planA` arm runs the engine as it is, with no note.

**What a run needs.**
- Plan A's own checks are fresh calls on Haiku 5.5. They can't be replayed from the stored Haiku 4.5 calls.
- The harness refuses to start a Plan A arm until both models have a published price row in `engine/m8/price_tables.py`. Haiku 5.5's row was added to `main` in pull request #2058 and merged into this branch.

**Status.**
- All 16 trial tests pass, and a dry run prints both arms' settings.
- The run itself still waits on:
  - Bedrock access to Sonnet 5.5 and Haiku 5.5;
  - Mark's approval of a name and cap.
- With the plain and reading-context arms, the side-by-side would have six arms and cost about $3.20. A $4 cap fits it.
