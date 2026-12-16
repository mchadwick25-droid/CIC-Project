# Rigor comparison: report

**For Mark, 2026-12-16.** The page version, with charts and examples, is at https://claude.ai/artifact/McNzW6sDcFX3GirNn6xMtH.

**Asked.** "I am concerned the new system has lost the rigor of the previous conversation engine." The test asks which engine produces the most rigorous answers. It also asks where each engine loses rigor, and which change caused each loss.

## Answer

The engine has not lost rigor overall, but one new route has.

- **P and N are the same overall.** Rigor is the same for the engine before the horizon guard (P) and the engine now (N), within noise.
- **Both beat L.** Both are clearly more rigorous than the older hand-written Representatives (L).
- **N stays in its time better than P.**
- **One change costs rigor:** the route that sends present-day questions to the Facilitator first (B).
- **One loss is unexplained.** N is also less accurate on sources than P, and no record change explains it.

## Scores

There are 60 questions: 20 each in alx, syr and pahc. Each was read by two blind Opus readers, with a third reader on 110 answers. Scores run 0 to 2, with 95% ranges from resampling the questions.

| Measure | L | P | N |
|---|---|---|---|
| Rigor, mean of the six below | 1.17 (1.10–1.24) | **1.38** (1.30–1.45) | 1.32 (1.24–1.39) |
| Source accuracy | 1.08 | **1.54** | 1.28 |
| Contextual integrity | 1.37 | **1.59** | 1.55 |
| Interpretive fidelity | 0.88 | **1.28** | 1.22 |
| Honest uncertainty | 1.18 | **1.50** | 1.43 |
| Inside its own time | **1.63** | 1.18 | 1.28 |
| Depth | 0.89 | **1.19** | 1.15 |
| Answers the question | **1.47** | 1.43 | 1.39 |
| World embodiment | **1.91** | 1.37 | 1.58 |
| Natural and engaging | **1.85** | 1.58 | 1.64 |
| Tier 1–2 errors per answer | 2.95 | **2.13** | 2.58 |
| Share of claims the sources support | 23% | 38% | **39%** |
| Breaches of its own time (total) | **18** | 53 | 40 |

Paired differences, with 95% ranges:

| Comparison | Rigor | Source accuracy | Depth | Inside its time |
|---|---|---|---|---|
| N − P | −0.06 (−0.13 to +0.01) | −0.26 (−0.41 to −0.11) | −0.04 | +0.11 |
| N − P, without P's 5 set-aside answers | −0.03 | −0.22 (−0.38 to −0.07) | −0.12 (−0.25 to 0.00) | +0.27 (+0.05 to +0.50) |
| P − L | +0.21 (+0.12 to +0.30) | +0.46 | +0.30 | −0.45 |

Both readers caught all 18 planted errors, including the 3 horizon breaches. Per measure, the two readers agree exactly 67 to 88% of the time, and within one point 97 to 100%.

## Causes

### N below P

1. **Present-day routing (B).** This is a clear cause. On the 8 questions N reroutes, it is worse than P on three rigor measures:
   - answering the question, by 0.75;
   - source accuracy, by 0.38;
   - honest uncertainty, by 0.44.

   It gains only 0.06 on speaking from inside its time.
   - **Fixed subject.** The voice gets the class's fixed subject, not the visitor's question. So different questions get the same answer.
   - **No ground.** The voice gets no turn ground for these questions.
   - **The premise is never answered.** The Facilitator's template doesn't address the visitor's premise. On the false claim that Ignatius's letters are "generally agreed" forgeries, nobody corrects it.
   - **One template line was upheld as an error:** "those years ended long before any church now living" (`engine/m4/facilitator_turns.py:188`).
2. **Source accuracy outside routing.** This loss is not traced. With the reroutes and P's set-asides left out, N is still 0.22 lower. N's answers are longer and carry more claims ("claim beyond the source" errors rose from 32 to 46).
   - 28 of N's errors are the same kind P made on the same question.
   - 33 are new with no input change behind them.
   - Searching for each error's wording found no case where a rewritten record put the error there.
3. **pahc depth.** This loss is not traced either. In pahc, N's depth is 0.35 lower (−0.53 to −0.18). It is not the records moved to analytic: the questions that lost those records dropped less (−0.20) than the rest (−0.42). The candidates are pahc's prompt-level changes, or drafting noise.
4. **No measurable cost:**
   - **Readability rewrites.** Questions with the same offer differ by 0.00 on rigor.
   - **Quotes moved to analytic.** Offer slots changed on 38 occasions and quotes cited rose from 21 to 24. Rigor on those questions moved by −0.04 (−0.13 to +0.05).
   - **Moral-verdict edits.** No error traced to them.
   - **Guard rewrites (F).** Nothing traced, apart from the pahc candidate above.
   - **The blocking check (C).** 30 sentences were withheld in each engine.

### What N fixed

- **Later events and the present.** Breaches that speak of later events or of the present fell from 11 to 3.
- **What remains is record-talk.** Most of what is left is the voice describing its own surviving sources ("our record", "reaches us", "survives"): 17 in P and 20 in N. That wording sits in both engines' records, about 100 to 160 times per world. The third readers split on whether it is a breach.
- **One code-placed lead-in still breaches in both.** It is "In today's English, … says" (`engine/m4/quote_placement.py:75`).

### P below L

P is more rigorous than L by 0.21. L's weaknesses:
- 23% of its claims are supported;
- it makes 19 invented details, against P's 2;
- its depth is 0.89.

The old app sent chunk summaries rather than source text, and cut answers to 150 to 165 words.

P falls below L on three measures:
- speaking from inside its time (−0.45);
- embodiment (−0.54);
- sounding natural (−0.27).

The V7 horizon trace already found the cause: P's voice prompt carries the whole world record, much of it written from after the window.

## Options to fix

| Option | What it changes | Gain | Cost and risk |
|---|---|---|---|
| 1. Rework the present-day route | Give the voice the visitor's own question, with only its present-day part removed, and its normal ground. Have the Facilitator correct a false premise from template facts. Drop the "now living" line. | Recovers most of B's loss on 8 of 60 questions | Engine change. A governance change, so it is Mark's call. |
| 2. Remove "In today's English" | Make the quote lead-in in-world | One breach gone in both engines | One template string |
| 3. Rule on record-talk | Decide whether "our record does not show" is in-world speech or a breach | Consistent reading | A decision only. If it is a breach, a large record sweep follows. |
| 4. Second draw | Re-draft and re-read P and N on the same 60 questions, plus a pahc cross run (P prompt, N records) | Tells a real loss from noise before any rewrite | About this run's drafting and reading cost |
| 5. Return to L | Back to the hand-written prompts | Voice and time | Clearly less rigorous; not advised |

**Recommendation.**
- Keep N.
- Do options 1 and 2.
- Put option 3 to Mark as a decision.
- Run option 4 before any record rewrite aimed at accuracy or pahc depth.

## Limits

1. **The stand-in model.** Every arm was drafted by the same stand-in, not the live Sonnet model.
2. **One draw per arm.** P's retry rule ran out on 5 answers by chance. P then showed only the Facilitator's set-aside line.
3. **An ambiguous voice prompt.** The prompt is unclear on citing records "below the line". Drafters read it the same way for P and N within each world.
4. **L is approximate:**
   - it uses the Build revision of each prompt, while the app ran a longer revision;
   - the chunk guard vote ran open;
   - there is no old Facilitator;
   - the evidence packs come from P's and N's citations.
5. **The readers.** Readers sometimes ruled from memory where a passage was missing, and marked those rulings "unsure". The third readers split on record-talk.

## Files

| Path | What it holds |
|---|---|
| `Plan.md`, `questions.json`, `Rubric.md` | The plan, the questions and the rubric, filed before drafting |
| `Reads/answers.jsonl` | All 180 answers, unblinded, with routing, offers, withheld counts, final scores and upheld errors |
| `Reads/replies/` | Every reader reply (reader-1, reader-2, adjudicator) |
| `Reads/key/` | The seed, the item key, the batches and the seeded copies |
| `Reads/tables.json` | Per-arm tables, paired differences and agreement |
| `Reads/attrib_*.json`, `Reads/decomp_NP.json`, `Reads/sweep_kinds.json` | The attribution data |
| `tools/` | The harness: the P and N driver, the L builder, the export, scoring and tables |

Sealed question wording is withheld from every file: runs of five words or more are replaced by "[question wording withheld]".

The working set stays outside the repository. It holds the request files, the reply files and the worktrees.
