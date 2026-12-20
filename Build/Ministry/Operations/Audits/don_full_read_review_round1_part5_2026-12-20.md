# Review of the don full-read fix pass, round 1, part 5 (eight term records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 8 changed records read; 2 blocking findings, 7 non-blocking findings; 0 dates to restore; 0 unchanged records (the unchanged list for part 5 is empty).

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Every diff was read with `git diff bf700a7e 3fa0df13 -- <path>`, every record was read whole in the working tree, and every new or changed locus with line numbers was printed and checked.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.term.confessor | 3 (informational, evidential, one locus) | Pass; 1 non-blocking |
| don.term.deo-laudes | 9 (plain_meaning, false_friend 2, all four senses, quick_meaning, means) and 1 new source entry | Pass; 1 non-blocking |
| don.term.ecclesia | 6 (informational, evidential, personal line 1, one locus) | REVISE: 1 blocking (over-removal) |
| don.term.episcopus | 10 (plain_meaning, all four senses, quick_meaning, means, two loci) | Pass; 1 non-blocking |
| don.term.liber-regularum | 6 (false_friend 1, evidential, personal, not_for 1, one locus) | Pass; 2 non-blocking |
| don.term.martyr-martyrdom | 9 (plain_meaning, informational, evidential, translational, means, four loci) | Pass; 1 non-blocking (shared with persecutio) |
| don.term.pars-donati | 5 (informational, evidential, personal, translational, loci) and 1 new source entry | REVISE: 1 blocking (wrong line range) |
| don.term.persecutio | 10 (plain_meaning, false_friend 2, all four senses, quick_meaning, means, loci) and 1 new source entry | Pass; 2 non-blocking (one shared with martyr-martyrdom) |

Front matter in all eight: no confidence mark raised; `use_note.status` is provisional in each; each body is empty; each `use_note.means` is one sentence; no `not_for` runs past four lines; no license line was moved; no source is entered twice in one record; every entry has `source_id` and `locus`. The three new entries (`augustine-answer-to-petilian` in deo-laudes, `passio-donati-sermon` in pars-donati and persecutio) carry `public-domain`, which every other don entry for those sources carries. No new quoted span of eight or more words entered a spoken field. No changed spoken field uses archivist talk, "scholars", the word "modern", or a year after 439.

## Findings

### Blocking

1. **don.term.pars-donati, `sources`, the new `don.source.passio-donati-sermon` locus.** It reads "the preacher speaks of his own body as the Church, a loving mother (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 320-322 and 633-635)". The second span is wrong. The words it points to stand at line 631: "Gaude et exulta pia mater Ecclesia, quz disciplinis". Lines 633-635 read "tatione luctaris. Si enim resistendum est, mente non / armis resistis, si uon manu sed fide congrederis. / Hac te pugnarum diversitas probat in szculo, coro-", which do not hold "mater Ecclesia". The fixer's own notes give "630-635". Minimal fix: change "633-635" to "631-635".

2. **don.term.ecclesia, `senses.personal`, line 1: over-removal.** OLD: "For substantial regions and periods this communion was the largest church in Africa." NEW: "We were a whole church, with our own bishops in town after town." The notes call the old line an unsupported ranking and say a search of Optatus for "majority", "greater part" and "more numerous" found nothing. But Optatus, a source record in this world with no scope limit on Books I-VII, grants the point in Book VII ch. I: "she was sufficient for herself also in Africa, although here she is but in few places" (cic/texts/optatus_against-the-donatists.txt, line 4843; "she" is the Catholic Church). That is our rival's own word that his church stood in few places in Africa in his day. The sentence it carried is what makes the next one work ("So 'sect' and 'schism' landed backward from inside"). The 411 count the notes set against it is a later year and is itself only "by one count". Minimal fix: keep the new sentence and add, before it: "Even Optatus, who wrote against us, said his church in Africa stood in only a few places." Add to the Optatus entry's locus: "Book VII, ch. I, the Catholic Church in Africa 'in few places' (line 4843)".

### Non-blocking

3. **don.term.deo-laudes, `sources`, new Answer to Petilian locus, and `senses.informational`, "Augustine, writing against us, calls it our cry".** The claim is supported by Book II ch. 85 (186): "you cause more terror than a war trumpet with your cry of "Praise to God;"" (npnf104, line 17474). But the ch. 65 (146) words at line 17124, "the cry of "Praises be to God," proceeding from your armed men", rest on a reading the Benedictine editors restored; the NPNF endnote at lines 17125-17127 says the older editions read "Quam multum et quantum luctum dederint Deo laudes amatorum vestrorum". Nothing in the record is wrong. Fix if wanted: lead the locus with ch. 85 and add "(ch. 65 on the Benedictine reading)". Note also that in both places Augustine ties the cry to armed men and to terror. The record does not merge that portrait with the stones, which is right under core caution 4.

4. **don.term.liber-regularum, `senses.personal`, "Yet his book was taken up by the very church we stood against."** The passage, De Doctrina III.30.42 (npnf102, lines 53014-53045), shows Augustine taking up the rules. The De Doctrina source records are licensed ONLY for Tyconius's influence on Augustine, so "the very church" says a little more than the passage. Fix: "Yet Augustine, our rival's bishop, took up his book." The same passage commends the rules with a stated limit ("but still they do not explain all the difficult passages"); `senses.evidential` "commends them as keys to the secrets of scripture" is fair.

5. **don.term.liber-regularum, `senses.informational` (unchanged in this pass).** It names a modern scholar in an emic spoken field: "by a Donatist whom Monceaux calls a layman" and "Monceaux characterizes Tyconius as a layman ...". The brief counts a modern scholar's name in an emic spoken field as a gate failure. The world file's OG-31 decision says "layman" may stand only "as Monceaux's", so the fixer followed a world decision and is not at fault. A rewording that meets both: "A nearly complete book by Tyconius, one of ours, setting out seven rules for reading scripture. We cannot be sure what his standing among us was. Augustine later drew on it in his own teaching on scripture." Listed for the project lead.

6. **don.term.martyr-martyrdom, `senses.informational`, "Our writers set the new martyrs beside the old."; don.term.persecutio, `senses.evidential`, "Our writers set the two kinds side by side."** Both rest on one sentence of one writer, the Passio Marculi: "Justum enim ... est, ut antiquorum testium laudibus recentium ... quoque martyrum virtus adjuncta glutinetur. Sicut enim illos gentilis saevitia diabolo parens destinavit ad regnum; sic et hos traditorum rabies Antichristo serviens misit ad caelum" (monumenta-vetera-donatistarum_migne-pl8.txt, lines 886-893). The plural is a small universal. Fix in both: "The writer of Marculus's passion sets ...".

7. **don.term.persecutio, `senses.translational`, "What came later was Christians using imperial force against Christians, and that is what our martyr accounts tell."** The record also cites the Acts of the Abitinian martyrs, which tell of the pagan persecution. So "our martyr accounts" as a whole do not tell only of Christian force. Fix: "and that is what our sermon on the Carthage dead, Marculus's passion and Macrobius's letter tell."

8. **don.term.episcopus, `senses.informational`, "Later his clergy were taken back without being ordained or baptized again."** (Old words, split for readability.) The passages show Felicianus of Musti, one of Maximian's ordainers, received "in company with those very men whom he baptized while he was separated from them" and not held to have lost "the sacrament of conferring baptism" (On Baptism I.1.2, npnf104, lines 10834-10838), and Felicianus and Praetextatus named among "the twelve ordainers of Maximianus" (Answer to Petilian I.10.11, lines 15504-15508). "His clergy" is loose: those named were his ordainers, and the ones not baptized again were the people Felicianus baptized. Fix: "Later some of his bishops, such as Felicianus, were taken back. They were not ordained again, and those they had baptized were not baptized again."

9. **don.term.confessor, `senses.evidential`, "We teach it from our martyr accounts. The Acts of the Abitinian martyrs call the faithful held in prison confessors."** The lines are right (monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 1722-1726 "confessores Domini, invicti martyres Christi, tanquam ex uno ore dixerunt : Christiani sumus"; lines 2039-2046 "confessores qui priores illic detrusi fuerant ... plurimi confessores"). But set right after "our martyr accounts", the Acts read as ours, and their source record marks them contested ("whether the surviving text is a Donatist or a Catholic transmission is not settled"). Fix: "The Acts of the Abitinian martyrs, which we read, call ...", or keep the Acts out of the "our" sentence.

## Dates to restore

None. Every AD year and span in the eight records stands as before this pass ("303", "347-348", "393", "394", "405", "411"). The one span removed, "in the repression of 347-348" from `don.term.martyr-martyrdom` `use_note.means`, came out because the old sentence put all our best-known dead in 347-348, which the sermon contradicts (the Carthage dead in Caecilian's time, lines 326-328, 532-539). It was not removed for its dating.

## Matters several records tell (those my set touches)

- **5. The 411 count (`don.term.episcopus`).** The line the world relies on is a Migne summary, not the acts: "Recensiti deinde episcopi omnes qui aderant et mandatis subscripserant, inventi e Catholicis 286, et ex Donatistarum parte 279" (pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 73348-73364, interleaved). So the figures count bishops both present and signed to the mandates. "By one count, 279 of our bishops sat facing 286" is fair. No record in my set gives 266 or 20.
- **8. The Maximianists (`don.term.episcopus`).** The new wording keeps the order right: Bagai condemned, and the reception came "later". No record in my set says "ordain again" was our rule. The names Cebarsussi and Bagai, "393", "394" and "310 bishops" rest in this world on NPNF endnotes (npnf104, lines 10836, 10909, 15507) and on Contra Cresconium and Contra Gaudentium in the Petschenig file, which are presence-only. The record keeps the names and years and drops the size ranking; that follows the dates rule. The names are for the project lead.
- **9. The catholica pun (`don.term.ecclesia`).** The passage bears it out as the sermon's own: ch. III, "Catholicam vocans ut de praejudicio nominis, qui communicare noluerunt, haeretici dicerentur" (monumenta-vetera-donatistarum_migne-pl8.txt, lines 313-315), and the later passage "ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur" (lines 646-650). The old locus "via Mabillon's annotation" is gone. Correct.
- **10. Deo laudes against Deo gratias (`don.term.deo-laudes`).** Searched npnf104, npnf101, Optatus English, and both Migne PL 8 files. The contrast stands only in the CIL editors' note (cil8 file header, lines 45-51) and the NPNF endnote quoting Enarrationes in Ps. 132.6 (npnf104, lines 17125-17127). Neither work has a source record that licenses it. Holding the contrast was right. Optatus I.14 has our own side's men answering "Thanks be to God" (line 183), which tells against making it a badge.
- **11. The Passio Donati sermon (`don.term.martyr-martyrdom`).** "Read aloud again on the yearly feast" stands on ch. I, acts read "anniversaria solemnitate" (lines 246-249), with ch. IX's "anniversalis dies religiosa devotione ... celebratur" (lines 541-542). No kneeling is voiced. The dead "clausis admodum oculis" in the middle of the basilica (lines 533-535) are not re-told in a way that breaks OG-32.
- **12. How many persecutions (`don.term.martyr-martyrdom`, `don.term.persecutio`).** The sermon names a persecution after Caecilian: "persecutionis etiam Caecilianensis" (lines 532-539), pressed "Caeciliano ... tunc instante" (lines 326-328). Both records now tell it and no longer count two. They agree with each other and with `don.gravity.church-of-the-martyrs` and `don.gravity.martyr-cult-identity`, which place the Sicilibba wound apart from 347-348. `don.term.persecutio` `retrieval.retrieve_when` still says "the difference between the two persecutions" (frozen field; for the project lead).

## Rulings on the fixers' unsettled items

- **don.term.confessor.** The divergence_note's Doc_03 tension claim is not spoken: project lead. The Acts' contested provenance in `senses.evidential`: fair, with the wording point in finding 9.
- **don.term.deo-laudes.** The Monceaux tome 4 widening and a source record for Enarrationes in Psalmos: project lead. The divergence_note: project lead. The Duval entry stays under the waiver: correct.
- **don.term.ecclesia.** The Breviculus Collationis widening (Petschenig, lines 63755-63760; no Petschenig source record names the Breviculus): project lead. Divergence_note: project lead.
- **don.term.episcopus.** "393" and "394": correctly kept under the dates rule. The council names: rest on editors' endnotes and presence-only texts; policy, project lead. 279 and 286 "by one count": supported as hedged (passage above). "Cirta was Petilian's": the acts give "Petilianus Constantiniensis" (pl11, line 113074) and Optatus's appendix has "the City of Constantine" (line 7222); that Constantina is Cirta rests on NPNF headings. Fair as a place name; project lead if the rule on editors' identifications is meant to reach place names. The Numidian basilica entry stays under the waiver: correct.
- **don.term.liber-regularum.** `false_friend` keeps "attested" (OG-31 set wording; false_friend is outside the gate): leave as is. Divergence_note's unhedged "condemned him c. 380": not spoken; project lead. The Contra epistulam Parmeniani I.1 widening for "perhibent": project lead.
- **don.term.martyr-martyrdom.** "347-348" kept: correct. `senses.personal` last sentence on the self-name: OG-63, project lead.
- **don.term.pars-donati.** The Psalmus entry is presence only and carries no spoken claim: fine. Augustine's usage of "Donatist": project lead.
- **don.term.persecutio.** Dates kept: correct. Frozen `retrieve_when`: project lead. The quoted span 'The Romans persecuted the Christians' is a hearer's sample line, not a quotation: fair.

## Second read of unchanged records

None. The part 5 unchanged list (`/home/claude/work/p2/assign/don_R5_unchanged.txt`) is empty.

## For the project lead

- OG-31 tells the world to voice "layman" only "as Monceaux's", and the brief's gate counts a modern scholar's name in an emic spoken field as a failure. `don.term.liber-regularum` `senses.informational` sits on that conflict (finding 5).
- Possible widenings named by the fixers: Monceaux tome 4 (Deo laudes against Deo gratias), a source record for Enarrationes in Psalmos (npnf108), the Breviculus Collationis (Caecilianists), and Contra epistulam Parmeniani I.1 (perhibent).
- The council names Cebarsussi and Bagai, and "310 bishops", rest only on editors' notes and presence-only works.
- Frozen fields that now disagree with corrected spoken fields: `don.term.persecutio` `retrieval.retrieve_when` ("two persecutions"); the divergence_notes of confessor (Doc_03 tension), episcopus (build note), liber-regularum ("condemned him c. 380", Monceaux's "only member"), and deo-laudes ("the build's one non-mediated anchor").

## For the build thread: same fault elsewhere

None named in the part 5 notes.

## What was searched

- Every changed locus with line numbers, printed in: monumenta-vetera-donatistarum_migne-pl8.txt (lines 136-148, 240-262, 300-345, 490-560, 615-705, 880-895, 1376-1433), monumenta-vetera-donatistarum-303-340_migne-pl8.txt (1716-1728, 2020-2048), npnf104 (10826-10910, 15504-15508, 17110-17130, 17455-17478), npnf102 (53010-53046), optatus_against-the-donatists.txt (191, 1942, 1950-1963), pl11 (73320-73366, 118958-118972), Monceaux tome 5 (3175-3200, 3208-3216, 3310-3318), cil8 file header (40-68).
- "Deo laudes", "Deo gratias", "Praise to God", "Thanks be to God" across cic/texts (all files, then npnf101, npnf104 and Optatus by name).
- "Caecilianist", "cilianist", "cilianens" in pl11, Optatus, both Migne PL 8 files and the Petschenig file.
- "Bagai", "Cabarsus", "Cebarsus" in npnf104, npnf101 and Optatus; "primate" in npnf104 and Optatus.
- "greater number", "majority", "more numerous", "greater part" in Optatus, which led to Book VII ch. I, line 4843 (finding 2).
- "Macari", "Paul" in the Passio Marculi; "basilic" in the Passio Donati; "proconsul", "Anulin" in the Acta.
- Source records: answer-to-petilian, acta-saturnini, passio-donati-sermon, monceaux tome 5, de-doctrina III, optatus, the Petschenig family (for scope lines).
- Other records telling the Carthage dead (grep "Advocata", "Sicilibba"; "two persecutions").

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
