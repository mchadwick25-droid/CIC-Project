# Desert full read: round 3 targeted recheck of the round 2 fix diff

Reviewer: independent Opus review, round 3 (targeted recheck of the round 2 fix diff)

Scope: `git diff 2cec904c 214f4d66 -- records/desert` (14 records, 21 changed lines), on branch `claude/records-full-read-desert` at `214f4d66`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 4 non-blocking). The one round 2 blocking finding (part 14, finding 1) is fixed. Thirteen of the fourteen round 2 findings applied in this diff are fully fixed; one (part 1, finding 2) is partly fixed.

## Table of changed records

| Record | Round 2 finding | Fixed? | Passage checked |
|---|---|---|---|
| desert.contested.alexandria-continuity | part 12 F1: Basil and Gregory loci sat under the Praktikos entry, which named no Praktikos passage | yes (see finding 4 on new wording) | clarke line 457; npnf202 lines 13527-13529 (Book IV, div2 at line 12220); dysinger lines 187-196 |
| desert.demo.identity-collision-womens-authority | part 11 F1: tell Paphnutius's answer | yes (see finding 2 on wording) | Budge vol. 2 line 620 |
| desert.dw.grace-and-effort | part 1 F1: "He" could be heard as Chaeremon | yes | as in round 2 (npnf211 lines 36709-36745); record read whole |
| desert.dw.jesus | part 1 F2: SS79 cited twice | partly (finding 1) | npnf204 lines 33132-33184 |
| desert.gravity.authority-tension | part 7 F1: "nothing done" is on line 204, not 200 | yes | Schodde lines 174, 186-206 (Part II from line 186 to line 206) |
| desert.gravity.elder-authority | part 7 F1, F2, F3 | yes (see finding 3 on `not_for`) | Schodde lines 200, 204; npnf211 lines 18530-18531, 18729-18731 |
| desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus | part 14 F1 (BLOCKING): "fourth-century Egyptian sayings"; part 14 F2: book does not open with the letter | yes, both | Budge vol. 2 lines 50-56, 392; clarke lines 164-185 |
| desert.quote.eight-principal-faults | part 15 F1: "the same list" heard as the same order | yes | npnf211 lines 30132-30137, 30914-30916; dysinger lines 187-196 |
| desert.quote.he-puts-into-us-the-beginnings | part 15 F2: line range | yes | npnf211 lines 38580-38592 |
| desert.quote.origen-to-gregory-handmaidens | part 16 F1: learned monks held to Origen on what | yes | npnf202 lines 17670-17682 |
| desert.story.kellia-day | part 10 F1: sec. 103 is the Great Sabbath, not a weekly meal | yes | Budge vol. 2 lines 226, 262, 1072, 2442, 2810 |
| desert.term.hesychia | part 3 F1: name Abbot Isaac | yes | npnf211 line 35878; lines 36334-36343 |
| desert.term.koinonia | part 4 F1: the five thousand is the same telling | yes | Schodde lines 34-40, 148, 182; clarke line 404 |
| desert.core.desert | part 13 F1: the faith-to-love ladder is given as the fathers' words | yes | dysinger lines 158-165 |

## Findings

### 1. NON-BLOCKING. desert.dw.jesus, `sources`, Life of Antony locus (round 2 part 1 F2 partly fixed)

Words: "SS79-80 - what the Cross changed, and Christ as the one who works the healings: since the Cross arose the knowledge of God shines, self-control and virginity appear, and death is despised (lines 33132-33149)".

Passage: cic/texts/npnf204_athanasius-select-works-letters.xml. Line 33132 opens SS79 ("79. 'Tell us therefore where your oracles"). SS80 starts at line 33151 (`n="80"`) and line 33153 ("80. 'And these signs are sufficient"). The healing claim is at lines 33164-33171: "signed the sufferers two or three times with the sign of the Cross. And immediately the men stood up whole" (33164-33165), "the doers of these things, but it is Christ who worketh them by means / of those who believe on Him" (33170-33171).

Why: The two items were joined, so SS79 now stands once. But the line range stops at 33149, the end of SS79. The words "Christ as the one who works the healings" are SS80 and lie outside the lines the locus gives. Round 2 asked to widen the lines if SS80 ran past 33149; that part was not done. The section numbers are right, so nothing is misattributed.

Minimal fix: change "(lines 33132-33149)" to "(lines 33132-33171)".

### 2. NON-BLOCKING. desert.demo.identity-collision-womens-authority, `exchange[1].text`, new sentence

Words: "He answered that he was doing God's work and cared nothing for what men said."

Passage: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 620: "Abbâ Paphnutius saith, “Paphnutius is here doing the work of God, and I have no concern whatsoever about man.”"

Why: The fix tells his answer, as round 2 asked, and the record's locus gives it truly ("has no concern about man"). But "what men said" adds an object the saying does not have. Paphnutius says he has no concern about man at all. Sarah's question is about his brother being reviled, so "what men said" narrows his answer to ignoring the talk. That makes his reply sound like a refusal of gossip. The saying is wider: he does not concern himself with men, his brother's plight included. That is the very point Sarah presses. The new sentence is a fair gist, not false, but a closer one costs nothing.

Minimal fix: "He answered that he was doing God's work and had no concern for men."

### 3. NON-BLOCKING. desert.gravity.elder-authority, `description` against `use_note.not_for[1]`

Words: description (new): "Here the Abbot gave the elder his charge. So the bond sat inside the Rule's order." not_for: "Presenting elder authority as a conferred office".

Passage: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 18729-18731: "he is handed over to another Elder, who is placed over ten of the juniors, who are entrusted to him by the Abbot, and whom he both teaches and governs".

Why: The new sentences are true to IV.7 and do what round 2 asked: they tie the cenobitic case to the Rule. The description now says plainly that in that strand the Abbot gave the elder his charge. The `not_for` line still bars "elder authority as a conferred office" with no limit. Read side by side, a retrieval reader may take the guard to forbid what the description now says. The guard is true for the solitary and semi-solitary strands, which is what it is meant to protect.

Minimal fix: make `not_for[1]` read "Presenting elder authority as a conferred office outside the Rule".

### 4. NON-BLOCKING. desert.contested.alexandria-continuity, `sources`, `desert.source.evagrius-praktikos` locus (new wording)

Words: "its writer's formation under Basil and Gregory of Nazianzus is told by Palladius and Socrates (the entries above)".

Passages: cic/texts/palladius_lausiac-history_clarke1918.txt, line 457: "He was ordained reader by the holy Basil ... Gregory Nazianzea the bishop ... ordained him deacon." cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13527-13529: "became a disciple of these men, acquired from them the philosophy of deeds, whereas he had previously known that which consisted in words only. He was ordained deacon at Constantinople by Gregory of Nazianzus".

Why: The move round 2 asked for is done. The Palladius entry (line 457) and the Socrates entry (Book IV, ch. XXIII, lines 13527-13529) now hold the ordination, and both line ranges hold the words. The Praktikos entry now cites Praktikos 6 (lines 187-196, "[6]" to "eighth, pride."), and its cc-by-4.0 line now sits over a Praktikos passage. But the two passages tell of ordination by Basil and Gregory, not formation under them. Socrates, in the very lines cited, puts his formation in deeds with the Egyptian monks ("became a disciple of these men, acquired from them the philosophy of deeds"). So "formation under Basil and Gregory" claims more than the passages give. The locus is not spoken, and the record's claim and `concedes` do not rest on it, so this is not blocking.

Minimal fix: "its writer's ordination by Basil and Gregory of Nazianzus is told by Palladius and Socrates (the entries above)".

## Checked and found sound

- desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus, `modern_lens_note` (round 2 BLOCKING): "He arranged sayings of Egyptian elders of the fourth and fifth centuries." Budge vol. 2 line 392 puts Arsenius in the palace "in the days of Theodosius, the great king" and then gives him forty years in Scete, ten in Troja and more in Canopus. So the Arsenius sayings at lines 54-56 reach into the fifth century, and the new span covers them. No other "century" word stands in the record. The `sources` locus "his letter to Lausus the chamberlain stands among its opening pieces (line 179)" is true: clarke line 165 "INTRODUCTORY PIECES", line 167 the Preface, line 179 the letter, line 183 the Prologue. "arsen" has 0 hits in the clarke file.
- desert.dw.grace-and-effort, `tensions[0]`: "Cassian wrote it down in Gaul ... He wrote it for two brothers" now has Cassian as the plain subject of both sentences.
- desert.gravity.authority-tension and elder-authority, Ethiopic loci: line 196 holds "except what is given to him by his superiors"; line 200 "let no one go anywhere without the knowledge of the prior"; line 204 "whenever anything is done let it not be done without the knowledge of the prior". All three lie in Part II (heading at line 186; "the second word" at line 206; Part III at line 208). Line 174 (Part I) holds the stranger "from another cloister, where there is not such an order". Institutes IV.1 lines 18530-18531 hold "adding some things from the rule of the Egyptians, some from that of the monks of Tabenna".
- desert.gravity.elder-authority `description`: the new sentences agree with `use_note.means` ("set within the Rule among the Pachomians") and with "In the cenobitic strand it was present, but set within the Rule." See finding 3 for the guard.
- desert.quote.eight-principal-faults, `not_for[0]`: "Evagrius names the same eight" is true. Cassian V.2 (lines 30134-30137) and Praktikos 6 (lines 189-196) list the same eight, in different order (Cassian: "fourthly anger, fifthly dejection"; Evagrius: "fourth, sadness; fifth, anger"). The line no longer implies the same order.
- desert.quote.he-puts-into-us-the-beginnings: lines 38589-38591 hold "draws others who are unwilling and resisting, and forces them to a good / will." Right.
- desert.quote.origen-to-gregory-handmaidens, `modern_lens_note`: "The more learned monks did hold to Origen, but on whether God has a body." Socrates VI.7 (lines 17671-17681): Theophilus warned against those who "affirmed that God had not a body ... being followers of Origen"; "Such as had a cultivated mind ... still adhere to Dioscorus and Origen". The sentence now says on what point Socrates has them hold to Origen, and it no longer ties them to the handmaiden idea. It agrees with the record's `divergence_note` and first `not_for`.
- desert.story.kellia-day, `sources`: sec. 103 now says "the Great Sabbath" (line 262: "used to fast the whole of the Great Sabbath, and when the brethren were assembled in the evening he used to flee to his cell in order that he might eat nothing in the church"). Sec. 499 (line 1072: "when the old men were eating in the church") is cited for the shared meal. Both true.
- desert.term.hesychia, `senses.evidential`: "In Cassian's Conference, Abbot Isaac passes on a short verse the oldest fathers gave for unceasing prayer." Conference X is "The Second Conference of Abbot Isaac" (line 35878), and X.10 has "delivered to us by a few of those who were left of the oldest fathers" (lines 36338-36339). No clash with `not_for`.
- desert.term.koinonia, `senses.informational`: "The same telling, kept with a longer set of rules, counts five thousand." Schodde line 182 (Part I) has "they amount to five thousand men" and keeps Palladius's "Aphthonius, who is an old friend to me [i. e., Palladius]"; Schodde's note (lines 34-38) calls Part I "the same as the Greek form", and line 148 ties it to Palladius's list. Palladius line 404 has "7000 men". Neither number is voiced as settled.
- desert.core.desert, `cautions` 1): "Where he gives a teaching as the elders' own words, such as the steps from faith to love, say that he does." Praktikos prologue 8 (lines 158-161): "these are the words the fathers always say to them ... Faith ... from these is born apatheia [dispassion], which brings into being love"; prologue 9 (line 164) calls it "the teaching of the elders". The caution now agrees with the world shape.
- Every changed record parses as YAML front matter. No new quoted span of 8 or more words in a spoken field. No archivist wording, no modern scholar, no year after the window added in an emic spoken field. No `sources` entry added or removed; license lines unchanged.

## What was searched

- `git diff 2cec904c 214f4d66 -- records/desert` in full; each changed record read whole at `214f4d66`.
- Round 2 review files parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15, 16 (findings sections); the round 2 brief and the world file; the "Round 2 review fixes (applied by the lead)" notes for dw.jesus, the demo, elder-authority and alexandria-continuity.
- Source lines opened: cic/texts/palladius_lausiac-history_clarke1918.txt 96, 160-185, 404-405, 453-457; npnf202_socrates-sozomen-ecclesiastical-histories.xml 12220-12223, 13520-13532, 17665-17682; evagrius_praktikos_dysinger.txt 155-197; anan-isho_paradise-v2-sayings_budge1907.txt 50-58, 226, 262, 392, 620, 1072, 2442, 2810; npnf204_athanasius-select-works-letters.xml 33125-33184; pachomius_rules-ethiopic_schodde1885.txt 26-52, 120-135, 148, 160-210; npnf211_sulpitius-severus-vincent-lerins-cassian.xml 18518-18533, 18722-18740, 30128-30138, 30912-30917, 35876-35880, 36330-36345, 38580-38592.
- grep for "arsen" (case-insensitive) in the clarke file (0 hits); "century" in the Palladius-for-Lausus quote record; section markers `n="79"`, `n="80"`, `n="81"` in the Life of Antony.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 3 is the last round the build cycle allows; no fourth round was run. It passed with 0 blocking and 4 non-blocking findings, and found the round 2 blocking finding fixed. Findings 1, 2 and 4 were applied as the reviewer worded them (commit 1ce2d2ab): the SS79-80 locus in `desert.dw.jesus` now runs to line 33171; Paphnutius's answer in `desert.demo.identity-collision-womens-authority` now reads "had no concern for men"; the Praktikos locus in `desert.contested.alexandria-continuity` now says "ordination". Each is a wording or line-range correction that changes no claim. Finding 3 was not applied: it asks to narrow the guard `use_note.not_for[1]` of `desert.gravity.elder-authority`, which changes a guard's scope with no review round left to check it. That guard stands as it did, and the point is carried for the project lead in this world's Open Gaps entry for this read. The records of this pass stand at Cleared review.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
