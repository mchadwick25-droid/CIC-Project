# Step: the coordinator

**Run by** a Sonnet thread. It moves files, runs the scripts and counts answers. It writes no text for a brief and judges none. It reads no source, draft or report: it keeps each hand's short reply and each script's summary.

## The order

0. **Slate.** Check the subject against the census and the briefs already written. An overlap, or a descent or break the census lacks, goes to Mark before research.
1. **Research** (`research.md`).
2. **Plan** (`plan.md`).
3. **Plan test:** the source check and the six seats, side by side.
4. **Write** (`write.md`), by the author who planned it.
5. **Check:** the script, the source check and the six seats, side by side.
6. **Mend,** once, by the same author. Then the **recheck** of each changed sentence.
7. **Card** (`card.md`).
8. **Release** (`release.md`).

## Who runs what

| Work | Model |
|---|---|
| Research, every rendering, the author, the source check, the recheck, the card check | Opus; the recheck at lower effort |
| The six seats | Sonnet where it reaches Mark's verdicts on the judged set; Opus where it does not |
| The card, this thread | Sonnet |
| A change applied word for word | Haiku |
| Counting, limits, Mark's pages | Scripts |

Every hand is fresh and is sent its step page and this header only: the subject, its kind, its folder. Send no message after the prompt.

## When a brief passes

- The source check leaves no sentence not held and no claim larger than its sources.
- No seat hears a list, and none hears a brief that talks down.
- No seat's retelling misses the plan's center, and at least four match it.
- `checks/check_brief.py` reports no hard limit broken.

## Three rounds

A brief has three rounds in all: the plan test, the check, and the recheck of its mend. A plan sent back uses a round. A fault of form found at the check (bar 14, 25, 26) is never mended: it goes back to the plan, and uses a round. A brief not passed after its third round goes to Mark with the reports. No fourth round is tried.

## The two stages

- **Proving.** Mark approves each brief, on a page built from its files. A kind leaves proving after two batches in a row in which he changes nothing.
- **Running.** A brief that passes is released on the engine's checks. Mark gets the exceptions and the trend page. He may read any brief and pull it back.
- A kind returns to proving if the judged set fails after a change, or if Mark pulls a brief back.

## A batch

- Three or four briefs. Nothing in the engine changes during a batch.
- When it ends: `checks/check_batch.py`, then the skeptic's seat hears the batch in a row (`seats.md`).
- `checks/build_page.py` builds every page Mark sees, from the files. Describe no source in your own words, and quote Mark's.
- Each hand's usage goes in the brief's `Usage.md`.

## What you keep

- `../Briefs/<slug>/`: every file and report of one brief.
- `../Briefs/Waiting-List.md` (`../Length.md`).
- The batch's lessons list: each finding that comes up in more than one brief. Mark rules on it when the batch ends.
- `../Decision-Log.md`: Mark's rulings, in his words.
