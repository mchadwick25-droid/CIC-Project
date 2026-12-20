# don full-read recheck, round 2, part 8 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Range: `3fa0df13..5e6a07e4` (fix round), base of the pass `bf700a7e`, branch `claude/records-full-read-don`. Round 1 file: `don_full_read_review_round1_part8_2026-12-20.md`. Set: the eight ids in `don_N8.txt`.

VERDICT: PASS. Blocking 0. Non-blocking 0. Round 1 findings 7 (5 fixed, 2 declined under the world rules with a true outcome). Faulty rulings 0. Dates to restore 0.

## Table

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 | "So did the Maximianist precedent" stood a sentence from its verb | don.gravity.rebaptism-boundary (description) | yes | New: "The Maximianist precedent turned on it too." On Baptism I.1, I.5 (npnf104 lines 10838, 10909-10911). No other field held the fault. |
| R1-2 | Crispinus passage labeled as Petilian's argument | don.gravity.rebaptism-boundary (sources locus) | yes | New: "and Augustine's charge that Crispinus of Calama baptized eighty again, Book II ch. 84 (lines 17440-17447)". npnf104 line 17446: "did not Crispinus of Calama, one of your party ... immerse in the waters of a second baptism no less than eighty souls". Range unchanged and inside ch. 84 (starts 17415). |
| R1-3 | Boyd entry for "After the Edict of Unity in 405 the laws pressed us again, up to the conference of 411." | don.gravity.refusal-of-imperial-legitimacy | no (declined) | Declined under FIX_FULL_DON.md: "Add no new citation of a source that the record does not already cite unless a blocking finding requires it." The finding was non-blocking. The sentence is true to Boyd (boyd lines 6765-6772, 6789-6812). Outcome true; Boyd entry left for the lead. Not a finding. |
| R1-4 | Editor-only names "the deacon", "Cebarsussi", "Bagai" | don.gravity.rigor-against-reception | no (left) | Conditional on the lead's ruling; the brief keeps these names wherever they stood before the pass (they did, per the fixer's `git diff bf700a7e`). Not a finding. |
| R1-5 | Deo laudes locus "never textual to begin with" | don.force.caecilianist-victory-selects-survivors (sources locus) | yes | New: "the carved acclamation, which stood outside the copying of books". Matches the description's own sentence (line 52). Description and manifestation already corrected in pass 1. |
| R1-6 | "nearly three decades" against "until the Vandals came into Africa" | don.force.conference-of-carthage-verdict (description) | no (declined) | Round 1 offered "Or leave the wording and let the lead rule on the span." The fixer took that option. The sentence that stands is true to Boyd (lines 6815-6816: "The conflict continued until the invasion of Africa by the Vandals"); the span is under the dates rule. Not a finding; listed for the lead. |
| R1-7 | Cyprian "again and again" in On Baptism, outside the licensed chapters | don.force.cyprianic-rigorist-inheritance (description and manifestation) | yes | Both fields fixed. Description: "In On Baptism, Augustine names him as the authority our side leaned on." Manifestation: "Cyprian named by Augustine in On Baptism as the authority our side leaned on, the authority both sides argued from". npnf104 line 10820: "the authority of the blessed martyr Cyprian, which they endeavor to use as a prop"; Cyprian named at lines 10820, 10823, 10824, all inside Book I ch. 1. The locus range 10809-10824 holds them. |
| Other | "seated" for the 279 (part 18 same-fault list; matter 5) | don.force.conference-of-411-verdict, don.force.conference-of-carthage-verdict (description and manifestations) | yes | Now "were listed" and "listed" in all four places. pl11 lines 73346-73347 and 73364: "Recensiti deinde episcopi omnes qui aderant et mandatis subscripserant ... licis 286, et ex Donalislarum parte 279." The two records agree. |
| Other | "three" as a count of turns to imperial power (part 19 same-fault list; matter 1) | don.gravity.refusal-against-recourse (manifestations) | yes | New: "the three dated acts named here, each at its own moment, standing beside the refusal itself". Description keeps "Here are three of those times" and "These are three separate acts that can be shown" (part 7 B1 lets the second stay). Optatus I.25 (lines 283-287) and Appendix V show more appeals than the three named. |
| Other | "reordained" rule (part 19 search match) | don.gravity.rigor-against-reception | no change needed | No spoken field states reordination as our rule. "It did not ordain them again" is the practice (Letter 51.4, npnf101 lines 29581-29585, "they returned with the same standing as bishops"). `use_note.means` is unvoiced. |
| Rulings | none of round 1's rulings found a sentence faulty | all | n/a | |
| Dates | none listed | all | n/a | The fix round removed or changed no year or span (diff read word by word). |

## Findings

None.

## Matters several records tell (spoken fields of all eight, changed or not)

- 1. Appeals to imperial power. `refusal-against-recourse` ("Here are three of those times") and `refusal-of-imperial-legitimacy` ("as in 313, in 361 and in the 390s") tell it as examples. No spoken field gives a total.
- 5. The 411 count. Both conference records: "By one count, 279 Donatist bishops were listed against 286 Catholic bishops." No "seated".
- 8. The Maximianists. `rebaptism-boundary` ("Those baptized in that split were taken back without being baptized again") and `rigor-against-reception` ("our main party ... took them back ... It did not ordain them again. Nor did it baptize again those they had baptized") agree with Letter 51.4. Neither says the council took them back; neither states ordaining again as our rule; no spoken field says a Cebarsussi sentence is quoted.
- 13. Julian. `refusal-against-recourse` ("In 361 we asked Julian to give back basilicas that had been seized") and `refusal-of-imperial-legitimacy` ("Julian granted us toleration in 361 and gave back our basilicas") fit Answer to Petilian II.93 (npnf104 line 17723, "Julian that they should be restored") and II.98 (line 17873, "on the petition of Rogatianus, Pontius, Cassianus, and other bishops ... everything should be restored to its former position").
- 18. Petilian. `rebaptism-boundary`: "Petilian argues for the practice in his own words. Augustine quotes those words in order to answer them." No "only" limit. Agrees.
- 19. Donatus. No spoken field ties the Donatus of the retort to the Donatus who appealed. See "For the project lead" for two loci.
- 20. Limits. No sentence changed this round uses archivist wording. `caecilianist-victory-selects-survivors` is `voice: analytic` (engine/m1/loader.py, `voiced_records`), so its "survives" is not voiced.
- Matters 2, 3, 4, 6, 7, 9 to 12 and 14 to 17 are not told in the spoken fields of this set.

## Line ranges this round added or changed

- `don.gravity.rebaptism-boundary`, Answer to Petilian locus: the range 17440-17447 was kept with a new label. Printed; line 17446 holds the Crispinus words. Correct.
- No other range was added or changed. License lines unchanged; no duplicate `source_id` in any of the eight.

## Telling changes

None in this set (no story records).

## For the project lead

- Matter 19 in loci (not spoken): the Optatus entries of `don.gravity.refusal-against-recourse` and `don.gravity.refusal-of-imperial-legitimacy` join "Donatus's retort" and "Book I ch. 25, Donatus appealing to Constantine after the Roman judgment" in one locus, which can read as one man.
- Matter 8 in `divergence_note` of `don.gravity.rigor-against-reception`: "with the Bagai and Cebarsussi sentences quoted". No in-scope text quotes a Cebarsussi sentence. It also says "no account of the affair from the Donatist side survives" (round 1 listed this).
- `don.gravity.rebaptism-boundary` manifestation still reads "(592)" and "(594)" and "in Numidia in 592, in Africa in 594"; the world file expects "the 590s" (round 1 listed this).
- `don.force.conference-of-carthage-verdict`: "nearly three decades" beside "until the Vandals came into Africa" (round 1 finding 6, left for you). The record is `register: etic` yet says "our refusal", "We held to it" and "our institutions"; not touched this round.
- Boyd as a source for the 405 edict sentence (`refusal-of-imperial-legitimacy`) and for `conference-of-411-verdict`: declined by rule; yours to add.
- `don.gravity.refusal-of-imperial-legitimacy` manifestation (unchanged since before the pass): "reaching this record inside Optatus's own hostile narrative" is record talk in an emic manifestation.

## What was searched

- `git diff --word-diff 3fa0df13 5e6a07e4` for all eight records (six changed; `refusal-of-imperial-legitimacy` and `rigor-against-reception` unchanged).
- Each record read whole in the working tree at `5e6a07e4`.
- Each notes file's "Round 1 review fixes" section in `records_full_read_2026-12-20/don/`.
- `grep -n "<id>"` across all round 1 review files for each id: part 7 (B1, B2, lead list), part 18 ("seated"), part 19 ("three", "reordained").
- Vendored lines printed: npnf104 10809-10824 and "Cyprian" across 10803-10916, 17440-17447, 17723, 17870-17875; pl11 73339-73364; boyd 6812-6818; anf05 56856-56864 ("once and again").
- `engine/m1/loader.py` `voiced_records`; `git show bf700a7e` for the "reaching this record" line.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
