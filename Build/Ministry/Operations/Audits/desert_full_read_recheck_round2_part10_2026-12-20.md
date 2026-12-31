# Desert full-read fix pass: independent review, round 2 (targeted recheck), part 10

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`, round 1 state `e9c840b9`, base `d958f510`. Read-only review. Records: desert.story.kellia-day, desert.story.moses-leaking-jug, desert.story.pachomius-founding, desert.story.sarah-answer, desert.story.sarapion-anthropomorphite, desert.story.virgin-who-hid-athanasius. The fix round touched all six. Two of them (moses-leaking-jug, sarah-answer) were unchanged by the first pass, so I checked their whole change against `d958f510`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 9 round 1 findings, 4 faulty rulings, 5 cross-set items, 0 dates checked)

## Table of round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-F1 (blocking) | kellia-day | `text` vigil and shared meal on Institutes III.8, III.12 | yes | Cassian Institutes III.1 (npnf211 line 17781, "Palestine and Mesopotamia"), III.2 (lines 17794-17816, "on Saturday and Sunday, when they meet together at the third hour for the purpose of Holy Communion"); Sozomen VI.31 (npnf202 lines 39703, 39710-39711); Budge vol. 2 sec. 85 (line 226), sec. 103 (line 262), sec. 499 (line 1072). The vigil is gone; III.8 and III.12 are gone from the locus; Sozomen entry added. See finding 1 on the sec. 103 locus. |
| R1-F2 (blocking) | sarah-answer | archivist wording in `absent_detail` and `telling` | yes | Budge vol. 2 Sarah sayings, lines 604, 620, 926, 1210, 1524, 2438. "sayings we keep", "evidence", "came down", "kept under her name" are gone from every spoken field and from `not_for`. |
| R1-F3 | pachomius-founding | add the 3000 figure to `divergence_note` | declined (field left for the lead by rule) | Not a finding (brief rule 8). |
| R1-F4 | sarapion-anthropomorphite | `absent_detail` places the expulsion at Scete | yes | Socrates VI.7 (npnf202 about lines 17615-17693): the brothers known for "the extent of their erudition"; Theophilus went "to Nitria where the monasteries are ... and armed the monks against Dioscorus and his brethren; who ... made their escape with great difficulty." |
| R1-F5 | virgin-who-hid-athanasius | Syriac emperor name | yes | Budge vol. 1 line 1119: "in the days of the Emperor Constantine the Less (i.e., Constantius)" and "until the death of Constantine"; Clarke line 591, "when Constantius was Emperor". |
| R1-F6 | virgin-who-hid-athanasius | "the assumptions are the evidence" | yes | Now "those things tell us the most". |
| R1-F7 | virgin-who-hid-athanasius | `divergence_note` Sozomen note | declined (field left for the lead by rule) | Not a finding. |
| R1-F8 | moses-leaking-jug | non-matching quotes in `telling` | yes | Budge vol. 2 sec. 542 (line 1160). All three made indirect; each is true to the passage. |
| R1-F9 | sarah-answer | ground for "manly" and "womanly" | yes | Palladius ch. XLI, Clarke line 475 (474 is the heading): "certain women with manly qualities ... lest any should pretend that women are too feeble to practise virtue perfectly". Entry added with license. |
| Ruling | kellia-day | `modern_contrast` record talk | yes | Cassian Institutes X.24 (lines 24215-24245). New wording true. |
| Ruling (same fault, applied by fixer) | pachomius-founding | `modern_contrast` record talk | yes | Palladius ch. XXXII (Clarke line 403): "I gave this rule so as to make sure in advance that even the little ones keep the rule"; "I have legislated for as many as have not a discerning mind". |
| Ruling (same fault, applied by fixer) | sarapion-anthropomorphite | `modern_contrast` "This world's own record" | yes | Now "Our telling". |
| Ruling (same fault, applied by fixer) | sarah-answer | `modern_contrast` record talk and record id | yes | Budge sec. 525 (line 2438); Palladius XLI (line 475). |
| Part 11 item | sarah-answer | "genuinely thin", "we keep" | yes | Same as R1-F2. |
| Part 4 item | kellia-day | held "attached place of prayer" (kellia-excavations) | still held; no spoken sentence rests on the excavations | Lead's question; not a finding. |
| Part 4 item | pachomius-founding | nine and two houses | still held | Consistent with the world shape. |
| Part 12 item | pachomius-founding | Mark-at-Alexandria origin | no origin line in the record | Checked whole record; nothing to fix. |
| Part 9 item | pachomius-founding | inside-versus-outside contrast | not present | Checked whole record; nothing to fix. |
| Dates | all six | none listed under "Dates to restore" for part 10 | n/a | Diff `d958f510..2cec904c`: "346" stands in pachomius-founding `text`; "399" and "the following year" stand in sarapion-anthropomorphite; no year left any spoken field in this round. |

## Findings

### 1. NON-BLOCKING. desert.story.kellia-day, `sources` (apophthegmata entry, line 17)

Record words (locus): "sec. 103 (vendored line 262) - a brother in the Cells fled to his cell so as to eat nothing in the church when the brethren were assembled."

Passage: anan-isho_paradise-v2-sayings_budge1907.txt, line 262: "I knew a brother in the Cells who used to fast the whole of the Great Sabbath, and when the brethren were assembled in the evening he used to flee to his cell in order that he might eat nothing in the church".

Why: the locus is offered for the weekly meal of `text` ("Each week, on Saturday and Sunday ... We gathered for Communion and ate a meal together."). But sec. 103 tells of the Great Sabbath, a feast of the year, not a weekly Saturday. The locus drops those words, so it reads as weekly. The `text` sentence itself is sound: sec. 85 (line 226) has "a congregation on the Sabbath, or on Sunday" with cups of wine, and sec. 499 (line 1072) has "when the old men were eating in the church". Cassian III.2 gives the Saturday and Sunday Communion among the Egyptians. Nothing spoken is wrong; only the locus misdescribes its passage.

Minimal fix (locus): "sec. 103 (vendored line 262) - on the evening of the Great Sabbath, the brethren in the Cells ate in the church, and one brother fled to his cell to eat nothing; sec. 499 (vendored line 1072) - the old men eating in the church."

## Checked and found sound (new or changed sentences)

- kellia-day `text`: "Each week, on Saturday and Sunday, we left the cell and went to the church for the synaxis. We gathered for Communion and ate a meal together." Cassian III.2 (Egyptians, Communion on Saturday and Sunday); Sozomen VI.31 at Cellia, "They assemble together on the first and last days of each week" (line 39710-39711); Budge sec. 85 and sec. 499 for eating together in the church. Fair synthesis. The vigil, which had no Egyptian ground, is gone.
- kellia-day new Sozomen locus: lines 39702-39711 hold "another place called Cellia" (39703) and the assembly (39710-39711); "can neither see nor hear each other" supports "far apart". Source record is kind vendored. License line right.
- kellia-day `modern_contrast`: "We held the same rhythm of Psalms, work, and the cell as a way of being formed, not a way to get more done. The work was a discipline as much as a living." True to Institutes X.24 (Paul burned his work to purify his heart) and III.2. No record id or record talk left.
- moses-leaking-jug `telling`: "sent the priest of the church to tell him that all the people were waiting for him" (line 1160, "Come, for all the people are expecting thee"); "asked what it meant" ("What meaneth this, O father?"); "the sand was his sins, running down behind him where he could not see them" ("my sins which are running down behind me and I cannot see them"). True. Body removed; the notes keep it verbatim.
- pachomius-founding `modern_contrast`: "The rule was pitched so that even the weak could keep it" and "A way of life that asked so much of one hermit had to work for many" rest on XXXII.7 ("even the little ones keep the rule"; "legislated for as many as have not a discerning mind"). "told in Palladius's own frame, as a holy story" is fair. The "real problem we faced" frame carries over from the base wording; the angel's own reason for the rule supports it.
- sarah-answer `telling` and `absent_detail`: "We tell a few of her sayings"; "We tell only a few sayings of Amma Sarah, and this is one of them. She speaks it to her brethren, with no visit or challenge around it." Six sayings of Mother Sarah in Budge vol. 2 (lines 604, 620, 926, 1210, 1524, 2438); sec. 525 has no occasion. Limit said in the community's words. `modern_contrast` new sentences true to sec. 525 and Palladius XLI. `not_for` "Presenting it as one of a large body of women's sayings" sound. New Palladius entry: right file, line 475 verbatim, license right, no duplicate.
- sarapion-anthropomorphite `absent_detail`: all five sentences true. Cassian tells Sarapion only in Conference X.3-4; X is on prayer; Socrates VI.7 places the attack at Nitria. `modern_contrast` "Our telling" sound.
- virgin-who-hid-athanasius `absent_detail`: "Our Syriac telling and the Greek telling of the same book do not agree on how long she hid him" (line 1119 "thirty years"; Clarke line 591 "six years"). True, and now in step with the record's guard. `not_for` "Treating either telling's number of years as settled" sound. `modern_contrast` change sound.
- License lines added in this round (apophthegmata entries in kellia-day, moses-leaking-jug, sarah-answer; Cassian Institutes in kellia-day) attach to vendored public-domain sources. The kellia-excavations entry has no license line, as at the base. No duplicate or malformed entry in any of the six.
- No "modern", scholar's name or late year in any emic spoken field outside `modern_contrast`. No new quotation of 8 or more words. No new citation of an unvendored-kind source.

## Whole-record reads

All six read whole at HEAD. Each is consistent with itself after the fixes. kellia-day now tells the weekly gathering without a vigil; desert.term.synaxis (not in my set) still tells "vigil, worship, and a shared meal", as round 1 flagged for the build thread. pachomius-founding gives Palladius's numbers as his rough count, not bare, and keeps no brother John and no nine and two houses. virgin-who-hid-athanasius voices no count of years in a spoken field; the years stand only in unvoiced `divergence_note` and `narrative_tier_justification`, left for the lead. sarah-answer and moses-leaking-jug keep "surviving" only in unvoiced `divergence_note`, left for the lead.

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for all six records; all six read whole at HEAD; the six notes files, "Round 1 review fixes"; grep of every round 1 part file for the six ids (parts 4, 9, 11, 12 name them).
- Budge vol. 2 sayings: lines 226, 262, 604, 620, 926, 1072, 1160, 1210, 1524, 2438; grep for "in the church", "table", "agape", "Great Sabbath", "Sarah".
- Budge vol. 1 Palladius (Syriac): line 1119.
- Palladius, Clarke: lines 223-227, 397-405, 474-475, 591.
- Cassian, npnf211: Institutes III.2 (lines 17794-17816).
- Socrates and Sozomen, npnf202: Socrates VI.7 (lines 17563-17700); Sozomen VI.31 (lines 39698-39716).
- Source records: `kind` of sozomen-historia-ecclesiastica, palladius-lausiac-history, socrates-historia-ecclesiastica (all vendored); kellia-day sources at `d958f510`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
