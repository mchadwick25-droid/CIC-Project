# Step: the outside review

One reading from outside the engine, before the card and any recording: the third and last round of checking. Its mend also closes what the recheck left open.

## The review

**Run by** Mark, in an outside chat (ChatGPT or Perplexity), spending no tokens here.

1. When the recheck prints PASS or OPEN, or Mark has settled its lines, the coordinator runs `python checks/build_notes.py --paste <folder>/For-Outside-Review.md <folder>`. Mark gets that one file.
2. Mark pastes back the review. The coordinator saves it, word for word, as `Outside-Review.md`.

## The mend

**Run by** the author. **Reads** this page, `Bar.md`, `Outside-Review.md`, `AI-Skeptic.md`, the open findings in `Recheck.md`, the research file and the Library, and never another brief's words.

1. Every point is evaluated: the review's, each row of `AI-Skeptic.md`, and any still open. Name its bar line where one applies; story or clarity needs none.
2. Where right, change what settles it, smoothly in its place. A structural point is listed, not mended (`steps/story-edit.md`). A point on the notes page is mended in `Card-Handover.md`.
3. Where it is wrong, leave it under Disputed, with a reason from the record or from how a listener hears it. "No bar" is no reason.
4. List every point under The outside review in `Evidence.md`. Keep the record in step and run both scripts again (`steps/write.md`, Write).

## The check

**Run by** a fresh Opus hand. **Reads** this page, `Bar.md`, The outside review in `Evidence.md`, the `look` lines of `python checks/check_record.py <folder>`, and each changed or disputed sentence with the one on either side, its rows and their lines. It opens nothing else.

1. Test each changed sentence as `steps/source-check.md` says under On a recheck.
2. Hear each mend as a first-time listener: does it settle the point?
3. Rule on each disputed point: wrong, it stays out; right, it stands. For each point that stands, give the sentence and the words that settle it.
4. Write `Outside-Check.md`, opening as the source check does.

Where the author listed nothing, no check runs.

## The count

The coordinator runs `python checks/tally.py <folder> outside`, once.

- **PASS.** The brief goes on to the notes page and the card.
- **REPLAN.** As `steps/coordinator.md` says.
- **MARK.** A point that stands goes to Mark. He chooses, line by line: the sentence as it stands, or the checker's words. He writes nothing. An Opus hand applies his choice. Then `python checks/tally.py <folder> settled`.
