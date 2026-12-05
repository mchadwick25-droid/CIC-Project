# Step: the check of the fixes

A plan or a brief has three full rounds. When the third does not pass, `tally.py` prints **FIXES**, and this step runs once. It tests the fixes and nothing else.

## The author

**Run by** the author who made the plan.

1. Take every finding that stands: each source finding the second reading left standing, and each seat's blocking answer.
2. Mend each at its cause. Open the source at its lines first.
3. Change nothing else. Do not write the text again.
4. List each change, with the old wording and the new: for a plan in `Plan-Fixes.md`, for a brief under Changed in the mend in `Evidence.md`.

## The check

**Run by** a fresh Opus hand that has seen no draft or report, and six fresh seats.

1. The fresh hand tests each listed change, as `steps/source-check.md` says under On a mend. It writes `Plan-Recheck.md` for a plan and `Recheck.md` for a brief.
2. It sets the new text beside the old. A change the author did not list is tested the same way.
3. If it has a finding, the second reading runs (`steps/second-reading.md`).
4. The six seats hear the mended text (`steps/seats.md`).
5. `python checks/tally.py work/<slug> recheck <plan|brief>`.

## What follows

- **PASS.** The work goes on to its next step.
- **MARK.** It goes to Mark with its reports. He may order one more round: `python checks/tally.py work/<slug> ruling <plan|brief>`.

A fault of form in a brief that three seats or more hear, bar 14 or bar 26, is not a fix. It goes to Mark.
