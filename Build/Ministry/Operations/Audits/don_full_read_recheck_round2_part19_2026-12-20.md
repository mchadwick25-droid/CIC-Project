# Recheck of the don full-read fix round, part 19

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 saw `3fa0df13`; base of the pass `bf700a7e`. Records: don.contested.ministerial-purity, don.contested.parallel-hierarchy, don.contested.rebaptism-boundary, don.contested.refusal-against-recourse, don.contested.refusal-of-imperial-legitimacy, don.contested.rigor-against-reception, don.quote.deo-laudes, don.quote.donatus-quid-est-imperatori. All eight changed in this round.

VERDICT: PASS WITH NON-BLOCKING. Blocking findings: 0. Non-blocking findings: 2. Round 1 items checked: 7 blocking, 6 non-blocking, 1 faulty ruling, 0 dates; all 14 fixed. Other reviewers' items on these records: 4 checked, all fixed or rightly left.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | refusal-against-recourse (claim, held_against[1] and [3], concedes, divergence_partners[0], use_note, two loci) | yes | Optatus I.25, optatus_against-the-donatists.txt line 285 ("Yet Donatus thought well to appeal"); Answer to Petilian II.93.205, npnf104 line 17722 ("from the other you appealed to him"). No count is left in any field. |
| B2 | refusal-of-imperial-legitimacy (held_against[1], concedes, use_note.means) | yes | same passages; "the appeals to him after Rome and Arles" stands on line 17722 and Optatus line 285 |
| B3 | donatus-quid-est-imperatori (modern_lens_note) | yes | "for its own gain more than once"; same passages |
| B4 | donatus-quid-est-imperatori (modern_lens_note, "This record does not smooth that away") | yes, sentence deleted | OG-65, OG-73 |
| B5 | parallel-hierarchy (held_against[2], false limit "not as an argument but as a pun") | yes | npnf104 line 16657 ("the word 'catholic' is merely the Greek equivalent for entire or whole") |
| B6 | rigor-against-reception (held_against[0], "reordained" rule) | yes, in other words, and carried into `claim` and held_against[1] | On Baptism I.5.7, npnf104 lines 10910-10911 ("those whom Felicianus baptized in schism received true baptism"); Letter 185.17, lines 19493-19495. No "reordain" or "ordained again" left in the set. |
| B7 | rigor-against-reception (sources[0].locus, Cebarsussi sentence and line range) | yes | lines 10835-10838 ("not held by the Donatists themselves to have lost"), 10906-10907 ("sacrilegiously, to use the language of their own Council"), 10911-10912 ("what they themselves think that they conferred"). Range 10906-10912 is right. |
| N1 | parallel-hierarchy and rebaptism-boundary (pl11 "act 258") | yes ("act 251 in this printing") | pl11 line 129595, "251. Monianus episcopus dixit"; letter at 129600-129602 |
| N2 | parallel-hierarchy (held_against[2] and passio-donati locus, "the church") | yes, both places | monumenta pl8 lines 645-650, "qualis esse possit apostasia, si digne talis appellatur ... catholica ... ut eam vulgo dici fecisset catholicam" |
| N3 | ministerial-purity (held_against[4]) | yes | MATTER 18; no "only" |
| N4 | deo-laudes (body "The other three") | yes ("Further witnesses:") | body is citation only |
| N5 | rebaptism-boundary (use_note.not_for[2]) | yes | but see finding 2 |
| N6 / R-DL1 | deo-laudes (modern_lens_note, Deo gratias contrast) | yes, contrast taken out (MATTER 10) | cil8 line 3874 (editors' note); Optatus line 183 ("Thanks be to God") |
| Dates | none listed | n/a | Year counts compared between `bf700a7e` and `5e6a07e4` for all eight files. Every year lost since base stood in a body the earlier pass emptied or in a sentence round 1 judged; none is listed and none is missing from a front-matter field. |

Other reviewers' items on these records:

| Source | Record | Outcome |
|---|---|---|
| Parts 4, 7, 10, 11, 16 ("three times") | refusal-against-recourse, refusal-of-imperial-legitimacy | fixed (B1, B2) |
| Part 6 (concedes "survives", contradicted in part by I.5.7) | rigor-against-reception | fixed; see finding 1 on the new sentence |
| Part 2 (Deo gratias as the rival's word in use_note) | deo-laudes | fixed; `modern_rendering` never carried it |
| Part 18 ("the 279 was not found in the acts read here") | parallel-hierarchy | left, rightly: true of the acts (round 1 ruling); the Breviculus question is the lead's |

## Findings

### Non-blocking

**1. don.contested.rigor-against-reception, `held_against[4]`** (new sentence). Words: "Augustine reports only what they held of those Felicianus had baptized in schism - that the baptism was real but did them no good until they were received back." The report itself is true to On Baptism I.5.7, npnf104 lines 10911-10912: "what they themselves think that they conferred on those persons whom Felicianus baptized in schism ... that what they had received to no advantage in schism ... should be of profit to them". But "only" is too strong. In the same work the record cites (Answer to Petilian), Augustine also puts forward a motive for the reception: I.12.13, line 15531, "if, in receiving the followers of Maximianus, they made peace in behalf of their own unity", and I.13.14, line 15538, "If, in the interests of the unity of the party of Donatus, no one rebaptizes those who were baptized in a wicked schism". These are framed as Augustine's supposition, so the limit is not plainly false. Minimal fix: delete "only". The sentence then reads "Augustine reports what they held of those Felicianus had baptized in schism."

**2. don.contested.rebaptism-boundary, `concedes` (outside the diff) and `use_note.not_for[2]` (changed this round).** Words: concedes, "This communion did not repeat the baptism of those the Maximianist clergy had baptized in schism, without saying why, and nothing of that reasoning survives." not_for[2], "a claim that anyone can show the reasoning for not baptizing again those the Maximianist clergy had baptized". This record cites On Baptism at lines 10906-10911, and line 10911 begins Augustine's report of what they thought they conferred on those Felicianus baptized (it ends on line 10912, quoted in finding 1). In this same round don.contested.ministerial-purity (`concedes`, "beyond what Augustine reports they held of those baptized in schism") and don.contested.rigor-against-reception (`concedes`, held_against[4]) were changed to grant that report. The three records now tell the limit two ways. Minimal fix: concedes, "This communion did not repeat the baptism of those the Maximianist clergy had baptized in schism. We cannot show its own reasoning, beyond what Augustine reports it held: that the baptism was real but did them no good until they were received back." not_for[2], "a claim that anyone can show the communion's own reasoning, in its own words, for not baptizing again those the Maximianist clergy had baptized". The locus range may then read 10906-10912.

## New and changed sentences checked

- ministerial-purity held_against[1] (took back "with their rank"; baptism in schism accepted): lines 10835-10838, 10910-10911; Letter 185.17 lines 19493-19495. Fair, MATTER 8 shape. concedes ("beyond what Augustine reports they held"): lines 10911-10912. Fair. Locus range 10906-10912: words stand inside it. not_for[1]: fair.
- parallel-hierarchy held_against[2]: line 16657 and pl8 lines 645-650. Fair. The record no longer contradicts itself.
- rebaptism-boundary held_against[1] ("later received back ... those they had baptized in schism were not baptized again"): lines 10910-10911; 19493-19495. Fair. not_for[1]: fair. not_for[2]: see finding 2.
- refusal-against-recourse `claim` ("more than once"; "after Rome and Arles we appealed to him again"): Optatus line 285; npnf104 line 17722. Fair. MATTER 19 kept ("we", no named Donatus). MATTER 13 ("petitioned Julian to give back our seized church buildings"): line 17720, "Why did you seek to recover the basilicas from him?" Fair. No archivist words, no year after 439.
- refusal-of-imperial-legitimacy held_against[1] and concedes: same passages. Fair.
- rigor-against-reception `claim` ("We took Felicianus of Musti and Praetextatus of Assuris back later with their rank. We did not baptize again those they had baptized in schism."): Letter 185.17, lines 19493-19495, "received by them without degradation from their orders; and they did not venture to baptize a second time those whom the condemned ministers had baptized". Fair, MATTER 8 shape; no "council took them back"; no ordaining-again rule. held_against[0], [1]: fair. held_against[4]: finding 1. concedes ("can be shown beyond the decree Augustine quotes and what he reports of their view"): fair.
- deo-laudes modern_lens_note: the Deo gratias contrast is gone (MATTER 10); "the sign and token of the party" is attributed to the editors, cil8 line 3874 "signum ac tessera fuit Donatistarum". use_note.means ("on two pillars near Bagai and on three further stones"): matches the speaker line and the four CIL numbers. "Bagai" stood before this pass.
- donatus-quid-est-imperatori modern_lens_note: fair; no record talk left.
- No `sources` entry was added or removed in this round. No duplicate or malformed license line in any of the eight. No telling in this set.

## Self-consistency, each record read whole

All eight read whole after the fixes. Apart from finding 2, no record now contradicts itself or another in this set. "Unrepeated" for the clergy (ministerial-purity concedes; rigor-against-reception held_against[4], concedes, use_note.means) states a fact the texts bear (they kept their rank) and no rule; not a finding.

## The 20 matters in spoken fields

Spoken fields here are the six contested `claim` fields and the two quote records' `text`, `modern_lens_note` and `modern_rendering`. Matters touched: 1 (appeals), 5 (279 "by one count", "came", not "seated"), 8 (Maximianists), 10 (Deo laudes), 13 (Julian), 19 (the appealing Donatus). All agree with the shapes and the passages. No other matter is told in a spoken field of these records.

## For the project lead

- don.contested.parallel-hierarchy `divergence_partners[0]` says "two hundred and seventy-nine bishops" without "by one count" (MATTER 5). Not a spoken field.
- Still standing from round 1: out-of-scope loci (codex-theodosianus-book-16 in rebaptism-boundary and refusal-of-imperial-legitimacy; On Baptism Book II in refusal-against-recourse; Contra Cresconium in rigor-against-reception); deo-laudes `divergence_note` ("The one witness ... with no hostile hand" and "counterpart to the Catholic Deo gratias"); editors' place names in etic fields; Boyd and Title 6; a source record for the Ziwsa TEI file.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all eight files; each record read whole; each notes file's "Round 1 review fixes" read; `grep` of every round 1 review file for each id.
- Passages printed: npnf104 lines 10824-10840, 10905-10913, 15500-15545, 16657, 17717-17726; optatus_against-the-donatists.txt lines 280-288; monumenta pl8 lines 643-652; pl11 lines 129593-129603.
- Searches in the eight records: "three", "reordain", "reordin", "ordained again", "pieces of silver", "survive", "our record", "modern", "Deo gratias", "seated". Year counts per file at base and head.
- Not run: any gate tool (read-only recheck).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
