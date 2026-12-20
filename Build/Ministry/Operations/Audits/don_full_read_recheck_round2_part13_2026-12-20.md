# Recheck of the don full-read pass, round 2, part 13 (figures)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS. 0 blocking, 0 non-blocking. 2 round 1 findings rechecked, both fixed. 0 dates to restore. 2 records changed this round, 8 records checked against the 20 matters.

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 state `3fa0df13`. Base `bf700a7e`.

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Blocking: "a man of keen mind on our side" in `bridge_line` and "keen mind and rich speech" in `sources[0].locus` | don.figure.parmenian | yes, in both fields | augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2126-2131, 2183-2187 |
| 2 | Non-blocking: On Baptism locus named "Cebarsussi" and a rival primate | don.figure.primian | yes, in other words | npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10906-10910 |
| - | Faulty rulings | none in part 13 | n/a | n/a |
| - | Dates to restore | none in part 13 | n/a | `git diff bf700a7e 5e6a07e4` on all eight records: no `dates`, `floruit` or year line changed |

No other round 1 review file names any of my eight records (grep of `don_full_read_review_round1_part*_2026-12-20.md`, part 13 aside, found none).

## Findings

None.

## Checks

### don.figure.parmenian

The fix was applied as round 1 worded it.

- `bridge_line` sentence 2 now reads: "He wrote to Tyconius, one of ours, and warned him not to dare preach that the church is spread through the whole world." Augustine's praise "hominem quidem et acri ingenio praeditum et uberi eloquio" (lines 2130-2131) is gone. The warning stands on lines 2185-2187: "epistulae itaque Parmeniani quam scripsit ad Tychouium reprehendens eum, quod ecclesiam .praedicaret toto orbe diffusam, et ammonens ne facere auderet". That is Parmenian's own act, which the source record licenses ("Parmenian's own position"). "One of ours" fits matter 2. The sentence carries no praise, ranking, condemnation, recanting or silencing.
- `sources[0].locus` now reads "Contra Epistulam Parmeniani I.1 - the letter to Tyconius and its warning (... lines 2126-2187)". Line 2126 is "I. 1. Multa quidem", and line 2187 is "et ammonens ne facere auderet". The range is right. The praise is gone from the label too.
- One entry for each source. No duplicate. License `public-domain` as before.
- Read whole: the bridge line, locus, `divergence_note` ("Documented for ... the rebuke of Tyconius") and the relation to `don.story.tyconius-condemnation` agree.

### don.figure.primian

The fix was applied in other words. No spoken field changed.

- New locus: "On Baptism I.5.7 - the condemnation of the party of Maximianus, in the words of their own council, and their restoration afterward (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10906-10910)".
- Line 10906 begins "7. And yet this point had once" and holds "For the condemnation of the party of Maximianus, and their restoration after they had been condemned, together with those whom they had sacrilegiously,". Line 10907 holds "to use the language of their own Council,". Line 10910 holds "baptized in schism, settles the whole question in dispute". The range is right.
- "Restoration" is the passage's own word. Augustine's phrase "the language of their own Council" sits on "sacrilegiously ... baptized", which is part of what the council condemned. So "in the words of their own council" is a fair label for the condemnation. It is not a finding.
- Cebarsussi and a rival primate are gone from this locus. The rival ordination still rests on the Letter 43.26 entry (npnf101, lines 28354-28389), which round 1 checked.
- Read whole: the `bridge_line` ("whom a rival council deposed and a larger one cleared") agrees with both loci. Matter 8 is not told against its shape: no "council took them back", no "ordained again", no Cebarsussi sentence quoted.

## The 20 matters in spoken fields, all eight records

I read each record's spoken fields (`bridge_line`; these figures carry no other spoken text, and their bodies are empty).

- don.figure.optatus-of-milevis (etic). "Much of what can be told of how the division began comes through the book he wrote to prove we were wrong". No matter told against its shape. It does not say "only through Optatus" (matter 7).
- don.figure.optatus (emic). "Much of what can be shown of our early history is in his account." Limit said as what can be shown (matter 20). No archivist wording.
- don.figure.parmenian. Matter 2 fits, as above.
- don.figure.petilian. "whose letters Augustine quotes, clause by clause, in the book he wrote to answer them. At Carthage in 411 he refused the judge's offered chair." This fits matter 18: clause by clause, and he speaks in the acts of 411. Round 1 checked the acts (pl11, lines 122208-122236).
- don.figure.primian. Matter 8 fits, as above.
- don.figure.purpurius. "He wrote to Silvanus that he knew the deacon's accusation was true. He told the clergy and elders of Cirta that no one must learn of it." This fits matter 14 (optatus_against-the-donatists.txt, lines 6202-6204, 6208, checked in round 1). "Caecilian's head should be beaten in penance" stands on line 221: "let his head be well smacked in Penance".
- don.figure.secundus-of-tigisis. The Cirta scene is told from Optatus I.14 with no "only through Optatus" (matter 7).
- don.figure.silvanus-of-cirta. "A court found that he had been a betrayer in the persecution, back when he was a sub-deacon." This fits matter 14. It does not say he handed over books.

No spoken field in my set uses "modern", a year after 439, a scholar's name or archivist wording.

## For the project lead

These are matters in fields that are not spoken. They are not findings.

- don.figure.petilian `sources[0].locus`: "his letters, surviving only inside Augustine's Answer to the Letters of Petilian". Matter 18 is told another way in a locus label. He also speaks in the 411 acts.
- don.figure.parmenian `divergence_note`: "the letter to Tyconius itself survives only as Augustine's report of it" (archivist wording, matter 20).
- don.figure.primian `divergence_note`: "reaches us almost entirely through Augustine's own quotation" (matter 20). Its `dates.display` still gives Cebarsussi, Bagai, 393 and 394.
- don.figure.primian: this round took "Cebarsussi" out of the On Baptism locus at round 1's request. The name still stands in `dates.display`. Whether the names rule ("stay wherever they stood before this pass") also covers a locus label that the passage does not bear is yours to rule.
- Items round 1 put to you (Contra epistulam Parmeniani I.1 as a possible widening; the Optatus twins' floruit; secundus `divergence_note`) are still open. I do not raise them again.

## What was searched

- The brief, the world file, the section "Added for this world" of FIX_FULL_DON.md, and the round 1 part 13 review.
- `git diff --name-only 3fa0df13 5e6a07e4 -- records/don`; `git diff 3fa0df13 5e6a07e4` for parmenian and primian; `git diff --stat bf700a7e 5e6a07e4` for all eight records; `git show bf700a7e` for the primian record.
- grep of every round 1 review file for each of my eight ids.
- The notes files for parmenian and primian, section "Round 1 review fixes".
- cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2126-2132 and 2183-2188.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10900-10912.
- cic/texts/optatus_against-the-donatists.txt, line 221 (grep for "his head").
- All eight records read whole (parmenian and primian in full; the other six for register, loci, dates and `bridge_line`).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
