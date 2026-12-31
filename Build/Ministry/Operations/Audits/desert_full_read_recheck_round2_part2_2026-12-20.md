# Desert full-read fix pass: targeted recheck, round 2, part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`. Read-only review; this file is the only file written.

VERDICT: PASS (0 blocking, 0 non-blocking; 3 blocking and 4 non-blocking round 1 findings all fixed; 0 dates to restore)

## Scope

Records (assignment `desert_D2.txt`): desert.dw.marriage-ending, desert.dw.melitian-power, desert.dw.never-settled, desert.dw.only-true-religion, desert.dw.someone-like-me, desert.dw.strangest, desert.dw.the-heart-and-the-spirit, desert.dw.writings.

The fix round changed five of them (`git diff --name-only e9c840b9 2cec904c -- records/desert`): marriage-ending, melitian-power, never-settled, the-heart-and-the-spirit, writings. It did not touch only-true-religion, someone-like-me or strangest. None of the eight is on the brief's list of records first left unchanged and then changed.

Other reviewers' items on these records (grep of all round 1 review files): part 11 (lines 95, 97, 102, 133) checked marriage-ending, someone-like-me and writings and found no fault; part 12 (line 106) pointed at writings for "no desert text treats hard passages"; part 1 (line 84) noted the Praktikos license slip in writings and the-heart-and-the-spirit; part 7 (line 123) only notes that writings' locus names Poemen. I checked each below.

## Table of round 1 findings, rulings and dates

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 (B) | never-settled | `text` "in his Rule he calls them his children"; locus line 250 | yes | `pachomius_rules-ethiopic_schodde1885.txt` line 166 (PART I), 170, 208 (PART III), header 34-50; Palladius line 399 |
| 2 (B) | writings | `tensions[0]` contrast with Origen | yes | `palladius_lausiac-history_clarke1918.txt` line 251 |
| 3 (B) | the-heart-and-the-spirit | license moved to Praktikos entry | yes | source records evagrius-praktikos and macarian-homilies, `rights_status` |
| 4 (NB) | marriage-ending | `text` and `positions[2]` "sent him" | yes | Palladius line 357 (XXII.9-10) |
| 5 (NB) | melitian-power | license moved to Bell entry | yes | source records athanasius-vita-antonii and bell-jews-christians-egypt, `rights_status` |
| 6 (NB) | never-settled | `text` "the two were joined in Egypt" | yes | npnf211 Institutes II.3, lines 17082-17086 |
| 7 (NB) | writings | `text` over-shrink; add Isaac, Conference X.10 | yes (text; positions[2] left, still true) | npnf211 lines 36317-36360, 36384 |
| Ruling | the-heart-and-the-spirit | "We cannot say where they were written." FAIR | n/a (no change, none needed) | diff shows no spoken change |
| Part 1 l.84 | writings | Praktikos entry without license | yes, `license: cc-by-4.0` added | evagrius-praktikos `rights_status`; brief LICENSE LINES |
| Part 11/12 pointers | writings, marriage-ending, someone-like-me | "nothing more", "no desert text treats hard passages", doubt limit | not present; no change needed | record text read whole |
| Dates | all eight | none listed to restore | n/a | `git diff --stat d958f510 2cec904c`; every `use_note.years` unchanged |

## Detail of each check

1. desert.dw.never-settled, `text`. Old: "He loved his brothers, and in his Rule he calls them his children." New: "He loved men, and he loved his brothers." Passage: Schodde, line 170, inside PART I (heading at line 166; PART II at 186; PART III at 208): "And this man was a great lover of men and a lover of brethren." The header (lines 47-50) says "Part I may be attributed to the Pachomian foundation". Palladius XXXII.1 (line 399) agrees. The locus now reads "Part I: a great lover of men and a lover of brethren (line 170)". Line 250 is no longer cited. Fixed in both fields where the fault stood.

2. desert.dw.writings, `tensions[0]`. New: "Much of our use of Scripture was plain and practical. Yet some of us, like Ammonius, learned passages of Origen's writings by heart. For us it was a matter of how to live, not simply an absence of learning". Passage: Palladius XI.4, line 251: "Having learned by heart the Old and New Testaments and (passages) in the writings of the famous authors Origen, Didymus, Pierius and Stephen". "passages of Origen's writings" matches the bracketed "(passages)". "Much" instead of the reviewer's "Most" adds no frequency claim. The contrast link against Origen is gone. The tension now fits the record's own `text` ("some of our elders taught its deeper senses"). The Palladius locus gained the XI.4 clause. The origen-commentary-matthew entry was removed; its source record says `kind: vendored`, so this is not a removal of an unvendored-kind entry. Fixed.

3. desert.dw.the-heart-and-the-spirit, `sources`. `license: public-domain` now stands under desert.source.macarian-homilies (its `rights_status`: "public-domain - published 1921"). The desert.source.evagrius-praktikos entry carries `license: cc-by-4.0`, which its `rights_status` gives ("carried here under the Guide to Evagrius Ponticus's own CC BY 4.0 licence") and the brief's LICENSE LINES prescribe. No entry is duplicated or missing `source_id` or `locus`. Fixed.

4. desert.dw.marriage-ending. `text`: "In time Antony himself brought him a man with a demon, and said it was beyond his own power." `positions[2]`: "was later brought a case Antony said was beyond his own power". Passage: Palladius line 357: "This is not my work, for I have not yet been counted worthy of power over this order of high rank, but this is Paul's business." So Antony went off and led them to Paul". "Brought" matches "led them to Paul". The new locus ("Antony leads a demoniac to Paul himself, saying he has not yet been counted worthy of power over it") is true to the same lines. Fixed in every field.

5. desert.dw.melitian-power, `sources`. `license: public-domain` is back under the Vita entry (`rights_status: public-domain`). The Bell entry has no license line, as the notes intended; an entry with only `source_id` and `locus` is not malformed under the brief. The nepheros-archive entry is unchanged under the waiver. No spoken field changed. Fixed.

6. desert.dw.never-settled, `text`. New: "One of our tellers says that in Egypt no one was set over the brothers until he had first learned by obedience." Passage: Institutes II.3, npnf211 lines 17082-17086: "no one is chosen to be set over a congregation of brethren before that he who is to be placed in authority has learnt by obedience what he ought to enjoin". The added link "the two were joined" is gone. Fixed, as worded.

7. desert.dw.writings, `text`. New: "Abbot Isaac, as Cassian tells it, gave us one verse to say against every assault: O God, make speed to save me." Passage: npnf211, chapter head "Chapter X. Of the method of continual prayer." (line 36317); line 36343: "O God, make speed to save me: O Lord, make haste to help me"; lines 36352-36353: "can be fitly and satisfactorily adapted to every condition, and all assaults". The quoted span "O God, make speed to save me" (7 words) matches exactly and is under the 8-word bar. Cassian is an ancient teller, not a modern editor, so naming him in the emic voice is allowed. "gave us" is fair: line 36336-36337 says this is the formula "which every monk in his progress towards continual recollection of God, is accustomed to ponder", though line 36341-36342 also says it is "only divulged by us to a very few". The record does not claim every monk used it. The new locus ("Conference X.10 (Abbot Isaac) ... lines 36317-36404") is right in division and lines. `positions[2]` speaks only of Evagrius and stays true. Fixed.

## New or changed sentences in this round

Every new or changed sentence is listed above (items 1, 2, 4, 6, 7) and checked against its passage. No new ranking, universal, causal or contrast link, or staged scheme. No archivist wording ("survives", "came down", "our record", "evidence") in any spoken field. No "modern", modern scholar or late year in a spoken field. No new `sources` entry cites an unvendored-kind source record. No new quoted span of 8 or more words.

## Whole-record reads after the fixes

- desert.dw.never-settled: `text`, `positions` and `use_note.means` ("Pachomius remembered partly as a personal father") agree. The record says "the Rule", not "his Rule", for the Part II lines 196-204, so the header's caution on Part II is kept.
- desert.dw.writings: `text`, `positions`, `tensions` and `not_for` ("the monks as anti-learning, when applied reading is presented as a choice") now agree. Evagrius stays "One of our teachers", as in the-heart-and-the-spirit ("our teacher Evagrius").
- desert.dw.marriage-ending: `text`, `positions[2]` and the locus now tell XXII.10 the same way.
- desert.dw.melitian-power and desert.dw.the-heart-and-the-spirit: only front matter changed; the spoken fields read as at round 1.

## Findings

None.

## What was searched

- `git diff e9c840b9 2cec904c` for the five changed records; `git diff --stat d958f510 2cec904c` for the three unchanged ones; `git diff --name-only e9c840b9 2cec904c -- records/desert`.
- All eight records read whole at HEAD.
- Notes files, "Round 1 review fixes" sections, for the five changed records in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- Grep of all round 1 review files for each of the eight ids.
- Palladius (`palladius_lausiac-history_clarke1918.txt`): lines 251, 357.
- Ethiopic Rules (`pachomius_rules-ethiopic_schodde1885.txt`): header 34-52, PART headings (166, 186, 208), line 170.
- Cassian (`npnf211_sulpitius-severus-vincent-lerins-cassian.xml`): 36310-36360; every line with "make speed to save me" (36343-36436); "assault" in 36300-36420.
- Source records' `kind` and `rights_status`: macarian-homilies, origen-commentary-matthew, athanasius-vita-antonii, evagrius-praktikos.
- The eight records for "most", "nine houses", "housemaster", "systematic", "Kellia", "scheme", "martyr", "survive", "came down", "our record". Only strangest's martyr line (Antony alone, Vita 47, per OG-51) and a `not_for` "most monks" (a guard, not a claim) turned up.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
