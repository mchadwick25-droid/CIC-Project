# Grade report: the Scattered Households (`post-apostolic-house-church`), Kit 3 attempt 4

Method: the Brief Kit's own (`checks/build_set.py`, two bare readers, the modern reader, the listener, the third read, `merge.py`, the ruling hand's review, the final check on the changed sentences, `grade_whole.py` and `grade.py`). Every reader was a fresh hand that saw only its packet and the bar. The ruling hand saw the outline and sources, not the earlier review files. Scored on the readers' findings the review upheld, plus the final check's findings on the changed sentences (none).

## Result

| Scorer | Rigor | Craft | Overall |
|---|---|---|---|
| `grade_whole.py` | B (1.7) | F (11.9) | F, must be redone |
| `grade.py` | C | F | F |

The two scorers differ on rigor (B against C). Both give craft F. Use `grade_whole.py` first for comparison with earlier batches and read `reference/Scores.md` for how they were recorded.

## What was scored

The grade counts the readers' upheld findings on the draft as the readers saw it (751 words), before the revision. The brief now is 827 words. The final check found nothing on the ten changed sentences.

Upheld, scored:
- Bar 15, rigor and craft: "Pliny, a Roman governor, wrote to the emperor Trajan for a ruling on the Christians" (a ruling on what). Fixed in the revision.
- Bar 15, rigor: "Justin, a Christian, wrote to the emperor Antoninus Pius in defense of the Christians" (defense against what). Fixed in the revision.
- Bar 15, craft: the earlier letter "written to us through Clement" (which letter). Fixed in the revision.
- Bar 20, craft, medium: "Each church called itself the church of God..." (the offices sentence). Split in the revision, still a list of offices.
- Bar 20, craft, medium: "They would always draw advice from it, as from the earlier letter..." Fixed in the revision.
- Bar 20, craft, large: the same offices sentence, "after the image it turns into a list of offices with no one acting". This is the leadership thread Mark asked for. The revision did not change its substance.

Not upheld, not scored: "Christians sent to work in the mines" (twice); two test lines (bar 10); "That day, the Lord's holy day, Corinth had read Rome's letter"; "No one knows who wrote that manual"; the "From outside... From inside..." pair (bar 17); and a bar 14 finding that the brief is a run of witnesses and not a community followed through time.

## Source check

Ruling hand: 37 sentences HELD, 0 NOT HELD. Final check: the ten changed sentences all HELD, craft lines MET.

## What each hand read

Readers and listener: only their packet (`packets/S01.md` or `L01.md`) and the bar lines their cards name. Third read: the third-read packet and its source lines. Ruling hand: the brief, `Outline.md`, `Source_Sheet.md`, `Excerpts.md`, `cic/texts/` at cited ranges, and in its section 5 the held findings and the listener's block. Final check: `Revision.md`, the brief, and cited source ranges only.

## Deviations, stated plainly

- `Final_Check_Findings.json` is empty because the final check found nothing, after it ran.
- The final check had no second-reading files or card; the coordinator named stand-ins (the revision list for `Revision.md`; no card; no second reading since the only new quote is under six words). Its report says so.
- `Set.json` word count was updated by hand from 751 to 827 (the only difference a rebuild from the revised brief gives); the readers read the 751-word draft.
- The first attempt to run the final check by writing an empty findings file before any check ran was refused and not done; the check was then run.
- The Stop 1 and Stop 2 form answers and Mark's order ruling are in `Choices.md`; the order of Justin before Rome's letter is a story-only exception to bar 13 on Mark's word and no reader raised it as a finding.
