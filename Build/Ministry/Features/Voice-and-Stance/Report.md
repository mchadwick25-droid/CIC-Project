# Voice and stance: report

Mark ruled on 2026-12-16 ("A", option 5 of the rigor comparison) that today's engine adopts an in-world voice-and-stance section for every world. Each world goes live only after a blind test shows the gain, by the rule filed in [Plan.md](Plan.md) before any run. This report gives each group's result as it lands.

## Round 1: alx, syr and pahc (2026-12-17)

**Result by the filed rule.**

| World | Goes live? | Why |
|---|---|---|
| syr | **Yes** | All four parts of the rule hold. |
| pahc | **Yes** | All four parts hold. Honest uncertainty fell (see below). |
| alx | **No** | Inside its own time fell, and tier 1 errors rose. Sent to the PM session with these numbers. |

**Method.**
- Arms: B, the engine with no section, and V, the same engine with the world's cleaned passage, placed exactly where `build_prompt` compiles it. Both ran on main at `a44cf435`, the same packages and the same records.
- Questions: the rigor comparison's 20 per world (7 ordinary, 8 hard, 5 present-day).
- Each question's safety and reader replies were drafted once and shared by both arms, so routing was the same in B and V.
- 120 answers were read blind by two Opus readers, the arms mixed in each batch. There were 18 seeded errors, 3 of each kind. **The catch gate held:** both readers caught all 18. A third reader ruled on 82 answers.
- No metered spend. Voice-drafter stand-ins answered every model call.

**V against B, per world** (mean difference, 95% range; positive is better except for errors).

| Measure | alx | syr | pahc | Pooled, 60 |
|---|---|---|---|---|
| Inside its own time + embodiment (the gain) | −0.16 (−0.39 to +0.06) | **+0.26** (+0.06 to +0.45) | **+0.26** (+0.07 to +0.47) | +0.12 (−0.01 to +0.25) |
| Inside its own time | −0.25 (−0.60 to +0.10) | +0.33 (0.00 to +0.65) | **+0.45** (+0.17 to +0.75) | +0.18 (−0.03 to +0.38) |
| World embodiment | −0.08 (−0.35 to +0.15) | **+0.20** (+0.05 to +0.38) | +0.08 (−0.12 to +0.28) | +0.07 (−0.06 to +0.19) |
| Tier 1 errors per answer | +0.15 (−0.30 to +0.55) | −0.15 (−0.60 to +0.30) | −0.20 (−0.65 to +0.20) | −0.07 (−0.32 to +0.17) |
| Tier 1 or 2 errors per answer | −0.05 | **−0.65** (−1.05 to −0.25) | −0.05 | −0.25 (−0.57 to +0.08) |
| Source accuracy | +0.10 | +0.08 | +0.15 | +0.11 (−0.05 to +0.27) |
| Rigor, mean of six | −0.03 (−0.19 to +0.10) | +0.07 (−0.01 to +0.15) | −0.02 (−0.13 to +0.09) | +0.01 (−0.07 to +0.07) |
| Context | +0.10 | −0.03 | −0.15 (−0.38 to +0.07) | −0.03 (−0.15 to +0.11) |
| Depth | −0.05 | −0.05 | −0.18 (−0.35 to 0.00) | −0.09 (−0.19 to +0.01) |
| Answers the question | −0.15 | 0.00 | −0.15 | −0.10 (−0.23 to +0.02) |
| Honest uncertainty | −0.08 | +0.03 | **−0.33** (−0.53 to −0.12) | −0.13 (−0.25 to 0.00) |
| Conversational quality | +0.03 | **+0.25** (+0.03 to +0.47) | +0.10 | +0.13 (0.00 to +0.25) |
| Share of claims the sources support | 36% → 38% | 26% → 30% | 47% → 53% | 36% → 40% |

**By kind of question, pooled.** On the 15 present-day questions, V is better on time (+0.40, +0.03 to +0.77) and rigor (+0.16, +0.07 to +0.27). On the 24 hard questions, rigor (−0.10, −0.23 to +0.01) and context (−0.21, −0.42 to +0.02) lean lower. NL showed the reverse split; the old passages then still held present-day framing, which the cleaning removed.

**Plain reading.**
- In syr and pahc the cleaned section does what NL showed: the voice stays inside its own time and its own world, with fewer serious errors and no loss of accuracy.
- In alx it does not. Readers upheld more breaches of its own time in V (13 against 9) and more tier 1 errors. The cause is not traced yet. This is one draw of 20 questions, and the ranges cross zero. By the rule, alx stays without the section.
- pahc's honest uncertainty fell by a third of a point, with a range that excludes zero. The filed rule does not include that measure, so pahc goes live by the rule; the loss is reported here and to the PM session.
- Pooled across the three worlds the rule also holds, but the gain is smaller than NL's: NL showed +0.32 on time against NR, and this round shows +0.18.

**Cost per turn** (the PM session's question; offline, no model call).

| World | World prompt, B | World prompt, V | Added | Section in a cached block | Turns that drafted the voice again, B → V |
|---|---|---|---|---|---|
| alx | about 18,400 tokens | about 21,600 | about 3,200 | yes (system block 2, `cache_control`) | 4 → 5 of 20 |
| syr | about 17,100 | about 19,600 | about 2,500 | yes | 3 → 5 of 20 |
| pahc | about 16,700 | about 20,800 | about 4,200 | yes | 2 → 0 of 20 |

Token counts are characters divided by 3.8, not a tokenizer. The section compiles into the world prompt, which the voice call sends as its second system block with `cache_control`, so it is cached with the rest of the prompt. Redrafts are any voice call after the first in a turn; the change is within draw noise (9 in B, 10 in V across 60 turns).

**What went live.** syr and pahc: `voice_craft.voice_and_stance` set word for word from the reviewed passage (after the test, its British spellings were changed to American, as the records require; nothing else changed), the passage kept in `Build/worlds/<code>/<code>_Voice_and_Stance.md`, and the packages rebuilt and repinned. `deployed` passes for both.

**Files.** `passages/` holds every reviewed passage; `provenance/` holds the briefs, the cleaning tables and the Fable grounding tables; `Reads/round1/` holds the key, the final per-answer scores, the comparison and the cost data. Sealed question wording appears nowhere in this folder.

## Round 2: desert, hal and ijc (2026-12-17)

**Result by the filed rule.** None of the three goes live. Each stays without the section, and the numbers went to the PM session.

| World | Goes live? | Why |
|---|---|---|
| desert | **No** | No gain, tier 1 errors rose, and rigor fell. |
| hal | **No** | No gain. Source accuracy is at the bar, and its low end reaches −0.30. |
| ijc | **No** | No gain, and the low end of source accuracy is below −0.30. |

**Method.** This round used the same method as round 1, with three differences:
- Each world had 10 questions, fixed before any run in `questions.json` (sealed wording by hash only). That gave 60 answers.
- There were 6 seeded errors, one of each kind. **Both readers caught all 6.**
- A third reader ruled on 43 answers.

**V against B, per world** (mean difference, 95% range; positive is better except for errors and breaches).

| Measure | desert | hal | ijc | Pooled, 30 |
|---|---|---|---|---|
| Inside its own time + embodiment (the gain) | −0.25 (−0.47 to 0.00) | +0.03 (−0.15 to +0.20) | +0.08 (−0.30 to +0.45) | −0.05 (−0.23 to +0.12) |
| Inside its own time | −0.20 | +0.10 | +0.25 (−0.25 to +0.80) | +0.05 (−0.18 to +0.28) |
| World embodiment | −0.30 (−0.60 to 0.00) | −0.05 | −0.10 | −0.15 (−0.37 to +0.05) |
| Tier 1 errors per answer | +0.30 (−0.10 to +0.80) | −0.50 (−1.20 to +0.20) | 0.00 (−0.60 to +0.50) | −0.07 (−0.43 to +0.30) |
| Tier 1 errors, total B → V | 1 → 4 | 17 → 12 | 8 → 8 | 26 → 24 |
| Source accuracy | +0.10 (−0.25 to +0.40) | −0.10 (−0.30 to +0.10) | +0.05 (−0.40 to +0.50) | +0.02 (−0.18 to +0.22) |
| Rigor, mean of six | −0.16 (−0.35 to 0.00) | −0.04 (−0.19 to +0.10) | +0.02 (−0.16 to +0.20) | −0.06 (−0.16 to +0.04) |
| Context | −0.05 | −0.25 (−0.65 to +0.10) | +0.05 | −0.08 (−0.28 to +0.10) |
| Depth | **−0.65** (−1.05 to −0.30) | 0.00 | −0.15 | **−0.27** (−0.48 to −0.07) |
| Answers the question | −0.35 (−0.75 to +0.05) | −0.15 | **−0.55** (−1.05 to −0.10) | **−0.35** (−0.60 to −0.12) |
| Breaches of its own time per answer | +0.30 (0.00 to +0.60) | −0.30 | 0.00 | 0.00 (−0.33 to +0.33) |
| Share of claims the sources support | 33% → 37% | 15% → 15% | 47% → 37% | 32% → 29% |

**Plain reading.**
- None of the three worlds shows the gain. In desert the section made things worse: the voice sat less inside its own world, broke its own time in 3 answers where B broke it in none, and made more tier 1 errors.
- hal had fewer tier 1 errors with the section (12 against 17), but no gain in time or embodiment.
- Across all three, answers with the section were shallower and answered the question less directly. Both ranges exclude zero. Round 1 leaned the same way (answers the question −0.10, depth −0.09, pooled) without excluding zero.
- With alx, four of the six old-prompt worlds show no gain, and only syr and pahc do. The cleaned old passages do not carry NL's gain in general. The cause is not traced.

**Cost per turn.**

| World | World prompt, B | World prompt, V | Added | Section in a cached block | Turns that drafted the voice again, B → V |
|---|---|---|---|---|---|
| desert | about 18,100 tokens | about 21,100 | about 3,000 | yes (system block 2, `cache_control`) | 0 → 0 of 10 |
| hal | about 17,000 | about 19,300 | about 2,300 | yes | 1 → 0 of 10 |
| ijc | about 16,300 | about 19,000 | about 2,700 | yes | 1 → 2 of 10 |

**What went live.** Nothing. The reviewed passages stay in `passages/`, and the three worlds' records and packages are unchanged.

**Files.** `Reads/round2/` holds the key, the final per-answer scores, the comparison, the planted seeds and the cost data. One reader quoted a sealed question in an error; that quotation is replaced by its probe id.

## Round 3: cappadocian, don, gallic, lpc, rzg and witt (2026-12-17)

**Result by the filed rule.** The passages for these six worlds were drafted by Fable from approved construction material and reviewed by Opus within the cap.

| World | Goes live? | Why |
|---|---|---|
| gallic | **Yes** | All four parts of the rule hold. |
| witt | **Yes** | All four parts hold. |
| cappadocian | **No** | No gain. Tier 1 errors rose and rigor fell. |
| don | **No** | No gain. Tier 1 errors rose (2 → 8), mostly breaches of its own time. |
| lpc | **No** | No gain. Tier 1 errors rose (0 → 3), and the low ends of source accuracy and rigor fall below −0.30. |
| rzg | **No** | No gain. Tier 1 errors rose by one, and the low end of source accuracy is at −0.30. |

**Method.** This round used the same method as round 2:
- Each world had 10 questions, fixed before any run (sealed wording by hash only). That gave 120 answers.
- There were 6 seeded errors, one of each kind, spread over the six worlds and both arms. **Both readers caught all 6.**
- A third reader ruled on 79 answers.
- The evidence packs for two lpc quotations held passages from the wrong NPNF volume. The records cite npnf107 correctly; the error is in the test's pack builder. Both arms shared the same packs, so the comparison is fair, but readers marked those quotations unverifiable.

**V against B, per world** (mean difference, 95% range; positive is better except for errors and breaches).

| Measure | cappadocian | don | gallic | lpc | rzg | witt |
|---|---|---|---|---|---|---|
| Time + embodiment (the gain) | −0.35 (−0.78 to +0.12) | −0.10 (−0.38 to +0.17) | **+0.35** (+0.12 to +0.57) | +0.05 (−0.33 to +0.40) | +0.08 (−0.15 to +0.28) | **+0.20** (−0.05 to +0.45) |
| Inside its own time | −0.50 | −0.15 | **+0.45** (+0.15 to +0.75) | −0.20 | +0.10 | +0.30 (−0.05 to +0.65) |
| World embodiment | −0.20 | −0.05 | **+0.25** (+0.05 to +0.50) | +0.30 | +0.05 | +0.10 |
| Tier 1 errors, total B → V | 6 → 12 | 2 → 8 | 6 → 4 | 0 → 3 | 5 → 6 | 6 → 4 |
| Source accuracy | 0.00 (−0.20 to +0.20) | +0.10 (0.00 to +0.25) | +0.05 (−0.25 to +0.40) | 0.00 (−0.35 to +0.35) | −0.10 (−0.30 to +0.10) | +0.15 (−0.05 to +0.40) |
| Rigor, mean of six | −0.16 (−0.32 to +0.01) | +0.03 | +0.09 (−0.04 to +0.23) | −0.16 (−0.41 to +0.08) | +0.07 | +0.06 (−0.11 to +0.25) |
| Depth | −0.05 | **+0.25** (+0.10 to +0.40) | 0.00 | −0.20 | −0.10 | −0.25 (−0.60 to +0.10) |
| Answers the question | +0.15 | +0.20 | +0.15 | −0.10 | −0.10 | 0.00 |
| Breaches of its own time per answer | +0.50 (−0.20 to +1.10) | **+0.60** (0.00 to +1.20) | −0.30 | +0.20 | +0.10 | −0.20 (−0.50 to 0.00) |
| Share of claims the sources support | 13% → 13% | 7% → 10% | 61% → 57% | 71% → 57% | 40% → 35% | 18% → 15% |

Pooled over 60 questions: time + embodiment +0.04 (−0.10 to +0.18), and tier 1 errors 25 → 37 (+0.20 per answer, 0.00 to +0.42).

**Plain reading.**
- gallic shows the clearest gain of any world in the three rounds. The voice sits inside its own time and its own world, with fewer tier 1 errors. witt gains less, its range just crosses zero, but every part of the rule holds.
- In the other four, the section added breaches of the world's own time. Readers upheld the Representative speaking the build's own words: a record's catalog label, a world record's note that the sources are thin, and "our record". Most of the rise in tier 1 errors is these breaches.
- Unlike round 2, the section did not make answers shallower here (answers the question +0.05 pooled, depth −0.06).

**Cost per turn.**

| World | World prompt, B | World prompt, V | Added | Section in a cached block | Turns that drafted the voice again, B → V |
|---|---|---|---|---|---|
| cappadocian | about 29,000 tokens | about 32,600 | about 3,700 | yes (system block 2, `cache_control`) | 2 → 2 of 10 |
| don | about 39,500 | about 42,900 | about 3,400 | yes | 1 → 0 of 10 |
| gallic | about 36,000 | about 39,600 | about 3,600 | yes | 3 → 1 of 10 |
| lpc | about 24,700 | about 28,000 | about 3,300 | yes | 2 → 2 of 10 |
| rzg | about 13,700 | about 17,100 | about 3,400 | yes | 0 → 1 of 10 |
| witt | about 32,500 | about 35,800 | about 3,200 | yes | 1 → 3 of 10 |

**What went live.** gallic and witt: `voice_craft.voice_and_stance` is set word for word from the reviewed and tested passage. The passage is kept in `Build/worlds/<code>/<code>_Voice_and_Stance.md`, and both packages are rebuilt and repinned. `deployed` passes for both. witt's passage scores Flesch-Kincaid grade 6.8 in the readability gate, below the band floor of 8; the gate reports this and does not fail it. The passage is instruction text, not participant-facing, and is left as tested.

**Files.** `Reads/round3/` holds the key, the final per-answer scores, the comparison, the planted seeds and the cost data.

## After three rounds

Four of twelve worlds show the gain: syr, pahc, gallic and witt. Eight do not, and each of those went to the PM session with its numbers. NL's gain does not carry over to most worlds: a passage cleaned or drafted to today's rules helps some worlds and hurts others, and no common cause is traced yet.

**Ruling.** On 2026-12-17 Mark ruled "Keep current prompts". The eight worlds without the gain stay without the section (System Hub Decision Log, same date).
