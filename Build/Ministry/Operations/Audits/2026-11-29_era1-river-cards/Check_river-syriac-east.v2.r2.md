# Recheck: river Syriac East, whole-river card (`river-syriac-east`, lane 1, v2), round 2, 2026-11-29

**Counts.** Findings checked: 62 of 62 applied word for word (59 seen in the card by a field-by-field diff against the pre-apply copy; 41, 43 and 44 seen in the apply script, applied before 45 deleted their seven entries). Touched timeline lines reopened: 52 (51 HELD, 1 HELD with a minor reference fix). Touched period fields: 14 (13 HELD, 1 NOT HELD). Touched influential, uncertain and other fields: all HELD but 2. Card now: 19 periods, 105 lines (107 - 3 deleted + 1 inserted), 19 traditions, 8 people, 35 briefSources, 17 modernWorks. Validator: 0 errors (4 warnings, all on other movements). shortDescription: names out grade 9.7, reading ease 73.7, pass. Remaining findings: 4 (blocking 2, minor 2), plus 6 flag-line replacements in `Card_Edits_river-syriac-east.v2.md`.

Checker: independent card checker (Opus); targeted recheck only. Read: `Check_river-syriac-east.v2.md`, `Applied_river-syriac-east.v2.md`, the card, the hand's pre-apply copy and apply script (scratch), and the cited lines in `cic/texts/` for the changed lines. Tools: a field-level diff, `node tools/validate-census.mjs <copy> --atlas cft-website/index.html --skip-quotes` on a census copy carrying the card, `python -m engine.m1.profile_readability` on a plain file of the shortDescription.

---

## 1. Applied word for word

Every old text in findings 1 to 62 is gone from its field and every new text stands in its place, at the path the check gave. Moves: finding 9's new line is `timeline[8].lines[0]`; finding 24's Verapoly line now sits before the 1665 line (`timeline[17].lines[4]`, 1665 at `[5]`). Deletions: `timeline[19]` (finding 28); people `aphrahat`, `michael-the-syrian`, `bar-hebraeus`, `yahballaha-iii`, `aleixo-de-menezes`, `yohannan-hormizd`, `mar-shimun-xxi` (finding 45). Findings 41, 43, 44: the apply script replaced each old text, which it required to occur exactly once, and then removed the entries. Optional notes 63 to 65 were not applied, as is right.

## 2. Touched lines at their cited lines

| Path (now) | Finding | Verdict | At the lines |
|---|---|---|---|
| [0].lines[8] | 1 | HELD | in the Doctrine's voice throughout |
| [1].lines[1], [1].lines[3] | 2, 3 | HELD | W10 1340-1351 "Papa, Bishop of Seleucia about the year 300 ... though not the starting-point" |
| [1].lines[2].note | 53 | HELD | the census `sourcing` wording, attributed |
| [2].lines[0], [1] | 49 | HELD | CHR 49 "Bardesanes", named as the Chronicle's spelling |
| [3].lines[1], [3] | 4, 5 | HELD | Irenaeus 33664-33668; Epiphanius 15997-16002 |
| [5].lines[3].note | 60 | HELD | file named |
| [5].lines[4] | 6 | HELD | APH 28558-28561 and the translator's note "Sc., in the years 337 and 344" |
| [6].lines[3] | 48 | HELD | |
| [7].lines[3] | 7 | HELD | SYN 17712-17727 "Le premier ... Séleucie ... Après lui vient le siège de Beit Laphat ... Ensuite vient le siège de Ni[sibe]" |
| [7].lines[5].reference, [7].lines[6].note | 8, 59 | HELD | W10 6139-6140 "met in the spring of 424" |
| [8].lines[0] (new) | 9 | HELD, minor fix | Barhadbeshabba 20547-20551 "ayant passé à l'assemblée d'Édesse, Cyoré jouit du repos avec tous ses disciples". "The school" and "its teacher" are at 20487 ("Le directeur et l'interprète de l'école était alors Cyoré"), outside the cited lines. Finding R3. |
| [8].lines[2] | 58 | HELD | |
| [9].lines[3] | 9 | HELD | SYN 26548-26550, 26570-26571 |
| [9].lines[4], [9].lines[6] | 10, 62 | HELD | W10 13601-13603; 12662-12665 |
| [10].lines[0].note, [1].note, [2].reference | 32, 50, 11 | HELD | |
| [11].lines[2] | 12 | HELD | Michael 32990-32998 "'Amrou, fils de Sa'd, ... émir des Taiyayê ... 'Amrou écrivit à notre patriarche Jean" |
| [11].lines[4] | 13 | HELD | W10 15321-15332 "they were now a melet ... and contented so to be" |
| [12].lines[0], [1].note | 14, 50 | HELD | Bar Hebraeus vol. 3, 10963-10969 "dominica secunda jejunii ... (inchoato 23 Jun. 852)" |
| [13].lines[1], [2].note | 15 | HELD | |
| [14].lines[1], [2] | 16, 17 | HELD | MIN 1797-1798 "one thousand eight hundred and one of Alexander (a.D. 1490)" |
| [15].lines[0] | 18 | HELD | Assemani III.2 29210-29216 "rejecto Nestorianorum nomine Chaldaeos ... appellandos ... nemo ... audeat haereticos appellare" |
| [15].lines[1] | 19 | HELD | Mansi 32, 63557-63558 "Undecima sessio inchoatur decimanona Decembris 1516" |
| [16].lines[0] | 20 | HELD | BAD 7968-7972 "frequent attempts made by Romish missionaries to induce these two Nestorian patriarchs" |
| [16].lines[1] | 21 | HELD | BAD 8048-8060 "in 1778 a plague ... my uncle, who departed this life on the 29th of April ... So on the 30th of April I embraced"; 8072-8074 "Hormuzd ... changed to Hanna" |
| [17].lines[2] | 22 | HELD | |
| [17].lines[3] | 23 | HELD | Sebastiani 567-570 "D. Francesco Garzia del medesimo Instituto" (the Society of Jesus), 663-666 |
| [17].lines[4] (moved) | 24 | HELD | WH 19221-19227 "After these things came another Carmelite bishop ... much flattering language, and offered bribes"; the history tells it before 19232 (1665), as the card now does |
| [17].lines[7] | 25 | HELD | WH 19247-19250 "two natures and two substances, on which account much dispute arose" |
| [17].lines[9] to [11] | 26 | HELD | |
| [18].lines[0], [1] | 61, 27 | HELD | Maclean and Browne 210-216 "to give them the means of restoring that old Church" |

| Period field | Finding | Verdict |
|---|---|---|
| [2].headline | 49 | HELD |
| [7].headline | 29 | HELD (lines [0], [2], [6]) |
| [8].when "From about 488" | 30 | **NOT HELD** now: the inserted first line is earlier than 488, and its own note says it comes before the closing at Edessa. Finding R1. |
| [9].when, [9].headline | 31 | HELD (522 at CHR 221; 612 at W10 13601) |
| [10].when | 32 | HELD |
| [12].when | 14 | HELD |
| [13].headline | 33 | HELD (Budge 2817-2826 two monks from China; [13].lines[0]) |
| [14].headline | 34 | HELD |
| [18].when "Before 1892 to 1915" | 35 | HELD (the 1892 book; 1915 at W29 9752-9795) |

Influential, uncertain and the rest: findings 36 to 40, 42, 46, 47, 50 to 57 all HELD as applied. Two lines the changes left out of step: R2, R4.

## 3. What the changes broke

- Empty period: none. All 19 periods have lines.
- Dangling reference: none. "(next line)" in [16].lines[1].note still points to Wigram's 1778 line. The moved Verapoly line's note ("after 1665") names a year, not a line, and reads right before the 1665 line. No line opens on "He", "They" or "The same history" any longer.
- Period headlines: all still true of their lines, P8's included (the new first line leads into the school's closing).
- A line the changes now contradict: P8's `when` (R1). `influential.traditions[8]` (Maronites, 1445 to 1516) still cites Mansi without the session's date lines that finding 19 added to the timeline (R4).
- shortDescription: names out grade 9.7, inside 8 to 10; reading ease 73.7.
- Counts: 105 lines in 19 periods; 8 people; briefSources 34 - 6 + 7 = 35. Validator 0 errors.

## 4. Census-only years

- 1653: gone from the line's `when` ("date unknown") and from `traditions[13].years` ("from 1599"). It appears only in the line's note, attributed to the tree's link. HELD.
- 1886: gone from the period and from `traditions[16].years`. It appears only in [18].lines[0].note, as the tree's entry's date. HELD.
- 1915 to today: the period is deleted. `uncertain[12]`, `legacy[2]` and `[3]`, `datesNote` and `traditions[17]` say the tree's entries carry the river to today. HELD.
- The same fault remains in one field the check did not name: `traditions[18].years` "1912 to today". Finding 28 found 1912 held by no source (Malankara entry, unopened court records). The `why` attributes it ("The tree's entry says"), but the `years` field gives it bare. Finding R2.

---

## Remaining findings

**R1. `timeline[8].when`. Bar 4. Blocking.** Old: "From about 488". New: "Date unknown, then from about 488".

**R2. `influential.traditions[18].years` (the-malankara-churches-orthodox-and-jacobite). Bar 4. Blocking.** Old: "1912 to today". New: "the tree's entry gives 1912 to today".

**R3. `timeline[8].lines[0].reference`. Bar 27. Minor.** Old: "lines 20547-20551". New: "lines 20487, 20547-20551".

**R4. `influential.traditions[8].reference` (maronite-christianity-era-6). Bar 27. Minor.** Old: "Mansi 32, lines 63569-63571 and 63581-63582". New: "Mansi 32, lines 63557-63558, 63569-63571 and 63581-63582".

## Flag lines in `Card_Edits_river-syriac-east.v2.md` (not the card)

The writer's flags still say these years are unheld. Replace each whole line.

**F1. Line 394.** Old: the line beginning "- Year 1653 for the oath at Mattancherry." New: "- Year 1653 for the oath of the hill country. Sebastiani, lines 567-570 and 663-666, gives the oath and the Jesuit prelate Francesco Garzia but no year, and the year is nowhere in the Sebastiani file's text (only in the Library's content note). The census edge `st-thomas-christians-under-portuguese-pressure-d--the-society-of-jesus` is Documented and gives 1653, but cites only lines 663-666. The card line now reads \"date unknown\", and its note names the tree's link as the source of 1653."

**F2. Line 395.** Old: "- Year 1516 for the Maronite obedience at the Fifth Lateran Council. Mansi lines 63569-63582 carry no year; the card says so." New: "- Year 1516 for the Maronite obedience at the Fifth Lateran Council: held, so not a flag. The acts date the session at which the mandate is read to 19 December 1516 (Mansi 32, lines 63557-63558: \"Undecima sessio inchoatur decimanona Decembris 1516\"), and the card line cites those lines."

**F3. Line 396.** Old: the line beginning "- Year 1886 for the start of the Archbishop of Canterbury's mission." New: "- Year 1886 for the start of the Archbishop of Canterbury's mission. Maclean and Browne's preface (lines 205-216) gives no year; the census entry `church-of-the-east-chaldean-consolidation` says 1886, and no held line gives it (the years 1886-91 are only in the Library's content note on the book). The card's period now reads \"Before 1892 to 1915\", the tradition's years \"before 1892 to 1896\", and the line's note says the tree's entry dates the mission from 1886."

**F4. Line 397.** Old: the line beginning "- Year 1778 for the Hormizd line." New: "- Year 1778 for Hormizd's turn to Rome: held, so not a flag. Badger, lines 8048-8050: \"when in 1778 a plague broke out in the village of Alkosh, and many persons died, among whom was my uncle, who departed this life on the 29th of April\"; line 8059: \"So on the 30th of April I embraced\". The census `church-of-the-east-three-patriarchates` `why` (the patriarch of the plain died of plague, and the next day his nephew Hormizd turned to Rome) is held, except that these lines call him \"my uncle\" without saying patriarch. Wigram 1929, line 7498, dates the Elia line's final submission to the same year. The card line now reads \"30 April 1778\" and cites lines 8048-8060 and 8072-8074."

**F5. Line 452.** Old: "The lines for 1933 to 1995 rest on the tree's entries." New: "The card has no lines after 1915; the tree's entries alone carry the river from 1915 to today."

**F6. Line 453.** Old: "- A held line for the year 1653, 1516 and 1886 (see Flags, section 2), and for 1778 on Hormizd's own page." New: "- A held line for the years 1653 and 1886 (see Flags, section 2). The years 1516 and 1778 are held (Mansi 32, lines 63557-63558; Badger, lines 8048-8059)."

The same file's field tables still show the pre-check text in places (for instance the headings at lines 160, 174, 198, 276 and 288, and rows 243, 252, 265, 319 and 322). The card is the record. Bring those tables in line with it when the file is next touched.

---

## Verdict

**FIX.** All 62 changes are in, word for word, and they hold at their lines. Two blocking faults are left, both on years: P8's span now opens later than its first line (R1), and the Malankara tradition gives census-only years bare (R2). Two references are short (R3, R4). Each has its exact change, and none needs new research.
