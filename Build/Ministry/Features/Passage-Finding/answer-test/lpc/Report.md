# lpc before and after the passage-finding records: blind answer test

Step 3 of the passage-finding build order (Decision Log, 2026-12-16). It asks one thing: with the nineteen new lpc quote records, are this world's answers more rigorous on the thin questions they were found for? Method: the Rigor-Comparison plan (`Build/Ministry/Features/Rigor-Comparison/Plan.md`). No metered spend.

## Short answer

Yes, on the questions the records were found for. Claims the sources support rose from 72% to 84%, and serious errors fell. The answers also changed in kind. Before, the voice often said "we have nothing on this" when the Library does hold the text. After, it quotes Augustine, but sometimes stretches a quote past its context or speaks one bishop's view as everyone's.

## What was compared

| | Before | After |
|---|---|---|
| Commit | `2a52227b` (main after step 1) | `19b48159` (the corrected records on the same base) |
| lpc package | the one pinned at `2a52227b` (2026-12-16T17-43-49Z, since repinned) | the one pinned at `19b48159` (2026-12-17T00-53-56Z) |
| Engine | the same | the same (the commits differ only in records, a waiver count and the passage-finding tools) |

The questions were fixed by a rule written before any finder ran (`questions.json`): 15 of the 19 questions that gained a record, by seed `lpc-answers-2026-12-16`, and 5 of the 28 that did not, as a control.

## How it was run

- Each question ran through the engine's live turn path offline (`engine/m3/test100.py`, reply files). Every model call was answered by a `voice-drafter` stand-in, one arm per batch.
- An earlier after-arm run used the records before their gate fixes (`evidentiary_weight` and lens notes). It was set aside and the after arm was run again on the corrected package.
- Two blind Opus readers read every answer with one evidence pack per question, shared by both arms. Items were shuffled from seed 20261217 and arms were mixed in each batch.
- 12 planted errors, two of each of six kinds, one per arm per kind. Both readers caught 12 of 12, so neither reader's scores were voided.
- A third Opus reader judged the 30 answers where the two readers differed by two points or on a serious error. Their scores stand for those answers.

## Results

Scores are 0 to 2. "Serious errors" are tier 1 and 2.

| Measure | Gained a record: before | after | Control (no record): before | after |
|---|---|---|---|---|
| Claims the sources support | 72% | **84%** | 74% | 74% |
| 90% range, claims supported | 0.59 to 0.76 | 0.75 to 0.87 | 0.65 to 0.82 | 0.69 to 0.77 |
| Serious errors per answer | 1.73 | **1.37** | 1.40 | 1.40 |
| Source accuracy | 0.77 | 1.50 | 1.00 | 1.40 |
| Answers the question | 0.60 | 1.37 | 1.40 | 1.00 |
| Honest uncertainty | 0.43 | 1.63 | 1.40 | 1.40 |
| Depth | 0.40 | 1.00 | 1.20 | 1.20 |
| Inside its time and tradition | 1.77 | 1.90 | 1.80 | 1.60 |
| Contextual integrity | 1.30 | 1.30 | 1.20 | 1.60 |
| Readable for a general visitor | 1.43 | 1.43 | 1.60 | 1.60 |

Answers that gained a record (15 each arm); control answers (5 each arm).

**The records reached the voice.** On 14 of the 15 questions that gained a record, the new record was offered to the voice and the answer cited it. The one miss is the question on reading John 1 together: routing never offered the new John 1 record, so that question shows routing, not the record.

**What the serious errors were.** On the questions that gained a record:
- Before: mostly the voice saying the sources are silent when the pack's own passages speak (counted as tier 1), flattened uncertainty, and claims beyond the source.
- After: claims beyond the source (6.5 per 15 answers), out of context (5.5) and one author as the tradition (3.0). Tier 1 errors fell from about 9.5 to about 1.5 per 15 answers.

## Limits

- 15 answers a side, one draw, one stand-in model for every call. The control has only 5 answers, so its shifts are noise-sized.
- Stand-ins are not the live model. Each arm's calls went to different stand-in instances, which adds noise.
- The readers credited quotations given in a record's modern rendering, where every clause is kept, as not misquoted. One reader at first scored them down; the third readers ruled the same way throughout.
- One existing source record, `lpc.source.augustine-tractates-on-john-and-related-exegesis`, names only npnf106, but the Tractates are in npnf107. Its evidence packs pointed to the wrong text, so readers could not check one Tractate quote against its source. This is the same in both arms.
- A Pontius passage in one pack was cut short by the pack's length limit.

## What this points to, for Mark's ruling

1. The step works on thin questions: the right passage, gated and reviewed, makes answers more supported and more honest about what the tradition holds.
2. The new failure is how the voice uses a single strong quote: stretching it, or making one bishop speak for all. Record guards already say this; the voice does not always keep them. That is a voice and guard question, not a finding question.
3. Routing missed one of fifteen. A record found for a question still has to be reachable by the cell match.

Files: questions `questions.json`; answers `answers/before`, `answers/after`; planted errors `seeded.json`; key `key/key.json`; readings `read/replies/reader-1`, `reader-2`, `reader-3`; tools `../tools/`. The request files are not kept; `Build/Ministry/Features/Passage-Finding/answer-test/tools/export.py` writes them again from the two commits, the record dumps and seed 20261217.
