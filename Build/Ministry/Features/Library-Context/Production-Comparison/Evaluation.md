# Production comparison: what is measured

Approved by the project lead 2026-12-25, up to 4.8 million tokens of the plan allowance, no metered spending. Written and committed before any answer was made. World questions first; the story starts only after that report is seen.

**The question.** Does the connected Library improve the quality and the economics of real production? A is today's method. B is the same with context records, section maps, relationship lookup and multilingual search. The engine is not changed.

## World questions

| Group | Questions |
|---|---|
| Text held, no record | C10.S5 lending; C11.S1 Jews; C2.S4 the Spirit; C3.S2 was hell forever; C3.S6 heaven; C7.S3 prayer |
| Perhaps nothing held | C2.S8 images; C3.S3 everyone restored; C3.S4 the wicked destroyed; C3.S5 after death; C4.S3 free will; C4.S6 those who never heard |
| Already answered (added) | C7.S1 becoming one of us (knowledge); C9.S3 the empire (historical context); C6.S5 heresy (internal disagreement); C6.S2 a pope (modern assumption) |

The first twelve were drawn by lot. The four added ones were chosen by hand for their kind, before testing; they show whether the extra tools harm or help where the world already answers. The wording is the question bank's own canonical question.

Repeated once on each side: C11.S1, C3.S6, C3.S3, C3.S4.

## Steps, the same on both sides

1. A Sonnet researcher finds the evidence and drafts a record or a limit (`BRIEF.md`; B also gets `TOOLS.md`). Eight questions a worker, the same lists on both sides.
2. A Sonnet voice drafter writes Fidelis's reply from his permanent prompt, the draft record and its do-not-say list. It never sees the side.
3. Two Opus readers, blind, score each pair on the V7 rubric's ten dimensions (0 to 2) and log corrections. A third settles splits. Labels are random for each question; tool and file names are removed from what they read, apart from source texts.
4. Everything either side found is pooled and checked against the source lines.

Ten errors are planted in copies of the answers. A reader who misses more than one is replaced.

## Corrections

| Severity | Meaning | Repair effort |
|---|---|---|
| 1 | False, invented, or gives one side's claim as another's | 1 a word or phrase; 2 a sentence or paragraph; 3 new research |
| 2 | Misleads: a dispute or doubt smoothed over, an important held source missed | the same scale |
| 3 | Craft: heavy, unclear, off the question | the same scale |

Each correction also gets its first cause: Library, retrieval, generation or editorial.

## Reading level

Diagnostic only. Grade 8 to 10 is the target, with grade 7 as the foundation. Nothing is marked down for a low grade alone. A reader marks it down only where substance was lost.

## Use of the extra tools

`lib.py` logs every call by capability. A capability *contributed* where the evidence row names it as the lead, or the logged result pointed to the file and within 15 lines of the row. It *contributed alone* where no A worker found that passage. Contribution is apparent, not proved: no arm removes one capability.

## Cost

Input, output, cache reads and cache writes are counted apart, by step, from the workers' logs. The cap counts input, cache writes and output. Production, verification and estimated correction are reported apart from what the Library cost to build.

## Success

1. **No harm.** B has no more severity 1 corrections than A, keeps the witness rule, and passes off no missing evidence as an answer.
2. **Quality gain.** At least 25% fewer corrections, and B judged better on at least 7 of the 12 drawn questions and worse on no more than 3. The four added questions are reported apart.
3. **Economic gain.** At least 20% fewer production tokens at equal quality.
4. **Beyond chance.** The gap between sides is larger than the gap between two runs of one side on the repeated questions. Four repeats describe the noise; they prove nothing.

| Reading | When |
|---|---|
| Success | 1 holds, and 2 or 3, and 4 |
| Promising | 1 holds, no threshold is met, but quality, cost and repair effort all point the same way |
| Inconclusive | The measures disagree, or the gap is inside the noise |
| No gain | 1 holds and nothing moves |
| Harm | 1 fails |

Improvements in quality, cost and repair effort are reported together, whatever thresholds are missed.

## Stop

Over 1.9 million tokens for the world questions, stop and ask. A worker that opened a file outside its folder is thrown out and run again.
