# Phase 1, corrected test: how it will be judged

Set on 2026-12-25, before the test. Approved by the project lead with a cap of 1.5 million tokens.

**What changed after the first test.** The old search is back exactly as it was: same instruction, same words, same ranking. The links are added beside it. The places and the linked records are offered as short cards, and the reader opens up to six. A free check on spent cases showed that adding links to the old long extracts, for the same reading, gains nothing. So that form is not tested.

**Before:** as in `Evaluation.md`, both rounds. **After:** `Sandbox/library-release/check.py` as committed with this file. Both use the same searches, written once.

**Cases:** `sealed-2.json`, sha256 `4cea07ff8a435b692324b37acdf8e94491ef26f0a124b0552b3de91fcfd2c277`, added after the test. 45 disputes our records describe, told from one side, from records no test has used. 45 lesser disputes logged by the audits and never run, in the wording the audit faulted; earlier work counted them only as a group. 10 claims a tougher audit passed. The first 45 come from eras 1, 2, 3, 6 and 7 only: the others were used up.

**Main measure:** the other side's own lines, within five, printed for the reader, over the 90 disputes. **Pass marks:** up at least 12 points; no more characters read for a claim; no more than one extra false finding in the 40 claims judged; no claim of agreement from a failed search.

The two kinds of dispute are also reported apart. 40 claims are read to the end: 15, 15 and the 10 sound ones. If the cap is reached, the test stops and is reported as it stands.
