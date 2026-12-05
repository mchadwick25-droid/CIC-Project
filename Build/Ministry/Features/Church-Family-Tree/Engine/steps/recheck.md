# Step: the recheck

A brief has one full check and one mend. This step tests the mend, and nothing else except a sentence that would leave a listener believing something false (bar 22). It runs once.

## The check

**Run by** a fresh Opus hand that has seen no draft or report.

1. Read `Evidence.md`, Changed in the mend and Disputed. Set the mended brief beside the checked one: a change the author did not list is tested the same way.
2. Test each changed or added sentence, and rule on each dispute, as `steps/source-check.md` says under On a recheck. A bar 22 fault outside the mend is a finding, never a note.
3. Write `Recheck.md`.

## The seats

Each seat whose own answer blocked the brief hears the mended brief, fresh, as `steps/seats.md` says under On a brief. It writes `seats/recheck-<seat>.md`. No other seat hears it again.

## The count

The coordinator runs `python checks/tally.py work/<slug> recheck`, never the hand: each run records a round.

- **PASS.** The brief goes on to the card.
- **CLOSE.** No seat blocks, but findings are open. The close follows.
- **MARK.** A seat still blocks. It goes to Mark with `Recheck.md` and the seats' reports: a short list of what is open. He may settle each line himself, or order one more recheck.

## The close

It runs once, after CLOSE, and ends the checking.

1. The author closes the open findings (`steps/write.md`, Close).
2. A fresh Opus hand reads this page, `Bar.md`, the open findings in `Recheck.md`, `Evidence.md` under The close, and each changed or disputed sentence with the one on either side, its rows and their lines. It opens nothing else.
3. It tests each changed sentence as `steps/source-check.md` says under On a recheck, and rules on each dispute. A finding stands only by the test for the close (`Bar.md`, How findings are given).
4. For each that stands, it gives the sentence as it stands and the exact words that settle it.
5. It writes `Close-Check.md`, opening as the source check does. The coordinator runs `python checks/tally.py work/<slug> close`.

- **PASS.** The brief goes on to the card.
- **MARK.** Mark chooses, line by line: the sentence as it stands, or the checker's words. He writes nothing. A Haiku hand applies his choice. Then the coordinator runs `python checks/tally.py work/<slug> settled`.
