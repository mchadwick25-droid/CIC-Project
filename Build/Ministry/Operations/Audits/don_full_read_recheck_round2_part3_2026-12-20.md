# don full-read fix pass: independent review, round 2 (targeted recheck), part 3

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 saw `3fa0df13`; base of the pass `bf700a7e`.
Set (`don_N3.txt`): don.dw.what-belonging-cost, don.dw.what-we-argued-among-ourselves, don.dw.what-we-did-with-the-power-we-had, don.dw.what-we-never-settled, don.dw.who-decides-a-disputed-case, don.dw.who-jesus-was-among-us, don.dw.written-by-our-opponents, don.witness.boundary-is-doctrine. All eight were changed in this round.

VERDICT: PASS. 11 of 11 round 1 blocking findings fixed; 7 of 7 non-blocking findings fixed; 0 dates to restore (0 missing); 3 items from other reviewers checked and fixed or not applicable; 0 new blocking findings; 0 new non-blocking findings.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | what-belonging-cost | yes | Sentence "That much nobody among us wrote down." is gone; paragraph now ends "Whether the neighbors stopped speaking." OG-65, OG-73 |
| B2 | what-belonging-cost | yes | Now "because we wrote it ourselves." and "in a sermon for a day we kept every year". `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt` lines 541-542, "IX. Nam et anniversalis dies religiosa devotione non immerito celebratur" |
| B3 | what-we-argued-among-ourselves | yes | "with many texts" gone; text reads "argued from Scripture, at length, that the church" |
| B4 | what-we-argued-among-ourselves | yes | Now "Tyconius did not leave. It is reported that a council of ours condemned him." `cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt` lines 2183-2184, "postea uero etiam concilio eorum perhibent esse damnatum" |
| B5 | what-we-argued-among-ourselves | yes | positions[0] now "our bishop's rebuke of Tyconius"; lines 2185-2187, "reprehendens eum ... et ammonens ne facere auderet" |
| B6 | what-we-did-with-the-power-we-had | yes | Text and positions[2] now "Our opponents quote our council's own hardest sentence back to us, beside the two we took back." `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml` lines 15512-15514 (decree, then "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Prætextatus") |
| B7 | what-we-never-settled | yes | Same wording, same passage |
| B8 | what-we-never-settled | yes | Text "He did not leave. It is reported that a council of ours condemned him."; positions[4] the same. Petschenig lines 2183-2184 |
| B9 | who-jesus-was-among-us | yes | positions[3] "we can show no treatise of ours on what his death meant." `cic/texts/tyconius_liber-regularum_burkitt1894.txt` lines 7015, 7280-7281 no longer contradicted |
| B10 | who-jesus-was-among-us | yes (other words) | Text "Our own martyr told of a cup, a crown and a palm he saw ... The one who told his story read them as what finishing looked like."; positions[3] "Our martyr told of a vision, and his teller read it as what finishing looks like"; locus matches. pl8 lines 1104-1120: "praesentium fratrum fideli sermone patefecit. Videbam, inquit, tria haec mihi munera" (his report), then "in qua accepit calicem, quem fuerat in passione bibiturus; in qua sumpsit coronam, quae ei peracto martyrio debebatur" (the teller's reading). The fixer's split is truer to the passage than round 1's "he said" |
| B11 | boundary-is-doctrine | yes (other words) | Locus "in the sermon's own words, not an editor's note". pl8 lines 645-651, "ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur". No chapter number given; the brief allows this |
| N1 | who-decides-a-disputed-case | yes | "where notaries took down every word"; `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt` lines 73365-73366, "quce dicebantur a Notariis ex ulraque parte" (OCR). New locus clause "notaries from both sides taking down what was said" stands on the same lines |
| N2 | what-we-did-with-the-power-we-had | yes | positions[4] "in the places we held" matches the text; npnf104 line 17439, "the places which you hold" |
| N3 | written-by-our-opponents | yes | Locus "the sermon for the yearly day; the basilica where the slain lay buried (chapters VIII-IX)"; pl8 lines 532-534 ("Basilica, inquam, intra cujus parietes et occisa et sepulta suni corpora") and 541-542. Text also changed to "A sermon for our martyrs' yearly day." (no line says where it was preached) |
| N4 | what-belonging-cost | yes | "We cannot show you words of ours on what held us together across distance." |
| N5 | what-we-argued-among-ourselves | yes | use_note.means "the rebuke of Tyconius's case that the church spans the earth" |
| N6 | who-jesus-was-among-us | yes | "We can show you no treatise of ours on what his death meant." |
| N7 | what-we-did-with-the-power-we-had | yes (fixer's words) | Added "Yet we had asked emperors to judge for us too, more than once." npnf104 line 17722 (Answer to Petilian II.93.205): "For on your ancestors making their petition, Constantine had given an episcopal judgment both at Rome and at Arles; and yet the first of them you accused before him, from the other you appealed to him", and "why did you thus present a petition to the other?" (Julian, who "ordered ... that they should be restored"). Fair synthesis; matches matter 1 ("more than once") |
| Ruling: Macrobius "a bishop of ours" | what-belonging-cost, who-jesus, written-by-our-opponents | yes | All now "Macrobius, one of ours" (matter 3). pl8 lines 1930-1931, "epistola beatissimi martyris Macrobi ad plebem Karthaginis" |
| Ruling: OG-25 wording | who-jesus-was-among-us | left for the lead | Not a finding (lead's item) |
| Part 1 consistency (Macrobius "bishop of ours") | what-belonging-cost | yes | As above |
| Part 1 and part 15 ("did not recant") | what-we-argued, what-we-never-settled | yes | Both now "did not leave" only |
| Part 15 ("the night before") | who-jesus-was-among-us | not applicable | The record says "the last night before he was thrown from a cliff", of Marculus; pl8 lines 1124-1125, "dum adhuc aliqua noctis momenta ... superessent"; the cliff at the passage's "asperrimae rupis praecipitium" (scan line 1170, "rupis pracipitiuin"). Not the cup of Maximianus |
| Part 13 (Contra Parm. widening) | what-we-argued | lead | Not a finding |
| Dates to restore | all | none listed | `git diff bf700a7e 5e6a07e4` on all eight: no year, span or day removed from any field (only body notes removed in pass 1). "In 393", "In the year 320", "seventeen years later", "a century", "for a century", "405", "the twelfth of March", "for three days" all stand |

## Checks of the round's new and changed sentences

- Matter 8 wording in four records ("Later we took two of the condemned bishops back with their rank, and those they had baptized were not baptized again"; what-we-never-settled "afterwards took two of those same condemned bishops back with their rank"; who-decides "later two of the condemned were taken back into office"; boundary-is-doctrine tensions "They were received back with their rank, and those they had baptized outside were not washed again"). npnf104 lines 10836-10837 (On Baptism I.1.2): Felicianus "is a recognized member of their own body, in company with those very men whom he baptized while he was separated from them"; line 15521 (Answer to Petilian I.11.12): "those whom Prætextatus and Felicianus baptized ... are now retained among them ... without being again baptized". None says the council took them back. No "ordained again" as our rule anywhere in the set.
- what-we-never-settled: "We said, for a century, that baptism from a broken line is nothing and must be given again." The old "a sacrament" is narrowed to baptism, as matter 8 asks. True.
- New augustine-on-baptism locus in what-we-argued, "Book I, ch. 1 - Felicianus received back with those he baptized outside, who were not baptized again": inside that record's scope (Book I chs. 1 and 5). Ch. 1 §2 is at npnf104 lines 10809-10837; the words "not baptized again" are a fair reading of "was not held ... to have lost either the sacrament of baptism or the sacrament of conferring baptism" there, and ch. 5 §7 (line 10910, "with no other baptism than that which they received in schism") says it outright. No line numbers in the locus.
- New answer-to-petilian loci in what-we-did and what-we-never-settled: "Book II, ch. 20, §45 - the offer to read them the records of the proconsular province if they deny the deeds" matches line 16199, "For if you say that you committed no such deeds, we simply read to you the records". "Book II, ch. 93, §205 - our ancestors' petition to Constantine and appeal to him, and the petition to Julian" matches line 17722 (section id v.v.iv.xciii, Book II).
- written-by-our-opponents: "One of our bishops, Petilian, wrote letters, and the bishop of Hippo answered them clause by clause in a book written to demolish them." Matches matter 18. npnf104 line 15346 (Book I heading, "the letter which Petilian had written to his adherents"); line 15751 (Book II, "replies to all the several statements in the letter of Petilianus"); line 18192 (Book III, "the second letter which Petilianus wrote"). "Letters" in the plural is right.
- Limits written this round use the community's words ("We cannot show you", "We can show you no"). No "survives", "our record", "evidence", "modern", horizon words or year after 439 in any changed spoken sentence.
- No new quoted span of 3 or more words; no new locus gives line numbers; no `sources` entry added or removed; no `license` line changed; no duplicate `source_id` in any of the eight.
- No telling in this set (no story records).

## MATTERS SEVERAL RECORDS TELL, spoken fields, all eight records

- 1 (appeals): what-we-did "more than once"; no count anywhere. `not_for` lines no longer count "three recourses".
- 2 (Tyconius): what-we-argued and what-we-never-settled now say he was warned "not to dare preach it", "did not leave", "It is reported that a council of ours condemned him". written-by-our-opponents "a man our own council is reported to have condemned". No "recant", "silenced", praise or ranking in a spoken field. No record says he drew the conclusion about Africa.
- 3 (Macrobius): "Macrobius, one of ours" in three records. what-belonging-cost: "one in prison and one drowned alive"; pl8 lines 1742-1743, "vivum pariter cum defuncto, marinis fluctibus mergi". The close urges readers to hurry; line 1919, "Properate graviter".
- 4 (money): what-we-did "four hundred pieces of money".
- 5 (411): "by one count two hundred and seventy-nine" and "279 by one count"; neither says "seated". PL11 line 73363, "ex Donalislarum parte 279".
- 8 (Maximianists): above.
- 9 (pun): boundary-is-doctrine locus is the sermon's own words.
- 11 (sermon): what-belonging-cost "a sermon for a day we kept every year", "Our sermon was preached on the yearly day of the Carthage dead"; written-by-our-opponents "A sermon for our martyrs' yearly day". Author unnamed ("we wrote it ourselves").
- 14 (Purpurius): what-we-did and what-we-never-settled, "in the same letter, that he knew the accusation was true".
- 16 (Marculus): the vision is his own report in who-jesus (text, positions, locus).
- 18 (Petilian): written-by-our-opponents as above.
- 20 (limits): changed limits in our own words, as above.
- Matters 6, 7, 10, 12, 13, 15, 17 and 19 are not told in any spoken field of the set.

## Findings

None.

## For the project lead

These fields are not spoken, or were left by rule; each tells one of the twenty matters another way.
- don.dw.what-belonging-cost, `divergence_note`: "Our own commemorative sermon, read every twelfth of March" (matter 11; pl8 lines 541-542 keep the day, not a reading of the sermon). Also "survives only in" (matter 20).
- don.dw.what-we-argued-among-ourselves, `divergence_note`: "the silencing of Tyconius" (matter 2) and "does not survive" (matter 20).
- don.dw.what-we-never-settled, `sources` locus for contra-epistulam-parmeniani: "our own bishop forbidding an interpreter to preach what he had proved" (matter 2: "what he had proved" ranks his argument). It stood at `bf700a7e`; not changed by this pass.
- don.dw.what-we-did-with-the-power-we-had, `divergence_note`: "where we were locally dominant" (the text and positions now say "in the places we held").
- `tensions` in what-belonging-cost, what-we-argued, what-we-did, what-we-never-settled, who-decides and who-jesus still use "survives", "preserved", "documented", "recorded" or "modern synthesis". Tensions are not a spoken field of doctrinal witness records.

## What was searched

- The brief, `/home/claude/work/p2/WORLD_don.md`, "Added for this world" in `/home/claude/work/p2/FIX_FULL_DON.md`, the round 1 part 3 review, and the "Round 1 review fixes" section of each of the eight notes files.
- `git diff 3fa0df13 5e6a07e4` (word diff) and `git diff bf700a7e 5e6a07e4` for all eight records; each record read whole at `5e6a07e4`.
- `grep -n <id>` over all round 1 review files for each of the eight ids (parts 1, 13, 15, 19 named records of this set).
- Source record `don.source.augustine-on-baptism-against-the-donatists` (scope: Book I chs. 1 and 5).
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: lines 10809-10840, 10880-10912, 15340-15358, 15504-15521, 15595-15605, 15751, 16188-16199, 17716-17726, 18192.
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: lines 530-548, 1085-1125, 1725-1750, 1905-1920; search for "pondere", "praecipitium".
- `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`: lines 73355-73372.
- Each record checked for duplicate `source_id`, `license` count, new loci with line numbers, and horizon words in changed sentences.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
