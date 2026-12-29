# alx full-read fix pass: review round 2, part 10 (targeted recheck of story records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Records: alx.story.didymus-meeting, alx.story.gregory-formation, alx.story.leonides-martyrdom, alx.story.origen-daring-deed, alx.story.plague-nursing. Also checked: the one "same fault elsewhere" item round 1 raised for alx.quote.gregory-spark.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 | didymus-meeting, `reading_card.reads_differently_today` | yes | Socrates HE IV.25, npnf202 lines 13814-13816; card now matches `text`, `telling`, `modern_contrast` |
| Finding 2 | gregory-formation, `text` and `telling` | yes | Address V, anf06 lines 2815-2817, 2845-2847 ("journeying to these parts"; "The then governor of Palestine ... carried him off here") |
| Finding 3 | gregory-formation, Nautin caveat | left for lead | not re-raised |
| Finding 4 | leonides-martyrdom, `narrative_tier_justification` | yes | Eusebius VI.2.1, npnf201 lines 32516-32517: "gathering them from certain letters, and from the statement of persons still living who were acquainted with him" |
| Finding 5 | origen-daring-deed, `telling` (sentence order) | yes | Eusebius VI.8.1, npnf201 lines 33197-33201 |
| Finding 6 | origen-daring-deed, `text` (both aims) | yes, other words | same lines: "in order to fulfill the Saviour's word, and at the same time to take away from the unbelievers all opportunity for scandal" |
| Finding 7 | daring-deed and gregory, stale `reading_card.sources.open` | yes (both) | both now cite only their own `absent_detail` |
| Finding 8 | plague-nursing, `reading_card.open` | yes | VII.22.7-10, npnf201 lines 41084-41127; VII.21.9, lines 41004-41010 |
| Finding 9 | plague-nursing, `sources[1]` locus to anf06; drop quotation marks in `sources[0]` | yes; see finding 1 below on line numbers | anf06 line 11489 "treated them for their healing in Christ"; line 11521 "appeared to come in nothing beneath martyrdom itself"; npnf201 line 41110 "seemed to lack nothing of martyrdom" |
| Ruling 7 | leonides, "Origen's own letters" | yes | as finding 4 |
| Ruling 10 | daring-deed, "from Alexandrian church memory" | yes | VI.8, npnf201 lines 33135-33240 name no informant |
| Ruling 11 | plague, instruction in `absent_detail` | yes | npnf201 lines 41120-41121 "But with the heathen everything was quite otherwise"; `use_note.not_for` keeps the guard |
| Same fault elsewhere | alx.quote.gregory-spark, `reading_card.setting` "from Pontus" | yes, other words | De viris 65, npnf203 lines 40776-40778 ("bishop of Neocæsarea in Pontus, while yet a very young man ... went from Cappadocia to Berytus"); Eusebius VI.30, npnf201 lines 36681-36684 ("although they were still young, both of them were honored with a bishopric in the churches of Pontus"); new locus lines all exist, c. 238 at anf06 lines 2296-2297 |
| Dates to restore | none listed | n/a | the fix round removed "McGiffert dates it before Easter 263" from plague `reading_card.open` to meet the card ceiling; `historians_conclude` still reads "The editor dates it just before Easter of 263" (npnf201 lines 41028-41029: "shortly before Easter of the year 263"), and `text` and `telling` keep "By about the Easter of 263". No date lost; no date in this set contradicts another. |

## Findings

1. NON-BLOCKING. alx.story.plague-nursing, `sources[0].locus`: "reaching the bodies of the saints taken up in open hands at lines 41111-41112 (§9)". The words sit one line lower. npnf201 line 41112: "<p id="iii.xii.xxiii-p17">9. And they took the bodies of"; line 41113: "the saints in their open hands and in their bosoms, and closed their". Line 41111 is blank. (Round 1 gave "line 41111"; the fixer copied it.) The wording is now right and unquoted. Fix: change "lines 41111-41112" to "lines 41112-41113".

## Self-consistency after the fixes

- didymus-meeting: every field now gives the hearing claim to later tellers. Consistent.
- gregory-formation: `text` and `telling` both say Gregory tells of a journey to Palestine and later tellers name Caesarea. `absent_detail` and the card still say "at Caesarea" as plain setting; round 1 passed those, they are true (Address heading, anf06 lines 2294-2297, and De viris 65), and this round did not touch them.
- leonides-martyrdom: `narrative_tier_justification`, `telling` and `whose_view` now agree on letters and people who knew Origen.
- origen-daring-deed: `text`, `telling` and `reading_card.source_says` all give the scandal aim; `text` and `telling` give both aims. Consistent.
- plague-nursing: `absent_detail`, card `open` and `use_note.not_for` agree on no names, no count and no disease named. The card stays within its limit per the fixer's tool check; I did not rerun it.
- No new sentence names a modern scholar or uses "modern" in an emic spoken field. No `sources` entry is duplicated or malformed; each has `source_id`, `locus`, `license`.

## What was searched

- Round 1 review file (part 10); `git diff ef6f6dd8 310dbeba` for the five story records and alx.quote.gregory-spark; each record read whole at HEAD; the "Round 1 review fixes" section of each notes file in `records_full_read_2026-12-20/alx/`.
- anf06 Address heading and V (lines 2288-2298, 2803-2850); anf06 Dionysius plague letter (lines 11480-11525, grep for "healing in Christ", "nothing beneath martyrdom", "Circa").
- npnf201 VI.2.1 (lines 32512-32519); VI.8.1 (lines 33190-33204); VI.30 (lines 36566-36571, 36678-36685); VII.22 editor's note and §8-10 (lines 41020-41036, 41100-41122; grep for "lack nothing of martyrdom", "And they took the bodies", "deserted those who began", "dearest").
- npnf203 De viris 65 (lines 40774-40779).
- The gregory-spark `use_note.not_for` change came from another reviewer's round (part 13) and touches the authorship matter left for the lead; not reviewed here.
- Not run: any gate or engine command.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
