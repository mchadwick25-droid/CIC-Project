# Recheck of the don full-read fix pass, part 12 (round 2)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 state `3fa0df13`, base `bf700a7e`. Records: `don.figure.lucilla`, `don.figure.macrobius`, `don.figure.majorinus`, `don.figure.marcellinus`, `don.figure.marculus`, `don.figure.maximian-of-cebarsussi`, `don.figure.maximianus-martyr`, `don.figure.mensurius`. This round changed three of them: `don.figure.macrobius` (divergence_note), `don.figure.maximianus-martyr` (one locus), `don.figure.mensurius` (one locus line range).

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. Round 1 items checked: 5 findings and 6 rulings; all fixed or rightly left for the lead. Dates to restore: none were listed.

## Round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | don.figure.mensurius | Optatus locus "lines 200-202" | yes, now "lines 201-203" | optatus_against-the-donatists.txt line 201 heading "XVII. Mensurius when summoned to the court entrusted the ornaments of the Church to certain seniors."; line 203 holds "sent to the palace", "seniors", "old woman", "not able to reach Carthage" |
| F2 (blocking) | don.figure.macrobius | divergence_note "the letter's own heading and close name him" | yes, now "The letter's close names him and the congregation he is writing to" | pl8 lines 1380-1381, the manuscript heading, name neither ("Incipit Passio SS, Martyrum Isaac et Maximiani, quie est 7 kal. septembris."); lines 1930-1932 "Explicit (8) epistola beatissimi martyris Macrobi ad plebem. Karthaginis" |
| F3 (non-blocking) | don.figure.maximianus-martyr | locus: add line 2349 for the name Isaac | yes | pl8 line 2349 "rem trusis, Isaac statim martyrii consummavit effec-" |
| F4 (non-blocking) | don.figure.macrobius | homonym guard lost with the body | declined, left for the lead | a figure record has no guard field; adding one would be new content. Acceptable; not a finding |
| F5 (non-blocking) | don.figure.macrobius, don.figure.mensurius | names and dates out of step with corrected fields | left for the lead by rule | `names` and `dates` fields; not re-raised |
| Ruling | don.figure.macrobius | "our bishop" in names, scholarly name, dates.display | left for the lead | names and dates fields |
| Ruling | don.figure.maximianus-martyr | dates.display "a layman" | left for the lead | dates field |
| Ruling | don.figure.mensurius | dates.display "expecting exile", "dead by 311 or 312", scholarly "died away from his see" | left for the lead | dates and names fields |
| Ruling | don.figure.maximian-of-cebarsussi | dates.display "a deacon deposed by Primian" | left for the lead | dates field |
| Ruling | don.figure.marculus | dates.display "Novapetra" fair, "Vegesela" unsupported | left for the lead; the fixer's notes now confirm Nova Petra stands in the Passio (lines 990, 1010-1011) | dates field |
| Ruling | don.figure.lucilla | dates "c. 305-320", "320", "six years later" | left for the lead | dates rule |
| Dates | all | none listed | n/a | `git diff bf700a7e 5e6a07e4` on the eight records changes no year in a `dates` field |

Items other reviewers raised about these records (part 15): "Macrobius, our bishop" in `don.figure.macrobius` names, and "killed at a cliff called Novapetra" in `don.figure.marculus` dates.display. Both are lead's fields; the fixers left them. Not findings.

## New or changed sentences this round

- don.figure.macrobius, divergence_note: "Documented as author and audience. The letter's close names him and the congregation he is writing to, and he writes close in time to what he describes." True to lines 1930-1932. The rest of the note is as round 1 saw it.
- don.figure.maximianus-martyr, locus: "(lines 1626-1630, 1654-1692, 1762-1765, and line 2349)". Line 2349 holds the name Isaac and his death in prison. Correct.
- don.figure.mensurius, locus: "(cic/texts/optatus_against-the-donatists.txt, lines 201-203)". The cited words stand inside the range. Correct.

No new `sources` entry, no license change, no duplicate entry, no spoken field changed this round. Each of the three records reads as one whole with no new clash. The old clashes between corrected fields and the lead's `names` and `dates` fields remain, as round 1 listed.

## Findings

### 1. NON-BLOCKING. don.figure.marculus, `bridge_line`, the vision is told as the Passio's showing, not as his own report (matter 16)

Record words: "It tells that he was shown a cup, a crown and a palm shortly before he was thrown from a cliff."

Passage: `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, lines 1105-1112 (OCR as printed): line 1105 "quid ei divinitus esset ostensum", line 1108 "praesentium fratrum fideli sermone patefecit. Vidc-", line 1109 "bam, inquit,tria li:ec mihi munera de zeternis thesauris", line 1112 "sublimissimam palmam". Marculus himself tells the brothers what he saw ("I saw, he said").

Why: the sentence is true and it is put on the Passio, so it is not told as fact in our voice. But the shape set for matter 16 is that the vision is his own report ("Our martyr told of a vision"). This sentence was not touched in this round; it is listed because matter 16 is to be checked in every record.

Minimal fix: "He told the brothers of a vision of a cup, a crown and a palm. Soon after, he was thrown from a cliff."

## Matters several records tell (spoken fields)

- 3, Macrobius's letter: `don.figure.macrobius` bridge_line "The writer of a letter to the church at Carthage" gives him no office; "hurry after them" agrees with lines 1918-1921. `don.figure.maximianus-martyr` bridge_line has "The day before" (pridie, line 1465), the crown in the cup as his, and him alive in the sea (lines 1742-1743). Agrees.
- 4, money: `don.figure.lucilla` locus says "pieces of money" (lines 6198, 6776). Its bridge_line "Optatus says her money paid for the bishop set up against the man who rebuked her" rests on line 229, "at her instigation, and through her bribes----was consecrated Bishop". Agrees.
- 8, the Maximianists: `don.figure.maximian-of-cebarsussi` bridge_line "A council of three hundred and ten bishops condemned his party" rests on Augustine (npnf104 line 18842). It says nothing of a later reception or of ordaining again. Agrees. "the deacon" and "393" stood before this pass.
- 16, Marculus: see finding 1. "thrown from a cliff" rests on lines 1234-1235 (OCR "crudeli dexiera iu przceps / impulit martyrem").
- 20, limits: no spoken field in the eight records uses archivist wording.
- The other matters are not told in these records' spoken fields.

## For the project lead

- Matter 3 in a lead's field: `don.figure.macrobius` names "Macrobius, our bishop, writing to his own people" and scholarly "Donatist bishop"; dates.display "bishop over the Carthage congregation he addresses".
- Matter 16 in a lead's field: `don.figure.marculus` dates.display "killed at a cliff called Novapetra" (the Passio names the fort of Nova Petra beside the cliff) and "seized at Vegesela" (in no vendored text).
- Matter 8 in a lead's field: `don.figure.maximian-of-cebarsussi` divergence_note and dates.display "deposed", "Cebarsussi in 393", "Bagai in 394" (NPNF endnotes only).
- Matter 20 in divergence_note fields (not spoken): "reaches us" in `don.figure.lucilla`, `don.figure.majorinus`, `don.figure.maximian-of-cebarsussi`, `don.figure.mensurius`; "survives" in `don.figure.macrobius`, `don.figure.majorinus`, `don.figure.maximian-of-cebarsussi`.
- Round 1's points still open: the Macrobius homonym guard; mensurius dates.display against its corrected divergence_note; maximianus-martyr "a layman".

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff --name-only 3fa0df13 5e6a07e4 -- records/don`; `git diff bf700a7e 5e6a07e4` for the eight records (stat and year lines).
- The whole text of all eight records at HEAD; the "Round 1 review fixes" section of all eight notes files.
- grep of every round 1 review file for each of the eight ids (hits only in part 15, lines 163 and 167).
- `cic/texts/optatus_against-the-donatists.txt`: lines 197-207, 229; grep for "Lucilla".
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: lines 1095-1130, 1230-1237, 1378-1382, 1624-1631, 1928-1933, 2345-2352.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
