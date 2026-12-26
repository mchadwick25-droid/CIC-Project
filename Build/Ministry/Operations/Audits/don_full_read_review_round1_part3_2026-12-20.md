# don full-read fix pass: independent review, round 1, part 3

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`.
Set: eight changed records (`don_R3_changed.txt`). The unchanged list (`don_R3_unchanged.txt`) is empty.

VERDICT: REVISE. 8 records reviewed; 11 blocking findings in 6 records; 7 non-blocking findings; 0 dates to restore; 0 unchanged records to second-read.

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| don.dw.what-belonging-cost | 5 | REVISE (B1, B2) |
| don.dw.what-we-argued-among-ourselves | 11 | REVISE (B3, B4, B5) |
| don.dw.what-we-did-with-the-power-we-had | 6 | REVISE (B6) |
| don.dw.what-we-never-settled | 11 | REVISE (B7, B8) |
| don.dw.who-decides-a-disputed-case | 6 | PASS WITH NON-BLOCKING |
| don.dw.who-jesus-was-among-us | 5 | REVISE (B9, B10) |
| don.dw.written-by-our-opponents | 7 | PASS WITH NON-BLOCKING |
| don.witness.boundary-is-doctrine | 1 | REVISE (B11) |

Front matter in all eight: no confidence value changed; `use_note.status` is provisional; body empty; `means` one sentence; `not_for` four lines each; no `license` line changed; no duplicate `source_id`; every new entry carries `public-domain`, as all other don entries for the same sources do (33 for answer-to-petilian, 14 for passio-marculi). `status`, `relations`, `canon_cells`, `retrieve_when` untouched. No new locus gives line numbers. No new quoted span of 8 or more words. No removed waiver citation. None of the ten flagged opponent-text citations is in this set. For doctrinal witness records the spoken fields are `text` and `positions` (`engine/m1/spoken_fields.py` line 135-137), so record-talk in `tensions` is not counted.

## Findings

### Blocking

**B1. don.dw.what-belonging-cost, text, paragraph 3.** Changed sentence: "That much nobody among us wrote down."
The fixer cut the motive clause (rightly) but kept a claim that our people never wrote down household costs. The fixer searched only the vendored texts; a gap in what we can show is voiced as the tradition's own absence. That breaks the project lead's decision of 2026-12-16 (OG-65, OG-73: "a Library gap is never voiced as the tradition's own absence ... the world never says it lacked what it held"). The paragraph already opens "What we cannot give you is the smaller ledger".
Fix: delete the sentence.

**B2. don.dw.what-belonging-cost, text, paragraph 4.** "because we wrote it ourselves and still read it aloud" and "family grief we set down in our own voice and kept reading every year".
Matter 11. The sermon says the day is kept, not that the sermon was read again: `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt` lines 541-542, "IX. Nam et anniversalis dies religiosa devotione non immerito celebratur". The heading says it was preached on that day once: lines 122-124, "Sermo est habitus 4 Idus Martii in solemni et anniversaria commemoratione" (Mabillon). No passage says it was read every year. Unsupported specific. The record's own last paragraph, as changed, says it rightly: "a fixed day, kept every year".
Fix: "One piece of it we can give you, because we wrote it ourselves." and "this is family grief we set down in our own voice, in a sermon for a day we kept every year, not silence."

**B3. don.dw.what-we-argued-among-ourselves, text, paragraph 3.** New words: "argued from Scripture, at length and with many texts, that the church".
"with many texts" is a new positive specific. The fixer's notes give its only basis as Contra epistulam Parmeniani I.1, `cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt` lines 2148-2150, "multis et magnis et manifestis sanctarum scripturarum testimoniis oppilaret". The world file lists Contra Parmenianum as presence only, "no claim drawn". Under the brief's rule (b) the words come out.
Fix: "argued from Scripture, at length, that the church". Passage listed for the project lead.

**B4. don.dw.what-we-argued-among-ourselves, text, paragraph 3.** "Tyconius did not recant and did not leave. He went on saying it from inside the party that had told him to stop."
Matter 2 says no "he did not recant". Contra Parm. I.1 (lines 2128-2130, 2184-2187) says only that Parmenian wrote to him "uelut corrigendum" and that "postea uero etiam concilio eorum perhibent esse damnatum". Nothing says he refused to recant, and nothing says he kept preaching after the letter. Searched also On Baptism, Answer to Petilian, Letter 185 (NPNF104) and the Book of Rules introduction: no such passage. "Did not leave" rests only on "sed tamen Donatistam" (line 2130), the same presence-only text.
Fix: "Tyconius did not leave." and delete "He went on saying it from inside the party that had told him to stop."

**B5. don.dw.what-we-argued-among-ourselves, positions[0].** "The other was the silencing of Tyconius over the extent of the church."
OG-31 and OG-32: Tyconius's condemnation is only reported, and the voice never says we silenced him. The record's own text now says only "warned him not to dare preach it" and "It is reported that he was cut off." The fixer rewrote positions[1] to [3] and missed this line.
Fix: "The other was our bishop's rebuke of Tyconius over the extent of the church."

**B6. don.dw.what-we-did-with-the-power-we-had, text, paragraph 3, and positions[2].** New: "Our opponents read the proconsul's orders back to us, beside our council's own hardest sentence."
The passages the notes give do not say this. Answer to Petilian II.20.45 is a condition, not a reading done (`cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml` line 16199): "For if you say that you committed no such deeds, we simply read to you the records of the pro-consular province and the state." I.18.20 (lines 15600-15601) names "the mandates of the proconsul ... manifestly procured by the followers of Primianus" but quotes nothing beside the decree. The decree is quoted in I.10.11 (lines 15512-15514), and what is set beside it there is the reception: "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Prætextatus". So "read ... back" and "beside" are an added link.
Fix (text and positions[2]): "Our opponents quote our council's own hardest sentence back to us, beside the two we took back."

**B7. don.dw.what-we-never-settled, text, paragraph 2.** The same new sentence: "our opponents read the proconsul's orders back to us, beside our council's own hardest sentence."
Same passages and same fault as B6. Note: this record's positions[1] ("Our opponents read it back to us beside our council's own hardest sentence") is fair as it stands, since I.10.11 sets the reception beside the decree.
Fix: "our opponents quote our council's own hardest sentence back to us, beside the two we took back."

**B8. don.dw.what-we-never-settled, text, paragraph 5.** "He did not recant and he did not leave."
Same as B4 (matter 2).
Fix: "He did not leave."

**B9. don.dw.who-jesus-was-among-us, positions[3].** New: "we left no teaching on what his death meant."
A new false limit, wider than the text's own "We left no treatise on what his death meant." The Book of Rules, which has an in-scope vendored source record (`don.source.tyconius-liber-regularum`), says the church is the one "quam Dominus suo sanguine sibi mundauit" and "nihil enim defuit Christi passionibus" (`cic/texts/tyconius_liber-regularum_burkitt1894.txt` lines 7280-7281 and 7015). The fixer used the same text to soften tensions[0] to "treatise", then wrote "no teaching" here.
Fix: "we left no treatise on what his death meant."

**B10. don.dw.who-jesus-was-among-us, positions[3] (new) and text, paragraph 4.** New: "The martyr is shown in advance what finishing looks like". Unchanged: "Our own martyr was shown a cup, a crown and a palm on the last night before he was thrown from a cliff".
OG-42: Marculus's vision is not voiced as fact. The passion gives it as his own report: `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt` lines 1104-1110, "praesentium fratrum fideli sermone patefecit. Videbam, inquit, tria haec mihi munera ... poculum ... coronam ... palmam". The new positions line repeats the fault.
Fix: positions[3] "Our martyr told of a vision of what finishing looks like." Text: "Our own martyr told of a cup, a crown and a palm he saw on the last night before he was thrown from a cliff, shown, he said, what finishing looked like."

**B11. don.witness.boundary-is-doctrine, sources, passio-donati-sermon locus (changed this pass).** "the preacher's own turn of 'catholic' into a sarcastic pun on impunity, per Mabillon's annotation".
Matter 9 and OG-34: the pun is the sermon's own (ch. XI), not Mabillon's. Sermon, lines 645-651: "ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur." The fixer extended this locus and kept the wrong attribution; the fixer's own notes say the pun "stands in the sermon's own text".
Fix: "the preacher's own turn of 'catholic' into a sarcastic pun on impunity, in chapter XI; the persecution named for Caecilian (Caecilianensis) in chapter VIII".

### Non-blocking

**N1. don.dw.who-decides-a-disputed-case, text, paragraph 2 (unchanged).** "where imperial notaries took down every word". The 411 summary has notaries from both sides: `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt` lines 73365-73366, "quae dicebantur a Notariis ex utraque parte excepta et recognita". Suggest "where notaries took down every word".

**N2. don.dw.what-we-did-with-the-power-we-had, positions[4] (unchanged).** "where we were locally dominant" now differs in wording from the changed text, "in the places we held". Both are fair on Answer to Petilian II.84.184 (line 17441, "the scanty numbers of the Catholics"; line 17439, "the places which you hold"). Suggest the same words in both.

**N3. don.dw.written-by-our-opponents, sources, new passio-donati-sermon locus.** "the sermon preached on the yearly day in the basilica where the slain lay buried". Chapter VIII says the dead were buried in the basilica (lines 532-534); no line says where the sermon was preached. Suggest "the sermon for the yearly day; the basilica where the slain lay buried".

**N4. don.dw.what-belonging-cost, text, paragraph 5 (unchanged).** "No text of ours says what held us together across distance." Same class as B1 (OG-65). Pre-existing; suggest "We cannot show you words of ours on what held us together across distance."

**N5. don.dw.what-we-argued-among-ourselves, use_note.means.** "Tyconius's silenced case". Not spoken, but it is the guard line; suggest "the rebuke of Tyconius's case that the church spans the earth".

**N6. don.dw.who-jesus-was-among-us, text, paragraph 4 (unchanged).** "We left no treatise on what his death meant." OG-65 class; suggest "We can show you no treatise of ours on what his death meant."

**N7. don.dw.what-we-did-with-the-power-we-had, text, paragraph 3 (unchanged).** "the very law and the very machinery we spent a century saying had no standing to judge the church". Matter 1: the saying is ours (Optatus I.22, `cic/texts/optatus_against-the-donatists.txt` line 261, "What have Christians to do with kings"), but so are the petition for judges (line 263), the appeal from Rome (line 285) and the entreaty to Julian (line 1065). The record would be truer if it said we had also asked emperors to judge for us. The span "a century" stays under the dates rule.

## Consistency

- Matter 2 (Tyconius). "did not recant" stands in `don.dw.what-we-argued-among-ourselves` and `don.dw.what-we-never-settled` (B4, B8). No record in the set says Tyconius himself drew the conclusion that Africans belong to the worldwide church; the passage says he did not: Contra Parm. I.1, lines 2148-2152, "non uidit quod consequenter uidendum fuit, illos uidelicet in Africa christianos pertinere ad ecclesiam toto orbe diffusam". Parmenian's warning, line 2185-2187, "reprehendens eum, quod ecclesiam praedicaret toto orbe diffusam, et ammonens ne facere auderet": the new wording "warned him not to dare preach it" in both records matches the passage. Whether the world may voice it at all is the lead's (presence-only scope).
- Matter 1 (appeals). No record in the set says "three times". The passage bears out more than one appeal: Optatus I.22 (petition for judges from Gaul), I.25 (Donatus appeals from Rome), I.26 (Donatus asks to return), II.16 (the entreaty to Julian, line 1065, "this was the man whom you entreated to be allowed to return"). "More than once" is right. See N7.
- Matter 3 (Macrobius). `don.dw.what-belonging-cost` tells it rightly: one died in prison, one sunk alive (lines 1735-1747, "vivum pariter cum defuncto, marinis fluctibus mergi"); the close urges the readers to hurry (lines 1915-1918, "Tendunt ad vos e celo jam brachia ... Properate"). "Bishop": see rulings.
- Matter 4 (money). `don.dw.what-we-did-with-the-power-we-had` now says "pieces of money", as the accusation does (`cic/texts/optatus_against-the-donatists.txt` line 6198, "the four hundred pieces of money, that were given by the noble woman Lucilla").
- Matter 5 (279). The PL11 summary counts those present who signed the mandates: lines 73346-73364, "Recensiti deinde episcopi omnes qui aderant et mandatis subscripserant, inventi e Catholicis 286, et ex Donatistarum parte 279." So "by one count" 279 bishops "in another room" (`what-belonging-cost`) and "came in great numbers, 279 by one count" (`who-jesus`) are fair.
- Matter 8 (Maximianists). The reception came later than the sentence: Letter 185 §17 (lines 19493-19494, "But afterwards some of these twelve ... were received by them without degradation from their orders; and they did not venture to baptize a second time"). All four records in the set now say "later" or "then ... taken back" and no longer make the council the receiver. "Cebarsussi" is gone from `who-decides`: it stands only in NPNF endnotes, the index, PL11 notitia notes and presence-only Latin (searched). "Maximian the deacon" rests on Letter 185 §17, which `what-we-argued` does not cite (lead). No record in the set voices "ordain again" as our rule.
- Matter 9 (catholica pun): B11.
- Matter 11 (sermon): B2.
- Matter 14 (Purpurius): both of his letters say the charge is true (lines 6204 and 6208, "What is contained in the bill of accusation is true"); the first also has "before the flame burst forth". `what-we-did` and `what-we-never-settled` attribute "the same letter" correctly.
- Matter 16 (Marculus): B10.
- Matter 18 (Petilian): `written-by-our-opponents` speaks of his letters only ("We have the letters of one of our bishops, Petilian, only chopped into clauses"), which is true; `who-jesus` voices him at 411. No conflict.
- Within the set the proconsul sentence of B6 and B7 is the same fixer's wording in two records; fix both together.

## Dates to restore

None. Every year and span stands as before the pass ("In 393", "In the year 320", "seventeen years later", "for a century", "a century", "405", "the twelfth of March", "for three days", the locus "394", all `use_note.years`).

## Rulings on the fixers' unsettled items

- what-belonging-cost: "A bishop of ours" for Macrobius. Fair, resting on an identification, not the letter. The letter's explicit says "epistola beatissimi martyris Macrobi" (PL8 lines 1930, 2608); "Episcopus" is the editors' note (lines 1496-1497), citing Gennadius, which has no source record. Optatus II.4 names "your colleague Macrobius" sitting as Donatist bishop at Rome (`cic/texts/optatus_against-the-donatists.txt` lines 845-859); that he wrote the letter is the editor's identification. If the lead wants it tighter: "Macrobius, one of ours, wrote to the church at Carthage". Not blocking.
- what-belonging-cost: "from across the African provinces". Fair for the 411 gathering, whose sees span the provinces in the PL11 acts (in-scope source record). The 394 wording "ex uniuersis prouinciis Africae" is presence-only; no change needed if read of 411.
- what-belonging-cost: dates "the twelfth of March", "seventeen years later". Dates rule; left.
- what-belonging-cost: augustine-on-baptism locus for 310 at Bagai. Not spoken; the number stands on Answer to Petilian III.39.45 (line 18842, "a Council of 310 bishops"). For the lead.
- what-we-argued: "In 393". Dates rule; left.
- what-we-argued: "Bagai" by name. Rests on NPNF endnotes (line 15507, "That of Bagai") and presence-only Latin. Policy; for the lead.
- what-we-argued and what-we-never-settled: Tyconius sentences on Contra Parm. I.1. Policy; for the lead. The wording now matches the passage except B3, B4, B8.
- what-we-did: the quoted span broken by an endnote marker (lines 17444-17446). Supported: the words match with only the marker between.
- what-we-did and who-decides: augustine-on-baptism loci naming the Bagai reception and Optatus's troops lie outside that record's scope (Book I chs. 1 and 5). Not spoken; Answer to Petilian now carries both. For the lead.
- who-decides: divergence_note still names the Cebarsussi sentence. Field left by rule; for the lead.
- who-jesus: OG-25 "Even then it rested on our separation". Fair in part. The law grounds the name heresy in repeated baptism growing out of the schism (`cic/texts/theodosianus-16_mommsen-meyer1905.txt` lines 88884-88887, "ut baptisma ... iterarint ... Ita contigit, ut haeresis ex schismate nasceretur"). "not on anything we said about Christ" is supported. A truer wording, if the lead reopens OG-25: "Even then it rested on our separation and our second baptism, not on anything we said about Christ."
- written-by-our-opponents: Deo laudes stones voiced as "our voice". Policy (CIL editors' identification, OG-70/71); for the lead.
- boundary-is-doctrine: "the 313 petition" in a locus. Dates rule. Duchesne's view on "Donati": editor's note, not voiced; left.

## Second read of unchanged records

None. `don_R3_unchanged.txt` is empty (0 bytes).

## For the project lead

- Contra epistulam Parmeniani I.1 (presence only) carries every Tyconius sentence in `what-we-argued` and `what-we-never-settled`. Possible widening: lines 2125-2187 (Parmenian's letter, "ammonens ne facere auderet"; "perhibent esse damnatum"; "sed tamen Donatistam").
- Letter 93.43 (`cic/texts/npnf101_augustine-confessions-letters.xml` lines 39045-39075), outside scope, was used to soften "once" and "without qualification". Possible widening.
- Letter 185 §17 has an in-world source record but is not cited in `what-we-argued`, `what-we-did`, `what-we-never-settled` or `who-decides`, though their Maximianist sentences rest on it.
- Contra Parm. lines 3766-3776 ("ex uniuersis prouinciis Africae") for the 310 at Bagai. Presence only.
- OG-25 against CTh XVI.6.4 (see rulings).
- `divergence_note` and `tensions` lines in this set still use "survives", "documented", "preserved", "modern synthesis" and "silencing of Tyconius"; left by rule or not spoken.
- Macrobius as bishop rests on the editors and Optatus II.4 (see rulings).

## For the build thread: same fault elsewhere

- "did not recant": `don.dw.room-for-dissent` lines 78 and 100; `don.story.tyconius-condemnation` line 88 ("Tyconius did not recant, and did not leave. He kept arguing"). Matter 2.

## What was searched

- Diffs `bf700a7e..3fa0df13` for all eight records; each record read whole; each notes file read.
- Source records: answer-to-petilian, optatus-appendix-of-documents, augustine-on-baptism-against-the-donatists, augustine-correction-of-donatists-letter-185, passio-donati-sermon, passio-isaac-et-maximiani, contra-epistulam-parmeniani, tyconius-liber-regularum (work, kind, body).
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: lines 15500-15516, 15590-15606, 16190-16202, 17428-17446, 18796-18808, 18842, 19316-19322, 19493-19494; "Cebarsussi/Cabarsussi" (endnotes and index only).
- `cic/texts/optatus_against-the-donatists.txt`: lines 205-220, 255-294, 845-859, 1063-1072, 6190-6290; "Macrobius"; "Cebarsussi" (none).
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: lines 120-135, 225-232, 470-560, 640-700, 1100-1125, 1490-1500, 1905-1925; "macrob".
- `cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`: lines 2125-2195.
- `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`: lines 73340-73372, 115170-115195, 122790-122802, 130240-130265; "279" and "Cabarsussi".
- `cic/texts/theodosianus-16_mommsen-meyer1905.txt`: lines 88880-88892.
- `cic/texts/tyconius_liber-regularum_burkitt1894.txt`: header; the Book of Rules from line 6706 for passio, mors, sanguine (lines 7015, 7280-7281).
- `engine/m1/spoken_fields.py` for the spoken fields of doctrinal witness records.
- `records/don` for "did not recant", "silencing of Tyconius", "still read it aloud", "proconsul's orders back".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
