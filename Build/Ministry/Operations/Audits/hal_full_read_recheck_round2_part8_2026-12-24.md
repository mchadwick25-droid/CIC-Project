# hal full-read fix pass: independent review, round 2, part 8

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`. Round 1 state
`79918c49`, base `3a71d46a`. Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a
file is named. They were printed with `awk NR`, `sed -n` and a Python line split.

VERDICT: PASS (0 blocking, 0 non-blocking)

The fix round changed three of my eight records: `hal.force.transmission-ongoing`,
`hal.figure.augustine` and `hal.figure.jerome` (listed as unchanged by the first pass; changed now).
Blaesilla, damasus, eustochium, fabiola and marcella are the same as at `79918c49`.

## Round 1 findings, faulty rulings and dates

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), locus range 26177-26188 | hal.figure.marcella | Declined, and the decline is right. No fault stood. | 26177 "Consequently after my departure from Rome, in case of a dispute arising"; 26187 "whom (including sometimes priests) questioned her concerning obscure"; 26188 "and doubtful points."; sec. 8 starts on 26190. The round 1 numbers were one line off. |
| Finding 2, "Jerome called this" | hal.force.transmission-ongoing | Yes, as worded | 47370-47374 "And so I issue my customary admonition by way of preface both to you ... and to those persons who desire to have copies" |
| Finding 3, locus gloss "kept to the end" | hal.figure.augustine | Yes, as worded. The optional bridge_line sentence was not added, which the brief allows. | npnf101 lines 35730-35751 "my only reason for objecting to the public reading of your translation from the Hebrew in our churches"; "I would prefer to call it 'gourd'" |
| Finding 4, locus range 17539-17544 | hal.figure.fabiola | Declined, and the decline is right. | 17539 holds "and sold all that she could lay hands on"; 17540 "of her property"; 17542 "first person to found a hospital" |
| Finding 5, "never on a bishop's seat" with no word of his priest's charge | hal.figure.jerome | Yes, as worded | npnf211 lines 2889-2891 "The presbyter Jerome ... rules the church of this place; for it is a parish of the bishop who has possession of"; the place is Bethlehem, line 2886 |
| Part 4 item, "nearly every translated book" | hal.force.transmission-ongoing, manifestations[0] | Yes | Proverbs preface 47141-47148 argues for the new version; one preface covers three books (47111), so "nearly every" is rightly gone |
| Rulings on `dates`, `floruit`, the marcella-letters and Ep. 112 loci | all | Left for the lead or the build thread by rule | not a finding |
| Dates to restore | none listed | Nothing to do. `git diff 3a71d46a 78df7a85` shows blaesilla keeps 385 and damasus keeps December 384. No other year left a spoken field. | the diff |

## New or changed sentences

- transmission-ongoing, description s3, "Jerome spoke of giving his customary word of warning by way of
  preface." True. It is no longer tied to "defended it".
- transmission-ongoing, manifestations[0], "the prefaces set before the books he translated, which
  argued for the work as they handed it on". True and fair. No count or universal is claimed.
- jerome, bridge_line, "A visitor said that as a priest he ruled the church at Bethlehem." True. The
  visitor is Postumianus in Sulpitius, Dialogue I.8 (div ii.iv.i.viii, registered). It is told as the
  visitor's word. "Never on a bishop's seat" now stands with it, as matter 6 asks.
- jerome, sulpitius-dialogues locus: file and lines 2889-2891 hold the cited words. No new entry.
- augustine, locus gloss "still kept in this letter": true of Letter LXXXII, sec. 35.

All three records read whole: each agrees with itself. The jerome body was cut and is saved in its notes
file. YAML loads for all eight. No source is entered twice in a record, every entry has a locus, and
every license is the value the other hal entries for that source carry.

## Matters several records tell (spoken fields, all eight records)

- 1, leaving Rome: blaesilla "Jerome left Rome in 385" and damasus "favor" fit Ep. 45 secs. 3 and 6
  (8636-8641, 8695-8696) and Apology III.22 (npnf203, 55429-55434, "choosing my own time"). No "driven
  out", "protection" or "secretary" is spoken.
- 2, Blaesilla: the crowd's anger is told as the crowd's (8109-8117). Fasting is not stated as the cause.
  Her death is not tied to his going.
- 3, the attack: no spoken field touches it. Eustochium's body and a locus do (see below).
- 4, Marcella: "after he left, people in Rome, priests sometimes among them" fits 26177-26188. "Her
  household was already a circle when Jerome came to Rome" is a fair joining of sec. 5 (26096-26110: her
  example was followed by Sophronia and others, Paula was her friend, Eustochium was trained in her
  cell). No house is named as the place of study. No "Aventine" is spoken.
- 6, Paula, Jerome and Bethlehem: the jerome sentence is now right. Eustochium's bridge_line names no years.
- 7, "Nearly everything we can tell you of the circle comes from his hand" makes no claim about the men.
- 8, Augustine: "would not give way on the old Greek text" is true of sec. 35. It does not say that he
  denied the worth of the Hebrew work, which he grants in sec. 34 (npnf101, 35700-35702).
- 15, prefaces and dedications: "tie many books to Paula and Eustochium" and "the prefaces set before
  the books he translated" both fit the shape.
- 5 and 9 to 14 are not touched by any spoken field in this set.

## Findings

None.

## For the project lead (not findings)

- Fields left by rule that still tell a matter another way: damasus floruit ("secretary", "clerical
  protection"); jerome floruit ("secretary", "the Aventine circle") and `born` (modern names); marcella
  floruit ("the Aventine household", "Roman clergy") and `died` ("Gothic sack"); augustine floruit
  ("revolt"); eustochium attack-letters locus ("her lost report") and her unvoiced body ("written,
  received, lost").
- Optional for augustine's bridge_line: a line saying he came to grant the worth of translating from the
  Hebrew (Ep. 82 sec. 34).

## What was searched

- Diffs `79918c49..78df7a85` and `3a71d46a..78df7a85` for the eight records; each record read whole; the
  "Round 1 review fixes" section of all eight notes files; every mention of the eight ids in the other
  round 1 review files.
- Printed: 7779-7784, 7917-7923, 8105-8120, 8582-8700, 17534-17546, 17584-17590, 17660-17670,
  22130-22140, 22236-22239, 25960-25975, 26070-26192, 28464-28497, 46640-46660, 47109-47148,
  47339-47378, 47585-47612, 47964-47975; npnf101 32516-32531 and 35690-35755; npnf211 2870-2900; npnf203
  55429-55436; Palladius ch. 41.
- Source records read whole: vulgate-prefaces, sulpitius-dialogues, augustine-letters, jerome-ep127.
- Not checked: the gates and readability scores (the build thread's by rule).

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
