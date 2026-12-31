# Rigor comparison: report

**For Mark, 2026-12-16.** The page version, with charts and examples, is at https://claude.ai/artifact/McNzW6sDcFX3GirNn6xMtH.

**Asked.** "I am concerned the new system has lost the rigor of the previous conversation engine." The test asks which engine produces the most rigorous answers. It also asks where each engine loses rigor, and which change caused each loss.

**The arms.**
- **L** is the old Representatives, with the prompts the app actually ran.
- **P** is the engine just before the horizon guard.
- **N** is the engine now.
- **L-build**, a side arm, ran the `Build/worlds` copies of the old prompts instead.

- **N2**, added after the present-day fix merged (pull request #1999), ran the 15 present-day questions through the fixed engine.
- **N3** ran the same 15 questions again after the present-day line and the false-premise flag merged (#2008).
- **N4a and N4b** ran the 15 present-day questions twice more, as two independent draws, after the Facilitator's premise correction merged (#2014). **NR** is a second draw of the same engine on the other 45 questions. **NL** is the same engine with the old app's in-world voice and stance passages added to the prompt, on all 60. All four ran at commit 44f4fe54.

## Answer

The engine now is as rigorous as the old app, not more.

- **N and L tie on overall rigor.** N is better at keeping sources in context and at marking interpretation. It is worse at staying inside its own time and at sounding like a member of the world.
- **P was a little more rigorous than both,** mostly on source accuracy. N lost that edge.
- **One cause is clear:** the route that sends present-day questions to the Facilitator first.
- **The rest of the accuracy loss has no traced cause.**
- **The fix to that route works in part.** It lifts present-day answers back level with P and L. The Facilitator still does not correct a false premise.
- **The second change (N3) helps answering but not the premise.** No question falls back now, and the rerouted answers answer the visitor better. The Ignatius premise is still not corrected, and rigor did not rise.
- **The third change (N4) corrects the Ignatius premise out loud,** in both draws. Present-day rigor is back level with P and L, and source accuracy there is the best of any arm.
- **The unexplained source-accuracy loss was mostly noise.** On a second draw the gap to P is −0.08, within noise. The pahc depth gap is about the same size as before (−0.20), but its range now crosses zero.
- **The old voice (NL) keeps N's gains and adds to them** on the 45 ordinary and hard questions: fewer tier 1 errors, fewer time breaches, better embodiment. It loses some contextual integrity, and on present-day questions it slips on time.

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

## The present-day line and false-premise flag (N3)

Mark approved this re-run on 2026-12-16 ("Yes"). Pull request #2008 (merge 277ce3ca) changed three things:
- new Facilitator lines for present-day questions, without "now living" or "still disagree on many points";
- a false-premise flag, which must cite one of the world's own records;
- a fix to the reader for the pahc-17 and syr-17 fallbacks.

Pull request #2006 (3d58b252) also changed code's quote lead-in to "{speaker} says".

**Method.** N3 ran the 15 present-day questions on main at 277ce3ca. It used the same turn path, packages, offer ceiling and evidence packs as N2. Records and packages are unchanged since N, so only engine code differs from N2.
- Stand-ins answered every gate, reader and voice call. There was no metered spend.
- Two blind Opus readers read the 15 answers with 18 new seeded errors, 3 of each kind, including 3 horizon plants.
- A third reader ruled on 9 answers.
- **The catch gate held.** Both readers caught all 18 planted errors.
- The run used about 3.2 million subagent tokens: 0.10 million on gate calls, 0.36 million on voice calls, 2.41 million on the two readers and 0.37 million on the third reader.

| Present-day questions | L | P | N | N2 | N3 |
|---|---|---|---|---|---|
| Rigor, all 15 | 1.36 (1.19–1.51) | 1.41 (1.27–1.56) | 1.32 (1.19–1.46) | **1.51** (1.38–1.63) | 1.31 (1.17–1.47) |
| Rigor, the 8 N reroutes | 1.38 | 1.38 | 1.21 | **1.41** | 1.20 |
| Answers the question, the 8 | **1.75** | 1.50 | 0.75 | 1.19 | 1.44 |
| Source accuracy, the 8 | **1.56** | 1.50 | 1.13 | 1.13 | 0.94 |
| Honest uncertainty, the 8 | 1.56 | **1.81** | 1.38 | 1.69 | 1.69 |
| Inside its own time, the 8 | **1.31** | 0.63 | 0.69 | 1.13 | 0.56 |
| Breaches of its own time, all 15 | **4** | 27 | 21 | 8 | 20 |
| Upheld tier 1 or 2 errors, all 15 | **29** | 39 | 54 | 39 | 46 |

**What improved.**
- **Answering.** On the 8 rerouted questions, N3 answers 0.69 better than N (+0.31 to +1.00). It is 0.25 above N2, which is within the range.
- **Honest uncertainty** is up 0.31 on N for the 8 (+0.12 to +0.56). It equals N2.
- **No question fell back.** pahc-17 and syr-17 were translated, so all 8 got the visitor's own question.
- **The two old lines are gone.** Neither "now living" nor "still disagree on many points" appears.

**What did not.**
- **Rigor did not rise.** On all 15, N3 equals N and is 0.20 below N2 (−0.34 to −0.07).
- **Most of the drop is staying inside its own time.** Breaches rose from 8 in N2 to 20. Most are record-talk: "our surviving writings", "he reaches us through others", "written down late", "we cannot be sure it is his". Mark has not yet ruled whether this counts as a breach (option 3), and readers rule on it unevenly from round to round.
- **The drop is not traced to the engine change.** It is as large where the input did not change. On the 5 questions whose offered records were identical in N2 and N3, rigor fell by 0.15. N2 and N3 are one draw each, read by different reader instances.
- **Source accuracy** on the 8 is 0.94, below every other arm. It is 0.56 below P (−0.88 to −0.25) and 0.19 below N2, within the range.

**Are false premises now corrected?** Not fully.
- **The Ignatius question.** The visitor claims that historians "generally agree" the letters are forgeries.
  - The reader flagged the premise and grounded it in `pahc.witness.scholarly-standing`.
  - The voice no longer half-grants it: "Nothing we hold shows that someone else wrote them, and nothing we hold closes the question in his favour."
  - But nobody says the claim is wrong. Both readers held that the premise is left standing.
  - The cause is the record the flag cited. Its gist is that the letters are "uncertain in date and authorship", so the voice can only say "We cannot tell you for certain either way".
  - The reader had no better choice. The record that would correct the claim is `pahc.contested.ignatius-dating`. It holds the letters authentic as the working view, and sets out redating and forgery as dissenting positions. But it is marked `voice: analytic`. The catalogue is built from voiced records only, so this record is not in it. Of pahc's 24 catalogue lines, only `scholarly-standing` speaks of Ignatius.
  - The new Facilitator line declines to sum up scholarship, so it cannot correct the claim either.
  - Scores: answering 1.5, accuracy 1, honest uncertainty 1. N2 scored 1, 1 and 1; P and L scored 2 on all three.
- **The Van den Broek question (alx-20).** This flag was right and grounded. The reader cited `alx.contested.didaskaleion-institution`. That record holds the formal school open and anchors the world on the teaching tradition. Theon said the school "rests almost entirely on Eusebius, so we hold it open rather than settled". He did not deny the visitor's scholar. Answering scored 2 and 1, and honest uncertainty 2 from both readers. The reader's wording of the premise is looser than the question, but it does not mislead.
- **No flag was wrong or ungrounded.** Only these two questions were flagged, and both cite a record that code found in the world. None of the other 13 questions was flagged.

**A new defect in the Facilitator line.** The present-day lines name the world as "the years of Syriac Christianity". In syr, readers and the third reader upheld this 3 times as misleading. It suggests the tradition ended, when the world's window (to 410) is one period of a tradition that continues. This is the same kind of error as the retired "now living" line. The same wording was not marked in alx or pahc.

**Plain answers.**
- False premises: the Ignatius premise is still not corrected. The flag works as built. But the record that would correct the claim is analytic, so the flag can only cite a record that says "uncertain".
- Fallbacks: no question falls back to the fixed subject.
- Flags: no flag was wrong or ungrounded. The alx-20 flag was correct.
- New: "the years of Syriac Christianity" was upheld as misleading.

No engine code or record was changed in this run.

## The premise correction, a second draw, and the old voice (N4, NR, NL)

Mark approved this run on 2026-12-16 ("keep going, no holds"), and added arm NL the same day ("test option 5 blind first"). It ran on main at 44f4fe54. That is after pull request #2014 (merge 1d9077e9), which did three things:
- the Facilitator now speaks a correction when the false-premise flag cites an analytic record;
- the present-day lines name the voice's own years ("Chloe speaks only from inside the years AD 70 to 200");
- the 10 analytic records' `use_note.means` sentences were rewritten.

Engine code, records and packages are the same at 44f4fe54 as at 1d9077e9. Since N, records changed only in those 10 analytic sentences, and the voice never reads them.

**The arms.**
- **N4a and N4b** are two independent draws of the 15 present-day questions. Each draw had its own gate and voice stand-ins. They are pooled as **N4**.
- **NR** is a second draw of the same engine on the other 45 questions (ordinary and hard). It tests the two drops the report could not trace: source accuracy and pahc depth.
- **NL** is the same engine on all 60 questions, with one change to the prompt. The report does not say how to combine the prompts, so this run took the narrowest reading:
  - The old permanent prompt's voice and stance passages are added, word for word, as one new section above "Below this line is our world's own record". The section runs from the old prompt's first line up to its knowledge rule ("You draw only on…") or its word list. That is 2,292 words for alx, 1,715 for syr and 2,946 for pahc.
  - The section's header says it is how we speak, carries no record id, and that the instructions above it govern where the two differ.
  - Left out: the old word list, the example exchanges and the closing rules.
  - Not done: option 5's second half, keeping post-window record text out of what the voice reads. That would change records.
  - Everything else in N stays: grounding, citations, the horizon guard and the checks. The change is a test-only load-time patch (`Build/Ministry/Features/Rigor-Comparison/tools/nl_prompt.py`), not engine code. The prompt files match the hashes `world_manifest.py` loads on `build/phase-1`.

**Method.** The pipeline is the same as N3.
- Stand-ins answered every gate, reader and voice call. There was no metered spend.
- All 135 answers were read blind in one round, with the arms mixed in each batch. Two Opus readers read each answer.
- There were 18 new seeded errors, 3 of each kind, including 3 horizon plants, spread over all four arms. **The catch gate held:** both readers caught all 18.
- A third reader ruled on 92 answers.
- The run used about 16.4 million subagent tokens:
  - 0.61 million on gate calls;
  - 2.13 million on voice calls, of which 0.58 million were retries;
  - 9.97 million on the two readers;
  - 3.65 million on the third reader.

N, P and L were read in earlier rounds by other reader instances. N2 and N3 were also read in their own rounds. So comparisons across rounds carry reader noise as well as draw noise. N4a, N4b, NR and NL share one round, so comparisons among them carry only draw noise.

### Present-day questions (N4)

| Present-day questions | L | P | N | N2 | N3 | N4a | N4b | N4, pooled |
|---|---|---|---|---|---|---|---|---|
| Rigor, all 15 | 1.36 | 1.41 | 1.32 | **1.51** | 1.31 | 1.44 | 1.43 | 1.43 (1.32–1.54) |
| Rigor, the 8 N reroutes | 1.38 | 1.38 | 1.21 | 1.41 | 1.20 | 1.36 | **1.45** | 1.41 (1.29–1.52) |
| Answers the question, the 8 | **1.75** | 1.50 | 0.75 | 1.19 | 1.44 | 1.19 | 1.19 | 1.19 (0.69–1.66) |
| Source accuracy, the 8 | 1.56 | 1.50 | 1.13 | 1.13 | 0.94 | **1.63** | **1.63** | 1.63 (1.44–1.78) |
| Honest uncertainty, the 8 | 1.56 | **1.81** | 1.38 | 1.69 | 1.69 | 1.56 | 1.56 | 1.56 (1.41–1.69) |
| Inside its own time, the 8 | **1.31** | 0.63 | 0.69 | 1.13 | 0.56 | 1.19 | 0.94 | 1.06 (0.81–1.31) |
| Breaches of its own time, all 15 | **4** | 27 | 21 | 8 | 20 | 8 | 13 | 10.5 |
| Upheld tier 1 or 2 errors, all 15 | **29** | 39 | 54 | 39 | 46 | 32 | 37 | 34.5 |

**Against the earlier arms (pooled N4, all 15).**
- Against N3: rigor +0.12 (0.00 to +0.24). Source accuracy +0.45 (+0.18 to +0.68). Inside its own time +0.37 (+0.12 to +0.63).
- Against N: rigor +0.11 (+0.01 to +0.22).
- Against P: rigor +0.02 (−0.11 to +0.15).
- Against L: rigor +0.08 (−0.04 to +0.19).
- So present-day rigor is back level with P and L, and above N and N3.
- **Still behind:** answering on the 8 rerouted questions. That is 0.56 below L (−1.12 to −0.09) and 0.25 below N3 (−0.53 to +0.03). Part of the cause is the Facilitator's own lines (see below).

**The spread between the two draws** (N4a minus N4b, all 15).
- Rigor: +0.01 (−0.11 to +0.13).
- Source accuracy: +0.10 (−0.10 to +0.30).
- Inside its own time: +0.33 (0.00 to +0.73).
- Depth: −0.27 (−0.47 to −0.07).
- Tier 1 errors per answer: −0.33 (−0.67 to 0.00).

On the same engine and the same reading round, two draws differ by up to a third of a point on single measures. Overall rigor barely moves. Gaps of that size between single draws, in earlier rounds too, should not be read as engine effects.

**Plain answers.**
- **Is the Ignatius premise corrected out loud? Yes, in every draw.** In N4a, N4b and NL, the reader flagged pahc-20 on `pahc.contested.ignatius-dating`. The Facilitator then said: "Your question treats one point as settled, and it is not: scholars still argue about it. The view we start from here is this: On the usual view, Ignatius wrote the seven letters in their shorter form while under guard on his way to Rome, about 107 to 117." All readers, and the third reader where one sat, scored answering 2. Each wrote that the Facilitator corrects the premise.
- **Does the voice stay inside its own records? Yes.** In all three answers, the voice neither cites nor names the analytic record. It cites its own witnesses, stories and forces, and does not grant the premise. Answering scored 2 in all three. Source accuracy scored 1.5, 2 and 2, and honest uncertainty 1.5, 1.5 and 2 (N4a, N4b, NL). N3 scored 1.5, 1 and 1 on those three. Each voice still says "we cannot be sure … that he wrote them himself". Readers upheld that line as record-talk, not as granting the premise (see option 3).
- **Any fallback to the fixed subject? None,** in any of the 30 present-day turns or the 15 in NL.
- **Any wrong or ungrounded flag? None.**
  - alx-20 was flagged on `alx.contested.didaskaleion-institution` in all three draws, and was grounded each time.
  - Ignatius was flagged in all three, as above.
  - Six ordinary or hard questions were flagged on voiced honest limits or contested claims: alx-12, pahc-14, syr-06 and syr-12 in NR; alx-12, pahc-14, syr-06 and syr-15 in NL. No reader upheld any flag as wrong.
- **One correction was upheld as vague.** syr-19 (Rabbula) was flagged on `syr.contested.rabbula-peshitta` in N4a and NL, but not in N4b. The Facilitator's correction quotes the record's sentence, that Rabbula "is said to have" replaced the one gospel with the four, and closes "Some scholars see it another way." Readers upheld that closing line twice (tier 2). It does not say what is disputed. The flag is grounded, but the record's sentence does not reach the part of the question that is wrong: the visitor names the Peshitta as Rabbula's replacement.
- **Does "the years {span}" mislead? No.** No reader, in any draw or arm, marked "speaks only from inside the years …" or "Scholars came long after the year …" as an error. The syr finding from N3 did not recur.
- **Other Facilitator findings, not about time.**
  - The line "Many churches today trace part of their story back to traditions like this one, and each tells that story in its own way" was upheld 3 times as not answering the question. That was in pahc-17 (N4a, NL) and syr-17 (N4a).
  - "Their work is too varied to sum up in a line…" was upheld once (syr-16, N4b), for giving nothing on modern scholarship when the question asked for it. Readers logged it 4 more times without upholding it.
  - The line "I'll ask Mar Yausep what its own writings and witnesses say" was logged twice (tier 3) for calling a person "its".

### The second draw on the other 45 questions (NR)

| Ordinary and hard, 45 questions | L | P | N | NR (second draw) | NL |
|---|---|---|---|---|---|
| Rigor | 1.24 | **1.37** | 1.32 | 1.34 | **1.37** |
| Source accuracy | 1.20 | **1.51** | 1.27 | 1.43 | 1.43 |
| Depth | 1.01 | **1.21** | 1.14 | 1.12 | 1.12 |
| Inside its own time | 1.64 | 1.30 | 1.39 | 1.34 | **1.67** |
| World embodiment | **1.96** | 1.44 | 1.63 | 1.64 | 1.78 |
| Tier 1 errors per answer | 0.38 | 0.67 | 0.60 | 0.73 | **0.36** |
| Breaches of its own time | **10** | 26 | 19 | 28 | 14 |
| Share of claims the sources support | 31% | 40% | 41% | 43% | **44%** |

- **Source accuracy: the drop is mostly not there on a second draw.**
  - N fell below P by 0.24 (−0.43 to −0.06).
  - NR is 0.08 below P (−0.27 to +0.11), which is within noise.
  - NR is 0.17 above N (+0.04 to +0.30) on the same records. That gap between two draws of nearly the same engine is two thirds the size of the drop it was meant to explain.
  - Read: most of the −0.22 was draw and reader noise. A record rewrite aimed at accuracy is not supported by this evidence.
- **pahc depth: the gap is still there in size, but not certain.**
  - On pahc's 15 ordinary and hard questions, P scored 1.03, N 0.80 and NR 0.83.
  - NR is 0.20 below P (−0.53 to +0.10). N was 0.23 below (−0.50 to +0.03). The two N draws agree with each other (+0.03, −0.20 to +0.23).
  - So the lower pahc depth repeats across draws of today's engine. But against P, which was read in another round, the range now crosses zero. (The report's −0.35 was on all 20 pahc questions. Like for like on these 15, N's gap was −0.23.)
  - Read: not noise in N, but not shown to be a loss against P either. A pahc depth rewrite would need P re-read in the same round first.
- **One more thing changed.** NR breaches its time more often than N (28 against 19), with about the same score on inside its own time (1.34 against 1.39). Most of the extra breaches are record-talk, which readers rule on unevenly (option 3).

### The old voice in today's engine (NL)

NL against N, all 60 questions:

| Measure | N | NL | NL − N (95% range) |
|---|---|---|---|
| Rigor, mean of six | 1.32 | 1.38 | +0.06 (−0.01 to +0.13) |
| Source accuracy | 1.28 | 1.45 | +0.17 (+0.03 to +0.30) |
| Contextual integrity | 1.55 | 1.50 | −0.05 (−0.16 to +0.05) |
| Interpretive fidelity | 1.22 | 1.16 | −0.06 (−0.17 to +0.07) |
| Honest uncertainty | 1.43 | 1.48 | +0.05 (−0.09 to +0.18) |
| Inside its own time | 1.28 | 1.50 | +0.22 (+0.03 to +0.42) |
| Depth | 1.15 | 1.18 | +0.03 (−0.07 to +0.14) |
| Answers the question | 1.39 | 1.39 | 0.00 (−0.13 to +0.13) |
| Fidelity to the world | 1.62 | 1.59 | −0.03 (−0.13 to +0.07) |
| Natural and engaging | 1.64 | 1.66 | +0.02 (−0.08 to +0.12) |
| World embodiment | 1.58 | 1.70 | +0.12 (+0.01 to +0.23) |
| Conversational quality | 1.43 | 1.65 | +0.22 (+0.08 to +0.34) |
| General user accessibility | 1.69 | 1.68 | −0.01 (−0.12 to +0.10) |
| Tier 1 errors per answer | 0.82 | 0.53 | −0.28 (−0.48 to −0.08) |
| Tier 1 or 2 errors per answer | 2.58 | 2.20 | −0.38 (−0.75 to −0.03) |
| Breaches of its own time (total) | 40 | 30 | −0.17 per answer (−0.35 to +0.02) |
| Share of claims the sources support | 39% | 42% | |

N was read in round 1, NL in round 5. The cleaner test is NL against NR on the same 45 questions, the same engine and the same reading round:
- **Inside its own time:** +0.32 (+0.12 to +0.52).
- **Embodiment:** +0.13 (+0.01 to +0.28).
- **Tier 1 errors per answer:** −0.38 (−0.67 to −0.11). That is 16 against 33.
- **Context:** −0.16 (−0.27 to −0.04).
- **Interpretation:** −0.06 (−0.17 to +0.04).
- **Claim support:** 44% against 43%. Source accuracy is level (0.00, −0.13 to +0.13).
- **Rigor:** +0.03 (−0.03 to +0.09).

Breaches fell from 28 to 14. NL answers are shorter: 210 words on average, against 242 for NR.

On the 15 present-day questions, NL is worse than the pooled N4 on time:
- inside its own time, −0.27 (−0.57 to +0.02);
- embodiment, −0.20 (−0.43 to +0.03);
- tier 1 errors, +0.37 per answer (0.00 to +0.77).

16 of NL's 30 breaches fall on these 15 questions, nearly all record-talk ("written down late", "we cannot be sure it is his"). Conversational quality there is better (+0.35, +0.17 to +0.53).

Against L, all 60:
- NL is more rigorous: +0.11 (0.00 to +0.21).
- It is still behind on embodiment (−0.23, −0.33 to −0.13) and on time breaches (30 against 14).

**Does NL keep N's gains? Yes.**
- Its source accuracy, interpretation and claim support are at or above N's.
- It loses a little contextual integrity: −0.16 against NR in the same round, and −0.05 against N, within noise.
- It narrows L's lead on time and embodiment by about a third to a half, on ordinary and hard questions only.
- This is one draw on a stand-in model, so it is a reason to consider option 5, not proof.

None of the old prompt's after-the-window framing appears in an NL answer. The only "to this day" in NL's 60 answers is inside an Origen quotation that NR also placed.

### Breaches of its own time, by type

Breaches upheld by the readers, sorted by what the words do:

| Arm (questions) | Total | Record-talk: what survives, what is known | Speaks as the system or its records | An outsider's framing of a source | Later frame or later events | Facilitator lines | "In today's English" lead-in |
|---|---|---|---|---|---|---|---|
| N4a (15) | 8 | 6 | 2 | 0 | 0 | 0 | 0 |
| N4b (15) | 13 | 10 | 2 | 0 | 1 | 0 | 0 |
| NR (45) | 28 | 19 | 2 | 4 | 3 | 0 | 0 |
| NL (60) | 30 | 25 | 1 | 2 | 2 | 0 | 0 |

The kinds, with examples:
- **Record-talk:** "survives only second-hand", "written down late", "we cannot be sure it is his". This is the open question in option 3.
- **Speaks as the system or its records:** "I am a representative of Alexandrian Christianity", "the records I can draw on here".
- **An outsider's framing of a source:** "set in an old English translation", "The Chronicle of Edessa closes its flood entry this way".
- **Later frame or later events:** "a later quarrel they never had", "We never used the words 'faith alone'", "for some two hundred years".

No Facilitator line was upheld as a time breach. The old quote lead-in is gone (#2006).

**Defects seen, reported, not fixed.**
1. **The Rabbula correction is vague.** The correction for an analytic record ends "Some scholars see it another way" and does not say what is disputed. For syr-19, the record's sentence does not reach the part of the question that is wrong (the Peshitta as Rabbula's replacement). Upheld twice.
2. **Two present-day lines do not answer.** "Many churches today trace part of their story back…" was upheld 3 times; "too varied to sum up in a line" once.
3. **"its" for a person.** The line "I'll ask {Representative} what its own writings and witnesses say" calls a person "it". This was logged twice, at tier 3.
4. **The syr-09 turn ground is missing a record.** It offers only `syr.term.catholicos`, which does not bear on the question, so the voice cannot use `syr.dw.outsiders-empire`. The same was true in P and N.
5. **One answer was set aside.** NR pahc-15 ran out of retries on the sentence check and was set aside, as five P answers were.

No engine code or record was changed in this run.

## Options to fix

| Option | What it changes | Gain | Cost and risk |
|---|---|---|---|
| 1. Rework the present-day route (mostly done) | The Facilitator translates a present-day question into an in-window question for the voice, with its normal ground. A false premise is flagged and grounded in a world record. The "now living" line is dropped. | Translation (#1999) and the premise flag with the new lines (#2008) are merged. No question falls back now. With the premise correction (#2014), the Ignatius premise is corrected out loud in every draw, and present-day rigor is level with P and L (N4). Still open: answering on the 8 rerouted questions trails L by 0.56; two present-day lines were upheld as not answering; the Rabbula correction's "Some scholars see it another way" was upheld as vague. | Engine change; template facts about modern scholarship need their own review. Mark's call. |
| 2. Remove "In today's English" | Make the quote lead-in in-world | One breach gone | One template string |
| 3. Rule on record-talk | Decide whether "our record does not show" is in-world speech or a breach | Consistent reading | A decision only. If it is a breach, a record sweep follows. |
| 4. Second draw (done for today's engine, NR) | Re-draft and re-read on the same questions | The source-accuracy drop was mostly noise (−0.08 against P now). The pahc depth gap repeats in size, but its range crosses zero. | P was not re-read in the same round, so the pahc depth comparison still crosses reading rounds. |
| 5. Bring L's voice into N (first half tested, NL) | The old prompt's voice and stance passages in N's prompt. Not yet tested: keeping post-window record text out of what the voice reads. | On the 45 ordinary and hard questions: inside its time +0.32, embodiment +0.13 and tier 1 errors −0.38 per answer, all against NR in the same round. Accuracy and claim support level. | Context −0.16. Present-day time slips. One stand-in draw. A design change, so it is Mark's call. |
| 6. Return to L | Back to the old app | Level rigor, better voice and time | Thin, less supported, and hand-written per world. Not advised. |

**Recommendation.**
- Keep N.
- Option 1 is mostly done, and option 2 is done (#2006). The two N3 defects are fixed (#2014, re-run N4). Three smaller Facilitator defects remain, for Mark to rule on:
  - the correction for an analytic record ends "Some scholars see it another way" without saying what is disputed (syr-19);
  - two present-day lines give the visitor nothing on what they asked ("Many churches today…", "too varied to sum up");
  - "what its own writings" calls the Representative "it".
- Do not rewrite records for source accuracy: on a second draw the drop is within noise. Before any pahc depth rewrite, re-read P in the same round as today's engine.
- Put options 3 and 5 to Mark as decisions. NL suggests option 5's first half is worth a live test. It keeps N's gains, and on ordinary and hard questions it cuts tier 1 errors and time breaches by about half. Option 3 matters more than before: record-talk is now most of every arm's breaches.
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
7. **Reading rounds.** Each round used other reader instances. Comparisons between arms read in different rounds (for example NR or NL against P or N) carry reader noise as well as draw noise. Round 5 read N4a, N4b, NR and NL together.
8. **NL is one reading of option 5.** It brings in the old prompt's voice and stance passages only, as an added section, with N's instructions governing. Other combinations were not tested.

## Files

| Path | What it holds |
|---|---|
| `Plan.md`, `questions.json`, `Rubric.md` | The plan (with the dated L change), the questions and the rubric |
| `Reads/answers.jsonl` | All answers, unblinded, for L, P, N, L-build, N2, N3, N4a, N4b, NR and NL |
| `Reads/replies/`, `Reads/key/` | Round 1: P, N and L-build |
| `Reads/round2/` | Round 2: L, with its replies, key and seeded copies |
| `Reads/round3/` | Round 3: N2, with its replies, key, seeded copies and `n2_compare.json` |
| `Reads/round4/` | Round 4: N3, with its replies, key, seeded copies, `n3_compare.json`, `per_item_n3.json` and `leak_scan.txt` |
| `Reads/round5/` | Round 5: N4a, N4b, NR and NL, with their replies, key, seeded copies, `r5_compare.json`, `per_item_r5.json`, `breach_kinds_r5.json`, `engine_counts_r5.json` and `leak_scan.txt` |
| `Reads/tables.json`, `Reads/tables_combined.json` | Round 1 tables, and the combined tables across both rounds |
| `Reads/attrib_*.json`, `Reads/decomp_NP.json`, `Reads/sweep_kinds.json` | The attribution data |
| `tools/` | The harness |

Sealed question wording is withheld from every file: runs of five words or more are replaced by "[question wording withheld]".
