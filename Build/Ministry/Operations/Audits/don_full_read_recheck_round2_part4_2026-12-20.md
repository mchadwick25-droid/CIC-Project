# don full-read fix pass: recheck, round 2, part 4 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Range read: `3fa0df13..5e6a07e4` on `claude/records-full-read-don` (base of the pass `bf700a7e`). Records: the eight ids in `don_N4.txt`. Round 1 file rechecked: `don_full_read_review_round1_part4_2026-12-20.md`.

VERDICT: REVISE. 1 blocking (outside the diff, matter 8), 3 non-blocking. Every round 1 blocking finding (B1 to B7) is fixed in every field where it stood. No date to restore; none missing.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | one-formation-aim (`tensions[0]`, `text`) | yes | Optatus I.22, I.25-26 (`optatus_against-the-donatists.txt` 255-265, 283-291); no "three" count left in any field |
| B2 | refusal-and-recourse (`tensions[0]`, `positions[1]`, `text`, `use_note.means`) | yes | same lines, plus II.16 (1063-1065); "These are three of the times", "Here are three of those times", "more than once" |
| B3 | one-formation-aim (`positions[1]`) | yes | pl8 line 226 "Nomen scriptoris ignotum"; now "we preached" |
| B4 | agonistici (`senses.evidential`) | yes | Optatus III.4, line 2000 ("the second Donatus ... Bishop of that city ... called upon his fighting dervishes 115"), note line 2578 ("circumcelliones agonisticos"); new entry, license public-domain like the other 7 |
| B5 | anniversaria-commemoratio (`senses.informational`) | yes | pl8 lines 127-135 (Honoratus, "Carthagini gesta") |
| B6 | anniversaria-commemoratio (`senses.evidential`) | yes | pl8 lines 103, 124-125 |
| B7 | concilium (`senses.evidential`) | yes | Optatus I.19 (213-229) |
| N1 | one-formation-aim (`positions[1]`) | yes | Optatus III.3 (1898-1902) |
| N2 | refusal-and-recourse (`text`) | yes | npnf104 line 17723 ("O how you would wish that you could say"); one-formation-aim left, as allowed |
| N3 | refusal-and-recourse (`positions[1]`, `text`) | yes | `not_for[0]` |
| N4 | agonistici (`plain_meaning`, also `informational`, `quick_meaning`, `use_note.means`) | yes | Optatus III.4 |
| N5 | caecilianist (`senses.evidential`) | yes | pl8 line 536, 645-651 |
| N6 | concilium (new Answer to Petilian entry) | yes, range short (finding 4) | npnf104 15504-15513 |
| N7 | concilium (Cebarsussi, Bagai) | left for lead, by rule | not a finding |
| N8 | agonistici (`prior_sense`) | declined, as advised | not a finding |
| Ruling | refusal-and-recourse "We can show no account ..." (archivist shape) | yes | replaced by N2 wording |
| Part 18 | agonistici `divergence_note` "only through Augustine" | build field, lead | not a finding |
| Part 19 | catholicus `senses.evidential` "through Mabillon" | already true | evidential names only the sermon; only `divergence_note` names Mabillon |
| Dates | none listed | n/a | years 313, 361, 390s, 393, 394 stand as at `bf700a7e` |

## Findings

### Blocking

**1. don.term.concilium, `senses.personal`, `false_friend[1]`, `quick_meaning` (outside the diff; matter 8).** Words: "They are also where we condemned the Maximianists and then took some of them back"; "these councils deposed and restored clergy"; "with power to judge and to restore". These tell the reception of the Maximianists as a council's act. Matter 8: "Never 'the council took them back'." No in-scope passage gives the reception to a council. Letter 185.17 (`npnf104`, line 19494): "But afterwards some of these twelve ... were received by them without degradation from their orders". Answer to Petilian I.10.11 (line 15514): "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Prætextatus once again within their pale". On Baptism I.5.7 (lines 10906-10911) says "their restoration after they had been condemned" and "when they admitted them", with no council. Fix: `personal` "They are also where we condemned the Maximianists. Later we took some of them back." `false_friend[1]` "an advisory body without binding force -- these councils judged and condemned clergy". `quick_meaning` "A council of our own bishops, with power to judge."

### Non-blocking

**2. don.term.concilium, `senses.informational` (outside the diff; matter 8).** Words: "Through it the Maximianist crisis was fought and closed." "Closed" leans the same way as finding 1, since the closing was the later reception (Letter 185.17, line 19494). Fix: "Through it the Maximianist crisis was fought."

**3. don.term.concilium, `senses.evidential` (changed in pass 1; matter 8).** Words: "Taught to you through the councils' own sentences, which Augustine quotes against us." Coming after the sentence that names two councils, the plural reads as both. No in-scope text quotes a sentence of the first council (matter 8); Augustine quotes the second (Answer to Petilian I.10.11, lines 15512-15513, "Seeing that the shipwrecked members of certain men"). The next sentence names only the second, so the hearer is not misled for long. Fix: "Taught to you through our council's own sentence, which Augustine quotes against us."

**4. don.term.concilium, new `sources` locus (this round).** Words: "the council's sentence quoted (... lines 15504-15512)". The quotation begins at line 15512 ("Seeing that the shipwrecked") and runs on to line 15513 ("they fail to find so much as burial"). The twelve ordainers stand at line 15508, so the record's claim is inside the range. Fix: "lines 15504-15513".

## New and changed sentences confirmed

- one-formation-aim: all four changed sentences; new locus clause and ranges 255-265, 283-291 hold the petition, the appeal and the request to return.
- refusal-and-recourse: "In 361 we asked Julian to let us return and to give back our churches" (matter 13 shape; Optatus II.16 line 1065, npnf104 lines 17670, 17720); "These are three of the times"; "Here are three of those times"; "How we explained those times to ourselves, our opponents only guess"; "You may hear it as a settled refusal, with these turns beside it". New locus ranges hold their words.
- agonistici: four changed fields agree with Optatus III.4; nothing rests on the Enarrationes; "Bagai" is the matter 6 shape and Optatus names "Bagaia" (line 2000).
- anniversaria-commemoratio: range 103-135 holds "Describitur autem illic militaris executio adversus aliquot Donatistas Carthagini gesta" (133-135).
- caecilianist: "shows it" true to lines 536, 645-651.
- catholicus: "one way we refused" true; Petilian's own counter stands at npnf104 line 16657 ("the word 'catholic' is merely the Greek equivalent for entire or whole").
- church-of-the-martyrs: matter 17 clause added in the shape given.
- concilium: "We cannot show you how often our councils met" holds; no in-scope passage counts our councils.
- No duplicate `sources` entry; every new entry has `source_id`, `locus`, `license: public-domain`. No archivist wording, "modern", scholar name or year after 439 in a changed spoken sentence. No telling in this set.

## Matters several records tell (this part)

Matters 1, 3, 6, 8, 9, 11, 13, 17, 19 and 20 were checked in every spoken field of the eight records. Only concilium departs (findings 1 to 3).

## For the project lead

- `don.witness.refusal-and-recourse`: "give back our churches" rests on Answer to Petilian II.92 (npnf104 lines 17670, 17720), which the record does not cite. The fixer declined to add it by rule. A locus could be added.
- `don.term.anniversaria-commemoratio` (register emic-unavailable) names Mabillon in two spoken fields ("Mabillon and Monceaux disagree"; "the note Mabillon set before the sermon"). The name stood there before the pass, and round 1 asked for the second wording.
- Build fields that now disagree with corrected spoken fields: `divergence_note` of agonistici ("only through Augustine's report"), refusal-and-recourse ("Each of the three named turns"), catholicus (pun "through Jean Mabillon's ... annotation"), caecilianist, anniversaria-commemoratio, concilium ("no Donatist conciliar acta survive").
- concilium: the Contra Cresconium locus "the Cebarsussi and Bagai proceedings" (presence only); the names themselves (N7).
- agonistici: the Monceaux tome 4 locus quoting Enarrationes 132.6.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for each of the eight records; each record read whole; each notes file's "Round 1 review fixes".
- `grep -n <id>` across all round 1 review files; parts 7, 10, 11, 16, 18, 19 name these records.
- `cic/texts/optatus_against-the-donatists.txt`: 250-295, 1058-1067, 1895-1906, 1994-2001, 2576-2579.
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: 100-140, 530-546, 640-652.
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: 10904-10912, 15500-15514, 16657, 17670, 17720-17723, 19493-19494.
- Source records `don.source.augustine-answer-to-petilian` (scope) and the Optatus ids; all don loci for that Answer to Petilian id (I.10.11 is cited widely); license values for each new entry; duplicate `source_id` check; grep of the eight records for banned and matter words.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
