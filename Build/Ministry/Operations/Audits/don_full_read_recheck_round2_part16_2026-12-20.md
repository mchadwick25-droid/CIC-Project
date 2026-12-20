# don full-read recheck, round 2, part 16 (demonstration records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE. 4 blocking findings, 3 non-blocking findings. Every round 1 finding is fixed (3 blocking, 6 non-blocking with a concrete fix; finding 10 was left for the lead by rule). No dates to restore. All 4 blocking findings stand in sentences this round did not touch; each is a matter from "MATTERS SEVERAL RECORDS TELL" still told another way (matters 8, 16 and 20).

Range: `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for the eight records in `/home/claude/work/p2/assign/don_N16.txt`, working tree at HEAD `5e6a07e4` on `claude/records-full-read-don`.

## Round 1 items

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | don.demo.did-the-empire-change-you | "Three times we used ..." | yes | Optatus I.22, line 265; I.25, lines 285-287. Now "More than once ... and appealed again after the ruling". No count left in any spoken field. Loci "three exceptions" / "three named exceptions" also changed (not spoken). |
| R1-2 (blocking) | don.demo.did-the-empire-change-you | "because a court convened ... was not the church judging itself" | yes, in other words | Optatus I.25, lines 283-287. Now "we would not accept either. After the ruling at Rome we appealed again, to the emperor himself." The added reason is gone. True to Optatus; see non-blocking finding 5 on "at Rome". |
| R1-3 (blocking) | don.demo.power-against-dissenters | "you do not need a hostile witness ... You need our own minutes." | yes, in other words | npnf104 line 15511 (the Bagai sentence quoted), line 15514 (Optatus Gildonianus). Now "set our own council's words beside what we did after them." The denial of a hostile teller is gone. Leaving "at Bagai" out is fine: Bagai is named earlier in the same turn (line 34). |
| R1-4 | came-to-believe, someone-like-me, never-settled | locus "Book I, chs. 1-2" | yes | npnf104 line 15367 opens "2. The first point, then"; line 15368 "What we look for is the conscience of the giver". Now "Book I, ch. 1 (section 2)" in all three. |
| R1-5 | don.demo.death-wish | add line 990 to the Passio Marculi locus | yes | pl8 line 990, "statim eum secum ad castellum". |
| R1-6 | don.demo.death-wish | "beside the cliff" | yes | pl8 lines 1010-1011, "ardui montis praecipitio". Now "beside a cliff". No verdict, comfort or framing added. |
| R1-7 | don.demo.never-settled | "we were not hiding it: the exception is told in the same writings" | yes, in other words | npnf104 line 15367 (Book I ch. 1) and line 15514 (Book I ch. 10, "Optatus Gildonianus advancing with a military force"); Book II opens at line 15751, so "the same book" is right. |
| R1-8 | don.demo.did-the-empire-change-you | "We hid none of it. It sits in the same texts ..." | yes | Optatus I.22 (line 261 sets "What have Christians to do with kings" beside our petition, line 265) and II.16 (line 1065). Now "Our opponents set these down beside our hardest words against kings." |
| R1-9 | don.demo.did-the-empire-change-you | "the emperor's commissioners" | yes | Optatus III.3, line 1900, "to be his almoner"; line 1904, the question. Now "the men the emperor sent with alms". |
| R1-10 | don.demo.undiscovered-traditor | "years before" against "It was not long after this" (Optatus I.15, line 187) | left for the lead (dates rule) | Not re-raised. |
| Rulings | never-settled ("We can show you no line from anyone on our side ..."); death-wish ("one of ours") | judged fair in round 1 | unchanged, still fair | npnf104 lines 15548, 19495; pl8 lines 1386, 1930-1931, 1497. |
| Other reviewers | part 19 line 95 ("three" turns: did-the-empire, power-against-dissenters); part 13 line 50 (Silvanus, agrees with undiscovered-traditor) | yes / no change needed | No "three" count left in either record's spoken fields. undiscovered-traditor tells the court's finding (Optatus appendix line 6228), not scriptures handed over. |
| Dates | none listed in round 1 | n/a | `git diff bf700a7e 5e6a07e4`: "320", "in the first year" and "a century" stand as before in every record. |

Also changed this round, not named by round 1: `don.demo.mostly-legend` under matter 18. OLD "We have the letters of one of our most learned bishops only chopped into clauses inside the book built to demolish them." NEW "One of our most learned bishops wrote a letter to his clergy, and Augustine answered that letter clause by clause, in a book built to demolish it." Checked: npnf104 line 15364, "a letter, which they said that a bishop of the said schism had addressed to his presbyters"; line 15365, "especially conspicuous among them for learning and eloquence"; line 15751, Book II "replies to all the several statements in the letter of Petilianus"; line 15788, a clause and its answer. Matches the shape of matter 18. The new locus clause and its lines are right. Fine.

New and changed loci, ranges printed and checked: npnf104 15364-15365, 15367-15368, 15788; pl8 990, 1010-1015. All cited words stand inside them. No duplicate `source_id` in any record; no new entry; all license values are `public-domain`, as before. No "modern", archivist wording or year after 439 in any sentence this round wrote.

## Findings

### Blocking

1. `don.demo.never-settled`, `exchange[1].text` (matter 8; outside the diff). Record, line 34-35: "We said, for a century, without qualification, that a sacrament from a broken line is nothing and must be given again." Lines 38-39: "afterwards took two of those same condemned bishops back into office without baptizing or ordaining either one again."
   Read together, these make giving orders again part of our rule, and they put the not-baptizing-again on the two bishops. The texts in scope say otherwise. The rule in Petilian's clause is about baptism: "they do not require the repetition of what was already present, but confer what hitherto was wanting" (npnf104 line 15368). What was not repeated was the baptism of the people the two men had baptized: "those whom Prætextatus and Felicianus baptized while they were yet in communion with Maximianus are now retained among them ... without being again baptized" (npnf104 line 15521, Book I ch. 11); and Letter 185 sec. 17, "received by them without degradation from their orders; and they did not venture to baptize a second time those whom the condemned ministers had baptized" (npnf104 lines 19493-19494). No in-scope text says anyone weighed baptizing the two bishops again. The build thread already gave `don.demo.bagai-unresolved` this shape in this round.
   Minimal fix: "that a baptism from a broken line is nothing and must be given again" and "back into office without a new ordination, and the people they had baptized were not baptized again." Add line 15521 to the existing `don.source.augustine-answer-to-petilian` locus (it already says "chs. 10-13").

2. `don.demo.someone-like-me`, `exchange[1].text` (matter 8; outside the diff). Lines 43-45: "Afterwards our party took two of those same condemned bishops back into full office, without baptizing or ordaining either one again."
   Same fault as finding 1, same passages (npnf104 line 15521; lines 19493-19494).
   Minimal fix: "Afterwards our party took two of those same condemned bishops back into full office, without a new ordination, and the people they had baptized were not baptized again." Add "Book I, ch. 11 (section 12), line 15521" to the existing `don.source.augustine-answer-to-petilian` locus. This is a source the record already cites; no new entry.

3. `don.demo.death-wish`, `exchange[1].text` (matter 16; outside the diff; suicide-question record). Line 36: "He ended the last of those days with a fast, and that night he was shown a cup, a crown and a palm."
   The voice tells the vision as fact. Matter 16 and OG-42 say Marculus's vision is his own report, never told as fact. The Passio itself frames it as his telling: "quid ei divinitus esset ostensum, in gaudium praesentium fratrum fideli sermone patefecit. Videbam, inquit, tria haec mihi munera" (pl8 lines 1105, 1108-1109). The fix below takes only the passage's own frame. It adds no verdict, comfort, crisis wording or new framing.
   Minimal fix: "He ended the last of those days with a fast. That night, he told the brothers, he was shown a cup, a crown and a palm." Add lines 1105-1109 to the `don.source.passio-marculi` locus (it already lists 1074-1086 and 1108-1123; 1105 is the one line to add).

4. `don.demo.undiscovered-traditor`, `exchange[3].text` (matter 20; outside the diff). Lines 50-51: "No text of ours says what we did about the people he had baptized." Line 53: "No text of ours says how we fitted those two things together."
   Both voice a gap in what we can show as a lack in the tradition's own writings. No one can show that no text of ours said these things. OG-65 and matter 20 require the limit as what we can show. The other seven records in this set already do so ("We cannot show you a page", "We can show you no line").
   Minimal fix: "We cannot show you what we did about the people he had baptized." and "We cannot show you how we fitted those two things together."

### Non-blocking

5. `don.demo.did-the-empire-change-you`, `exchange[1].text`, lines 43-44: "After the ruling at Rome we appealed again, to the emperor himself." True to Optatus I.25 (lines 283-287). But the source witness `don.dw.the-emperor-and-the-church` (line 75) and `don.contested.refusal-against-recourse` (line 39) say we appealed after each ruling. The appendix bears that out: Constantine's letter to the bishops after their "most impartial inquiry" says "they are appealing to my judgement" and "They have made an appeal" (Optatus appendix, lines 7133, 7135); the editor dates it after Arles (line 7123; note 197, line 717). The sentence before already says we would not accept either ruling.
   Fix, for consistency: "After each ruling we appealed again, to the emperor himself." Both the Optatus file and the appendix are already sources of the witness this record compresses.

6. `don.demo.did-the-empire-change-you`, `exchange[1].text`, lines 53-57: "More than once we used the same machinery we denied had standing: when we asked for judges ..., when we asked a later emperor ..., and when we turned the law ..." No count, so matter 1 holds. But the colon list reads as the full list. Matter 1 asks that listed cases be marked as examples.
   Fix: "More than once we used the same machinery we denied had standing. Among those times, we asked for judges at the start and appealed again after the ruling, we asked a later emperor for our confiscated basilicas back, and we turned the law against heretics onto our own breakaway party."

7. `don.demo.did-the-empire-change-you`, `exchange[1].text`, line 47 (matter 20; outside the diff): "the only man who wrote that sentence down was one of our enemies". Optatus III.3 (line 1904) is the one place we can show it, but "the only man who wrote" claims more than we can show.
   Fix: "the one place we can show you that sentence is in the book of one of our enemies".

## For the project lead

- Matter 8 in non-spoken or out-of-set places: `don.story.bagai-reconciliation` line 59 "It repeats neither baptism nor ordination" and line 103 `use_note.means` "without rebaptism or reordination" put the not-baptizing-again on the two bishops (same fault as findings 1 and 2; outside this set; `use_note.means` is a build field).
- Matter 20 elsewhere: `don.dw.the-emperor-and-the-church` line 78 carries the same "The only man who wrote that" (finding 7); outside this set.
- `don.demo.mostly-legend` `sources` locus "our story reaches us mostly through writers opposed to us" (line 25) is a locus label, not spoken; listed only.
- Dating of the appeal: Optatus puts it after Rome; the editor puts the letter after Arles (line 717). Finding 5 avoids the choice.

## What was searched

- Brief, world file, the "Added for this world" section of FIX_FULL_DON.md, the round 1 review for part 16, and the "Round 1 review fixes" section of all eight notes files.
- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for each record; each record read whole at HEAD.
- `grep -n "<id>"` across all round 1 review files for the eight ids (hits only in parts 13 and 19 besides part 16).
- Passages printed by line: npnf104 15362-15369, 15504-15521, 15545-15549, 15751, 15788, 19490-19496; optatus_against-the-donatists.txt 255-310, 701, 717, 1895-1915, 7123-7145; monumenta-vetera-donatistarum_migne-pl8.txt 985-992, 1008-1016, 1044-1125. Chapter headings located for lines 15504-15555.
- Records grepped: `don.dw.the-emperor-and-the-church`, `don.term.refusal-of-imperial-legitimacy`, `don.contested.refusal-against-recourse` (appeal, "more than once"), `don.story.bagai-reconciliation` (baptism and ordination), `don.quote.deo-laudes` (two pillars and three stones, agreeing with `don.demo.mostly-legend`), `don.quote.donatus-quid-est-imperatori`.
- All eight records grepped for duplicate `source_id`, "modern", "survive", "our record", "has come down", "evidence", "reaches us", "to this day" in spoken fields: none.
- Each of the 20 matters checked in every spoken field of all eight records. Matters 1, 2, 3, 4, 7, 11, 13, 14 and 18 agree with their shapes; 8, 16 and 20 do not (findings 1 to 4, 7).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
