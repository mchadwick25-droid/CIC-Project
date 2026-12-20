# lpc full-read fix pass: review round 1, part 3 (gravity and story records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`. Read-only review. The only file written is this one.

VERDICT: REVISE (2 blocking, 6 non-blocking; 21 dates to restore; 13 rulings on unsettled items)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| lpc.gravity.conciliar-authority-theory | 4 (description x2, manifestations[1], not_for[2]) plus sources | Changes supported. One non-blocking finding (N3). |
| lpc.gravity.confessor-authority-vs-episcopal-peace | 4 (description x3, not_for[1]) plus sources | Changes supported. One non-blocking finding (N4). |
| lpc.gravity.penitential-discipline | 5 (description x3, manifestations[0], manifestations[2]) plus sources; 1 held | Changes supported. Removal of "our model way" warranted. No finding. |
| lpc.gravity.preaching-and-catechesis | 4 (description x2, manifestations[2]) plus sources | Changes supported, but the record still contradicts itself and keeps an unsupported ranking in its spoken name. B1, B2, N1, N2. One date to restore. |
| lpc.story.celerinus-writes-to-lucian | 8 (text x4, telling_long x4) | All supported. Fixes carried into every length that held the fault. No finding. |
| lpc.story.election-of-cyprian | 15 (years in all tellings and events; "Spain" to the three named churches; heart) | Place change and heart change supported. Years 248, 251, 257 removed only for resting on the editor: dates to restore. |
| lpc.story.numidicus | 1 (heart) | Supported. No finding. |
| lpc.story.the-death-of-cyprian | 5 (year 258 in four fields; one sentence removed) | Removal of the "not independent witnesses" sentence warranted. Year 258: dates to restore. |
| lpc.story.the-plague-and-the-enemies | 1 (modern_contrast) | Supported. "a few years later": date span to restore. |

Front matter on all nine: no confidence mark changed; `use_note.status` is `provisional` on each; body empty on each; `use_note.means` one sentence; `not_for` at most three lines; no record-talk word added in any changed emic spoken field (scanned every added line of the diff). `python -m engine.m10.cli records lpc` reports PASS.

## Findings

### B1. BLOCKING. lpc.gravity.preaching-and-catechesis, `name`
Words: "Preaching and Catechesis as the Primary Mode of Formation".
`name` is a spoken participant label for gravity records (engine/m1/spoken_fields.py, line 114: `"name": SpokenField("participant-label", "build_prompt's Gravities list + citation-card label fallback")`). "Primary" is a ranking. No passage the fixer or I read ranks preaching above other ways of forming believers. The record denies it itself: `classification: supporting`; `use_note.means` "Preaching and teaching brought the main concerns to believers but shape little alone"; `not_for[0]` "a claim that preaching and catechesis organize the world by themselves"; description paragraph 1 "It does not organize the world by itself". This pass removed the same ranking from paragraph 2 ("as its main task") but left it in the name.
Fix: "Preaching and Catechesis as a Mode of Formation".

### B2. BLOCKING. lpc.gravity.preaching-and-catechesis, `description` paragraph 2
Words after this pass: "The pastor's office leans on it. But nothing else leans on it the way three concerns do: the pastor's office, the discipline of penance, and keeping communion. It is the channel through which those concerns are taught and enforced."
Read plainly, this says three concerns lean on preaching, keeping communion among them, and that preaching is the channel for all three. The same record says the opposite twice. `not_for[1]`: "a claim that other concerns lean on it as they lean on the office, penance and communion". Description paragraph 3: "It supports three concerns: the pastor's office, the discipline of penance, and grace and human incapacity. No link has been shown with four others: keeping communion, ...". The second sentence was not changed, but the new first sentence now sits beside it and sharpens the misreading. The voice could say that keeping communion leans on preaching, which the record bars.
Fix: "The pastor's office leans on it. Other concerns do not lean on it the way they lean on three others: the pastor's office, the discipline of penance, and keeping communion. It is one channel through which the pastor's office and penance are taught."

### N1. NON-BLOCKING. lpc.gravity.preaching-and-catechesis, `description` paragraph 4
Words: "It also connects to every outside pressure that kept bearing on the world. These are the Valerianic persecution, the plague, the Donatist split, and the rival teachings of the Manichees and the Pelagians."
"every" with a closed list ("These are") leaves out two outside pressures this world names as forces of its own: the Decian persecution (lpc.force.decian-persecution-libelli-system) and the Vandal invasion (lpc.force.vandal-invasion-siege-of-hippo). The universal is a stretch in the paragraph this pass rewrote. The fixer marked the links FAIR but did not test "every".
Fix: "It also connects to outside pressures that kept bearing on the world. Among them are the Valerianic persecution, the plague, the Donatist split, and the rival teachings of the Manichees and the Pelagians."

### N2. NON-BLOCKING. lpc.gravity.preaching-and-catechesis, `sources[2]` to `sources[5]`
Four loci still read "see this record's own body text for the specific locus Doc_04/Doc_08 cite". This pass emptied the body, so they now point to nothing. The fixer flagged this under Not settled. It is a front-matter defect, not a spoken one.
Fix: give each an exact locus, or the work alone (for example "On the Catechising of the Uninstructed, the whole work").

### N3. NON-BLOCKING. lpc.gravity.conciliar-authority-theory, `description` last paragraph
New words: "But each of these reaches it mostly through bishops quoting texts to one another".
"to one another" is a new specific. Two of the four letters this pass added as support are not bishop to bishop. cic/texts/npnf101_augustine-confessions-letters.xml, lines 27545-27548 (Letter XLIII): "To Glorius, Eleusius, the Two Felixes, Grammaticus, and All Others to Whom This May Be Acceptable, My Lords Most Beloved and Worthy of Praise". Lines 29868-29869 (Letter LIV): "To His Beloved Son Januarius". Neither heading names the addressees as bishops. The old words ("someone quoting a text") did not have this problem. "mostly" softens it, so it is not blocking.
Fix: "But each of these reaches it mostly through what bishops wrote, not through pressure on how the church lived."

### N4. NON-BLOCKING. lpc.gravity.confessor-authority-vs-episcopal-peace, `description` paragraph 7
Words: "The forces around it hold the tension in place. ... The Valerianic persecution ended the phase in which the tension appears."
This pass rightly removed "kept the tension as it was" from the Valerian sentence (no passage shows the confessor tension under Valerian). The opening sentence still says all the forces hold the tension in place. One of them now only ends it. The paragraph is a little at odds with itself.
Fix: "The forces around it frame the tension."

### N5. NON-BLOCKING. lpc.figure.celerinus, `bridge_line` (unchanged record, second read)
Words: "He wept for his sister, who had sacrificed, and asked him to help restore her."
This pass changed the story's `text` from "His sister had sacrificed" to "It seemed plain to him that his sister had sacrificed", as a stretch on certainty. Its own grounds are cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 30574-30576 (Ep. XX.2): "for she has sacrificed and provoked our Lord, as seems manifest to us." The figure's spoken bridge line still gives the flat form. The same fact is now told two ways.
Fix: "He wept for his sister, who he believed had sacrificed, and asked him to help restore her."

### N6. NON-BLOCKING. lpc.figure.augustine, `names[1].name` (unchanged record, second read)
Words: "Augustinius of Hippo Regius, presbyter 391, bishop 395/396-430".
`names` is a spoken participant label (engine/m1/spoken_fields.py, line 153). "Augustinius" is a misspelling. The Latin form in the vendored Possidius and the record's own in-world name use "Augustine" or "Augustinus".
Fix: "Augustine of Hippo Regius, presbyter 391, bishop 395/396-430" (years left as they are, per the dates rule).

## Dates to restore

These were changed only because an editor or a standard chronology gives them. No vendored text I found contradicts any of them. Restore each as it was at the base until the project lead rules.

lpc.story.election-of-cyprian (old words from the diff):
1. `telling`: "In 248 Cyprian was chosen bishop of Carthage"
2. `telling`: "By 251 certain presbyters were renewing their old attack on him"
3. `telling`: "In 257 Cyprian and his fellow bishops wrote to the clergy and people in Spain." Restore the year only. Keep the new place words ("the churches of Legio, Asturica and Emerita"), because "Spain" is only in the editor's heading (anf05 line 37410).
4. `events[1].line`: "In 248, by God's judgment and the people's favor, Cyprian was chosen bishop of Carthage."
5. `events[5].line`: "In 251, in a letter to us, the people, Cyprian said ..."
6. `events[6].line`: "In 257 Cyprian and his fellow bishops wrote ..." (year only, as in 3)
7. `telling_short`: "In 248 Cyprian was chosen bishop of Carthage"
8. `telling_short`: "In 251 Cyprian wrote to us that some presbyters ..."
9. `telling_medium`: "In 248 Cyprian was chosen bishop of Carthage"
10. `telling_medium`: "By 251 certain presbyters were renewing their old attack on him"
11. `telling_medium`: "In 257 Cyprian and his fellow bishops told the church in Spain" (year only, as in 3)
12. `telling_long`: "In 248 Cyprian was chosen bishop of Carthage"
13. `telling_long`: "Three years later, in 251, certain presbyters of our church plotted ..."
14. `telling_long`: "In 257 Cyprian and his fellow bishops wrote to the clergy and people in Spain." (year only, as in 3)

lpc.story.the-death-of-cyprian:
15. `text`: "executed on 14 September 258"
16. `telling`: "put to death on 14 September, in the year 258"
17. `telling_long`: "put to death on 14 September, in the year 258"
18. `events[0].line`: "Cyprian was executed on 14 September 258."
19. `events[0].rests_on`: "executed on 14 September 258"

lpc.gravity.preaching-and-catechesis:
20. `manifestations[2]`: "Cyprian's treatise answering the plague of c. 249-262". Only the span is to be restored. The fixer's other change in this line ("not new structure" to "and with shared care as well") stands on Pontius 10 (anf05 lines 27982-27994) and should stay.

lpc.story.the-plague-and-the-enemies:
21. `modern_contrast`: "by a bishop who would himself be executed a few years later". The new words "banished and later executed" are supported (Pontius 11, anf05 line 28000: "Banishment followed these actions"). The lead may restore "a few years later" after "executed" if he rules for standard chronology.

## Rulings on the fixers' unsettled items

1. lpc.gravity.preaching-and-catechesis, `name` "Primary Mode of Formation": UNSUPPORTED (ranking). See B1. Fix: "Preaching and Catechesis as a Mode of Formation".
2. lpc.gravity.preaching-and-catechesis, the four loci that point to the empty body: not a spoken sentence. See N2.
3. lpc.gravity.confessor-authority-vs-episcopal-peace, description paragraph 1: "what we know rests mainly on one set of writings, Cyprian's letters", while De Lapsis is a treatise: FAIR. "mainly" holds. Letters XX and XXI are in Cyprian's letter collection but are not by him. If the lead wants it exact: "what we know rests mainly on Cyprian's writings and the letters kept among them."
4. lpc.gravity.penitential-discipline, "The Decian persecution" as a label: FAIR. Beyond Prosper, Augustine himself, a voice of this world, counts the persecutions and names Decius. cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, line 37347: "the seventh by Decius".
5. lpc.gravity.conciliar-authority-theory, `divergence_note`: not spoken. Policy, for the lead.
6. lpc.gravity.conciliar-authority-theory, "we/our" voice in an `etic` record: policy, for the lead.
7. lpc.gravity.confessor-authority-vs-episcopal-peace, the same voice question: policy, for the lead.
8. lpc.gravity.penitential-discipline, the same voice question: policy, for the lead.
9. lpc.story.election-of-cyprian, `use_note.years` 248 to 257: dates question, for the lead.
10. lpc.story.the-death-of-cyprian, `use_note.years` 258: dates question, for the lead.
11. lpc.story.celerinus-writes-to-lucian, lpc.story.numidicus, lpc.story.the-plague-and-the-enemies: the fixer listed nothing.
12. lpc.figure.celerinus, `dates.display` "his own sister and two other women": not a spoken field (figure spoken fields are `names` and `bridge_line`). On the text it is FAIR as a count of three women and UNCLEAR on whether the sister is one of Numeria and Candida. Ep. XX.2 (anf05 lines 30573-30584) speaks of "my sister" and then of "our sisters ... Numeria and Candida". The display does not say she is one of them, so it stands. For the lead only if `dates` is ever voiced.
13. lpc.figure.pontius, `dates.display` "the first Christian biography": UNSUPPORTED (ranking). Not spoken. The only ancient notice I found, Jerome, De viris illustribus 68 (cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt, lines 57618-57621), says Pontius "egregium volumen vitae et passionis Cypriani reliquit" and calls it nothing first. If `dates` is ever voiced, cut "the first Christian biography".

## Second read of unchanged records

The three I read sentence by sentence: lpc.figure.celerinus, lpc.figure.augustine, lpc.story.hundred-thousand-sesterces. I chose these because of a limit claim ("Cyprian never wrote again about the outcome"), a consistency risk with this pass's own change (the Celerinus bridge line), and the Augustine figure's double-election and death claims. I also checked lpc.figure.pontius's spoken fields (supported: Pontius 12, anf05 lines 28055-28058).

- lpc.figure.celerinus: `bridge_line` first sentence supported (Ep. XX.1, anf05 lines 30536-30541 and 30554-30556, his own "purple confession"; Ep. XX.3, line 30600, Lucian in prison). Second sentence: N5.
- lpc.figure.augustine: `bridge_line` supported. Possidius IV, cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 1817 ("while he wept freely") and 1863. Possidius VIII, lines 2131-2142: all "clamored", "the presbyter refused to accept the episcopate ... under compulsion and constraint he yielded". Possidius 29 and 31, lines 4147-4148 ("in the third month of the siege he succumbed to fever") and 4925-4929 (penitential psalms on the wall, "he wept freely and constantly"). `names[1]`: N6.
- lpc.story.hundred-thousand-sesterces: every spoken sentence (text, telling, telling_short, telling_medium, telling_long, heart, tellable_as) checked against Ep. LIX, anf05 lines 36007-36108. All supported or fair, including the eight names, "not love only, but also religion", Gal. 3:27, "who suffers these things to happen for this reason, that our faith may be tried", the virgins, the brotherhood giving "promptly and willingly and liberally", and the sum collected "by the contributions of the clergy and people". The editor's dollar figure (lines 36083-36086) is not voiced. The limit in `absent_detail` (not a spoken field) is true as tested: I found no later letter in anf05 on the outcome of this ransom. No finding.

## For the project lead

- Dates rule: 21 date items above wait on your ruling. Several unchanged records in the world still voice the same years (for example lpc.figure.cyprian `dates.display`, "executed under the emperor Valerian in 258"; lpc.figure.pontius "258"). Once you rule, the stories and the figures should be brought into line together.
- Etic records written in "we/our" (all four gravity records here): a voice-policy question the fixers left alone.
- lpc.story.the-death-of-cyprian: the removed sentence "On the sentence the two texts are not independent witnesses" was a judgment no text makes. Removal is right. For the record: Pontius himself points to written Acts of Cyprian's first hearing. anf05 lines 28002-28004 (Pontius 11): "And what God's priest replied to the interrogation of the proconsul, there are Acts which relate." That shows Pontius knew such Acts. It does not by itself show he copied the sentence from them.
- lpc.figure.pontius `dates.display` "the first Christian biography" (ruling 13) and lpc.figure.cyprian `dates.display` "over the recorded opposition of five presbyters" are unspoken today. The second is fair synthesis of Ep. XXXIX.1 and 3 (anf05 lines 32369-32373, "ancient venom against my episcopate, that is, against your suffrage", and 32404-32406, "the five presbyters, linked with Felicissimus"). Pontius 5 does not give a number.

## What was searched

- `git diff` base..HEAD for all nine changed records; each read whole in the working tree; each fixer notes file read.
- Passages opened and read: anf05 Pontius 5, 9-12, 15-18 (lines 27815-28075, 28160-28303); Epistles IX, X, XIV, XX, XXI, XXXIV, XXXIX, LI, LIX, LXVII; On the Lapsed 1 and 20; On the Mortality heading; Seventh Council preface (lines 56848-56888). npnf101 Letters XLIII and LIV (headings and SS19 and SS1). npnf104 On Baptism II.3.4 and every "plenary" line in lines 10756-15292 (found in all seven books, at lines 10933 to 15264). npnf102 line 37347. Possidius VIII, 29, 31. Jerome De viris illustribus 68 in the PL 23 file.
- Searches: "Decius" in anf05, Hartel CSEL 3 pars 1-2 and npnf102; "Curubis" in anf05; "Pontius" across cic/texts (file list) and in the Jerome file; "Glorius" and "Januarius" in npnf101; record-talk words in every added diff line of the nine records; "own body text" in all eighteen records; spoken-field registry in engine/m1/spoken_fields.py.
- Gate: `python -m engine.m10.cli records lpc` (PASS). Readability of three new gravity passages with `engine.m1.gates.grade_text` (FK 7.6 to 9.7, FRE 62.6 to 66.4).
- Not checked: the four Augustine catechetical and sermon loci of the preaching record (their sentences did not change); the full Latin Augustine corpus for the "no confessor authority in Augustine's years" limit (the fixer's search of the English volumes stands, and the sentence is hedged "that we have read").


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
