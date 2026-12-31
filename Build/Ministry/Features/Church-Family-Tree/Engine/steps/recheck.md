# Step: the recheck

A brief has one full check and one mend. This step tests the mend, and nothing else except a sentence that would leave a listener believing something false (bar 22) or lost (bar 20). It runs once.

## The check

**Run by** a fresh Opus hand that has seen no draft or report.

1. Read `Evidence.md`, Changed in the mend and Disputed. Set the mended brief beside the checked one in `checked/`: a change the author did not list is tested the same way.
2. Test each changed or added sentence, and rule on each dispute of a finding that stops a brief, as `steps/source-check.md` says under On a recheck. A dispute of one that guides stands, with its reason. A bar 20 or bar 22 fault outside the mend is a finding, never a note.
3. Write `Recheck.md`.

## The count

The coordinator runs `python checks/tally.py <folder> recheck`, never the hand: each run records a round.

- **PASS.** The brief goes on to the outside review (`steps/outside-review.md`).
- **OPEN.** A finding that stops a brief is open (`Bar.md`, How findings are given). It goes to the outside mend, with any that guide.
- **MARK.** A stop for Mark (`Bar.md`, How findings are given). It goes to him with `Recheck.md`: a short list of what is open. He may settle each line himself, or order one more recheck. Once he has settled, the outside review follows.
