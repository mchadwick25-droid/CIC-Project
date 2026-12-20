# Don full-read review, round 1, part 7 (gravity records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Set: eight changed records (`don_R7_changed.txt`); the unchanged list is empty.

VERDICT: REVISE. Blocking 3, non-blocking 6, dates to restore 0.

## Table of changed records

| Record | Sentences changed (incl. loci) | Result |
|---|---|---|
| don.gravity.circumcellion-agonistici | 12 | Pass on its changes; one non-blocking wording point (N1) |
| don.gravity.martyr-cult-identity | 4 | REVISE: unchanged false count "Three texts of ours" (B3) |
| don.gravity.ministerial-purity | 3 | Pass |
| don.gravity.parallel-hierarchy | 5 | Pass; Bagai name note (N2) |
| don.gravity.parallel-institutional-hierarchy | 4 | Pass |
| don.gravity.principled-refusal-vs-pragmatic-recourse | 3 | REVISE: unchanged "three points" count (B1) |
| don.gravity.purity-rigor-vs-institutional-reception | 8 | REVISE: new false limit "Its own document is" (B2) |
| don.gravity.rebaptism-boundary-marking | 7 | Pass |

All eight: body empty, `use_note.status` provisional, no confidence field changed, no record-talk word added in a spoken field, no new quoted span of 3 or more words, no year removed. Every new line range was printed and checked; each begins at its own chapter and holds the cited words (Letter 185 ch. 3 at npnf104 line 19449; On Baptism I.1 at 10809 and I.5 at 10896; Answer to Petilian I.1 at 15356, I.24 at 15683, II.58 at 17020; Letter 51.2 at npnf101 29490; Canons LVII at npnf214 34587 and LXVIII at 34960; Passio Donati chs. I and IX at pl8 lines 233 and 541; Ziwsa III.4 at 7017; Optatus English III.4 at 1996-2012; pl11 tally at 73364).

## Findings

### Blocking

**B1. don.gravity.principled-refusal-vs-pragmatic-recourse, `description` paragraphs 3 and 4 (also `use_note.means`, unvoiced).** Words: "Yet at three points we also turned to that same imperial power for our own gain." and "These are three separate acts that can be shown." The fixer read these and left them. Optatus, Against the Donatists, Book I, chs. XXV-XXVI (cic/texts/optatus_against-the-donatists.txt, lines 283-289): "Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied" and "At the same time Donatus also asked that he might be allowed to return". Book III, ch. IV (line 2006): the bishops of our party "are said to have written to Taurinus ... they requested that they should be punished". So the three are not the whole count. The twin record `don.gravity.refusal-against-recourse` now says "Here are three of those times." The two records tell one matter two ways (brief matter 1). Fix: "Yet we also turned to that same imperial power for our own gain. Here are three of those times." and "These are three separate acts that can be shown." may stay after that change. For `use_note.means`: "turned to imperial machinery more than once, as at 313, 361 and the 390s".

**B2. don.gravity.purity-rigor-vs-institutional-reception, `description` paragraph 5 (new).** Words: "Its own document is the sentence of Bagai." This new sentence narrows the episode to one document. Letter 51.2 (cic/texts/npnf101_augustine-confessions-letters.xml, lines 29510-29511): "Your own Council is witness. We have also the proconsular Acts, in which you have not once, but often, affirmed this." Letter 51.4 (lines 29561-29562): "as the Acts testify". Letter 51 is this record's own source. The twin `don.gravity.rigor-against-reception` says "Its own documents include the sentence of the Bagai council". Fix: "Its own documents include the sentence of Bagai."

**B3. don.gravity.martyr-cult-identity, `description` paragraph 2 (unchanged, read and left).** Words: "Three texts of ours carry it." The count reads as all. Petilian's quoted letter carries the same conviction: Answer to Petilian II.90.196 (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 17569): "He ordained that we should undergo death for the faith ... For Christianity makes progress by the deaths of its followers." The twin `don.gravity.church-of-the-martyrs` was changed on this ground to "Texts of ours carry it, these three among them." Fix: "Texts of ours carry it, these three among them."

### Non-blocking

**N1. don.gravity.circumcellion-agonistici, `manifestations[1]` and `use_note.means` (new) against `description` paragraph 2.** Words: "which Optatus says our bishop at Bagai gave them" and "Optatus says our bishop at Bagai gave them that name", beside "Beyond that bare fact and their own name". Optatus III.4 (Ziwsa lines 7033-7037): "praecones ... misit, circumcelliones agonisticos nuncupans" (sent heralds, calling the circumcellions agonistici). The passage says he called them so; it does not say he first gave the name, and "their own name" says more than the in-scope text. The description's new sentence "Optatus tells that Donatus, our bishop at Bagai, called them agonistici" is exact. Fix: "which Optatus says our bishop at Bagai called them"; "Optatus says our bishop at Bagai called them by that name"; and "Beyond that bare fact and that name".

**N2. don.gravity.parallel-hierarchy (`sources` On Baptism locus, new) and don.gravity.purity-rigor-vs-institutional-reception (`manifestations[1]`, new "quoting the Bagai sentence").** On Baptism I.5.7 (npnf104 lines 10906-10910) says only "to use the language of their own Council"; the name Bagai stands in the editor's note at line 10909 ("The Council of 310 Donatist bishops, held at Bagai in Numidia"). Answer to Petilian I.24.26 names it only in the note at line 15688 ("That of Bagai."), and Letter 51.2 only in the inserted note at npnf101 lines 29499-29503. Augustine's own words give "three hundred and ten" (npnf101 lines 29520-29521). The name Bagai was already in both records before this pass, so this is not a new claim; it is the brief's matter 8 and goes to the project lead.

**N3. don.gravity.martyr-cult-identity, `use_note.means` (changed) against `manifestations[2]` (changed).** The fixer removed "at the martyrs' own grave" as unsupported but kept "lived in graveside commemoration". Passio Donati ch. VIII (pl8 lines 534-537): "Basilica, inquam, intra cujus parietes et occisa et sepulta sunt corpora numerosa, et illic ... memoria prorogatur." Memory kept in the basilica where the dead lie is fair; no line says the sermon was read there. Both fields are defensible as they stand. The twin `don.gravity.church-of-the-martyrs` keeps "the annual commemoration at the grave". No change needed; noted for consistency.

**N4. don.gravity.principled-refusal-vs-pragmatic-recourse, `description` paragraph 3 (changed).** New: "Those laws were the emperors', and we pressed them before the proconsuls." True to Answer to Petilian II.58.132 (lines 17028-17035, "through whose proconsuls", "under laws which have been passed against heretics"). The fixer called the old "imperial and proconsular" a stretch, but line 17028 also says "making use of the edicts of the proconsul". The old words were not wrong; the twin keeps them. No change needed.

**N5. Scope of `don.source.augustine-answer-to-letters-of-petilian`.** Its body says only II.9, II.23, II.84 and II.52 were read and "The remainder of the work was not independently re-collated." New loci in this set cite I.1.1-2, I.24.26 (purity-rigor) and II.58.132 (principled-refusal). The source record states no ONLY limit and the world file lists none for it, so these are not scope breaches; the project lead may want the read passages widened in the source record.

**N6. don.gravity.circumcellion-agonistici, `relations`.** The Maximianist-involvement sentence and manifestation were held, but `relations` still carries `don.force.maximianist-fracture` and `don.gravity.rigor-against-reception`. Relations are the lead's by rule; listed below.

## Dates to restore

None. No AD year or span was removed or changed in this set. The 419 change in `don.gravity.rebaptism-boundary-marking` keeps the year and follows the world file ("that year dates the compilation, not the canon").

## Rulings on the fixers' unsettled items

- circumcellion-agonistici, gloss "the contestants" for agonistici: fair (a rendering of the word built on agon, contest; Optatus's translator's "fighting dervishes" at line 2000 is an English rendering, not the Latin).
- circumcellion-agonistici, divergence_note still says the name "reaches this record only through Augustine": wrong against Optatus III.4 (Ziwsa lines 7033-7037). Build field: for the project lead.
- circumcellion-agonistici, "Bagai, in Numidia": rests in the read files on editors' notes (npnf104 lines 10909, 13722). Policy (like the dates rule): for the project lead.
- martyr-cult-identity, "at Novapetra": SUPPORTED. The Passio Marculi names the place itself: pl8 line 990 "statim eum secum ad castellum" and line 1010 "Novae Petrae, quod ardui montis praecipitio ei nomine et vicinitate conjunctum est". The fixer's note that it stands only in editors' notes is mistaken (brief matter 16: the passage bears out "the fort of Novapetra beside a cliff"). Clubs: line 1005 "acerbis fustium ictibus".
- martyr-cult-identity, "every twelfth of March", "347-348", years 317-348: dates rule; stay.
- ministerial-purity, "Petilian of Constantina": SUPPORTED. 411 acts, pl11 line 113074, "Petilianus Constantiniensis"; Answer to Petilian I.1.1 (line 15364) sets the letter in the church of Constantina.
- ministerial-purity, divergence_note "fullest surviving Donatist voice": build field; for the project lead.
- parallel-hierarchy and parallel-institutional-hierarchy, "The Vandal capture of Carthage in 439 removed the imperial power it had contested" and "It held town for town ... to 439": rest on standard chronology; dates rule; stay.
- purity-rigor-vs-institutional-reception, divergence_note "Registry rows": build field; lead.
- rebaptism-boundary-marking, "(592)" in an etic manifestation: dates rule and the world file's Gregory exception; stay. "Imperial law paid it sustained attention. Rebaptizing Catholics was itself a targeted offense": fair on Boyd's narrative (boyd file lines 7000-7027), which this record does not cite; no change asked, since adding a sources entry is the lead's call.
- Register: martyr-cult-identity, parallel-institutional-hierarchy, principled-refusal, purity-rigor and rebaptism-boundary-marking are etic but speak as "we". For the project lead.

## Second read of unchanged records

The unchanged list for part 7 is empty, so no record was second-read. Unchanged sentences inside the changed records were read; B1 and B3 come from that read.

## For the project lead

- Possible widenings the fixers named (Enarr. in Ps. 132.6 for Donatists explaining "agonistici"; Letter 108; Letter 88 for circumcellions near Hippo; Contra Cresconium IV and Enarr. in Ps. 36 s. 2 for the Cebarsussi sentence; the Gallic Chronicle line 71308 for 439; CTh 16.6 for laws against rebaptism). No sentence in this set rests on them.
- Bagai as the council's name rests on editors' notes in every in-scope text read (N2).
- circumcellion-agonistici `relations` and `divergence_note` disagree with the corrected fields (N6).
- The twin pairs in this set (parallel-hierarchy / parallel-institutional-hierarchy) now read the same; other twins differ as noted in B1-B3 and N3-N4.

## For the build thread: same fault elsewhere

- "three times" for the appeals to imperial power still stands in `don.witness.refusal-and-recourse` ("Three times, at three real moments"), `don.witness.one-formation-aim` ("we set aside three times"), `don.contested.refusal-of-imperial-legitimacy` ("three times"), `don.contested.refusal-against-recourse` ("We turned to imperial and proconsular machinery three times") and `don.craft.fidelis-voice` ("the three times"). Optatus I.XXV-XXVI and III.IV show more.
- `don.gravity.rigor-against-reception` manifestation: "the deacon Maximian's break ... and the council at Cebarsussi that set him up as bishop" rests on the npnf104 editor's note (line 10836); no in-scope ancient text names Cebarsussi.

## What was searched

- `git diff bf700a7e 3fa0df13` for each record; each record read whole in the working tree; each notes file read.
- Ziwsa Optatus lines 7008-7040; Optatus English lines 255-295, 1063-1075, 1996-2012.
- npnf104: On Baptism I.1 (10805-10845) and I.5 (10893-10918); Answer to Petilian I.1 (15350-15372), I.24.26 (15683-15690), II.15.35 (16076-16081), II.58 (17018-17036), II.90.196 (17566-17570), II.97.224 (17866-17875); Letter 185 chs. 3-4 (19445-19495). Every "circumcell" line in npnf104 and every "Baga" line in npnf104, npnf101 and Optatus English. Proximity search of circumcellions within three lines of Maximianists in npnf104, npnf101 and Optatus English: only prolegomena and Answer to Petilian I.24.26, which does not say circumcellions acted against the Maximianists. "Hippo" in Letter 185: none.
- npnf101 Letter 51, lines 29485-29590.
- npnf214 Canons LVII (34583-34660) and LXVIII (34955-35045).
- pl11 411 acts: lines 73340-73366 (the tally "inventi e Catholicis 286, et ex Donatistarum parte 279", bishops present who signed the mandates), 117588-117592 (Petilian speaks), "Constantiniensis" (line 113074).
- pl8 monumenta: Passio Donati lines 226-250 and 520-547; Passio Marculi lines 990, 1000-1020, 1160-1175; "castell", "petr", "noct".
- Source records: ziwsa, correction-of-the-donatists, answer-to-petilian, answer-to-letters-of-petilian, letter-51, both On Baptism ids, code-of-canons-419, passio-donati-sermon, gregory, migne-pl11, gesta-collationis, optatus appendix and against-the-donatists, acta-saturnini. License lines for every new or changed entry: public-domain, as every other don entry for those sources.
- Twin and related records: rigor-against-reception, rebaptism-boundary, church-of-the-martyrs, refusal-against-recourse; grep across records/don for "three times / three points / three separate / more than once".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
