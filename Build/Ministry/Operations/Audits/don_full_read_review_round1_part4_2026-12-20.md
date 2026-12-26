# don full-read fix pass: review, round 1, part 4 (2026-12-20)

Reviewer: independent Opus review, round 1

Range read: `bf700a7e..3fa0df13` on `claude/records-full-read-don`. Records: the eight ids in `don_R4_changed.txt`. The unchanged list for this part is empty.

VERDICT: REVISE. 7 blocking, 8 non-blocking, 0 dates to restore.

| Record | Sentences changed (notes) | Result |
|---|---|---|
| don.witness.one-formation-aim | 10 | REVISE (B1, B3; N1, N2) |
| don.witness.refusal-and-recourse | 4 | REVISE (B2; N3) |
| don.term.agonistici | 12 | REVISE (B4; N4) |
| don.term.anniversaria-commemoratio | 7 | REVISE (B5, B6) |
| don.term.caecilianist | 2 | PASS WITH NON-BLOCKING (N5) |
| don.term.catholicus | 5 | PASS (one gate note for the build thread) |
| don.term.church-of-the-martyrs | 7 | PASS (one item for the project lead) |
| don.term.concilium | 9 | REVISE (B7; N6, N7) |

Front matter in all eight: confidence unchanged; `use_note.status` is provisional; body empty; `means` one sentence; `not_for` at most four lines. No record-talk word, "modern", scholar name or year after 439 in a changed spoken sentence. New `sources` entries carry `source_id`, `locus` and `license: public-domain`, the value every other don entry for that source carries (acta-saturnini 5, optatus-appendix 36, passio-donati 21, augustine-correction 4). No duplicate entry for one source in one record. Every new line range was printed and holds the cited words, starting in the right chapter: sermon lines 233-249, 532-544, 645-651, 103-126; Acta Saturnini 2254-2284; npnf104 19431 and 19493-19494; Optatus 7338 and 7374 (under the Appendix XII and XVI headings at 7330 and 7366); Monceaux tome 5, 3094-3104.

## Findings

### Blocking

**B1. don.witness.one-formation-aim, `tensions[0]` (changed) and `text`.** Words: "turned to the emperor's own power three times, when it served our case"; text: "The refusal we held as principle, we set aside three times when it served us." The count is contradicted by in-scope texts. Optatus I.22 (`cic/texts/optatus_against-the-donatists.txt`, lines 255-265) gives the 313 petition. Optatus I.25 (lines 283-287) gives a second turn: "Yet Donatus thought well to appeal ... 'A Bishop has thought fit to appeal to us'". Optatus I.26 (line 291): "Donatus also asked that he might be allowed to return". Optatus II.16 (lines 1063-1066) gives Julian. Augustine, Answer to Petilian II.92 (`npnf104`, line 17722): "on your ancestors making their petition ... the first of them you accused before him, from the other you appealed to him". With the 390s (II.58, line 17035) that is at least four or five turns. Fix: "turned to the emperor's own power more than once, when it served our case"; text: "we set aside more than once when it served us."

**B2. don.witness.refusal-and-recourse, `tensions[0]` (changed) and `positions[1]` (changed).** Words: "three times we turned to his power for our own case anyway"; "Refusal was our settled stance, and the three exceptions stand beside it." Same passages as B1. The record's own list (313, 361, the 390s) leaves out the appeal from the Rome judgment, which Optatus I.25 and Answer to Petilian II.92 both tell. Fix: tensions "more than once we turned to his power for our own case anyway"; positions[1] "Refusal was our settled stance, and these turns stand beside it." The unchanged sentences "Three times, at three real moments" (positions[1]) and "But three times we went to that same power ourselves" and "those three times" (text) carry the same count; suggested wording: "These are three of the times we used the very machinery..."; "But more than once we went to that same power ourselves"; "those times".

**B3. don.witness.one-formation-aim, `positions[1]` (changed).** Words: "Our bishops washed those who came over to us, and they preached on our martyrs' yearly day where our dead lay." The sermon that carries the yearly day does not name its preacher or say he was a bishop. `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, line 226: "Nomen scriptoris ignotum." No other in-scope passage cited by the record says bishops preached on the day. Fix: "Our bishops washed those who came over to us, and on our martyrs' yearly day we preached where our dead lay."

**B4. don.term.agonistici, `senses.evidential` (changed).** Words: "The name agonistici you hear from Augustine, who reports why our side used it." Two faults. (a) "who reports why our side used it" is a new positive claim resting on Enarrationes in Psalmos 132.6 (`augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt`, line 123425: "Sic eos, inquiunt, appellamus propter agonem"), a file with no don source record. (b) The channel the sentence gives is not the only one, and the earliest is in scope. Optatus III.4 has a bishop of ours use the name: Ziwsa TEI line 3686-3687 "circumcelliones agonisticos nuncupans"; the same in the Ziwsa critical file that has a source record, `optatus_libri-vii-critical_ziwsa1893.txt`, line 7037 (OCR "SOniflticos nuncupans"); the English, `optatus_against-the-donatists.txt`, line 2000 ("called upon his fighting dervishes"), with the translator's lemma at line 2578 ("circumcelliones agonisticos"). This also settles the world file's open item: the name does not come "only through Augustine". Fix: "The name agonistici you hear from our opponents. Optatus tells that Donatus, our bishop at Bagai, called the men by that name." A new `sources` entry for `don.source.optatus-against-donatists` (Book III, ch. 4, line 2000; license public-domain) would carry it.

**B5. don.term.anniversaria-commemoratio, `senses.informational` (changed).** Words: "The sermon on the bishop of Advocata is one such sermon". This breaks the world decision OG-35 (Advocata "on one reading"), and the sermon is not about that bishop. Mabillon's admonitio, lines 127-132: "Inscribitur in manuscripto : De passione sanctorum Donati et Advocati. At in ipso sermone neutrius nomen habetur ... Honorati episcopi ... qui ex Abvocatensi oppido Carthaginem venerat." The record's own `false_friend[2]` already says "the sermon for the Carthage dead". Fix: "The sermon for the dead of Carthage is one such sermon, preached on the yearly day itself."

**B6. don.term.anniversaria-commemoratio, `senses.evidential` (changed).** Words: "The Latin name used here comes from the heading Mabillon gave the sermon." The phrase is not in a heading. It is in the body of Mabillon's note: lines 124-125, "Sermo est habitus 4 Idus Martii in solemni et anniversaria commemoratione". The heading over it is "IN SEQUENTEM SERMONEM ADMONITIO" (line 103; OCR "REQUENTEM"). The record's `world_word` and its source locus both say "editorial note" and "admonitio". Fix: "The Latin name used here comes from the note Mabillon set before the sermon."

**B7. don.term.concilium, `senses.evidential` (changed).** Words: "Beyond these sentences, we cannot show you how often our councils met or how they deliberated." The limit on deliberation is false. Optatus I.19 (`optatus_against-the-donatists.txt`, lines 213-229) tells of our first bishops meeting at Carthage to judge Caecilian, with Caecilian's challenge and Purpurius's words: "Let him stand forth as if he were to be consecrated Bishop, and let his head be well smacked in Penance." The fixer cited this passage to drop "what else it decided", but kept the same limit for deliberation. Fix: "We cannot show you how often our councils met."

### Non-blocking

**N1. don.witness.one-formation-aim, `positions[1]`.** "Our primate also stood before the emperor's officers and denied the emperor any standing in the church." The passage supports it (Optatus III.3, lines 1898-1904), but this record tells it flat, and `don.witness.refusal-and-recourse` tells the same event as "Our primate is reported to have said". Fix: "Our primate is reported to have told the emperor's officers that the emperor had no standing in the church."

**N2. Consistency, `text` of the two witness records.** one-formation-aim now says "How we explained this to ourselves, you hear only from the books of our opponents." refusal-and-recourse (unchanged) still says "We can show no account of how we explained those three times to ourselves." That is the wording the one-formation-aim fixer classed as a false limit, and it is close to the archivist talk OG-65 and OG-73 bar. For the recourse, the opponents give only guesses at our answer (Answer to Petilian II.92, line 17723: "O how you would wish that you could say"). Fix for refusal-and-recourse: "How we explained those times to ourselves, our opponents only guess." For one-formation-aim, "this" now covers both strains; "you hear only from the books of our opponents" fits the Maximianist strain (On Baptism I.5.7, lines 10910-10912) better than the recourse.

**N3. don.witness.refusal-and-recourse, `positions[1]` (changed).** "Refusal was our settled stance, and the three exceptions stand beside it." The fixer classed the old sentence as a later synthesis voiced as our own self-description, which `not_for[0]` excludes. The new words keep the same frame ("settled stance", "exceptions") in our voice. Fix (with B2): "You may hear it as a settled refusal, with these turns beside it."

**N4. don.term.agonistici, `plain_meaning` (changed).** "Augustine says our side called some of our country folk agonistici." True, but the next sentences shift back to the group as "us" ("Our opponents called us Circumcellions ... That we existed"). The Enarrationes words are also Augustine's guess at our answer ("Fortasse dicturi sunt", line 123417). Fix: "Optatus tells that one of our bishops called some of our country folk agonistici. It means contestants." This rests on the in-scope Optatus III.4 instead of the unrecorded Enarrationes.

**N5. don.term.caecilianist, `senses.evidential` (changed).** "Our sermon for the dead of Carthage teaches it." The sermon names the persecution after Caecilian (line 536, "persecutionis etiam Caecilianensis") and mocks the rival's title (lines 645-651). It never calls the rival's people "Caecilianists". Fix: "Our sermon for the dead of Carthage shows it."

**N6. don.term.concilium, `senses.evidential` (changed).** "The council at Bagai condemned Maximian and the twelve who ordained him". The cited Letter 185 (line 19493) says "twelve others who had been present at his ordination". Answer to Petilian I.10.11 (npnf104, line 15508), in scope, does say "the twelve ordainers of Maximianus" and quotes the decree, so the words stand. Add that locus to `sources` (`don.source.augustine-answer-to-petilian`, Book I, ch. 10, sec. 11, line 15508; license public-domain).

**N7. don.term.concilium, `senses.informational` and `senses.evidential` (changed).** The place names "Cebarsussi" and "Bagai" in the rewritten sentences rest only on editors' endnotes (npnf104 line 10836 "Cabarsussis"; line 10906 "held at Bagai"; line 15506 "That of Bagai") and on Contra Cresconium (presence only). The councils and their sentence are supported in scope (On Baptism I.5.7; Answer to Petilian I.10.11; Letter 185.17). The names were there before the pass. See the ruling below.

**N8. don.term.agonistici, `prior_sense` (changed).** "circum cellas, around the cellae" is true but leaves "cellae" unexplained to the hearer. The only etymology in the vendored files is Augustine's "cellas circumiens rusticanas" (country storehouses), quoted in an editor's note to Optatus (line 2578), from Contra Gaudentium, which is presence only. Leave it as is unless the lead widens scope.

## Dates to restore

None. No AD year or span was removed or changed in this part. The anniversaria-commemoratio change dropped "a seventeenth-century editor" and "a 1920 literary historian" from build talk in `senses.evidential`. Those dates were about editors, not the world's events, and the dates rule does not cover them.

## Rulings on the fixers' unsettled items

- one-formation-aim, Letter 93 sec. 12 (edicts against the Rogatists): policy, for the lead. It would add to B1's count, but B1 stands on in-scope texts without it.
- one-formation-aim, Contra Cresconium on the Maximianist reception: policy, for the lead.
- refusal-and-recourse, `not_for` line on the Rome and Arles rulings beside positions that name them: not a spoken sentence. It is not false. Leave it.
- refusal-and-recourse, "We can show no account of how we explained those three times to ourselves": ruled fair as to fact. No in-scope passage gives our own explanation, and Augustine only guesses at it (II.92, line 17723). The wording is archivist-shaped and the count is wrong; see N2 and B2.
- agonistici, the Enarrationes 132.6 reason for the name: no source record, so it cannot carry a sentence (B4). Policy, for the lead.
- agonistici, the Contra Gaudentium etymology: policy, for the lead.
- agonistici, the Monceaux tome 4 locus quoting a footnote (chapter headings only): an existing entry outside scope. For the lead.
- anniversaria-commemoratio, `world_word` "(the phrase is Mabillon's editorial note, not the sermon's own words)": supported. Lines 124-125 have the phrase in Mabillon's note. The sermon's own words are "anniversaria solemnitate" (line 248) and "anniversalis dies" (line 541).
- concilium, the names Cebarsussi and Bagai: rests on editor. No in-scope ancient text names either council. A minimal true wording, if the lead rules names like dates: "A breakaway council of our bishops chose Maximian as a rival primate in 393. The greater part of our bishops, in council, condemned that choice in 394."
- divergence_note items (one-formation-aim, agonistici "only through Augustine's report", anniversaria "the practice's invention", caecilianist "No vendored passage", catholicus "through Jean Mabillon's ... annotation", church-of-the-martyrs "no vendored passage ... quotes a fixed Latin title"): unvoiced build fields left by rule. Each now disagrees with its record's corrected spoken fields, and agonistici's is also contradicted by Optatus III.4 (B4). For the lead.
- church-of-the-martyrs, the Acta Saturnini at a Contested source record: the new sentence says "the acts of the Abitina martyrs", not "our acts", and the words stand at lines 2283-2284 ("Ecclesiam martyrum et conventicula traditorum"). Supported. Whether a Contested and named-not-rechecked source may carry an emic `evidential` line is for the lead.

## Second read of unchanged records

None. `don_R4_unchanged.txt` is empty.

## Matters several records tell (those this part touches)

1. Appeals to imperial power. The passages show more than three turns: the 313 petition (Optatus I.22), the appeal from Rome (I.25; Answer to Petilian II.92), Donatus's request to return (I.26), Julian (II.16; Answer to Petilian II.92 "Why did you seek to recover the basilicas"), and the 390s laws against the Maximianists (Answer to Petilian II.58). "More than once" is true; "three times" is not. In this part, one-formation-aim and refusal-and-recourse tell it as "three times" (B1, B2). refusal-and-recourse's own text also says "The state ruled against us more than once" beside "three times we went to that same power".
6. Agonistici. Optatus III.4 (in scope) has Donatus of Bagai calling the circumcellions agonistici. The name does not come only through Augustine (B4, N4).
8. Maximianists. Letter 185.17 and On Baptism I.5.7 bear out that the condemnation came first and the reception later, and that those baptized by the condemned were not baptized again. No in-scope text shows a rule of ours to ordain again; one-formation-aim rightly dropped it. The council's sentence is quoted in Answer to Petilian I.10.11. "Cebarsussi" and "Bagai" rest on endnotes and Contra Cresconium only (N7). one-formation-aim and concilium now tell the reception the same way.
9. The "catholica" pun is the sermon's own, ch. XI, lines 645-651. catholicus and caecilianist both tell it so.
11. Passio Donati. Ch. I (lines 233-249) says the deeds are read at the yearly feast; ch. IX (lines 541-544) says the yearly day is kept; ch. VIII (lines 534-539) puts the dead and their names in the basilica. one-formation-aim and anniversaria-commemoratio tell it the same way. Neither has the sermon "read aloud every year" as a text of its own.
13. Julian. Answer to Petilian II.92 (line 17722) says we sought to recover the basilicas; Optatus II.16 says we asked leave to return. refusal-and-recourse's "asked Julian to give us back basilicas" agrees with Augustine's line.

## For the project lead

- Possible widenings, none used: Enarrationes in Psalmos 132.6 (the reason given for "agonistici"; no source record); Contra Gaudentium I.28 (Augustine's etymology of circumcelliones); Letter 93 secs. 12-13 (more recourse; a supposed reply); Contra Cresconium on the Maximianist reception.
- The place names Cebarsussi and Bagai for the two councils (ruling above).
- The divergence_notes listed above now disagree with corrected spoken fields.
- The Acta Saturnini (Contested, named-not-rechecked) newly carries an emic `evidential` line in church-of-the-martyrs.
- The Letter 185 entries added to one-formation-aim (sec. 17), concilium (sec. 17) and church-of-the-martyrs (sec. 10) are inside that source record's stated license ("the imperial-coercion defense"): sec. 10 is part of that defense, and sec. 17 is the narrative that leads into the laws. The corpus map gives this row role `tradition`, so the context gate does not count them.

## For the build thread

- Context-row gate: don.term.catholicus adds a new `sources` entry for `don.source.optatus-appendix-of-documents`. Its corpus-map row (`optatus_against-the-donatists--appendix-of-documents...`) has role `context` and no `voice_of`. It is not among the ten such entries the brief lists, so the gate count may be one higher. The sentence that rests on it ("Our first party, under Majorinus, also sent its charge to the emperor in the name of the Catholic Church") is voiced as our act and stands on Anulinus's report (line 7338, "Libellus Ecclesiae Catholicae criminum Caeciliani traditus a parte Maiorini"). The entry is needed for that sentence.
- Same fault elsewhere ("three times"): don.contested.refusal-of-imperial-legitimacy, positions line 53 ("turned to the same imperial machinery three times"); don.contested.refusal-against-recourse, line 39 ("We turned to imperial and proconsular machinery three times"); don.craft.fidelis-voice, line 50 ("Held alongside the three times this"). don.dw.the-emperor-and-the-church and don.term.refusal-of-imperial-legitimacy already say "more than once".
- Same fault elsewhere (Advocata unhedged): don.term.martyr-martyrdom, line 45 ("the bishop of Advocata killed"), while line 85 of the same record hedges "on one reading".

## What was searched

- Each record's diff (`git diff bf700a7e 3fa0df13`), the record whole, and its notes file.
- Source records for scope: augustine-correction-of-the-donatists, passio-donati-sermon, optatus-against-donatists, optatus-appendix-of-documents, acta-saturnini-abitinian-martyrs, both On Baptism ids, the Answer to Petilian ids, contra-cresconium, both Ziwsa ids; `cic/corpus-map/donatism.yaml` for row roles.
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: lines 95-140, 225-250, 485-545, 567-660; grep for "Advoc", "anniversaria commemoratione", "Czcilia", "catholica".
- `cic/texts/optatus_against-the-donatists.txt`: I.19-I.26 (lines 209-295), II.16 (1063-1070), III.3 (1885-1910), III.4 (1995-2004), Appendix XII-XVI (7330-7376), notes 115 and 123 (2578, 2594); grep for "Numidia", "circumcell", "agonistic", "Julian".
- Ziwsa files: grep for "agonisticos" and "nuncupans" (TEI line 3687; critical file line 7037).
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: Letter 185 secs. 10, 15-18 (19428-19500); On Baptism I.5.6-7 (10900-10912); Answer to Petilian I.10.11 (15500-15512), II.58 (17035), II.92 (17700-17723); grep for "Bagai", "Maximian", "Julian".
- `cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt`, lines 123410-123446 (read only to judge B4; it has no source record).
- `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`, lines 2240-2290 (Acta Saturnini XIX).
- `cic/texts/monceaux_histoire-litteraire-afrique-chretienne-tome5_1920.txt`, lines 3090-3106.
- grep across `records/don` for "three times", "more than once" and "Advocat"; for each new `source_id`, a count of its license values across all don records.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
