# W3: retrieval and question diagnosis

Proposed work for Mark's review. Nothing is applied. No model was called and no answers were generated, so this shows what evidence would be offered, not whether conversations improve.

## Recommendation

| Solution | Verdict | Why |
|---|---|---|
| **Agent A** (`selection.patch`, 25 links, John 1 split) | **Revise, then adopt** | Finds as much direct evidence as B and more supporting evidence. Its split keeps the John quote out of other verse questions. Its links still need review. |
| A's optional strict filter (F) | **Discard** | Cuts most irrelevant records, but with a wrong, unrelated label it keeps about 1 direct record where today keeps 20. |
| **Agent B** (one-line patch, 21 links) | **Discard as a separate package** | A's patch already contains its rule. Its John 1 link adds that quote to four unrelated verse questions. |

**Do first: fix the tool that builds the question maps.** It ignores several codes the coverage maps use for "a record speaks to it", which loses 714 question-to-record links in eleven worlds. Latin is not affected, because its map was reviewed by hand. The patch and tests are in `patches/`. The restored links still need review.

## Results, if the reader names the right sub-question

| | Today | A | B |
|---|---|---|---|
| **Latin, 20 questions:** direct records, of 25 | 20 | 22 | 22 |
| Supporting records and limits | 15 | 37 | 30 |
| Irrelevant records | 170 | 161 | 162 |
| Direct record comes first (questions) | 1 | 13 | 14 |
| Relevant records lost from today's offer | – | 2 | 1 |
| Characters a question (estimated tokens) | 12,762 (3,190) | 13,253 (3,313) | 12,938 (3,234) |
| **Eleven other worlds, 44 questions:** direct, of 38, maps as built | 19 | 26 | 26 |
| The same, maps corrected | 19 | 33 | 33 |
| Questions with nothing relevant, maps corrected | 21 | 15 | 15 |

- **Most offered records are still irrelevant:** about 7 in 10 for either solution.
- **Simulated label errors.** With no label, both give today's offer. With a wrong label, both keep about as much direct evidence as today but add unrelated records.
- **The labels are not the main limit.** In a saved run of 106 Latin questions, a stand-in reader's label fitted 92, but the mapped records fitted only 50.

## Why questions fall short today (64 questions, one main cause each)

Too much irrelevant evidence 17; not mapped 14; on the shelf with no record 13; ranked too low 7; supporting evidence left out 6; nothing available 5; facts with no stated link 2.

Better selection cannot fix the 13 with no record. I opened a source for six of them, among them Cyprian on the shared meal. I also found stronger passages for two questions counted under "not mapped": Augustine's first sermon on John 1, and Ambrose on the unforgivable sin. Lines are in `findings.jsonl`.

## Limits

- **One reader judged all 869 pairs.** The arm was hidden, but I had already read both reports, including B's results table. Agreement with each agent's own labels on what is relevant was 96% (A) and 93% (B).
- **The other worlds were judged from shortened text,** and only 4 of the 20 questions in each. Their maps are unreviewed.
- **Only first questions were tested,** with December's saved reader output, which was made for the Latin world.
- **Seven of the 13 shelf cases rest on the coverage maps;** I did not open those sources.
- **Not tested:** the live reader, follow-up questions, and the full engine test suite. An earlier, larger pipeline that included this router answered fewer questions than the old engine in all four worlds tested. A named, capped live test should come before any switch-on.
- Records under blind review were not judged and are left out.

Start with `results/latin_by_question.csv`, `results/others_by_question.csv` and `failure-causes.csv`. To rerun, see `REPRODUCE.md`.
