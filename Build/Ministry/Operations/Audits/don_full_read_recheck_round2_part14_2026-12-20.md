# Independent review, round 2 (targeted recheck), part 14: don full read (round 1 saw 3fa0df13, head 5e6a07e4, base bf700a7e)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE. 1 blocking finding, 2 non-blocking findings. All 12 round 1 findings and the one faulty ruling are fixed. Dates to restore: none were listed, and none were lost.

Records in this part: don.figure.tyconius, don.story.acta-purgationis-felicis, don.story.bagai-reconciliation, don.story.conference-of-carthage-411, don.story.council-of-cirta, don.story.gesta-apud-zenophilum, don.story.lucilla-affair, don.story.lucilla-consecration-dispute. The fix round changed six of them (not conference-of-carthage-411 or lucilla-consecration-dispute). I read all eight whole.

## Round 1 items

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (B) | acta-purgationis-felicis | `text` "a single accusation" | yes | Optatus I.19, optatus_against-the-donatists.txt line 217; Acta Saturnini, monumenta-vetera-donatistarum-303-340_migne-pl8.txt lines 2144-2148. New words: "At the root of our case against Caecilian lay an accusation". |
| R1-2 (B) | gesta-apud-zenophilum | `absent_detail` "His own words come only secondhand" | yes | Appendix II lines 6014-6022 (Acts read aloud), 6062, 6080 ("Silvanus said"), 6354-6372 (Victor of Samsuricum: "From Silvanus the Bishop", "In the basilica"). |
| R1-3 (B) | gesta-apud-zenophilum | `absent_detail` "Nor is there any account from our own side of what the money was for"; `not_for` line 3 | yes, both fields | Appendix II line 6198. Now agrees with lucilla-affair. This was also the faulty ruling; it is withdrawn in the notes. |
| R1-4 (B) | lucilla-affair | `telling` "From a crowded meeting" | yes ("At" restored, nothing else in the telling changed) | Optatus I.19, line 213. |
| R1-5 (B) | figure.tyconius | `bridge_line` "He would not." | yes (deleted) | Contra ep. Parm. I.1, Petschenig lines 2183-2187. |
| R1-6 | bagai-reconciliation | `absent_detail` first sentence | yes | npnf104 lines 15503-15514. |
| R1-7 | council-of-cirta | `absent_detail` quoted span set beside "the minutes" | yes | Appendix XI lines 7318-7324 ("They have God, to whom they must render their account."); Optatus I.14 line 183. "left the case to God" is fair for the minutes' answer. |
| R1-8 | council-of-cirta | `sources[0].locus` "all sit down" | yes ("Secundus bids them sit") | Appendix XI lines 7324-7328 ("You know and God knows. Sit down."). |
| R1-9 | gesta-apud-zenophilum | `text` first sentence | yes, in other words | Appendix II lines 5944-5972: Zenophilus first asks Victor's name, station and rank, then "what was the cause of the dissension amongst Christians?". "Early in it he asked" is exact. |
| R1-10 | lucilla-affair | `telling` bone kissed as fact | left (lead's, as round 1 ruled) | Optatus I.16, line 199, "It was said that she kissed a bone". |
| R1-11 | figure.tyconius | `bridge_line` "The one theologian" | yes | Burkitt's edition is vendored whole (cic/texts/tyconius_liber-regularum_burkitt1894.txt). |
| R1-12 | figure.tyconius | `sources[2].locus` | yes ("Augustine's own use of the seven Rules") | don.source.augustine-de-doctrina-christiana-iii, divergence_note: "Licensed NARROWLY for the influence claim". License public-domain, as the other don entry for that source. |
| Dates | all | none listed | n/a | `git diff bf700a7e 5e6a07e4` on all eight files: no year or span removed. |
| P19 | bagai-reconciliation | `text` "exactly as they had been ordained under the schism the council had just condemned in the harshest terms it had" | yes | npnf104 lines 15508-15514 (the two "counted among the twelve ordainers of Maximianus"; Optatus Gildonianus "sucking back Felicianus and Praetextatus once again"); On Baptism I.5.7, line 10906 ("their restoration after they had been condemned"). "later" and "into full office" fit matter 8. |
| P19 | bagai-reconciliation | `text` "most fiercely" | yes ("the party that preached it") | ranking removed. |
| P1 | bagai-reconciliation | "bishop of ours" checked for Macrobius | yes (no change needed) | The words name Optatus Gildonianus, npnf104 line 15514. |
| P13 | gesta-apud-zenophilum | "in the same terms" (matter 14) | yes | Line 6204 (first letter: "are true"); line 6208 (to the clergy and elders: "Be careful that no one knows the story of this conspiracy"); note 52, line 6966 (Du Pin's emendation in the second letter). |
| P13 | council-of-cirta | "only through Optatus" (matter 7) | yes (no such sentence) | `telling` "Optatus tells the story of that meeting in his books against us" is not exclusive. |
| P17 | figure.tyconius | cause of condemnation | yes (no change needed) | `bridge_line` gives no cause and keeps "is reported". |

## Findings

### Blocking

1. don.story.bagai-reconciliation, `telling` (recorded audio), paragraph 2, unchanged this round: "Three hundred and ten of our bishops met there and condemned the followers of Maximian in the harshest terms they had."
   - Matter 8 gives the shape "condemned Maximian's ordainers in harsh words". "The harshest terms they had" is a ranking no passage gives. Augustine, who quotes the decree, says only: npnf104_augustine-anti-manichaean-anti-donatist.xml line 15512, "For in it they speak in the following terms of the followers of Maximianus", and line 15514, "In such gross terms indeed, do they insult those who were guilty of schism from their body". No text compares this decree with any other words of ours.
   - The fix round already cut the same ranking from this record's `text` ("in the harshest terms it had", "most fiercely") as a stretch. So the telling now tells the matter one way and the text another.
   - Minimal fix, fewest words in the telling: change "in the harshest terms they had" to "in harsh terms". The sentence then reads: "Three hundred and ten of our bishops met there and condemned the followers of Maximian in harsh terms."

### Non-blocking

2. don.story.gesta-apud-zenophilum, `text`, paragraph 3 (a paragraph this round changed; this sentence itself untouched): "Letters were read into the record, and the letters are what a modern reader will find hardest." "modern" stands in an emic spoken field that is not `modern_contrast`. The brief lists this as a finding. Nothing in it is untrue. Minimal fix: "Letters were read into the record, and the letters are the hardest part to hear."

3. don.story.lucilla-affair, `absent_detail` (outside the diff; checked under matter 20): "Lucilla left no text and no one asked her what she thought she was doing. ... her own account of the rebuke, of the money, and of Majorinus does not exist." Matter 20 says limits are told as what we can show or tell, never as what the tradition lacked. "does not exist" tells a lack. "no one asked her" claims more than any passage I read gives (Optatus I.16-19, lines 199-217, says nothing of anyone asking her). Minimal fix: "We cannot give you Lucilla's own words. What we can tell of her comes from those who blamed her for the schism. We cannot show you her own account of the rebuke, of the money, or of Majorinus. We tell little of these events in our own words."

## The matters several records tell (all eight records)

- Matter 2 (Tyconius), figure.tyconius `bridge_line`: "he was told to stop" fits Parmenian's warning (Petschenig line 2187, "ammonens ne facere auderet"); "He is reported to have been condemned by his own side" fits "perhibent esse damnatum" (line 2184); "he never went over to the other side" fits "He did not leave us". No praise or ranking is left. No "would not", "did not recant" or "silenced".
- Matter 4 (money): every spoken field in gesta, lucilla-affair and lucilla-consecration-dispute says "pieces of money" (line 6198). Mensurius's "gold and silver" ornaments are Optatus I.17 (line 203) and right.
- Matter 5 (411): no spoken field gives "seated"; the `text` says "Our bishops stood while he sat". `use_note.means` now has "by one count 279".
- Matter 7 (Cirta): no "only through Optatus" in any spoken field.
- Matter 8 (Maximianists): "later" now in `text` and `telling`; no field makes "ordained again" our rule; "without reordination" and "Neither was baptized again or ordained again" speak of the two men, which the brief allows. "Cebarsussi", "a deacon named Maximian" and "three hundred and ten" stand as before (lead's question). The one fault left is finding 1.
- Matter 12 (persecutions): no count, no "second".
- Matter 14 (Silvanus, Purpurius): gesta `text` and `telling` now fit the shape. No record says Silvanus handed over books; Victor's "He did betray, but not in my presence" (line 6234) is told as Victor's word.
- Matter 18 (Petilian): conference-of-carthage-411 gives him his own words in the acts of 411. No hostile-text limit.
- Matter 20 (limits): finding 3. The new limits this round wrote ("we can give you only", "We tell little, in our own words") are in the community's own words.
- Matters 1, 3, 6, 9, 10, 11, 13, 15, 16, 17 and 19 are not told in these eight records.

## New and changed sentences (step 5)

- acta `text` first sentence: fair; no universal left.
- bagai `text` paragraph 3 and last sentence, `absent_detail`: checked above; true to npnf104 lines 15503-15522 and 10906.
- cirta `absent_detail`, `sources[0].locus`: checked above. No quoted span left in the `absent_detail`.
- gesta `text` first two sentences, paragraph 3 sentence on the clergy and elders, `absent_detail`, `not_for` line 3: checked above.
- lucilla-affair `telling`: "At" restored; no other word changed.
- tyconius `bridge_line`, `sources[2].locus`: checked above. The body build note was cut; no spoken field.
- No new or changed locus gives line numbers. No duplicate or malformed `sources` entry. No new source entry was added in this round. No modern scholar named in an emic spoken field. No year after 439 added.

## For the project lead

- bagai-reconciliation `text` paragraph 2, "A much larger council": no in-scope text gives the size of the Cebarsussi assembly (fixer's note). Unchanged.
- Build fields still at odds with corrected spoken fields: bagai-reconciliation `divergence_note` ("no account of the affair from our own side survives"); lucilla-affair `divergence_note` ("No account ... survives"); conference-of-carthage-411 `divergence_note` ("The two bishop-counts do not agree"; "The verdict is NOT part of what was read") and `retrieval.prefer_instead`; gesta-apud-zenophilum `divergence_note` ("survives") and `retrieval.retrieve_when` ("two independent sources"); acta-purgationis-felicis `retrieval.retrieve_when` ("the root of the whole dispute"); figure.tyconius `sources[0].locus` ("that survives on its own terms") and `dates.display` ("never suppressed").
- lucilla-affair `telling` states the kissing of the bone as fact (round 1 finding 10).
- Whether Contra ep. Parm. I.1 (Parmenian's rebuke) is in scope (parts 13 and 14 of round 1). The source record's "Parmenian's own position" reads to me as covering it.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all eight records; each record read whole at 5e6a07e4.
- Notes files, section "Round 1 review fixes", for the six changed records.
- `grep` of every round 1 review file for the eight ids (parts 1, 13, 17, 19 raise items here).
- cic/texts/optatus_against-the-donatists.txt: I.14 (lines 180-185), I.16-19 (lines 199-217), Appendix II (lines 5933-6450), Appendix XI (lines 7225-7332).
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml: On Baptism I.5.7 (lines 10900-10912); Answer to Petilian I.10.11-I.11.12 (lines 15503-15522).
- Source records: augustine-de-doctrina-christiana-iii, tyconius-liber-regularum; license values for the De Doctrina entries across records/don.
- `grep` across the eight records for "modern", "survive", "our record", "reaches us", "come down", "evidence", "to this day".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
