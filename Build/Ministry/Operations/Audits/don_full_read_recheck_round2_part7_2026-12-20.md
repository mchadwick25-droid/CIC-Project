# Don full-read recheck, round 2, part 7 (gravity records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 state `3fa0df13`, base `bf700a7e`. Set: the eight ids in `don_N7.txt`. All eight were touched by the fix round.

VERDICT: REVISE. Blocking 1, non-blocking 0. Round 1 blocking findings fixed: 3 of 3. Dates to restore: none listed, none lost.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | principled-refusal-vs-pragmatic-recourse (`description` p3, `use_note.means`) | yes | Optatus I.25-26, `cic/texts/optatus_against-the-donatists.txt` lines 283-289; III.4 line 2005; matter 1 |
| B2 | purity-rigor-vs-institutional-reception (`description` p5) | yes | Letter 51.2 and 51.4, `cic/texts/npnf101_augustine-confessions-letters.xml` lines 29510-29511, 29561-29562 |
| B3 | martyr-cult-identity (`description` p2, `use_note.means`) | yes, both fields | Answer to Petilian II.90.196, npnf104 line 17569 |
| N1 | circumcellion-agonistici (`description` p2, `manifestations[1]`, `use_note.means`) | yes, all three | Optatus III.4, Ziwsa lines 7033-7037 |
| N2 | parallel-hierarchy, purity-rigor (Bagai name) | left for the lead, as the brief allows (matter 8) | npnf104 lines 10909-10910 (editor's note) |
| N3 | martyr-cult-identity ("graveside commemoration") | no change needed; left | pl8 lines 534-537 |
| N4 | principled-refusal ("we pressed them before the proconsuls") | no change needed; left | npnf104 lines 17028-17035 |
| N5 | scope of answer-to-letters-of-petilian | lead; no ONLY limit in the source record | source record body |
| N6 | circumcellion-agonistici `relations` | lead by rule | none |
| Ruling | circumcellion-agonistici `divergence_note` "only through Augustine" | lead (build field, not edited by the pass) | Ziwsa lines 7033-7037 |
| Ruling | martyr-cult-identity "Novapetra" | yes, now "the fort of Nova Petra" | pl8 lines 990, 1005, 1010-1011 |
| Part 15 | martyr-cult-identity "the night before" (Marculus) | yes; now "the last night before his death", told as his own telling | pl8 lines 1049, 1077-1079, 1108-1112, 1160-1163 |
| Part 18 | parallel-hierarchy and parallel-institutional-hierarchy "the one tally" | yes, both loci | pl11 line 73364 |
| Part 6 | rebaptism-boundary-marking "We have his letters only inside a hostile text." | yes | npnf104 lines 15763-15768 |
| Matter 18 | ministerial-purity (`description` p2, `use_note.means`, `not_for`) | yes | npnf104 lines 15362-15363, 15763-15768 |
| Part 19 | purity-rigor `divergence_note` "most rigorously" | lead (build field) | none |
| Dates | none listed in round 1 | no year or span lost bf700a7e to 5e6a07e4 in any of the eight | year tokens compared base against HEAD |

## Checks on what the fix round changed

- Every new or changed line range was printed and holds its words:
  - martyr-cult-identity Passio Marculi locus, pl8 lines 990-1011 ("ad castellum" 990, "fustiam ... ictibus" 1005, "Novae Petrae, quod ardui montis praecipitio" 1010-1011) and 1070-1121 ("vicinum luci tempus" 1077-1078, "praesentium fratrum fideli sermone patefecit. Videbam" 1108, "poculum ... coronam ... palmam" 1110-1112). "Told to the brothers before dawn" is true to lines 1077-1079 and 1108.
  - ministerial-purity and rebaptism-boundary-marking Answer to Petilian II.1.1-2, npnf104 lines 15761-15768 (chapter opens at 15761; "answering them point by point" 15766; "Petilianus, a bishop, to his well-beloved brethren, fellow-priests, and deacons" 15768). "Clergy" is a fair rendering of priests and deacons. I.1.1-2 at 15356-15370 holds "addressed to his presbyters".
  - parallel-hierarchy and parallel-institutional-hierarchy tally at pl11 line 73364 ("286, et ex Donatistarum parte 279").
- New spoken sentences: no new quoted span of 3 or more words; no "modern", scholar's name, year after 439, or archivist wording; no ranking, universal or new link. The Answer to Petilian source records state no ONLY limit, so the new II.1 loci are in scope. No duplicate or malformed `sources` entry; every new or changed entry keeps `license: public-domain`, as other don entries for those sources do.
- No `telling` in this set. No suicide-question record in this set.
- Each record was read whole after the fixes; each reads consistently except finding 1.
- The 20 matters in spoken fields, all eight records: matter 1 (principled-refusal), 3 (martyr-cult: "Macrobius's letter to the church at Carthage"), 5 (both hierarchy records: "279 of our bishops, by one count, against 286"), 6 (circumcellion), 8 (purity-rigor, ministerial-purity: clergy kept their rank, no rule of ordaining again), 10 (martyr-cult: Deo laudes told without the Deo gratias contrast), 11 (martyr-cult: "preached for the day kept each year"; "We preached"), 12 (martyr-cult: no count of persecutions), 13 (principled-refusal: "we asked Julian to give back basilicas that had been seized" is true to npnf104 lines 17723 and 17873-17874; it tells part of the matter, not another shape), 16 (martyr-cult), 18 (ministerial-purity, rebaptism-boundary-marking), 19 (principled-refusal: "Donatus voiced it" is not tied to the appeal). All agree except matter 8 in finding 1.

## Findings

### Blocking

**1. don.gravity.rebaptism-boundary-marking, `description` paragraph 3 (outside the diff; matter 8 check).**
Words: "So did the Maximianist precedent, when clergy were taken back without rebaptism. That precedent matters only because the rite was the normal rule it broke."
Passages: Augustine, Letter 51.4 (`cic/texts/npnf101_augustine-confessions-letters.xml`, lines 29562-29586): "all those, I say, whom they baptized during that time, they now have in fellowship with them and with you ... in the case of none of them has the rite of baptism been repeated" and "brought back with themselves to your communion, without any repetition of their baptism, all those whom they had baptized in the schism of Maximianus." On Baptism I.1.2 (`cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, line 10826): "no one of the Donatists themselves denies that even apostates retain the grace of baptism; for when they return ... it is never given to them a second time."
Why: the rule the precedent broke was not broken by the clergy. They had been baptized inside our communion, and those who return are never baptized again. What broke the rule was that the people the clergy had baptized in the schism were not baptized again. The sentence tells matter 8 another way and, as written, is untrue. The record's own notes cite Letter 51.4 for it, and that passage says the opposite of what the sentence states.
Minimal fix: "So did the Maximianist precedent. Clergy were taken back, and those they had baptized were not baptized again."

### Non-blocking

None.

## For the project lead

- Matters in fields the brief puts to the lead, listed once:
  - circumcellion-agonistici `divergence_note`: "reaches this record only through Augustine's own report of it" and "its source passage in Augustine remains unidentified" (matter 6; Optatus III.4, Ziwsa lines 7033-7037).
  - ministerial-purity `divergence_note`: the argument "reaches this record substantially through Augustine's own refutation" (matter 18).
  - principled-refusal `divergence_note`: "Each of the three named instances" (matter 1).
  - martyr-cult-identity Monceaux locus: "persecution of 12 March 317, composition about 320" (Passio Donati dating is contested; neither date adopted); `use_note.years` from 317.
  - parallel-hierarchy and parallel-institutional-hierarchy `divergence_note`: "precise bishop counts" (matter 5 says "by one count").
- Bagai as the name of the council of 310 rests on editors' notes in the read texts (npnf104 line 10909); kept by decision.

## What was searched

- `git diff 3fa0df13 5e6a07e4` (word diff) and `git diff bf700a7e 5e6a07e4` year tokens for each of the eight records; each record read whole at HEAD.
- Each record's notes file, section "Round 1 review fixes", and the round 1 part 7 review.
- `grep -n "<id>"` across all round 1 review files for each of the eight ids (hits in parts 5, 6, 15, 18, 19).
- pl8 Passio Marculi lines 988-1012, 1040-1125, 1125-1170.
- npnf104 lines 10809-10844, 10896-10916, 15354-15372, 15755-15772; every "Julian" line.
- npnf101 Letter 51, lines 29550-29590.
- pl11 line 73364.
- Source records: augustine-answer-to-petilian, augustine-answer-to-letters-of-petilian, passio-marculi, petilian-of-constantina-letters-quoted.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
