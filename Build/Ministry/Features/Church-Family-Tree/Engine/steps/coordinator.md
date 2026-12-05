# Step: the coordinator

**Run by** a Sonnet thread. It sends each hand its work and runs the scripts. It writes no text for a brief, judges none, and opens no source, draft or report: `checks/tally.py` reads them.

## The order

0. **Start.** `python checks/tally.py work/<slug> start <kind>`. Read `steps/batch.md`, Before a batch.
1. **Research** (`steps/research.md`), then the **research check** (`steps/research-check.md`).
2. **Plan** (`steps/plan.md`).
3. **Plan test:** the source check and the six seats, side by side; then the second reading (`steps/second-reading.md`) if the source check has a finding. Then `python checks/tally.py work/<slug> plan`.
4. **Write** (`steps/write.md`), by the author who planned it.
5. **Check:** the source check and the six seats, side by side, and `python tools/check_tree_overlap.py <the brief>`, whose findings go to the author as bar 8 and bar 18. Then `python checks/tally.py work/<slug> brief`, which also runs the script.
6. **Mend,** by the same author. Then step 5 again, with fresh hands.
7. **Card** (`steps/card.md`), then the **card check** (`steps/card-check.md`).
8. **Release** (`steps/release.md`).

## Who runs what

| Work | Model |
|---|---|
| Research, every rendering, the author, the source check, the second reading, the card check | Opus |
| The six seats | Sonnet or Opus, as `steps/judged-set.md` settles |
| The card, release, this thread | Sonnet |
| A change applied word for word | Haiku |
| Counting, limits, Mark's pages | Scripts |

Running the thread: `steps/thread.md`.

## Passing

`tally.py` prints one word.

- **PASS.** On a plan: no source finding stands, no seat hears a list, and each seat's answers match the center. On a brief: no hard limit is broken; no source finding stands after the second reading; no seat hears a list or a brief that talks down; each retelling matches the plan's center; and no three seats hear the writers' story, a broken witness, or a part one that is an episode.
- **MEND.** The findings go to the author in the checker's or the seat's own words, with the seats' rows as notes.
- **PLAN.** Three seats hear a list or the writers' story: back to the plan step. A list one or two hear is mended.
- **FIXES.** The third round did not pass: `steps/fixes.md`.
- **MARK.** The check of the fixes did not pass.

## Rounds

The plan has three full rounds: its test, and the test of each plan written again. The brief has three of its own: its check, and the check of each mend. Either that fails its third gets one check of its fixes, then goes to Mark.
