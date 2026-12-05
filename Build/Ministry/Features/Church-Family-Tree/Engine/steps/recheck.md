# Step: the recheck

A brief has one full check and one mend. This step tests the mend, and nothing else except a sentence that would leave a listener believing something false (bar 22) or lost (bar 20). It runs once.

## The check

**Run by** a fresh Opus hand that has seen no draft or report.

1. Read `Evidence.md`, Changed in the mend and Disputed. Set the mended brief beside the checked one in `checked/`: a change the author did not list is tested the same way.
2. Test each changed or added sentence, and rule on each dispute, as `steps/source-check.md` says under On a recheck. A bar 20 or bar 22 fault outside the mend is a finding, never a note.
3. Write `Recheck.md`.

## The seats

Each seat whose own answer blocked the brief hears the mended brief, fresh, as `steps/seats.md` says under On a brief. It writes `seats/recheck-<seat>.md`. No other seat hears it again.

## The count

The coordinator runs `python checks/tally.py work/<slug> recheck`, never the hand: each run records a round.

- **PASS.** The brief goes on to the outside review (`steps/outside-review.md`).
- **OPEN.** No seat blocks, but findings are open. They go to the outside mend.
- **MARK.** A seat still blocks. It goes to Mark with `Recheck.md` and the seats' reports: a short list of what is open. He may settle each line himself, or order one more recheck. Once he has settled, the outside review follows.
