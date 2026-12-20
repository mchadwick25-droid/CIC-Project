# don full-read fix pass: independent recheck, round 2, part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`; round 1 saw `3fa0df13`; base `bf700a7e`. Part 2: nine records (`don.dw.the-books-they-came-for`, `the-creed-we-shared`, `the-emperor-and-the-church`, `the-line-we-actually-drew`, `the-test-we-took-from-the-text`, `the-word-catholic-and-no-door-today`, `two-churches-in-one-town`, `walking-to-one-font`, `washed-for-the-first-time`). Eight were changed in this round; `the-test-we-took-from-the-text` was not.

VERDICT: REVISE. 3 blocking findings (one wrong line range, in three records), 4 non-blocking findings.

## Round 1 items, checked

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | the-line-we-actually-drew (`text` para 3, `positions[2]`, `tensions[2]`, `use_note.means`, locus) | yes | npnf104 lines 17238-17239 ("twofold more the child of hell"), 17584 ("burned together with them at the last judgment"); all four fields now agree |
| B2 | walking-to-one-font (`text` para 4, `positions[3]`) | yes (but see finding 3 on the new range) | npnf104 III.39.45, lines 18842-18845 ("were yet again received with all honor by you"); I.10.11, lines 15502-15514 |
| B3 | washed-for-the-first-time (`text` para 5) | yes | Tyconius lines 8948-8949; npnf104 line 17584 |
| NB1 | the-emperor-and-the-church, Optatus range | yes | optatus text: ch. XXII at line 255, ch. XXVI ends at line 293, ch. XXVII at line 295 |
| NB2 | emperor-and-the-church and two-churches-in-one-town, Passio chapters | yes | pl8 line 499 "VI.", line 521 "Mauus contra innocuas ad Dominum extensas", line 526 "VM.", line 533 "clausis admodum oculis", line 541 "IX." |
| NB3 | the-word-catholic-and-no-door-today `positions[3]` | yes, other words | Petschenig lines 2184-2187 ("concilio eorum perhibent esse damnatum"); fair |
| NB4 | the-line-we-actually-drew `use_note.means` | yes | parses; folded into B1 |
| NB5 | two-churches-in-one-town `text` para 3 | yes, other words | "Later we received" no longer makes the council receive them; npnf104 line 18845 |
| NB6 | the-creed-we-shared duplicate Petilian entry | yes | one entry now; no duplicate `source_id` in any of the nine |
| NB7 | the-word-catholic-and-no-door-today, 310 locus | yes, but range wrong (finding 1) | npnf104 lines 18842-18845 |
| Ruling | washed-for-the-first-time "cannot speak to at all" | yes (B3) | as B3 |
| Ruling | walking-to-one-font council part of `positions[3]` | yes (B2) | as B2 |
| Dates | none listed | n/a | removed lines of each `3fa0df13..5e6a07e4` diff checked for digits, "century", "hundred", "year": no year or span removed |
| Part 1 | word-catholic "would not stop preaching" | yes | Petschenig lines 2182-2187 ("reprehendens eum, quod ecclesiam praedicaret toto orbe diffusam, et ammonens ne facere auderet") |
| Part 11 | emperor-and-the-church, matter 13 | yes | optatus line 1065 ("whom you entreated to be allowed to return"); npnf104 line 17873 ("you sought from the emperor that the basilicas should be restored to you") |
| Part 15 | washed "the young" | yes | pl8 lines 612-616 ("catechumenus puer") |
| Part 15 | washed "an enacted, dated, public act" | declined | fair: `text` para 2 says "on a day you could name"; nothing in it is untrue |
| Part 18 | two-churches 411 locus "seated" | no change needed | the locus says "answering by name"; no "seated" in a spoken field |
| Parts 4, 16 | emperor-and-the-church "more than once" | already so | optatus lines 263-265, 285-287 |

## Line ranges this round added or changed (printed and checked)

- optatus lines 255-293 (I.22-26): right. Line 1065 (II.16): right.
- npnf104 lines 17238-17239 (II.73): right. Line 17584 (II.91): right. Line 17873 (II.98): right.
- npnf104 lines 18842-18844 (III.39.45), in three records: WRONG, see findings 1 to 3.
- pl8 lines 247-249 (ch. I, "anniversaria solemnitate leguntur"), 533-535 (burial within the walls), 541-546 (ch. IX, the yearly day), 612-616 (the catechumen boy), 520-537 and 520-545 with the new chapter labels: right.

## Findings

### Blocking

1. `don.dw.the-word-catholic-and-no-door-today`, `sources`, new Answer to Petilian entry.
- Words: "III.39.45, the followers of Maximianus condemned by a council of 310 bishops, driven from the basilicas, and later received back with those they had baptized (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 18842-18844)".
- Lines: 18842 holds "after being condemned by the sentence of a Council of 310 bishops;" and opens a note. 18843 is blank. 18844 is the endnote "That of Bagai." The words "after being driven forth from the basilicas ... were yet again received with all honor by you, together with those whom they had baptized outside the pale of your communion, without any question respecting their baptism" stand on line 18845.
- Why: the locus cites words outside its range. The fixer's own note for walking-to-one-font says "received again ... stands at line 18844"; it is at 18845.
- Fix: "lines 18842-18845".

2. `don.dw.two-churches-in-one-town`, `sources`, Answer to Petilian locus.
- Words: "III.39.45, the council of 310 and the condemned received back (lines 18842-18844)".
- Lines and why: as finding 1. The receiving back is on line 18845.
- Fix: "lines 18842-18845".

3. `don.dw.walking-to-one-font`, `sources`, Answer to Petilian locus.
- Words: "III.39.45, the condemned received back with no question about their baptism (lines 18842-18844)".
- Lines and why: as finding 1. "without any question respecting their baptism" is on line 18845.
- Fix: "lines 18842-18845".

### Non-blocking

4. `don.dw.the-emperor-and-the-church`, `positions[3]` (changed this round). Matter 1.
- Words: "we used the emperor's machinery more than once ourselves. We did so in 313. We did so again when we asked to return and to have our churches given back. We did so against our own breakaway party."
- Passages: optatus lines 263-265 (the petition for judges), 285-287 (the appeal after Rome), 1065 (the entreaty to Julian); npnf104 line 17035 (the law turned on the Maximianists). There were more than three such times.
- Why: three cases follow with nothing marking them as examples, so they can read as the full list. Matter 1 asks for "Here are three of those times" or "among them". The `text` para 4 is fine.
- Fix: put "Here are three of those times." after "more than once ourselves."

5. `don.dw.the-line-we-actually-drew`, `text` para 4 (not touched this round). Matter 20.
- Words: "There is nothing." and "we have not a line".
- Why: the limit is told as what the tradition lacked, not as what we can tell. No passage I read speaks to divorce, so the limit itself stands.
- Fix: drop "There is nothing." Change "we have not a line" to "we cannot show you a line".

6. `don.dw.two-churches-in-one-town`, `text` para 4 (not touched this round). Matter 20.
- Words: "Of the ordinary Sunday between those things, we have almost nothing."
- Why: told as what we hold, not what we can tell. `tensions[0]` says it the right way ("we can show little of an ordinary gathering").
- Fix: "Of the ordinary Sunday between those things, we can tell you almost nothing."

7. `don.dw.walking-to-one-font`, `text` para 3 and `tensions[1]` (not touched this round). Matter 20.
- Words: "None of us left a page of that. Not one ordinary member of ours wrote down what he felt at the water, or what he prayed at night." `tensions[1]`: "no ordinary member of ours left a word of personal devotion."
- Why: these say what the whole tradition never wrote, a universal no passage can show. The world's rule is to say what we can show.
- Fix, `text`: "We cannot show you a page of that. We cannot show you what any ordinary member of ours felt at the water, or prayed at night." `tensions[1]`: "we cannot show you a word of personal devotion from an ordinary member of ours."

## Matters several records tell, in spoken fields (all nine records)

1. Appeals: "more than once" in emperor-and-the-church `text`, `positions[3]`, `use_note.means`; see finding 4. No "three times" in any of the nine.
2. Tyconius: word-catholic `text` now matches the shape ("Our bishop wrote to rebuke him and warned him not to dare. A council of ours is reported to have condemned him"); washed-for-the-first-time ("the man our own bishop wrote to rebuke"); no "did not recant", "silenced", "never received back", and no praise. Rests on Parmenian's letter and the reported sentence, Petschenig lines 2182-2187, inside the source record's licence.
4. Money: washed says "twenty pieces of money" and "A noble woman's money"; no "silver" for the Gesta.
5. 411: two-churches "by one count two hundred and seventy-nine of ours answered"; no "seated" in a spoken field.
8. Maximianists: walking, two-churches and word-catholic now have "we" take them back, not the council. No "ordained again", no new "Cebarsussi". "Bagai" stands where it stood.
9. Pun: word-catholic "One of our own preachers turned their own word back on them" (pl8 lines 648-651). Its `divergence_note` disagrees: lead.
10. Deo laudes: test-we-took and two-churches have no "Deo gratias" contrast.
11. Passio Donati: books, emperor, two-churches and washed now say the acts were read on the yearly day and the sermon was preached for a day kept each year (pl8 lines 247-249, 541-546). No "read aloud every year" of the sermon itself. Hands stretched out, eyes closed, no kneeling.
12. Persecutions: no count of two in any of the nine.
13. Julian: emperor-and-the-church now matches ("to let us return and to give back our churches").
15. Numidia: no "dominant church" in any of the nine.
17. Acts of Saturninus: books `tensions[1]` keeps the contested transmission in our words.
18. Petilian: no "only inside a hostile text" in a spoken field (the walking locus says it: lead).
19. Appeal after Rome: emperor says "we appealed again"; not tied to the Donatus of the alms.
20. Limits: see findings 5 to 7. The new sentences this round wrote carry no archivist wording.

Matters 3, 6, 7, 14 and 16 are not told in these nine records.

## New sentences this round, checked

- books `text` para 4: "kept the day they died each year, and read the acts of our martyrs aloud on their yearly day": pl8 lines 247-249, 533-535, 541-546. Fair.
- emperor `text` para 2: "We preached on one such day, and kept it each year": pl8 lines 541-546. Fair.
- emperor `text` para 4 and `positions[3]` on the later emperor: optatus line 1065, npnf104 line 17873. Fair.
- line-we `text` para 3, `positions[2]`, `tensions[2]`: npnf104 lines 17238-17239, 17584. "should be burned" renders "ought to be burned". Fair.
- word-catholic `text` para 2 and `positions[3]`: Petschenig lines 2182-2187; "preached" renders "praedicaret". Fair and in scope.
- two-churches `text` paras 3 and 4: npnf104 line 18845; pl8 lines 541-546. Fair.
- walking `text` para 4, `positions[3]`: npnf104 line 18845; On Baptism I.1 per round 1 (lines 10830-10838). Fair.
- washed `text` paras 3 and 5, `positions[2]`, `tensions[1]`: pl8 lines 612-616, 541-546; Petschenig lines 2182-2187. Fair.
- No new quoted span of 8 or more words. No modern scholar named in a spoken field. No year after 439 or "modern" added. No new citation of an unvendored source record. The one new `sources` entry (word-catholic, Answer to Petilian) carries `public-domain`, as the other 20 don entries for that source do. No duplicate or malformed entry in any of the nine.
- Self-consistency: each changed record read whole; the fields now agree within each record.

## For the project lead

- `divergence_note` fields that tell matters another way: books ("reaches us", "survives"), creed ("survives"), emperor ("three exceptions", "survives only", "our record"), line-we ("no text of ours says what became of a person baptized by the other party", "nothing survives"), test-we ("nothing in this compilation records"), word-catholic (pun "rests on a modern editor's annotation", against matter 9), two-churches ("seated counts", "survives"), walking ("no account survives"), washed ("nothing whatever survives", the Apocalypse notice).
- `sources` locus labels: walking, Petilian letters "surviving only as quoted clause by clause inside the refutation" (matter 18 told another way); two-churches "the Bagai council of 394".
- Still open from round 1: CTh 16.5.38 for the law of 405 beside the Manichaeans (creed); Contra ep. Parm. I.1 as a cited source where the Tyconius sentences rest on it (word-catholic, washed; no entry added).

## What was searched

- `git diff 3fa0df13 5e6a07e4` and the removed lines for dates, for all eight changed records; each of the nine records read whole at HEAD; each notes file's "Round 1 review fixes" section.
- grep of all round 1 review files for each record id; parts 1, 4, 11, 15, 16 and 18 read at the hits.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 17236-17240, 17582-17585, 17868-17876, 18840-18846 (numbered with awk).
- cic/texts/optatus_against-the-donatists.txt lines 253-299, 1060-1066.
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 244-250, 497-548, 608-618.
- cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt lines 2178-2190.
- Duplicate `source_id` check in all nine records; license lines of every don entry for Answer to Petilian.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
