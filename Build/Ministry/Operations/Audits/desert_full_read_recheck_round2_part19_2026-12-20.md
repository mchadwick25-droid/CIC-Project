# Desert full-read fix pass: independent recheck, round 2, part 19

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.

VERDICT: PASS (0 blocking, 0 non-blocking; 2 round 1 findings fixed; 0 dates to restore; 4 rulings, of which 1 needed a change and it is made, 3 sit in `divergence_note` and are left for the project lead by rule)

## Records in this part

`desert.quote.three-renunciations-solomon`, `desert.quote.three-years-a-servant`, `desert.quote.twelve-psalms-by-an-angel`, `desert.quote.when-the-cross-of-christ-arose`, `desert.quote.whence-canst-thou-prove-to-us`, `desert.quote.womens-house-across-the-river`.

`git diff --name-only e9c840b9 2cec904c -- records/desert` touches two of them: `three-years-a-servant` and `twelve-psalms-by-an-angel`. The other four are unchanged since round 1. A grep of the other round 1 review files (parts 1 to 18) finds none of my six ids, so no item from another reviewer was handed on for this set.

## Table of round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (non-blocking), `modern_lens_note` "the rule's own word" | three-years-a-servant | Yes | cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 174 |
| Finding 2 (non-blocking), body "at line 17133" | twelve-psalms-by-an-angel | Yes | cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 17180-17212 |
| Ruling 1, `confidence.divergence_note` "an exegetical convention older than he is" | three-renunciations-solomon | Not changed; `divergence_note` is left for the lead by rule | Not a finding |
| Ruling 2, body "line 17133" | twelve-psalms-by-an-angel | Yes (same as finding 2) | as finding 2 |
| Ruling 2, `divergence_note` build talk | twelve-psalms-by-an-angel | Not changed; left for the lead | Not a finding |
| Ruling 3, `confidence.divergence_note` "which Schodde places later" | womens-house-across-the-river | Not changed; left for the lead | Not a finding |
| Ruling 4, `confidence.divergence_note` "unnamed ... throughout this run" | whence-canst-thou-prove-to-us | Not changed; left for the lead | Not a finding |
| Dates to restore | none listed | n/a | Round 1 found no year or span removed |

## Checks of the two changed records

### `desert.quote.three-years-a-servant`

The only change in the diff is the first sentence of `modern_lens_note`. Old: "\"Association\" is the rule's own word." New: "\"Association\" is the word this English text of the rule uses." These are the round 1 reviewer's own suggested words. As the task message says, the round 1 fixer did not apply this and the build thread did afterwards. The record's notes file has no "Round 1 review fixes" section for this record, which fits that account; it is not a finding.

Checked against Schodde's English, line 174: "And they each shall consist of twenty-four associations" and "let them not receive him into the association before he has completed three years". The new sentence now claims only the English word, which is true. No other field still says "the rule's own word": `modern_rendering` and `use_note.means` use "association" as the English text does, and make no claim about the original wording. The rest of the lens ("twenty-four associations. Each is called by a Greek letter"; "The rule gives no reason for the three years") is unchanged from round 1, where it was checked.

`modern_lens_note` names no modern editor in this record. The word "modern" in "A modern reader" stands in `modern_lens_note`, which the brief says is not a finding. Whole record read once: the fields agree with each other and with line 174.

### `desert.quote.twelve-psalms-by-an-angel`

The only change is in the body: "at line 17133" became "at lines 17184-17211". Lines read: 17184 begins "And when each man in proportion to his own"; 17211 reads "their discussion and their service." The quoted `text` runs exactly from the first to the second, with only the editor's endnotes (n. 686 to 689) inside the span in the file, which the record's "no elisions" claim treats as apparatus. The new body numbers now match the `sources` locus ("lines 17184-17211"). No other field changed. Whole record read once: self-consistent.

## Findings

None.

## Unchanged records

`three-renunciations-solomon`, `when-the-cross-of-christ-arose`, `whence-canst-thou-prove-to-us` and `womens-house-across-the-river` have no diff between `e9c840b9` and `2cec904c`. Round 1 passed their changed sentences and found no fault needing a fix outside `divergence_note`. No new point is raised on them.

## For the project lead

Unchanged from round 1: the three `divergence_note` rulings (1, 3, 4) and the `divergence_note` build talk in `twelve-psalms-by-an-angel`, and whether `modern_lens_note` counts as a spoken field ("A modern reader"; "Schodde" in `womens-house-across-the-river`).

## What was searched

- `git diff --name-only e9c840b9 2cec904c -- records/desert` and the full diff for all six records.
- Both changed records read whole at HEAD.
- Notes files for all six records, "Round 1 review fixes" sections.
- `grep` of `desert_full_read_review_round1_part*_2026-12-20.md` for each of the six ids.
- cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 174.
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 17180-17212.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
