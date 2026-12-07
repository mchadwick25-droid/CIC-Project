# Step: the coordinator

**Run by** a Sonnet thread. It sends each hand its work and runs the scripts. It writes and judges no text, and opens no source, draft or report: `checks/tally.py` reads them.

## The order

0. **Start.** `python checks/tally.py work/<slug> start <kind>`. Read `steps/batch.md`.
1. **Research** (`steps/research.md`), then the **research check** (`steps/research-check.md`).
2. **Plan** (`steps/plan.md`).
3. **Plan test:** the seeker and the skeptic hear the short telling (`steps/seats.md`). Then `python checks/tally.py work/<slug> plan`, which also counts the fit.
4. **Write** (`steps/write.md`), by the author who planned it.
5. **Check,** side by side: the source check (`steps/source-check.md`), the claims check (`steps/claims-check.md`), the six seats, and `python tools/check_tree_overlap.py <the brief>`, whose findings go to the author as bar 8 and bar 18. Then `python checks/tally.py work/<slug> brief`. Give each checking hand, here and later, the `look` lines of `python checks/check_record.py work/<slug>`.
6. **Mend,** once, by the same author.
7. **Recheck** (`steps/recheck.md`).
8. **AI-skeptic reading** (`steps/ai-skeptic.md`), then the **outside review** (`steps/outside-review.md`).
9. **Notes page:** `python checks/build_notes.py <out.html> work/<slug>`. Then the **card** (`steps/card.md`) and the **card check** (`steps/card-check.md`).
10. **Release** (`steps/release.md`).

## Who runs what

| Work | Model |
|---|---|
| Research, every rendering, the author, every check but the seats | Opus |
| The seats | Sonnet or Opus, as `steps/judged-set.md` settles |
| The card, release, this thread | Sonnet |
| A change applied word for word | Haiku |
| Counting, limits, Mark's pages | Scripts |

Running the thread: `steps/thread.md`.

## Passing

`tally.py` prints one word.

- **PASS.** The work goes on to its next step.
- **PLAN.** A seat hears the short telling as a list or misses the center, or a part will not fit. The author writes the plan again, and it is tested once more; then it is PASS, with notes.
- **MEND.** The full check has a finding, or a seat's answer blocks. Every finding goes to the author in the checker's or the seat's own words, with the seats' rows as notes.
- **MARK.** The work goes to Mark with its reports, as a short list of what is open: the recheck's seats or the outside check did not pass, three seats hear a list or the writers' story, or the ceiling is reached.

Mark may order one more: `python checks/tally.py work/<slug> ruling recheck`.

## The ceiling

A brief may spend 2,000,000 tokens, and a tradition 2,500,000. After each hand reports, record its tokens: `python checks/tally.py work/<slug> usage <hand> <tokens>`. The tally prints the total at every step, and at the ceiling prints MARK and stops.
