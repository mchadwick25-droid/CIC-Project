# Phase 1, corrected test: results, 2026-12-25

Judged by `Evaluation-2.md`, fixed first. Cases: `sealed-2.json`. Which cases were found: `answers-2.json`. The tested code is commit `61033a7c`.

## Result

**Missed again.** With the old search kept and the links beside it, the other side's own lines reached the reader in 32 of 90 unseen disputes, against 35 with the old method alone. That is 3 points down, where 12 up were required. The difference could be chance (p 0.65).

| | Before | After |
|---|---|---|
| Correct passage, all 90 | 35 | 32 |
| of these, 45 disputes our records describe | 18 | 18 |
| of these, 45 disputes the audits logged | 17 | 14 |
| Correct book | 76 | 62 |
| Reading for a claim, in characters | 12,114 | 9,421 |
| Won / lost | | 8 / 11 |

**Not measured.** The test stopped at 1.19 million tokens of the 1.5 million allowed, once the main mark had failed. The rest would have cost about 0.28 million more. So false findings, disputes correctly reported and sound claims were not judged in this test.

## What the two tests show together

**Links point to the proof when our records have already told the dispute, and seldom otherwise.** They did so for 18 of the 45 recorded disputes and 3 of the 45 logged ones. The logged ones are the errors we most want to stop.

**Short cards are not a better way to read.** The reader opened the wrong cards in 8 of the 11 lost cases. The new method also read about a fifth less, which may explain part of the loss.

**The words sought are the limit.** The old search's whole list of 40 places held the proof in only 42 of the 90.

**Linking editions would not fix this.** The proof lay only in another edition of the same work for 10 of the 90, and for 1 of the 45 logged errors. It lay far more often in the same volume (16), in a study (17) or in another text of the same tradition (21).

## What was done with the code

The card step failed twice and is gone. `check.py` again gives exactly the old packets, checked on 13 claims. The release and its links stay. `links.py` now also answers a simple question at no cost: given a text and a line, which books bear on it, and what do our records already say?

    python Sandbox/library-release/links.py <release> <text file> <line> "words about the point"

## Limits

Ninety cases is a modest number. The first 45 cover eras 1, 2, 3, 6 and 7 only. Every case was written or logged by an AI reader. The search instruction was the same for both methods, but its writer gave fewer searches than usual, about 1.2 a claim.
