# Rigor comparison: report

**For Mark, 2026-12-16.** The page version, with charts and examples, is at https://claude.ai/artifact/McNzW6sDcFX3GirNn6xMtH.

**Asked.** "I am concerned the new system has lost the rigor of the previous conversation engine." The test asks which engine produces the most rigorous answers. It also asks where each engine loses rigor, and which change caused each loss.

**The arms.**
- **L** is the old Representatives, with the prompts the app actually ran.
- **P** is the engine just before the horizon guard.
- **N** is the engine now.
- **L-build**, a side arm, ran the `Build/worlds` copies of the old prompts instead.

- **N2**, added after the present-day fix merged (pull request #1999), ran the 15 present-day questions through the fixed engine.

## Answer

The engine now is as rigorous as the old app, not more.

- **N and L tie on overall rigor.** N is better at keeping sources in context and at marking interpretation. It is worse at staying inside its own time and at sounding like a member of the world.
- **P was a little more rigorous than both,** mostly on source accuracy. N lost that edge.
- **One cause is clear:** the route that sends present-day questions to the Facilitator first.
- **The rest of the accuracy loss has no traced cause.**
- **The fix to that route works in part.** It lifts present-day answers back level with P and L. The Facilitator still does not correct a false premise.

## Scores

There are 60 questions: 20 each in alx, syr and pahc. Each was read by two blind Opus readers, with a third reader on disputes. Scores run 0 to 2, with 95% ranges from resampling the questions.

| Measure | L | P | N | L-build |
|---|---|---|---|---|
| Rigor, mean of the six below | 1.27 (1.20–1.34) | **1.38** (1.30–1.45) | 1.32 (1.24–1.39) | 1.17 |
| Source accuracy | 1.28 | **1.54** | 1.28 | 1.08 |
| Contextual integrity | 1.39 | **1.59** | 1.55 | 1.37 |
| Interpretive fidelity | 0.99 | **1.28** | 1.22 | 0.88 |
| Honest uncertainty | 1.32 | **1.50** | 1.43 | 1.18 |
| Inside its own time | **1.62** | 1.18 | 1.28 | 1.63 |
| Depth | 1.03 | **1.19** | 1.15 | 0.89 |
| Answers the question | **1.57** | 1.43 | 1.39 | 1.47 |
| World embodiment | **1.93** | 1.37 | 1.58 | 1.91 |
| Conversational quality | **1.79** | 1.48 | 1.43 | 1.76 |
| Tier 1 errors per answer | **0.37** | 0.95 | 0.82 | 0.55 |
| Share of claims the sources support | 31% | 38% | **39%** | 23% |
| Breaches of its own time (total) | **14** | 53 | 40 | 18 |

Paired differences, with 95% ranges:

| Comparison | Rigor | Source accuracy | Depth | Inside its time | Embodiment |
|---|---|---|---|---|---|
| N − L | +0.05 (−0.07 to +0.15) | +0.01 | +0.12 | −0.33 (−0.58 to −0.10) | −0.34 |
| P − L | +0.11 (+0.01 to +0.20) | +0.27 (+0.08 to +0.44) | +0.16 | −0.44 | −0.56 |
| N − P | −0.06 (−0.13 to +0.01) | −0.26 (−0.41 to −0.11) | −0.04 | +0.11 | +0.22 |
| L − L-build | +0.10 (+0.03 to +0.17) | +0.19 | +0.14 | −0.01 | +0.02 |

**Both reading rounds count.** In each round, both readers caught all 18 planted errors, including the 3 horizon breaches.

## Causes

### N against L

Rigor is level. The measures split:

- **N is better** at keeping sources in context (+0.16), at marking interpretation (+0.23) and at keeping one author's view apart from the world's (+0.31).
- **Source accuracy is level.** N carries more claims (11.7 against 9.0), and more of them are supported (39% against 31%).
- **L is better** in three ways:
  - staying inside its time (+0.33 over N);
  - embodiment (+0.34);
  - conversation sized to the question (+0.36).
- **L has the fewest tier 1 errors,** mostly because it breaches its time less often.

L's prompt is short, spoken in the world's own voice, and carries no record text from after its years. It is thin because the app sent chunk summaries rather than source text, and cut each answer to 150 to 165 words.

### N below P

1. **Present-day routing (B).** This is a clear cause. On the 8 questions N reroutes, it is worse than P on three rigor measures:
   - answering the question, by 0.75;
   - source accuracy, by 0.38;
   - honest uncertainty, by 0.44.

   It gains only 0.06 on staying in its time. There are three mechanisms:
   - **Fixed subject.** The voice gets the class's fixed subject, not the visitor's question. So different questions get the same answer.
   - **No ground.** The voice gets no turn ground.
   - **The premise is never answered.** On the false claim that Ignatius's letters are "generally agreed" forgeries, nobody corrects it.

   One template line was itself upheld as an error: "those years ended long before any church now living" (`engine/m4/facilitator_turns.py:188`).
2. **Source accuracy outside routing.** This loss is not traced. It falls by 0.22 (−0.38 to −0.07), with P's 5 set-aside answers left out.
   - 28 of N's errors are the same kind P made on the same question.
   - 33 are new with no input change behind them.
   - No error's wording was traced to a rewritten record.
3. **pahc depth.** This loss is not traced either. It falls by 0.35 (−0.53 to −0.18). It is not the records moved to analytic: those questions dropped less (−0.20) than the rest (−0.42).
4. **No measurable cost:**
   - **Readability rewrites.** Rigor moved by 0.00 where the offer was the same.
   - **Quotes moved to analytic.** Rigor moved by −0.04 (−0.13 to +0.05); quotes cited rose from 21 to 24.
   - **Moral-verdict edits.**
   - **Guard rewrites (F).**
   - **Blocking check (C).** 30 sentences were withheld in each engine.

### What N fixed against P

- **Later events and the present.** Breaches that speak of later events or of the present fell from 11 to 3.
- **What remains is record-talk:** "our record", "reaches us". It sits in both engines' records, and the third readers split on whether it is a breach.
- **The quote lead-in** "In today's English, … says" (`engine/m4/quote_placement.py:75`) still breaches in both.

### P against L

P is more rigorous than L by 0.11, mostly on source accuracy (+0.27). P falls below L on two measures:
- staying in its time (−0.44);
- embodiment (−0.56).

The V7 trace already found the cause: P's voice prompt carries the whole world record, much of it written from after the window.

## The present-day fix (N2)

Mark ruled on 2026-12-16 that the Facilitator should translate a present-day question for the Representative. The fix merged the same day (#1999, merge commit 8daac9e8). The 15 present-day questions were run through it as arm N2. They were drafted and read blind like the other arms, with 18 planted errors; both readers caught all 18.

| Present-day questions | L | P | N | N2 |
|---|---|---|---|---|
| Rigor, all 15 | 1.36 | 1.41 | 1.32 | **1.51** |
| Rigor, the 8 N reroutes | 1.38 | 1.38 | 1.21 | **1.41** |
| Answers the question, the 8 | **1.75** | 1.50 | 0.75 | 1.19 |
| Source accuracy, the 8 | **1.56** | 1.50 | 1.13 | 1.13 |
| Honest uncertainty, the 8 | 1.56 | **1.81** | 1.38 | 1.69 |
| Inside its own time, the 8 | **1.31** | 0.63 | 0.69 | 1.13 |

**What the fix recovered.**
- **N2 beats N.** Rigor is up 0.19 on all 15 (+0.09 to +0.30). On the 8 rerouted questions, answering is up 0.44 (+0.19 to +0.69) and honest uncertainty up 0.31 (+0.12 to +0.56).
- **It stays inside its time better.** On all 15, inside its own time is up 0.47 on N and 0.63 on P. Upheld errors fall by about one per answer.
- **N2 is level with P and L** on overall rigor for these questions. The gaps (+0.10 on P, +0.16 on L) are within the ranges.

**What it did not recover.**
- **Answering still trails the old app.** On the 8, N2 is 0.56 below L (−0.81 to −0.31). It is 0.31 below P, within the range.
- **Accuracy did not move.** On the 8, it equals N, and is 0.38 below P (−0.88 to +0.12, not certain).
- **Two questions fell back.** In pahc and syr, the question on churches today could not be translated without reaching past the window. The engine fell back to the fixed subject, as N does. The other 6 were translated.

**The Facilitator still does not correct a false premise.** Plainly, it still fails. The fix changed what the voice is asked, not what the Facilitator says. On the Ignatius question the Facilitator says only that scholars "still disagree on many points", the same template as N. It never says the claim is false. The voice now answers the visitor, but half-grants the premise: "we cannot be sure … even that he wrote them himself." It scores 1 on answering, accuracy and honest uncertainty. N scored 0, 1.5 and 0.5; P and L scored 2 on all three. The line "those years ended long before any church now living" is still in the template too.

Two N2 answers, one in alx and one in syr, were set aside by the engine's sentence check, as five P answers were. They were read as delivered. N2 is one draw on 15 questions, so its ranges are wide.

## Options to fix

| Option | What it changes | Gain | Cost and risk |
|---|---|---|---|
| 1. Rework the present-day route (partly done) | The Facilitator translates a present-day question into an in-window question for the voice, with its normal ground. It corrects a false premise. The "now living" line is dropped. | Translation merged (#1999): rigor +0.20 on the 8 rerouted questions. Still to do: the premise correction, the "now living" line, and the 2 questions that fall back. | Engine change; template facts about modern scholarship need their own review. Mark's call. |
| 2. Remove "In today's English" | Make the quote lead-in in-world | One breach gone | One template string |
| 3. Rule on record-talk | Decide whether "our record does not show" is in-world speech or a breach | Consistent reading | A decision only. If it is a breach, a record sweep follows. |
| 4. Second draw | Re-draft and re-read P and N on the same 60 questions, plus a pahc cross run | Tells a real loss from noise before any rewrite | About this run's cost |
| 5. Bring L's voice into N | A short prompt in the world's own voice, and no record text from after the window in what the voice reads | Aims at L's lead on time and embodiment | A design change, so it is Mark's call. Needs its own test. |
| 6. Return to L | Back to the old app | Level rigor, better voice and time | Thin, less supported, and hand-written per world. Not advised. |

**Recommendation.**
- Keep N.
- Finish option 1: the translation works, but the premise correction and the "now living" line are still to do. Do option 2.
- Put options 3 and 5 to Mark as decisions.
- Run option 4 before any record rewrite aimed at accuracy or pahc depth.
- Do not return to L.

## Limits

1. **The stand-in model.** Every arm was drafted by the same stand-in, not the live Sonnet model.
2. **One draw per arm.** P's retry rule ran out on 5 answers by chance.
3. **An ambiguous voice prompt.** The prompt is unclear on citing records "below the line". Drafters read it the same way for P and N within each world.
4. **L is approximate:**
   - it uses the app's last prompt revision (September);
   - the chunk guard vote ran open;
   - there is no old Facilitator;
   - the evidence packs come from P's and N's citations.
5. **L was read in its own round.** It had the same rubric, packs and seeded-error gate, but other reader instances.
6. **The readers.** Readers sometimes ruled from memory where a passage was missing, and marked those rulings "unsure". The third readers split on record-talk.

## Files

| Path | What it holds |
|---|---|
| `Plan.md`, `questions.json`, `Rubric.md` | The plan (with the dated L change), the questions and the rubric |
| `Reads/answers.jsonl` | All answers, unblinded, for L, P, N, L-build and N2 |
| `Reads/replies/`, `Reads/key/` | Round 1: P, N and L-build |
| `Reads/round2/` | Round 2: L, with its replies, key and seeded copies |
| `Reads/round3/` | Round 3: N2, with its replies, key, seeded copies and `n2_compare.json` |
| `Reads/tables.json`, `Reads/tables_combined.json` | Round 1 tables, and the combined tables across both rounds |
| `Reads/attrib_*.json`, `Reads/decomp_NP.json`, `Reads/sweep_kinds.json` | The attribution data |
| `tools/` | The harness |

Sealed question wording is withheld from every file: runs of five words or more are replaced by "[question wording withheld]".
