# Step: the outside review

One reading from outside the engine, before the card and any recording: the third and last round of checking. Its mend also closes what the recheck left open.

## The review

**Run by** Mark, in an outside chat (ChatGPT or Perplexity), spending no tokens here.

1. When the recheck prints PASS or OPEN, or Mark has settled its lines, the coordinator runs `python checks/build_notes.py --paste work/<slug>/For-Outside-Review.md work/<slug>`. The file holds a fixed request, the brief as heard and its notes page. Mark gets that one file.
2. Mark pastes back the review. The coordinator saves it, word for word, as `Outside-Review.md`.

## The mend

**Run by** the author. **Reads** this page, `Bar.md`, `Outside-Review.md`, `AI-Skeptic.md`, the open findings in `Recheck.md`, the research file and the Library, and never another brief's words.

1. Take each point of the review, each row of `AI-Skeptic.md`, and each finding still open.
2. A point is a finding only by the test for the outside review (`Bar.md`, How findings are given), with the bar number it breaks. A shadow or a preference is not one.
3. Where it is a finding, change the fewest words that settle it. A point on the notes page is mended in `Card-Handover.md`.
4. Where it is not, leave the sentence and give one line of reason.
5. List every point under The outside review in `Evidence.md`. Keep the record in step and run both scripts again (`steps/write.md`, Write).

## The check

**Run by** a fresh Opus hand. **Reads** this page, `Bar.md`, The outside review in `Evidence.md`, the `look` lines of `python checks/check_record.py work/<slug>`, and each changed or disputed sentence with the one on either side, its rows and their lines. It opens nothing else.

1. Test each changed sentence as `steps/source-check.md` says under On a recheck.
2. Rule on each point the author left by the test for the outside review.
3. For each finding that stands, give the sentence as it stands and the exact words that settle it.
4. Write `Outside-Check.md`, opening as the source check does.

Where the author listed nothing, no check runs.

## The count

The coordinator runs `python checks/tally.py work/<slug> outside`, once.

- **PASS.** The brief goes on to the notes page and the card.
- **MARK.** Mark chooses, line by line: the sentence as it stands, or the checker's words. He writes nothing. A Haiku hand applies his choice. Then `python checks/tally.py work/<slug> settled`.
