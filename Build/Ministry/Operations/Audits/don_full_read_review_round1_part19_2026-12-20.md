# Review of the don full-read fix pass, part 19

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Set: eight changed records (`don_R19_changed.txt`); the unchanged list (`don_R19_unchanged.txt`) is empty.

VERDICT: REVISE. Blocking findings: 7. Non-blocking findings: 6. Dates to restore: 0. Rulings on unsettled items: 8 records, 15 items.

## Table

| Record | Sentences changed (fields) | Result |
|---|---|---|
| don.contested.ministerial-purity | 4 sentences (held_against[1], held_against[4], concedes x2) and 3 loci | Pass with one non-blocking finding (N3) |
| don.contested.parallel-hierarchy | claim (whole), held_against[2], held_against[4], concedes x2, not_for[1], 3 loci, 1 new entry | Revise (B5); non-blocking N1, N2 |
| don.contested.rebaptism-boundary | held_against[0] to [3], concedes x1, 2 loci, 2 new entries | Pass with non-blocking N1, N5 |
| don.contested.refusal-against-recourse | held_against[2], held_against[4], divergence_partners[1], 2 loci, 1 new entry | Revise (B1, unchanged sentences now contradicted) |
| don.contested.refusal-of-imperial-legitimacy | held_against[0], [3], [4], divergence_partners[0] x2, 1 locus, 2 new entries | Revise (B2) |
| don.contested.rigor-against-reception | held_against[0], [1], [2], [4], concedes x1, 2 loci, 1 new entry | Revise (B6, B7) |
| don.quote.deo-laudes | modern_lens_note (3 sentences), body cut | Pass with non-blocking N4, N6 |
| don.quote.donatus-quid-est-imperatori | modern_lens_note (whole), divergence_note, 1 locus, body cut | Revise (B3, B4) |

Front matter, all eight: no confidence mark moved; `use_note.status` is provisional on all eight; bodies are empty except `don.quote.deo-laudes`, which keeps one citation sentence (see N4); each `use_note.means` is one sentence; no `not_for` list exceeds four lines; `text`, `speaker_or_author` and `license` of both quote records are untouched; no `modern_rendering` changed. Every new `sources` entry carries `source_id`, `locus` and a license value that other don entries for the same source carry (augustine-answer-to-petilian 20 entries, public-domain; boyd 11, public-domain; migne-pl11 22, public-domain; passio-marculi 20, public-domain; augustine-correction-of-the-donatists, public-domain). No source appears twice in one record. No emic record gained a citation of an unvendored source or of a "context" shelf row; none of the ten listed gate entries falls in this set.

## Findings

### Blocking

**B1. don.contested.refusal-against-recourse, `claim`, `held_against[1]`, `held_against[3]`, `concedes`, `sources[0].locus`, `use_note.not_for[0]`.** Words: "We turned to imperial and proconsular machinery three times." "We name these three turns." "the three instances". "Every one of the three instances". "the earliest of the three instances". The count is contradicted by in-scope passages the fixer cited in this very record. Optatus I.25, cic/texts/optatus_against-the-donatists.txt line 285: "Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied". Answer to Petilian II.93.205, npnf104 lines 17719-17725: "on your ancestors making their petition, Constantine had given an episcopal judgment both at Rome and at Arles; and yet the first of them you accused before him, from the other you appealed to him." Letter 185.6, npnf104 lines 19376-19381: "even after the bishops had pronounced their judgment ... they brought him in person before the above-named emperor for trial." So the turns were more than three (MATTER 1). Minimal fix: claim, "We turned to imperial and proconsular machinery more than once. In 313 we petitioned Constantine, and after Rome and Arles we appealed to him again." Then "We name these turns." Elsewhere replace "the three instances" with "these instances", "the earliest of the three instances" with "the earliest instance", and not_for with "a claim that these turns were opportunism all along".

**B2. don.contested.refusal-of-imperial-legitimacy, `held_against[1]` and `concedes`.** Words: "This communion turned to the same imperial machinery three times"; "The earliest of the three"; "Three documented turns to imperial or proconsular machinery stand on the record - 313, 361, and the 390s". The fixer's own notes quote Answer to Petilian II.93.205 ("from the other you appealed to him") for this record's claim, and the same passages as B1 show more than three. Minimal fix: "This communion turned to the same imperial machinery more than once: the 313 petition to Constantine forwarded through Anulinus's relatio, the appeals to him after Rome and Arles, the 361 petition to Julian for restoration of confiscated basilicas, and the 390s invocation ... The earliest of these is not a late drift". In concedes: "Documented turns to imperial or proconsular machinery stand on the record: 313 and the appeals after it, 361, and the 390s against this communion's own dissidents".

**B3. don.quote.donatus-quid-est-imperatori, `modern_lens_note`** (changed field, emic). Words: "And this same movement turned to imperial power for its own gain at three other named points in its history." Contradicted by the passages in B1. Minimal fix: "And this same movement turned to imperial power for its own gain more than once."

**B4. don.quote.donatus-quid-est-imperatori, `modern_lens_note`** (changed field, emic). Words: "This record does not smooth that away." This is build and record talk in a spoken field, against the set decision OG-65 and OG-73 (no archivist talk) and the brief's list ("record(s)" as evidence). The fixer rewrote the field and kept it. Minimal fix: delete the sentence, or say "We do not hide that."

**B5. don.contested.parallel-hierarchy, `held_against[2]`** (changed sentence). Words: "this communion's own counter to the word stands not as an argument but as a pun in one of its own martyr sermons". The record's own new `concedes` now says "Petilian wrote that catholic is only the Greek for entire or whole, and that the other side had gone aside into a part", from Answer to Petilian II.38.90, npnf104 line 16657: "the word 'catholic' is merely the Greek equivalent for entire or whole. But it is clear that you are not in the whole, because you have gone aside into the part." That is an argument, not a pun. The changed sentence is a false limit, and the record now contradicts itself. Minimal fix: "this communion's counters to the word include Petilian's argument from its meaning and a pun in one of its own martyr sermons - the enemy had the rival body commonly called catholica, a place where whatever public law condemns is done without punishment (don.term.catholicus)".

**B6. don.contested.rigor-against-reception, `held_against[0]`** (changed sentence). Words: "then the absolute rule - that invalidly ordained clergy must always be rebaptized and reordained, without exception - did not hold even for the party that preached it". No in-scope passage states a Donatist rule of reordaining clergy. A search of npnf104 for "ordained again", "reordin" and "ordination again" finds only On Baptism I.1.2, line 10831, which states the Catholic practice ("those who return, having been ordained before their secession, are certainly not ordained again"). What Augustine turns against the Donatists is baptism given in schism: On Baptism I.5.7, lines 10906-10911 ("those whom Felicianus baptized in schism received true baptism"); Letter 185.17, lines 19493-19495 ("they did not venture to baptize a second time those whom the condemned ministers had baptized"). The "reordained" rule is unsupported (MATTER 8). Minimal fix: "then the rule that baptism given outside the true church is no baptism did not hold even for the party that preached it, since those Felicianus baptized in schism were not baptized again".

**B7. don.contested.rigor-against-reception, `sources[0].locus`** (changed locus with new line numbers). Words: "On Baptism, Against the Donatists I.1.2 and I.5.7: the Bagai and Cebarsussi sentences quoted rather than paraphrased (... lines 10826-10838 and 10906-10911)". Printed lines: 10826-10838 quote no council sentence; 10906-10911 give only "to use the language of their own Council ... baptized in schism" (one word, "sacrilegiously"). No Cebarsussi sentence stands in either range; "Cabarsussis" appears only in the editor's endnote 1150 (line 10836). The cited words are not inside the lines given (MATTER 8: the Cebarsussi sentence is not quoted in any in-scope text). Minimal fix: "On Baptism, Against the Donatists I.1.2 and I.5.7: Felicianus not held to have lost his orders, and the reception of those he baptized in schism, in the words of their own council 'sacrilegiously' baptized (... lines 10826-10838 and 10906-10911)".

### Non-blocking

**N1. don.contested.parallel-hierarchy `sources[0].locus` and don.contested.rebaptism-boundary `sources` (pl11 entry).** Words: "act 258". In the vendored scan the speech that introduces the letter is numbered "251." (pl11 line 129595, "251. Montanus episcopus dixit"; 250 and 252 bracket it). The lines 129600-129602 are right. Fix: "act 251 in this printing (258 in other numbering)", or drop the act number.

**N2. don.contested.parallel-hierarchy, `held_against[2]` and `sources` (passio-donati-sermon locus).** Words: "the enemy had the church commonly called catholica". In monumenta pl8 lines 645-651 the object is the apostasy: "qualis esse possit apostasia, si digne talis appellatur catholica. Nam et hoc ... ut eam vulgo dici fecisset catholicam". "the church" can be heard as the sermon's own church. Fix: "the enemy had that apostasy commonly called catholica".

**N3. don.contested.ministerial-purity, `held_against[4]`.** Words: "Even Petilian's arguments, a Donatist bishop's own words on the doctrine, survive because Augustine quoted them". Petilian also speaks in the 411 acts (pl11, "Petilianus episcopus dixit", for example lines 117590, 127485, 127512), though there on procedure and the name, not on this doctrine (MATTER 18). True as worded, but clearer as "Petilian's letter on the doctrine survives because Augustine quoted it".

**N4. don.quote.deo-laudes, body.** The kept sentence begins "The other three are no. 20482 ...", which now has nothing before it to be "other" than. Fix: "Further witnesses: no. 20482 (...), no. 17368 (...) and no. 18669 (...)."

**N5. don.contested.rebaptism-boundary, `use_note.not_for[2]`.** Words: "the reasoning for suspending the rite for Maximianist clergy". The fixer changed `concedes` from "councils suspended it" to "did not repeat the baptism of those the Maximianist clergy had baptized", but left this line. Fix: "a claim that anyone can show the reasoning for not baptizing again those the Maximianist clergy had baptized".

**N6. don.quote.deo-laudes, `modern_lens_note`, "They said Deo gratias, thanks to God. We said Deo laudes, praise to God."** See ruling R-DL1. The contrast rests only on the CIL editors' note (cil8 line 3874), and in-scope texts show the founders of this communion saying "Thanks be to God": Optatus I.14, line 183 ("They all replied 'Thanks be to God,' and sat down"), and the Acts of Cirta, Optatus appendix XI, line 7328. Fix: "In later years the other church's cry was Deo gratias, thanks to God, and the editors of these stones set our cry against it. We said Deo laudes, praise to God."

## Dates to restore

None. No AD year or span was removed or changed in this set. Every date the fixers listed ("313", "314", "361", "the 390s", "394", "411", "256", "592 and 594", "a century and a half", "(314/315)", "around 417", the `use_note.years` ranges) stands as it was.

## Rulings on the fixers' unsettled items

- don.contested.ministerial-purity. "Its existence and centrality are Documented independently" (held_against[3], etic): fair. The 411 Donatist bishops' letter (pl11 lines 129994-129998, "qui haereticorum baptisma reprobant") and Letter 185.17 attest the practice. Dates: policy, left for the lead.
- don.contested.parallel-hierarchy. The 279 "by one count": fair. The editorial summary at pl11 line 73364 reads "Recensiti deinde episcopi omnes qui aderant et mandatis subscripserant, inventi e Catholicis 286, et ex Donatistarum parte 279", so "came to Carthage" is fair and "seated" was rightly removed. 266 + 20 = 286 is borne out by lines 124985-125001 (MATTER 5). Dates: lead. Other records: see "same fault elsewhere".
- don.contested.rebaptism-boundary. The Codex Theodosianus entry's locus ("rebaptism of Catholics specifically") rests on Title 6, outside that source record's scope (16.5.52 only): out of scope; no spoken sentence now rests on it; for the lead. Dates: lead.
- don.contested.refusal-against-recourse. The On Baptism entry's locus for the 390s rests on Book II.11-12, outside scope: out of scope; the claim now also stands on Answer to Petilian II.58.132 (npnf104 lines 17024-17029, "making use of the edicts of the proconsul to expel your schismatics"), so the claim is supported; the entry is for the lead. Dates: lead.
- don.contested.refusal-of-imperial-legitimacy. The Codex Theodosianus locus naming the 405 Edict of Unity: outside scope; no sentence of the record rests on it alone; for the lead. Dates: lead.
- don.contested.rigor-against-reception. The Contra Cresconium entry ("the same affair pressed a third time"): that source is licensed for presence only, so the locus draws a claim it may not; "three separate works" is now supported by On Baptism, Answer to Petilian I.10.11 and Letter 185.17. For the lead. Dates: lead.
- don.quote.deo-laudes. R-DL1, "They said Deo gratias, thanks to God." (modern_lens_note): stretch as an exclusive contrast voiced as our own knowledge. It rests on the CIL editors' identification alone (line 3874, "Uti [Deo] gratias ... catholicorum, ita [Deo] laudes signum ac tessera fuit Donatistarum"), and Optatus I.14 (line 183) and the Acts of Cirta (line 7328) show the bishops Optatus names as the schism's first leaders answering "Thanks be to God". Rewording in N6. The divergence_note ("The one witness ... with no hostile hand"): not a spoken field; same false limit as the fixer's change 1; for the lead. Dates: lead.
- don.quote.donatus-quid-est-imperatori. A source record for the Ziwsa TEI file: policy, for the lead. Dates: lead.

## Second read of unchanged records

None. The unchanged list for part 19 is empty.

## The shared matters this set touches

- MATTER 1 (appeals to imperial power). The passages bear out "more than once": Optatus I.22 (petition), I.25 (appeal after Rome), II.16 (the entreaty to Julian, line 1065), Answer to Petilian II.58.132 and II.93.205, Letter 185.6. Records in this set that still say three: B1, B2, B3.
- MATTER 5 (the 411 count). See the ruling above. parallel-hierarchy now agrees with the passage.
- MATTER 8 (the Maximianists). The passages bear out: condemnation by a plenary council (Answer to Petilian I.10.11, lines 15504-15514); reception afterwards (Letter 185.17, "But afterwards"); no second baptism for those baptized in schism (On Baptism I.5.7; Letter 185.17). No in-scope text states a Donatist rule to ordain again (B6). The Cebarsussi sentence is not quoted in any in-scope English text (B7). "Bagai", "310 bishops" and "Cabarsussis" stand only in the NPNF editors' endnotes (npnf104 lines 10836, 10909, 15507, 15688, 18844) and prolegomena (line 10238); Optatus names Bagaia only for the 347 events (line 2000). The three etic records here that say "At Bagai in 394" or "the Bagai decree" (ministerial-purity, rebaptism-boundary, rigor-against-reception) use the editors' place name; this is for the lead, not counted as a finding, since it is old wording in etic fields.
- MATTER 9 (the catholica pun). parallel-hierarchy now gives it as the sermon's own, monumenta pl8 lines 645-651. Correct.
- MATTER 10 (Deo laudes against Deo gratias). See R-DL1.
- MATTER 13 (Julian). Both readings stand on in-scope text: Optatus II.16, line 1065, "the man whom you entreated to be allowed to return", and Answer to Petilian II.93.205, "Why did you seek to recover the basilicas from him?" The records in this set ("give back our seized church buildings"; "restoration of confiscated basilicas") are supported.
- MATTER 18 (Petilian). See N3. parallel-hierarchy uses his 411 words correctly.

## For the project lead

- Possible widenings the fixers named: Letter 43.3-4 (seventy bishops' Acts on Felix, npnf101 lines 27600-27660); Codex Theodosianus 16.6 (laws against rebaptizers); On Baptism II.11-12; Letters 43.24 and 87.5 (Thamugadi for Optatus Gildonianus); Answer to Petilian II.65.146 ("Deo laudes" of armed men, already in scope); a source record for Enarrationes in Psalmos 132.6 (the Deo laudes and Deo gratias contrast); a source record for the Ziwsa TEI file.
- Boyd scope. The Boyd source record's body describes "legislation in Codex Theodosianus Book 16 Title 5"; the passage now cited in rebaptism-boundary (boyd lines 6999-7027) narrates the Title 6 edicts against rebaptizers (Boyd's own footnote: "C. Th., xvi, 6"). No explicit limit in that record bars it, so I did not count it as a finding; the lead may want to say whether Boyd covers Title 6.
- Out-of-scope loci left in place: codex-theodosianus-book-16 entries in rebaptism-boundary and refusal-of-imperial-legitimacy; the On Baptism entry in refusal-against-recourse (Book II); the Contra Cresconium entry in rigor-against-reception.
- `confidence.divergence_note` of don.quote.deo-laudes ("The one witness in this world's whole corpus with no hostile hand between the reader and the words") is contradicted by the Passio Marculi (monumenta pl8 line 874), the Passio Donati sermon and the 411 bishops' letter. Left by rule.
- Editors' place names (Bagai, Cebarsussi, 310 bishops) in etic fields; see MATTER 8.

## For the build thread: same fault elsewhere

- "three" turns to imperial power (B1 to B3 class), found by search: don.gravity.refusal-against-recourse, don.gravity.principled-refusal-vs-pragmatic-recourse, don.witness.one-formation-aim, don.witness.refusal-and-recourse, don.craft.fidelis-voice, don.demo.did-the-empire-change-you, don.demo.power-against-dissenters, don.source.augustine-letter-51-to-crispinus. Each needs a read; the search matched "three times", "three turns", "three instances" or "three named".
- "reordained" rule (B6 class): don.gravity.rigor-against-reception (search match).
- From the fixers' notes: don.story.conference-of-carthage-411 still says the two counts "do not agree"; don.term.catholicus (divergence_note, senses.evidential), don.witness.boundary-is-doctrine (locus) and don.dw.how-we-read-and-heard still say the pun reaches us through Mabillon; don.core.donatism caution 7 carries "the Donatist bishop of Thamugadi"; don.story.bagai-reconciliation keeps "exactly as they had been ordained under the schism the council had just condemned" and "most fiercely"; don.gravity.purity-rigor-vs-institutional-reception and don.term.reception-without-reordination keep "the most rigorously and repeatedly directly-quoted internal tension".

## What was searched

- Every diff in the set with `git diff bf700a7e 3fa0df13`, each record read whole, each notes file read whole.
- Every new or changed locus with line numbers printed and checked: npnf104 lines 10811-10824, 10826-10838, 10906-10911, 15504-15514, 15763-15766, 16657, 17024-17029, 17610, 17719-17725, 19376-19381, 19493-19495; optatus_against-the-donatists.txt lines 285, 1063-1065, 1900-1904, 1950-1958, 5699-5705, 5785, 7330-7338; pl11 lines 73340-73366, 124975-125003, 127478-127532, 129590-129606, 129925-129936, 129988-130000; monumenta pl8 lines 630-655, 872-876, 926-936; anf05 lines 56856-56873; boyd lines 6995-7028; npnf201 lines 66728-66735; Ziwsa TEI lines 3355-3358; cil8 line 3874 as cited.
- Searches: "Bagai" in npnf104, npnf101 and Optatus; "Thamug" in npnf104 and Optatus; "ordained again", "reordin", "ordination again" in npnf104; "Thanks be to God" and "Deo gratias" in Optatus; "279", "septuaginta novem" in pl11 (an isolated "279" at line 122798 is garbled OCR near a "mandavi et subscripsi" formula; I could not read it as a count); "Petilianus episcopus dixit" in pl11; "appeal" in Optatus; source-record scope lines for every source cited by a changed sentence; license lines across records/don for each new entry; a search across records/don for "three times", "three turns", "three instances", "three named", "reordained".
- Not checked: the 411 acts 144-145 (chairs refused), which the fixers cite for removing "seated"; the change does not rest on them, since "came" is supported by line 73364.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
