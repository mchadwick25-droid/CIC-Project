# hal full-read fix pass: independent review, round 2 (targeted recheck), part 14

Reviewer: independent Opus review, round 2 (targeted recheck)

State judged: `78df7a85`. Fix round: `79918c49..78df7a85`. Base of the pass: `3a71d46a`. Records: 8 quote records (4 changed by the first pass, 4 not). The fix round changed one line in one of them: `use_note.not_for[0]` of hal.quote.ever-let-the-bridegroom-sport-with-you.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Round 1 items

All line numbers are in `cic/texts/npnf206_jerome-principal-works.xml`.

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (locus "lines 22130-22133") | hal.quote.buried-beneath-the-church | Declined, and rightly. The round 1 finding was wrong. | Line 22129 is blank. Line 22130: "One after another they chanted the psalms, now in Greek,". Line 22133: "cave of the Lord, but throughout the remainder of the week. All who". The locus is exact. |
| Finding 2 (not_for[0] ruled out a sexual sense) | hal.quote.ever-let-the-bridegroom-sport-with-you | Yes, applied as worded | Line 6223: "let the Bridegroom sport with you within." with the editor's note "Cf. Gen. xxvi. 8". |
| Finding 3 (locus "lines 6222-6228") | hal.quote.ever-let-the-bridegroom-sport-with-you | Declined, and rightly. The round 1 finding was wrong. | Line 6221 is blank. Line 6222: "25. Ever let the privacy of your chamber guard you; ever". Line 6228: "of love.”", then "Then He will reply:". The Bridegroom's reply itself starts on 6229. The locus is exact. |
| Dates to restore: the two ages ("a man in his forties to a girl in her teens") | hal.quote.ever-let-the-bridegroom-sport-with-you | Not restored. Not a finding. | This is an age figure, not a year or span, and round 1 put it to the project lead. The new words are true without it: "us who are but young girls" (6251) and "I am a girl delicately reared" (6532). |
| Faulty rulings | none | n/a | Round 1 part 14 ruled no sentence faulty. |
| Part 12, "same fault elsewhere" (its finding 2) | hal.quote.dispute-to-learn | No fault here, no change needed | Lines 26168-26170: "not, however, for argument’s sake but to learn the answers to those objections which might, as she saw, be made to my statements." The rendering and `means` agree. |

No year or span was removed from any of the eight records between `3a71d46a` and `78df7a85`.

## The one new sentence

hal.quote.ever-let-the-bridegroom-sport-with-you, `use_note.not_for[0]`: "a claim about what the Latin word behind 'sport' means". It is a true limit. The world has no source record for a Latin text of Ep. 22, and the record now claims nothing about the word's sense either way. It no longer pulls against the lens note ("The erotic charge is real and is scriptural, taken from the Song"). It adds no ranking, universal or link, and no archivist wording. Read whole, the record agrees with itself.

## Loci

I printed all eight locus ranges and matched each record's `text` against its range by script, with the editor's notes left out. All eight quotes stand whole inside their ranges, and no range can lose its first or last line. Each record has one `sources` entry with one license line. No duplicate or malformed entry. No entry was added in this round.

## Matters several records tell

| Matter | Record | Result |
|---|---|---|
| 2. Blaesilla | hal.quote.detestable-monks | Told as the crowd's charge ("whispers such as these were audible in the crowd", 8110-8111). not_for keeps the cause open. Nothing ties her death to Jerome's leaving. Agrees. |
| 4. Marcella | hal.quote.dispute-to-learn | No house, no "Roman clergy". "to learn the answers" matches 26169. Agrees. |
| 5. The sack | hal.quote.city-taken | No "Goths" or "Alaric" in a spoken field; no line denies Jerome's reading of God's sentence. "heard of the sack second-hand" stands on "a dreadful rumour came from the West" (26315). Agrees. |
| 6. Paula | hal.quote.buried-beneath-the-church, hal.quote.eyes-of-faith | Neither tells her debt, gifts or years. Burial "beneath the church and close to the cave of the Lord" (22132-22133). Agrees. |
| 10. The dream | hal.quote.dream-follower-of-cicero | Told as Jerome's own report. No place, no enemies, and no charge voiced as fact. "We have it only from Jerome's own telling" is true: Rufinus repeats it out of Jerome's letter ("he gives an account of a revelation divinely made to him", `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` line 49087). Agrees. |
| 14. Limits in our own words | all eight | No banned archivist phrase in a spoken field. |

The other nine matters are not touched by these records. No hostile teller is voiced. None of these records is a recorded telling.

## Findings

None.

## For the project lead

- Still open from round 1, not raised again as findings: the `divergence_note` generalization in two records, the two ages, and the `retrieve_when` line "what physically survives of this community".
- Round 1 part 14 gave some line numbers one too low (its findings 1 and 3, and some lines in its checks). Its judgments on the words are not affected.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the eight records; each record read whole at `78df7a85` (clean working tree).
- The "Round 1 review fixes" section of all eight notes files; all other round 1 review files searched for the eight ids.
- npnf206 printed with line numbers: 6218-6230, 6248-6272, 6476-6492, 6530-6534, 8104-8122, 17440-17470, 17532-17552, 17590-17640, 21126-21146, 22126-22136, 26158-26190, 26308-26330, 26345-26354. npnf203: 49084-49112.
- Source records for Ep. 22, 39, 77, 108 and 127: each registers its whole letter.
- `FIX_FULL_HAL.md`, "Added for this world" (all 15 matters), and the lines of `WORLD_hal.md` on the dream, Fabiola and leaving Rome.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
