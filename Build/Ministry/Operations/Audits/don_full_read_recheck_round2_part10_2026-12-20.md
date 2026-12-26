# Don full-read recheck, round 2, part 10 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Range read: `git diff 3fa0df13 5e6a07e4` for the eight records in `don_N10.txt`; dates checked with `git diff bf700a7e 5e6a07e4`. Round 1 file: `don_full_read_review_round1_part10_2026-12-20.md`. The fix round changed seven of the eight records (`don.force.sustained-purity-and-rebaptism` was left as it was). No other round 1 file names any of these eight records.

VERDICT: REVISE. Blocking 2 (1 outside the diff, 1 in a notes line range). Non-blocking 0. All 8 round 1 findings and both faulty rulings are fixed. Dates to restore: 0.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (B) | transmission-hostile-manuscript-tradition | yes | pl8 303-340 file lines 1267-1272; source record `don.source.acta-saturnini-abitinian-martyrs` (contested) |
| Finding 2 (B) | transmission-through-hostile-hands | yes | same; wording matches matter 17's shape word for word |
| Finding 3 (B) | transmission-through-hostile-hands | yes | "How we lived with this is hard for you to see now. Our own people seldom speak of it." No archivist word in the changed sentences |
| Finding 4 (B) / ruling 2 | transmission-caecilianist-victory | yes (other words) | new sentence states no causal link; it matches the twins' kept sentence and rests on the record's own next paragraph (quotation inside Optatus and Augustine) |
| Finding 5 (NB) | transmission-through-hostile-hands | yes | "Together they are rare and of great worth to us." |
| Finding 6 (NB) | sustained-purity-rebaptism-practice | yes | npnf104 line 15518 (Book I ch. 11 heading), lines 15520-15521, Augustine's own words |
| Finding 7 (NB) | figure.augustine | yes (other words) | npnf104 lines 17720-17723 (II ch. 93 sec. 205); line 17726 "Christian emperors decide against your wishes"; dating c. 400-402 at lines 10278-10279 |
| Finding 8 (NB) | vandal-capture-of-carthage | yes (other words) | locus now says Optatus tells the judgments and our appeals, and does not tell the removal in 439; true of Optatus I.22-25 (lines 283-287) |
| Ruling 1 | oscillating-imperial-policy | not faulty | stands on Boyd (round 1) |
| Ruling 3 | transmission-through-hostile-hands | for the lead | not re-raised |
| Ruling 4 | figure.augustine | not checked by either round | not spoken |
| Matter 1 (consistency) | oscillating-imperial-policy | yes | "more than once ... Among those times were 313 and the years just after, 361, and the 390s." Fits the shape; Optatus lines 285-287, Appendix V line 7135 |
| Matter 18 (applied by fixer) | hostile-manuscript, hostile-hands | yes | npnf104 lines 15763-15768: "I will set down the words of his epistle under his name"; "Petilianus, a bishop, to his well-beloved brethren, fellow-priests, and deacons" |
| Dates | all eight | none to restore | year diffs bf700a7e to HEAD show only body-text years removed (not spoken); every spoken year stands |

## Findings

### 1. BLOCKING (outside the diff; false limit). don.force.transmission-through-hostile-hands and don.force.transmission-hostile-manuscript-tradition, `description`
Words (both records, same sentence): "What survives is only the martyr cult's narrative response to that repression." (hostile-hands line 56-57; hostile-manuscript lines 41-42). The sentence sits beside lines this round rewrapped and next to the Petilian sentence this round rewrote.
Passage: the records' own cited source, Answer to Petilian II ch. 93, `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, line 17760, quotes Petilian: "Macarius perished, Ursacius perished, and all your counts perished in like manner, by the vengeance of God". Line 17757 quotes him on Ursacius: "For Ursacius was slain in a battle with the barbarians". So a Donatist answer to the Macarian repression stands outside the martyr texts, in Petilian's letter.
Why: "only" is a false limit a vendored text contradicts. In the emic record it also speaks as if we had nothing else to say of those years.
Minimal fix (both records): "What survives is mostly the martyr cult's narrative response to that repression." The word "survives" in the emic record stays with ruling 3 for the lead.

### 2. BLOCKING (line range). Notes file for don.figure.augustine, "Round 1 review fixes"
Words: "npnf104, Answer to Petilian II ch. 93 (heading line 17608), sec. 205, lines 17720-17722: "Constantine ... deciding most justly on behalf of His unity" and "Constantine ordered that the basilicas should be taken from you, Julian that they should be restored"".
Passage: "deciding most justly" is at line 17721. "Constantine ordered that the basilicas should be taken from you" is at line 17723, outside the range.
Minimal fix: give the range as lines 17720-17723. The record's own locus carries no line number and is true.

## Checks that passed (changed sentences)
- don.force.oscillating-imperial-policy: no count; three cases framed as examples; years kept.
- don.force.sustained-purity-rebaptism-practice: locus clause now names Augustine's answer for Book I ch. 11; no duplicate entry; license `public-domain` as on the other three don entries for this source.
- don.force.transmission-caecilianist-victory: "Nearly all the writings that came down from this world passed through that party's hands." No ranking or link added.
- don.force.transmission-hostile-manuscript-tradition (etic): Acts of Saturninus hedged ("their teller may not have been of this world"); Latin at lines 1267-1272 bears "so they would not fade" and "tell holy communion from profane". New locus clause Book II ch. 1 checked (lines 15763-15768). Book III ch. 40 clause checked: line 18863, "he has added the two words which he accused me of having suppressed".
- don.force.transmission-through-hostile-hands (emic): new sentences carry no archivist word, no scholar, no "modern". Matter 17 shape exact. New locus clause as above.
- don.force.vandal-capture-of-carthage: locus only; true.
- don.figure.augustine: bridge_line new sentence true ("emperors'" plural stands on line 17726); new locus quotes "most justly" (line 17721); body removed and kept verbatim in the notes (not spoken).
- Licenses: no license line moved; no duplicate entry; every entry has `source_id` and `locus`.
- Notes line ranges checked and correct: 15518, 15520-15521, 15762-15768, 1266-1272, 263-287 (appeal at 285-287), 7133-7137 (7135), 17720-17722 for the Julian petition (17720), 10278-10279, 15763, pl11 lines 117590, 118192, 118247 ("Petilianus episcopus dixit"), Boyd 6813-6816.

## Matters several records tell (spoken fields, all eight records)
- 1 (appeals): oscillating fits. No other record of mine counts appeals.
- 2 (Tyconius): only in etic manifestations and in "Tyconius's Liber Regularum" as a named remainder. No praise in our voice.
- 3 (Macrobius): named only as a text in an etic record. Fits.
- 8 (Maximianists): purity twins say "Augustine says we took Felicianus and Praetextatus back. We did not baptize again the people they had baptized". Fits; no "ordained again".
- 10 (Deo laudes): stone acclamation named; no contrast told. Fits.
- 13 (Julian): oscillating "Julian granted toleration and gave back our basilicas"; true on line 17723. Not against the shape.
- 17 (Acts of Saturninus): both twins hedged. Fits.
- 18 (Petilian): spoken fields fit in all records. Purity twins: "quoted in Augustine's reply, speaks of it too" (no "only").
- 20 (limits): changed sentences fit. Unchanged "survives" sentences in the emic hostile-hands record are under ruling 3 (for the lead); finding 1 is about "only", not about that word.

## For the project lead
- Locus labels and divergence notes that still say Petilian survives "only" inside Augustine (matter 18), against the acts of 411: hostile-manuscript (`augustine-answer-to-letters-of-petilian` locus), hostile-hands (`augustine-answer-to-petilian` locus), sustained-purity-and-rebaptism (`petilian-of-constantina-letters` locus "surviving only inside their own refutation"; divergence_note "survive ONLY").
- don.force.transmission-through-hostile-hands (emic) still says "reaches us", "reached us" and "survives" in unchanged sentences (ruling 3). The world file lists "reaches us" and "survives" among the horizon gate's terms; if the gate passes them here, the waiver should be named.
- don.force.transmission-caecilianist-victory `name` still carries the causal thesis ("... Victory Determines What Survives").
- Body text: the fixer cut the body of don.figure.augustine; don.force.vandal-capture-of-carthage keeps its body. Not spoken either way.
- Possible widening, as round 1 and the fixer noted: Boyd lines 6813-6816 as the citation for the Vandal end.

## What was searched
- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for each of the eight records; each record read whole at HEAD; each notes file's "Round 1 review fixes" read.
- `grep -n "<id>"` over all round 1 review files for each id (none outside part 10).
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: lines 10276-10280, 15516-15522, 15760-15779, 17716-17726, 17748-17760, 18548-18617, 18857-18863; greps for "two words", "Macarius", "emperors".
- `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`: lines 1262-1274.
- `cic/texts/optatus_against-the-donatists.txt`: lines 283-287, 7135.
- `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`: lines 117590, 118192, 118247.
- `cic/texts/boyd_ecclesiastical-edicts-theodosian-code_1905.txt`: lines 6812-6816.
- Source records: augustine-answer-to-petilian, augustine-answer-to-letters-of-petilian, petilian-of-constantina-letters-quoted, npnf104-prolegomena-analysis; license values counted across `records/don`.
- `engine/m1/spoken_fields.py` lines 140-155 (force `name`, `description`; figure `names`, `bridge_line`).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
