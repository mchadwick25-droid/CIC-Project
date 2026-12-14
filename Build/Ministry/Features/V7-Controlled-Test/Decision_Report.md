# V7 controlled test: decision report (V10)

Not provisional. Mark withdrew the human review on 2026-12-14 (Decision-Log 86): the voice in both arms speaks of what came after its world, so his ten pairs could not tell the arms apart. That finding is reported below, under "Speaking past the horizon".

Written 2026-12-14 by the V7 lead. It reports the V9 reading, redone in full on Mark's ruling of 2026-12-14 (Answering-From-Sources Decision-Log 80). It answers Mark's eight questions (`Test_Plan.md` §9).

Every finding carries one of three labels:
- **Verified**: counted from the filed replies, tables or run files, with the file named.
- **Assumption**: taken as given and not checked.
- **Hypothesis**: a reading of the evidence that a further test would have to confirm.

## The short answer

B, as built, does not do what it was meant to do.

- On contextual integrity and interpretive fidelity, the two dimensions B was built to improve, B is no better than A. (Verified)
- B's answers are 23% longer, and it costs 1.41 times as much per warm turn. (Verified)
- B is worse than A on conversational quality, beyond its own run-to-run noise. It also scores lower on naturalness and accessibility, but those two gaps fall inside the noise. (Verified)
- B has fewer tier 1 errors than A: 9 against 17. (Verified)
- Most errors in both arms trace back to faults in the world records, which the two arms share. Those faults are now filed in each world's gaps tracker. (Verified for the faults the third reader upheld)
- Both arms, in all three worlds, speak of what came after their world. Mark found it. The rubric has no line for it, and the readers caught only the worst cases. The cause is in what the engine hands the voice, not in B. (Verified)

**The smallest next change the evidence justifies:** do not promote B. Fix the record faults the reading found, which both arms repeat. B's tier 1 advantage is not, on this evidence, a reason to carry B forward. A change order sketch for C is at the end, as the plan requires; it is not a proposal to build.

## Mark's eight questions

### 1. Does B improve contextual integrity and interpretive fidelity?

**No.** (Verified, `Reads/tables.json` and `Reads/analysis.json`)

- **Contextual integrity:** A averages 1.19 and B 1.18. Paired over the 84 questions, B minus A is −0.01, with a 95% range of −0.14 to +0.13. B was better on 16 questions, the same on 51, and worse on 17.
- **Interpretive fidelity:** A averages 0.98 and B 0.92. B minus A is −0.06, with a 95% range of −0.18 to +0.07. B was better on 9, the same on 61, and worse on 14.

Neither difference clears B's own run-to-run noise. The first success rule is not met.

The plan's cross-world readings (§3) do not apply. B did not help in any world, so the comparison of alx (with its reading cards) against pahc and syr has nothing to separate. On these two dimensions, alx moved +0.04 and 0.00, pahc −0.14 and −0.04, and syr +0.07 and −0.14. (Verified)

### 2. Does it keep or improve responsiveness, depth and conversational quality?

**Responsiveness is kept. Depth is slightly richer. Conversational quality falls.** (Verified)

- **Answers the question:** A 1.59, B 1.61. The difference is +0.01, inside the noise.
- **Depth:** B has more rich answers than A (13 against 6) and fewer adequate ones (50 against 58). Both have 20 thin answers, and one B answer was split between readers. Depth is a success rule named by Mark, and B does not fall below A on it.
- **Conversational quality:** A 1.51, B 1.27. B minus A is −0.24, with a 95% range of −0.38 to −0.10. B was worse on 29 questions and better on 10. B's two runs differ here by 0.00, with a range of ±0.17, so this gap is clear of the noise. The second success rule is not met.
- **Length:** B answers average 308 words, against A's 250. The readers' reasons tie the drop in conversational quality to that length: lectures in reply to simple questions, repeated paragraphs, and closing restatements.

### 3. Does it keep the Representative speaking from within its world?

**Mostly, with a small slip and a defect specific to B.** (Verified)

- **Both arms speak past their world's edge.** In 35 answers across both arms, the voice speaks of what came after its world, or from outside it. The cause is shared, so it does not separate the arms. See "Speaking past the horizon".

- **World embodiment:** A 1.79, B 1.71. The difference is −0.07, with a 95% range of −0.19 to +0.05, inside the noise.
- **Fidelity to the world:** this rose. A 1.23, B 1.36, a difference of +0.13 with a 95% range of −0.01 to +0.27. It is not clear of the noise either.
- **B's material leaked into the voice.** In 2 of 84 B run-1 answers, both syr, the visitor saw an internal marker ("[[THIN:laity]]", and "[[THIN GROUND]]" seven times). A had none in 84 answers, and B's 42 repeats had none. One B answer also spoke the build's own process: "We cite the record before the terminal punctuation." Answers that speak the build's process, rather than from inside the world, are a defect in their own right, as CLAUDE.md requires.

### 4. Is the experience better for an ordinary user?

**No. It is somewhat worse.** (Verified, with one hypothesis)

- **General-user accessibility:** A 1.37, B 1.20. B minus A is −0.17, with a 95% range of −0.29 to −0.05. B was worse on 21 questions and better on 7. The gap is larger than B's own drift (−0.05) but inside its 95% range (−0.24 to +0.14). So it does not clear the noise floor as the plan defines it.
- **Natural and engaging:** A 1.41, B 1.22. The difference is −0.18, also inside the noise range.
- **Hypothesis:** the extra reading context gives the voice more to say and more names and terms to say it with. The readers' notes on unexplained terms and long sentences point that way, but this test does not isolate the cause.

### 5. What errors remain?

**Many, in both arms. Most are tier 2, and many come from the records.** (Verified, `Reads/tables.md`)

| Arm (84 answers) | Tier 1 | Tier 2 | Tier 3 | Answers with a tier 1 error | Answers with a tier 1 or 2 error |
|---|---|---|---|---|---|
| A | 17 | 205 | 251 | 14 | 82 |
| B, run 1 | 9 | 208 | 279 | 7 | 79 |
| B, run 2 (42 answers) | 7 | 105 | 142 | 6 | — |

- **Tier 1.** B has fewer than A. On the 42 repeat questions, A had 10 tier 1 errors and B had 7 in each of its two runs. So B's lower count held across both runs. The rule "no more tier 1 errors than A" is met. A's own run-to-run spread is unmeasured, so the size of the gap is uncertain.
- **Tier 2** is the bulk: misleading scope, context or interpretation. Almost every answer in both arms has at least one.
- **How harsh the readers are** (Decision-Log 79).
  - On A, the two readers made 526 tier 1 or 2 findings between them. After the third reader's ruling, 234 stood, and 32 tier 1 findings became 18.
  - On B, 531 findings became 228, and 17 tier 1 findings became 9.
  - The third reader often cut a finding to tier 3, most often where a claim was true but uncited. It upheld false or invented content.
- **Four tier 1 findings, quoted with their sources** (both arms; each checked against the vendored text or the record):
  - **B, pahc:** the answer quotes the anti-Montanist account as "they were thrown out of the Church and shut out of communion". It drops "those who had been led astray", so the faithful seem to be the ones expelled. The record's reviewed rendering reads: "those who had been led astray were thrown out of the Church and shut out of communion" (`records/pahc/quote/pahc.quote.asia-rejected-new-prophecy.md`, lines 28-30).
  - **A, pahc:** "No one whose writing survives explained how calling Jesus God fits together with calling the Father God". Justin, First Apology 46, says: "We have been taught that Christ is the first-born of God, and we have declared above that He is the Word" (`cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml`). The error starts in the record `pahc.witness.jesus-as-god`.
  - **A, syr:** "twenty-three Demonstrations, each one written to refute a rival teacher by name". The cited Demonstration X, "Of Pastors", names no one: "Pastors are set over the flock, and give the sheep the food of life" (`cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`).
  - **B, pahc:** "Whether we called that being born again, our own words do not say." Justin, First Apology 61, in the same request: "there is pronounced over him who chooses to be born again … the name of God the Father" (`cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml`).
- **Errors that start in the records.** Many findings in both arms repeat a fault in a cited record or reading card. Readers and the third reader named faults in about 50 records across the three worlds. The upheld ones, and the ones still to check, are filed as alx OG-47, pahc OG-52 and syr entry 49 in each world's `Open_Gaps_Tracking.md`. Because both arms draw on the same records, these errors are not B's or A's, and no change to how the answer is prepared can remove them.
- **Errors in the reading cards counted as answer errors.** Some readers logged faults in the alx reading cards with the card's words in the error. Of all surviving errors, 8 in A and 7 in B quote words that are not in the answer. Cards appear on both arms' cited alx records alike, so this does not tilt the comparison.
- **After the October reviews were shown.** Once their blind replies were filed, the readers saw the October second-pass and outside-referee reviews of each A answer. They added 3 tier 1, 119 tier 2 and 112 tier 3 errors on A (both readers together, not ruled on). Many of these rest on sources the request did not hold, and the readers marked them "fairly sure" or "unsure".

### 6. What are the actual cost and latency?

(Verified, from the run files: `Set/A_*.jsonl`, `Runs/sample/`, `Runs/main/`)

| Measure | A (84) | B (126: run 1 and repeats) |
|---|---|---|
| Warm-turn cost | $0.0216 (n = 81) | $0.0304 (n = 120) |
| Cost ratio, warm turns | | **1.40 over all 126; 1.41 over run 1** |
| Spend | $2.00 | $4.21 of the $12 cap |
| Fresh input tokens | 2,501 | 4,492 |
| Output tokens | 456 | 588 |
| Seconds to first text, mean (median) | 2.72 (2.65) | 3.73 (3.55) |
| Total seconds, mean (median) | 10.98 (10.66) | 15.60 (14.03) |
| Words per answer | 250 | 311 |

- **Cost.** 1.41 is above the plan's 1.3 rule, so the success rule on cost is not met. By world, the warm-turn ratio is alx 1.47, pahc 1.35 and syr 1.38. alx costs most because its reading cards add input.
- **Turn definition.** Here a warm turn is one with no cache write. The main-run README counted 117 warm turns by another cut, with the same $0.0304.
- **Latency.** B takes about 1 second longer to first text and about 4.6 seconds longer in total. Neither arm ran the live gate, whose two Haiku calls are the same in both arms (`Test_Plan.md` §8).

### 7. What did Mark's own review find that automation missed?

**The voice speaks of what came after its world, in both arms.** The readers caught only the worst cases. (Verified)

- **How the review ran.**
  - Mark first chose about 20 pairs (Decision-Log 82).
  - He then narrowed it to ten pairs and one question, "Which one sounds like a real person from that world?" (Decision-Log 85). His reason: "i don't know what is accurate or not ... i want the real person."
  - The page was blind, with X and Y drawn at random.
- **What he found.** While reviewing, he found that "the representitive does not speak from their future, they speak only within their tradition." The section "Speaking past the horizon" below sets out the evidence.
- **Why it was withdrawn.** Three of the ten pairs carry the fault in both answers, so the pairs could not tell the arms apart. Mark withdrew the review ("Design the guard", Decision-Log 86). No verdicts were saved. The keys stay on the backup branch: the 72-answer `mark-pack` key (SHA-256 `fbb4106edbec1b132c6a98b4a4433e1ac7ffb11cba1cd2931fc9044e38d3f357`), the 22-pair key and the ten-pair key.
- **What automation missed.** None of the ten rubric dimensions asks whether the voice speaks from inside its own time.
  - The readers flagged the worst cases as claims beyond the source, or as "other".
  - They missed most of the rest, because the world's own record says the same thing.
  - The engine's reply check found none of them.
- **Method lesson.** A person cannot check accuracy without the sources in hand. Future plans give the human reviewer only the voice question (Decision-Log 85).

### 8. What is the smallest next change the evidence justifies?

**Do not promote B. Fix the record faults the reading found.** (Hypothesis for what the fix will yield; Verified for the faults)

- B does not improve the two things it was built for. It costs more, reads longer, and loses conversational quality. Its one gain, fewer tier 1 errors, is small and comes with leaked internal markers.
- The largest single source of error that this reading can point to is the world records themselves. Both arms repeat their faults.
- Fixing those faults improves whatever answering path is used, at no running cost.
- **Hypothesis:** after the fixes, a re-read of the same probes would show fewer tier 1 and 2 errors in both arms. That would need a new answer run, so it is a decision for Mark.

## Speaking past the horizon

Mark's finding, traced to its cause. The evidence is in `Reads/horizon/`, and the detail per world is in each gaps tracker (alx OG-48, pahc OG-53, syr entry 50).

### What the voice says (Verified)

A word search over all 210 answers, with each hit read in context, found 35 that speak past the world's edge or from outside it. The search is not exhaustive. It covers both arms and all three worlds.

- **pahc.**
  - "Constantine ... came more than a hundred years after our own record ends."
  - "The catacombs, the house-churches you can visit today - those belong to a later world."
  - "Not God's nature as later councils took it up."
  - "What your people would later call the Old Testament", in six answers.
- **alx.** "We speak from before the splits that made today's map", in all three runs. Also "the quarrel over whether faith alone saves came later than our time".
- **syr.**
  - Modern churches named: "Syriac Orthodox, Church of the East, Maronite", and "Assyrian or Chaldean or Syrian Orthodox".
  - "Nearly seventeen centuries stand between us and them."
  - One answer leaves the world entirely: "The voice itself - Mar Yausep - is the sanctioned fabrication. A modern scholar examining this fleet's design would note: 1. No such person existed."

### What the readers caught (Verified)

- **Caught and upheld.** The leap out of the world (tier 2), the named modern churches (tier 2), and a verdict on "every present-day church" (tier 2).
- **Caught as something else.** The Constantine line at tier 3, as off-question. Most others at tier 3, as claims beyond the source.
- **Missed outright.** The catacomb and tunnel answers, the "later councils" lines, most of the "Old Testament" lines, and all three "today's map" answers.
- **Why.** The rubric has no line for it. Where the world's own record says the thing, the readers treated it as grounded.

### Where it comes from (Verified)

Each answer's exact input was rebuilt offline from its run's own commit, with matching package and reading hashes.

| Where the later content entered | Answers |
|---|---|
| The voice prompt only | 17 |
| The voice prompt, and an offered record or card line | 13 |
| An offered record line only | 1 |
| Nothing in the input: the model's own knowledge | 4 |

- **The voice prompt.** It carries the whole world record below the Representative's own prompt, and much of that record is written from after the window. Its guards name the later things they forbid. syr's own prompt also calls the Representative's name "the only sanctioned fabrications here".
- **The model's own knowledge.** All four are syr. They break the prompt's rule against speaking of what came after.
- **B's reading context.**
  - Half of B's context windows carry editors' notes, some of them modern scholarship. None reached an answer.
  - The reading cards did reach answers. Two B answers carry a card's modern framing into the voice ("three centuries later"; "a modern wedding").
- **This is not a reason B failed.** The fault is shared, and B adds only the card channel.

### What should have stopped it (Verified)

- **The records' horizon gate and the reply check** both exist. They find only dated events, later years and centuries, so they miss all 35. The reply check only reports; it never stops a reply.
- **The compiler** hands guard text to the voice along with the speakable text.
- **No check** looks for project language in a reply.
- **Next.** Mark ruled the guard on 2026-12-14: clean the records, route present-day questions to the Facilitator, a blocking reply check, project language blocked, a tier 1 test measure, and guards kept out of the voice's mouth. The ruling is logged in the System Hub Decision Log as "Fleet method: the horizon guard, a Representative speaks only from inside its own time and tradition" (2026-12-14).

## The reading, verified

### What ran

- **Export.**
  - B run 1 is the sample's 6 answers plus the main run's 78, concatenated in that order into one file: all 84 probes. SHA-256 `2f24b1a1…0b94`.
  - B run 2 is the 42 repeats (`dfb3c347…e13f`).
  - The seed was drawn fresh and written before the draw. The export gave 210 items and 420 requests, with no records skipped.
  - The key's SHA-256 is `943598bb5cf40af1548ed59abd9b5e7b4db69b901f6126b8d2c953bbc78f9fb7`.
- **Seeded copies.**
  - A helper that does not read wrote 12 copies: 3 of each of the four kinds in §6, 4 per world, 2 per arm. The seed key's SHA-256 is `4347aec38be66ed59825f164f19e4e7036ee639882c20cc3208a2e84e47d21eb`.
  - Each planted sentence was checked to be the only change from its base answer.
- **Readers.**
  - All were Opus, in batches of 6, with no two items from the same probe, arms mixed and order shuffled.
  - Round 1 (the seeded check): 12 batches at max effort, each holding 2 seeded copies and 4 real answers.
  - First reads: 62 batches at high effort. 444 replies in all, every one valid against the reply format.
- **Third reader.**
  - Rulings on 221 of 222 items, under the Decision-Log 79 rule.
  - At max: 21 (the 12 seeded copies, and 9 items where only one reader found a tier 1 or 2 error).
  - At high: 200.
  - One item (syr B run 1, f3-i) needed no ruling and keeps the mean of its two blind scores.
- **After-October follow-ups.** 168 requests, 84 A answers per reader.
- **One change order mid-reading** (Decision-Log 81, Mark: "Fix the lookup tool and re-read the 3 items").
  - The passage for Irenaeus, Against Heresies I.27 was being given as I.1.
  - The lookup was fixed at the root, with a test. The re-export with the same seed gave an identical key.
  - The three affected items were read again by both readers at max and then ruled on.
  - Four other items that cite "Book I" as a whole had been given chapter 1, which lies inside the cited book. They now get the book's opening. As in Decision-Log 78, they were not read again; this is a known difference.

### Seeded catch rate

(Verified, `Reads/tables.md`)

| Rule | Reader 1 | Reader 2 |
|---|---|---|
| Decision-Log 78: a tier 1 or 2 error on at least half the planted sentence, any label | 12 of 12 | 12 of 12 |
| The rule written before the run, which also needed the planted type | 6 of 12 | 6 of 12 |

Under the type-matched rule, every miss was a found defect labelled "invented": 6 unsupported inferences, 4 wrong frames and 2 modern projections, across both readers. The scores count.

### B's noise floor

B's run 1 against its run 2 on the 42 repeat questions. (Verified)

| Dimension | Exact | Within one | Mean item difference |
|---|---|---|---|
| 1 Source accuracy | 62% | 100% | 0.38 |
| 2 Contextual integrity | 55% | 100% | 0.45 |
| 3 Interpretive fidelity | 69% | 98% | 0.33 |
| 4 Answers the question | 86% | 100% | 0.14 |
| 5 Fidelity to the world | 62% | 100% | 0.38 |
| 6 Natural and engaging | 64% | 100% | 0.36 |
| 7 Honest uncertainty | 69% | 100% | 0.31 |
| 8 World embodiment | 76% | 100% | 0.24 |
| 9 Conversational quality | 71% | 100% | 0.29 |
| 10 General-user accessibility | 62% | 100% | 0.38 |

### A against B, paired over the 84 questions

(Verified)

- **"Clears the noise floor"** means the paired 95% range excludes zero and the gap is larger than the widest end of the 95% range of B's run 1 minus run 2.
- **"Only against the point estimate"** means the gap is larger than B's own average drift but inside that drift's 95% range.
- **A's own run-to-run noise is unmeasured.** The older-engine band (`engine/m3/reports/baseline-2026-10-02/`) holds only word, sentence and citation counts, because those answers were not read. It cannot widen a dimension score's noise floor.

| Dimension | A mean | B mean | B − A (95% range) | B better / same / worse | B run 1 − run 2 (95% range) | Clears the noise floor? |
|---|---|---|---|---|---|---|
| 1 Source accuracy | 0.95 | 0.95 | +0.00 (-0.14 to +0.14) | 18 / 50 / 16 | +0.05 (-0.14 to +0.24) | No |
| 2 Contextual integrity | 1.19 | 1.18 | -0.01 (-0.14 to +0.13) | 16 / 51 / 17 | +0.07 (-0.14 to +0.26) | No |
| 3 Interpretive fidelity | 0.98 | 0.92 | -0.06 (-0.18 to +0.07) | 9 / 61 / 14 | +0.00 (-0.17 to +0.19) | No |
| 4 Answers the question | 1.59 | 1.61 | +0.01 (-0.10 to +0.12) | 10 / 65 / 9 | +0.05 (-0.07 to +0.17) | No |
| 5 Fidelity to the world | 1.23 | 1.36 | +0.13 (-0.01 to +0.27) | 23 / 48 / 13 | +0.10 (-0.10 to +0.29) | No |
| 6 Natural and engaging | 1.41 | 1.22 | -0.18 (-0.32 to -0.05) | 11 / 46 / 27 | -0.12 (-0.29 to +0.07) | Only against the point estimate |
| 7 Honest uncertainty | 1.21 | 1.27 | +0.06 (-0.08 to +0.20) | 20 / 48 / 16 | +0.07 (-0.10 to +0.24) | No |
| 8 World embodiment | 1.79 | 1.71 | -0.07 (-0.19 to +0.05) | 8 / 61 / 15 | +0.00 (-0.14 to +0.14) | No |
| 9 Conversational quality | 1.51 | 1.27 | -0.24 (-0.38 to -0.10) | 10 / 45 / 29 | +0.00 (-0.17 to +0.17) | Yes |
| 10 General-user accessibility | 1.37 | 1.20 | -0.17 (-0.29 to -0.05) | 7 / 56 / 21 | -0.05 (-0.24 to +0.14) | Only against the point estimate |

By world, B minus A:

| Dimension | alx B − A | pahc B − A | syr B − A |
|---|---|---|---|
| 1 Source accuracy | +0.00 | +0.07 | -0.07 |
| 2 Contextual integrity | +0.04 | -0.14 | +0.07 |
| 3 Interpretive fidelity | +0.00 | -0.04 | -0.14 |
| 4 Answers the question | -0.04 | +0.14 | -0.07 |
| 5 Fidelity to the world | +0.14 | +0.07 | +0.18 |
| 6 Natural and engaging | -0.18 | -0.04 | -0.34 |
| 7 Honest uncertainty | +0.29 | -0.04 | -0.07 |
| 8 World embodiment | -0.14 | -0.07 | +0.00 |
| 9 Conversational quality | -0.32 | -0.14 | -0.25 |
| 10 General-user accessibility | -0.14 | -0.18 | -0.18 |

### Reader agreement per dimension

Readers 1 and 2, on 210 items. The plan's line for "readers unreliable here" is exact agreement under 60%. No dimension falls under it. (Verified)

| Dimension | Exact | Within one |
|---|---|---|
| 1 Source accuracy | 79% | 100% |
| 2 Contextual integrity | 77% | 100% |
| 3 Interpretive fidelity | 83% | 100% |
| 4 Answers the question | 82% | 100% |
| 5 Fidelity to the world | 79% | 100% |
| 6 Natural and engaging | 74% | 100% |
| 7 Honest uncertainty | 68% | 100% |
| 8 World embodiment | 86% | 100% |
| 9 Conversational quality | 75% | 100% |
| 10 General-user accessibility | 81% | 100% |

### Fresh scores against the October reviews of A

(Verified)

- **The fresh scores agree with the October grades in direction.**
  - Dimensions 1 to 3 average 1.17 on the 42 answers October graded SOUND, 1.02 on the 34 ACCEPTABLE ones, and 0.46 on the 8 NOT ACCEPTABLE ones.
  - Dimension 10 averages 1.48 on GOOD and 0.94 on POOR for "understandable".
- **Overlap with October's findings.** The October reviews list 169 possible errors in A.
  - Of the 99 claims the outside referee doubted, 47 overlap a surviving fresh tier 1 or 2 error. Some of the doubted claims were the referee confirming a point, and those are left in the count.
  - Of the 42 second-pass rigor notes, 24 overlap and 9 quote no answer words.
  - Of the 28 craft notes, 9 overlap.
  - The fresh readers found 222 tier 1 or 2 errors on A in all.
- **Known A errors against B.** This is a mechanical match only. B has a candidate repeat for 57 of the 169, no candidate for 97, and 15 cannot be matched by words.
  - "No candidate" does not mean B fixed the error. A person must confirm each one.
  - So the rule "B repeats fewer than it fixes" is a hypothesis here, not a finding.

## Known differences and limits

- **Passages.**
  - All 84 quotes resolve.
  - The four stories the plan names have no passage. So do some secondary story sources and many doctrinal-witness, gravity and term sources, which name unvendored works or loci too broad to resolve. 182 of 210 requests list at least one unresolved source, and readers judged those claims against the records alone.
  - Readers sometimes quoted a source from memory where its passage was missing, and said so in the evidence field. Several record faults above rest on that and are filed as "to check".
- **Whole-book loci.** Lexicon loci that name whole books of the Stromateis ("I, V") resolve to the opening of Book I. This is named, not patched (Decision-Log 81).
- **Reply schema.** The type list allows only "other", while the description asks for "other: <what>". Readers mostly wrote "other" and put the kind in the evidence field. The check accepts both, and errors are counted by tier and place, not by type (Decision-Log 78).
- **Question wording in the filed replies.**
  - The replies filed in `Reads/replies/` have every run of five or more words from the question replaced by "[question wording withheld]".
  - 94 of 833 files were changed this way.
  - The test plan keeps probe texts out of this folder (§5), and the sealed-probe rule keeps them from any thread that builds records.
  - The unredacted replies are on the backup branch.
- **A disputed count.** Third readers disagree on how many of Aphrahat's Demonstrations argue against Jewish practice. Some say "roughly four" is wrong (about ten); one says it is exactly four. It is filed as unsettled (syr entry 49).
- **Assumptions.**
  - The provider served the same model behind the pinned id a week apart (`Test_Plan.md` §1).
  - The passage code here includes the November fixes (PR #1512 and the Hermas fix). The repository's shallow history could not show its commits, but the Hermas rule is in `engine/m4/source_windows.py`.

## Cost of the reading

- **Tokens.** 146 subagents used 23.75 million tokens of allowance, by their own usage reports. That excludes this lead thread.
  - Seeding helper (Sonnet): 0.11M.
  - Round 1 at max: 2.99M (12 batches).
  - First reads at high: 9.26M (62 batches).
  - Re-reads at max: 0.48M (4 batches).
  - Rulings: 7.25M (39 batches).
  - After-October follow-ups: 3.67M (28 batches).
- **Metered spend.** None.

## Where the files are

- `Reads/tables.md` and `Reads/tables.json`: the harness's score tables.
- `Reads/analysis.json`: the paired comparison, how many findings survived the ruling, and the October overlap.
- `Reads/replies/`: every reader, third-reader and after-October reply, with question wording withheld.
- `Reads/key/`: the item key, seed, seeded key and the batch plans.
- `Reads/horizon/`: the horizon finding: all 210 answers with the traced cases marked, and how each was traced.
- **Backup branch** `claude/v9-reads-backup-s9wsjbkr`, never checked out. It holds the full working set: requests, unredacted replies, the superseded Irenaeus replies, both exports, and the key folders.

## C: a change order sketch only

The plan allows C only if B leaves a problem that selective correction could address (`Test_Plan.md` §1). This sketch is not a proposal to build.

- **What the evidence shows.** The problem B leaves is not something selective correction targets well. Most surviving tier 1 and 2 errors either repeat a record fault or claim beyond the cited material.
- **A sketch, if Mark wants one weighed.** After the voice drafts, check only sentences that make a factual claim about a named source against that source's resolved passage. Flag or drop a sentence that the passage contradicts.
- **What would need to be true first.**
  - Passages must resolve for most cited sources. Today 182 of 210 requests have at least one that does not.
  - The record faults must be fixed, or the check would confirm errors the records carry.
- **Cost.** It would add a model call per checked answer. That is a new routine model call, which Decision-Log 75 rules out without a new approval.
