# Sample and selection

Reviewed: branch `claude/overnight-w4b` at `df954cac`. Five findings added later, at `e87f35a9`, were not reviewed.

- **Blocking:** 11 of 13. The first reviewer had already confirmed W4b-007 and 011.
- **Majors by seed:** 26, half of the 52. Seed 20261229 (Python `random.Random`), drawn from the 47 the first reviewer had not checked, in proportion to each era: 2, 2, 7, 5, 10.
  - Era 1: 002, 012. Era 2: 018, 023. Era 3: 027, 028, 032, 034, 041, 044, 046.
  - Era 4: 052, 057, 060, 063, 070. Era 5: 075, 083, 084, 085, 090, 093, 096, 100, 102, 103.
- **Completing check (not a random sample):** 14 more majors: 021, 026, 035, 037, 047, 066, 071, 072, 076, 081, 088, 104, 105, 106. After the seeded sample, 12 stories were still counted as serious only on majors that nobody had rechecked. I checked those so that the rate by era would rest on checked findings.
- **Faultless stories:** 15, same seed, from the 52 of 60 the first reviewer had not checked, by era 4, 2, 4, 4, 1. They are listed in `controls.jsonl`.
- **Order of reading:** less blind than intended. For some findings I read the story and the source before the worker's reasoning. For many, the source and the finding were printed in the same step, though I read the source passage in full each time. The finding titles were also visible in the list used to draw the sample. I used the worker's line numbers to find each place. My verdicts were formed without sight of the first reviewer's, except W4b-039 and 080, which I amended afterward and marked.
- **Second round, after the coordinator's message:** the first reviewer had by then covered all 13 blocking findings, 26 majors and 16 stories (13 of them among the 60 faultless ones). My first-round verdicts were already written and pushed before I opened theirs.
  - Majors neither of us had read: 022, 042, 053, 095, 101. All five were checked. W4b-009, 030 and 058 were read by the first reviewer only.
  - Faultless stories: 12 more, seed 20261230, from the 32 neither of us had read, by era 2, 1, 4, 3, 2.
- Every blocking and major finding at `df954cac` has now been read by at least one reviewer. Twenty faultless stories have been read by none.
