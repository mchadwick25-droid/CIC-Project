# don full-read review, round 1, part 18 (2026-12-20)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, diff `bf700a7e..3fa0df13`. Changed records: 7. Unchanged records: 1.

VERDICT: REVISE. Blocking 2, non-blocking 6, dates to restore 0, rulings 6, unchanged records second-read 1 (sound).

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.limit.womens-own-voice | 1 (why_sources_cannot_answer, not spoken) | Sound |
| don.contested.bishop-count-411-conference | 5 (held_against 2, concedes 1, use_note 2) and 2 source entries | Sound; one non-blocking scope note |
| don.contested.church-of-the-martyrs | 4 (held_against 3, concedes 1) and 4 source entries | Sound; one non-blocking |
| don.contested.circumcellion-agonistici | 4 (held_against 3, not_for 1) and 2 source entries | REVISE: one blocking false limit; one non-blocking |
| don.contested.circumcellion-character | 4 (held_against 2, concedes 2) and 2 source entries | REVISE: one blocking false limit |
| don.contested.cirta-reserved-to-the-lord | 2 (held_against 1, concedes quote) and 1 source entry | Sound; one non-blocking |
| don.contested.maximianist-reception | 1 (concedes) | Sound; two non-blocking on unchanged loci and wording |

All seven bodies are now empty. No confidence mark moved. `use_note.status` went to provisional in the two records whose use_note changed (bishop-count, agonistici). The others changed only fields that are not compiled (why_sources_cannot_answer; contested held_against and concedes, engine/m1/gates.py lines 889-903). No `means` runs past one sentence. No `not_for` runs past four lines. The only emic record (womens-own-voice) had no spoken field changed. Every new `license:` line copies the value other don entries carry for the same source (ziwsa 4 of 4, augustine-donatist-correspondence 3 of 3, petschenig-csel51-53 2 of 2, passio-isaac-et-maximiani all public-domain). No duplicate entries for one source in one record.

## Findings

### 1. BLOCKING. don.contested.circumcellion-agonistici, held_against item 2

Words: "In the texts this world holds it stands in Optatus's Latin (Against the Donatists III.4) ... naming them agonistici; no vendored passage of Augustine gives the name."

Source: cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446 (Enarr. in Ps. 132.6). Line 123420: "Dicant quid eos vocent, et audietis. Agonisticos eos vocant." Lines 123423-123427: "ostendant ubi scriptum sit nomen agonisticorum. Sic eos, inquiunt, appellamus propter agonem. ... milites Christi agonistici appellantur." Lines 123441 and 123445 repeat "agonisticos". The brief itself names this file as a vendored text with no source record in this world. The world file's open items also name this passage ("the Latin of Enarr. in Ps. 132.6 has Donatists explaining the name"). And don.term.agonistici cites the same words through Monceaux tome 4 (locus "milites Christi agonistici appellantur").

Why: the new clause is a false limit that a vendored text contradicts. Rule (a) says such a limit is softened, not created. The fixer's notes say the Enarrationes is "not in any vendored file of this world", but it is vendored; it only lacks a source record. Because the Enarrationes has no source record, no positive sentence may rest on it either.

Minimal fix: delete the clause "; no vendored passage of Augustine gives the name". Then change "rests on single-channel reportage" to "rests on reportage from opponents". Put Enarr. 132.6 on the list of possible widenings for the project lead.

### 2. BLOCKING. don.contested.circumcellion-character, held_against item 2

Words: "Optatus (Against the Donatists III.4) has Donatus, bishop of Bagai, summon the circumcelliones by that name, and no vendored passage of Augustine gives it."

Source: the same passage as finding 1, Enarr. in Ps. 132.6, lines 123420-123445.

Why: this is the same false limit. The sentence before it, "reaches this world's texts only through an opponent", is still true, since Augustine is an opponent too.

Minimal fix: end the sentence at "summon the circumcelliones by that name." Delete ", and no vendored passage of Augustine gives it".

### 3. Non-blocking. don.contested.circumcellion-agonistici, use_note.not_for line 1, and concedes "single-channel"

Words: "a claim that any text this world holds gives agonistici as the group's own name for itself"; concedes: "the self-designation reliable reportage but single-channel".

Source: Enarr. 132.6 (lines 123420-123427) has the Donatist party say "Sic eos ... appellamus". That is the party's name for the group, not the group's name for itself. So the not_for line is not contradicted. But "this world holds" reads loosely next to a vendored file that carries the name, and "single-channel" holds only for the texts that have source records.

Fix (optional): "a claim that any text gives agonistici as the group's own name for itself". The concedes field is the build's own wording; leave it for the lead.

### 4. Non-blocking. don.contested.bishop-count-411-conference, new sources entry don.source.petschenig-scripta-contra-donatistas-csel51-53 (Breviculus collationis I.14)

Words: "Augustine, Breviculus collationis, first day, ch. XIV (... lines 63374-63420 and 63463-63465)".

Check: lines 63374-63420 begin at chapter XIIII ("XIIII. Quarto decimo loco mandatum etiam Donatistarum", line 63374) and hold "nomina Donatistarum episcoporum esse ducenta septuaginta nouem annumeratis etiam illis, pro quibus absentibus alii subscripserant, computato et illo defuncto" (lines 63415-63418) and "catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex" (lines 63419-63420). Lines 63463-63465: "omnium nomina cum ipsis etiam, pro quibus alii subscripserant, ducenta septuaginta nouem subscriptio continebat". The ranges are right. The record's new words match them.

Scope: the source record's `work` line is the whole edition ("Scripta contra Donatistas, CSEL 51 and 53"), and it says nothing that limits it to certain works. But its body names only four works, all held for presence or dating only (rows 17, 18, 37, 56), and the Breviculus is not among them. don.force.maximianist-fracture already cites the Breviculus through the same source id. I judge the entry inside the work line, so it is not blocking. Whether the Breviculus is licensed for claims is a question for the project lead.

### 5. Non-blocking. don.contested.cirta-reserved-to-the-lord, held_against item 3

Words: "Every account of this council in this world's texts comes from the movement's later opponents. They are Optatus's narration ..., the Acts he says he subjoined as proof ..., and Augustine's retelling in Letter 43 ..."

Sources: optatus_against-the-donatists.txt line 183 (I.14, "in the Appendix to these books I have subjoined"); npnf101 lines 27601-27626 and 27823-27886 (Letter 43.3, 43.10-11). These bear the sentence out. One point: the Acts are minutes of the council itself, which opponents brought forward. They were not written by those opponents.

Fix (optional): "Every account of this council in this world's texts is brought forward by the movement's later opponents."

### 6. Non-blocking. don.contested.church-of-the-martyrs, held_against item 3

Words: "They are the attack the Passio Donati sermon tells, which it says soldiers carried out to serve the traditores (its date disputed), and the Macarian repression of 347-348."

Source: monumenta-vetera-donatistarum_migne-pl8.txt, lines 499-520 (ch. VI): "militum manus traditorum furiis ministrantes"; "cohors militum progreditur ad Christianorum necem a Pharisaeis neotericis procurata". This supports the sentence. The sermon also names Caecilian as the man who pressed the attack: line 326 (ch. II), "Res apud Carthaginem gesta est Caeciliano ... tunc instante". The sentence is true as it stands, but it could be stronger.

Fix (optional): "which it says Caecilian pressed and soldiers carried out to serve the traditores".

### 7. Non-blocking. don.contested.maximianist-reception, sources loci for Contra Cresconium and the Psalmus (unchanged)

Words: Contra Cresconium locus "'the Synod had granted a season of delay during which all who returned should be held innocent'"; Psalmus locus "'Why rebaptize us... when you do not repeat the rite upon your once expelled but now restored Maximianists?'"

Source: npnf104 line 10353 (the editor's prolegomena summary of Contra Cresconium III, "The Synod had granted a season of delay during which all who returned should be held innocent"). The Psalmus words appear in no vendored file; the nearest is the prolegomena at npnf104 line 10180. Both loci put an editor's English summary in quotation marks as if it were the work's own words. Neither locus is spoken. held_against item 1 already labels the first one correctly.

Fix: in each locus, add "(the NPNF editor's summary)".

### 8. Non-blocking. don.contested.maximianist-reception, held_against item 1 (unchanged)

Words: "the Bagai council itself 'had granted a season of delay ...'".

Source: the prolegomena at npnf104 line 10353 says only "The Synod". The name Bagai comes from the editor's notes and prolegomena (npnf104 lines 10238, 10909 "The Council of 310 Donatist bishops, held at Bagai", 11525). I found no passage in Augustine's own text that names Bagai. The sentence is not spoken and was not changed in this pass. Listed for the lead under matter 8.

## Dates to restore

None. No AD year or span was removed or changed in these seven records. "347-348", Mabillon's c. 340, Monceaux's 317 and 320, "(305)", "411" and every `use_note.years` stand as they were.

## Rulings on the fixers' unsettled items

1. don.limit.womens-own-voice, the Doc_02 quotation "No comparably individually-attested ... woman has been identified this pass" against Victoria in the Acta Saturnini (monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 1615-1622, "Nullius, inquit, persuasione profecta sum ... quia christiana sum"). The field is not spoken, and it reports what a build document says. This is policy, so it goes to the project lead. The record's own spoken limit ("We have neither woman's own words") is true. I searched Optatus English (13 Lucilla hits, including the Gesta apud Zenophilum, lines 6198-6776) and Letter 43.17 and 43.26, and found no words of either woman.
2. don.limit.womens-own-voice, the waived unvendored citation. Left as it is under the waiver. This is policy, so it goes to the lead.
3. don.contested.bishop-count-411-conference, "seated" in other records. Ruling: stretch. Breviculus I.14 (lines 63415-63418, 63463-63465) counts 279 names on the mandate, absent signers and one dead man included. It is not a count of bishops present. A true wording: "by one count, 279 bishops were named on the Donatist side." This claim's own "seated" is the contested position held against, so it stands. The records outside this set are listed below.
4. don.contested.church-of-the-martyrs, dates and the "second persecution" wording elsewhere. Dates: left (dates rule). On "second": supported by the passage. The Passio Donati (ch. II line 326, ch. VI lines 499-520) lays an earlier, post-schism attack at Caecilian's and the traditores' door, so "the second" persecution is unsupported where it means the first one after the schism. Records outside this set are listed below.
5. don.contested.circumcellion-agonistici, the Frend and Shaw entries keep loci that describe readings. Loci are not spoken. This is policy, so it goes to the lead. I accept the held claims: I found no vendored text that carries either reading.
6. don.contested.maximianist-reception, the Contra Cresconium locus quotes the NPNF summary. Ruling: unsupported as an attribution in a locus, non-blocking (finding 7).

## Second read of unchanged records

Only one record was unchanged, so I read it: don.contested.augustine-precipice-charge (a suicide-question record). I read each sentence against the passages:
- claim: Optatus III.4, optatus_against-the-donatists.txt line 2014 ("out of desire for a false martyrdom ... cast themselves down headlong"); Answer to Petilian II.114, npnf104 lines 16887-16891. Supported.
- held_against 1: Letter 185.12, npnf104 lines 19451-19456; Petilian II.46, 110, 114, 160, 193, 197, 204 at lines 16209, 16857, 16889-16890, 17232, 17532, 17575, 17715. Supported.
- held_against 2: line 16209 ("Marculus and Donatus, present a great question,--whether they threw themselves down a precipice ... or whether they were thrown down"). Supported.
- held_against 3: monumenta-vetera-donatistarum_migne-pl8.txt lines 1232-1235 ("crudeli dextera in praeceps impulit martyrem"). Supported.
- held_against 4: Circumcelliones named at II.46, 110 and 204; "your martyrs" and "those confessors of yours" at II.114, 160 and 193. True. II.195 (line 17550) also names the Circumcelliones and Marculus, but it is not cited as a charge passage, so the sentence stands.
- held_against 5: II.114 answers Petilian's "The traitor hung himself" (line 16890). Supported.
- concedes, "Augustine treats such deaths as common": II.46 "examples of daily occurrence", II.197 "so great a crop of similar suicides". Supported.
- use_note: it gives no verdict, no comfort and no crisis wording. Sound.
No faulty sentence.

## Matters several records tell (those this set touches)

- 5 (the 411 count). The Breviculus I.14 bears out that the 279 are names on the Donatist mandate, absent signers and one dead man included. It gives 286 as the names of all Catholics present, and adds "uiginti enim non subscripserant" (line 63421), which fits 266 signers plus 20 present. bishop-count now tells it that way. The records outside this set that still say "seated" are listed below.
- 6 (agonistici). Optatus III.4 (Ziwsa lines 7025-7039, "circumcelliones agonisticos nuncupans") bears out that Donatus of Bagai used the name. Enarr. in Ps. 132.6 (vendored, no source record) has Donatists explain it. Both records in this set wrongly add that no vendored passage of Augustine gives it (findings 1 and 2).
- 7 (Cirta). Letter 43.3 and 43.10-11 bear out a second account besides Optatus's. cirta-reserved-to-the-lord now tells it that way.
- 8 (Maximianists). This set says only "no reordination, no repeated baptism", which Letter 51 (npnf101 lines 29615-29617) and On Baptism I.1.2 (npnf104 line 10838) bear out. "Bagai" and "310 bishops" rest on NPNF notes only (finding 8).
- 12 (persecutions). church-of-the-martyrs now gives the Passio Donati attack and the Macarian repression, which the sermon bears out (ch. II, ch. VI).

## For the project lead

- Possible widening: Augustine, Enarr. in Ps. 132.6 (augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446): Donatists give and explain the name agonistici. No don source record names the file.
- Possible widening: whether don.source.petschenig-scripta-contra-donatistas-csel51-53 licenses the Breviculus collationis for claims (finding 4).
- Possible widenings the fixer listed: Letter 88.1 (npnf101 lines 36493-36503) and Letter 133.1 (lines 45916-45925), the Circumcelliones of the district of Hippo. Contra Cresconium III.27 for the Acts of Cirta.
- Doc_02 SS6's sentence on women set against Victoria's words in the Acta Saturnini (ruling 1).
- Bagai as the council's name rests on NPNF notes (finding 8).

## For the build thread: same fault elsewhere

- "seated" or "sat" for the 279: don.force.conference-of-411-verdict ("By one count, it seated 279 Donatist bishops"; "279 Donatist against 286 Catholic bishops seated by one count"), don.force.conference-of-carthage-verdict ("it seated 279 Donatist bishops"; "bishops seated, by one count"), don.term.episcopus ("279 of our bishops sat facing 286 of theirs"; locus "bishops seated"), don.dw.two-churches-in-one-town locus ("279 of our bishops answering by name").
- "the one tally": don.gravity.parallel-hierarchy and don.gravity.parallel-institutional-hierarchy loci ("the one tally gives 286 against 279") and don.contested.parallel-hierarchy ("the 279 was not found in the text of the acts read here"). Breviculus I.14 gives the same figures.
- Agonistici "only through Augustine": don.gravity.circumcellion-agonistici line 19 ("SELF-DESIGNATION: reaches this record only through Augustine's own report of it") and don.term.agonistici line 20 ("this record only through Augustine's report of it"). Optatus III.4 (Ziwsa lines 7025-7039) contradicts both.

## What was searched

- The diff `bf700a7e..3fa0df13` for all 7 changed records. All 8 records were read whole, along with their notes files.
- Passages opened and printed: Optatus English lines 183, 197-229, 1996-2014, 2062-2098, 6198-6776; Ziwsa lines 7012-7042; monumenta-vetera-donatistarum_migne-pl8.txt lines 229-340, 495-522, 1100-1113, 1226-1236, 1630-1646; monumenta-vetera-donatistarum-303-340_migne-pl8.txt lines 1612-1623; npnf101 lines 27601-27626, 27820-27886, 28044-28048, 28350-28390, 29613-29618; npnf104 lines 10180, 10238, 10350-10355, 10834-10840, 10906-10911, 16200-16215, 16857, 16884-16893, 17232, 17532, 17550, 17575, 17715, 19449-19456; Petschenig lines 63360-63425, 63455-63470; pl11 lines 73355-73368; Enarrationes Latin lines 123405-123450.
- grep -i "agonist" over npnf101, npnf102, npnf103, npnf104, npnf108, Petschenig and the Enarrationes Latin. grep for Bagai and Cebarsussi in npnf101 and npnf104. grep for "279" across records/don. grep for "only through Augustine" and "only through Optatus" across records/don. grep for "Breviculus" across records/don. The scope lines of the source records cited by new entries.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
