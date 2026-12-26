# Don full read: independent review, round 1, part 17

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Records changed in this part: 7. Records left unchanged in this part: 1 (read in full as the second read).

VERDICT: REVISE (blocking 1, non-blocking 8, dates to restore 0)

| Record | Sentences changed | Result |
|---|---|---|
| don.demo.woman-authority | 3 spoken, 1 locus, body removed | Pass. Non-blocking 1 (finding 9) |
| don.limit.bagai-violence-no-account | 2 spoken, 2 sources entries | Pass. Non-blocking 2 (findings 5, 6) |
| don.limit.doubt-and-reception | 1 spoken, 1 not_for, 1 new entry | Pass. Non-blocking 1 (finding 7) |
| don.limit.no-ordinary-day-survives | 2 spoken, 2 in why field, 1 locus | Pass. Non-blocking 1 (finding 8) |
| don.limit.questions-we-never-argued | 5 spoken, means, why field, 1 new entry | Revise. Blocking 1 (finding 1), non-blocking 2 (findings 2, 3) |
| don.limit.the-room-we-cannot-show-you | 1 spoken, 1 new entry | Pass. Non-blocking 1 (finding 4) |
| don.limit.theology-beyond-tyconius | 3 spoken, why field, 1 locus | Pass. No finding |

Front matter, all seven: no confidence mark raised; `use_note.status` set to provisional in the six records that have a `use_note` (the demonstration has none; see finding 9); body empty in all seven; each `use_note.means` is one sentence; each `not_for` has two lines; no `text`, `speaker_or_author` or `license` of a quote record touched (none in the set). New `sources` entries each carry `source_id`, `locus` and `license: public-domain`, the value every other don entry for that source carries (answer-to-petilian 51 of 51 licensed entries, letter-185 4 of 4, optatus-appendix 45 of 45, tyconius 12 of 12). No duplicate entry for one source was added in any record. No new citation of an unvendored source. No new quoted span of 8 or more words in a spoken field.

## Findings

### 1. BLOCKING. don.limit.questions-we-never-argued, `why_sources_cannot_answer`
Words (new in this pass): "On justification the one Donatist text is Tyconius's third rule, De promissis et lege, which sets the law against faith with Paul."
Passage: cic/texts/tyconius_liber-regularum_burkitt1894.txt, Rule III. Line 7504: "Lex ergo aduersus promissa?" and the answer at lines 7507-7512: "absit. videmus legem ad promissionem non pertinere nec aliquando alteram in alteram inpegisse sed utramque ordinem suum tenuisse. quia sicut lex numquam fidei obfuit, ita nec fides legem destruxit ... Inuicem namque firmant." Also lines 7375-7376: "eadem auctoritate firmissimum est numquam defuisse qui legem facerent et iustificarentur."
Why: Tyconius says law and faith are different things (line 7445, "lex enim et fides diuersa res est"), but he says outright that the law never stood against the promise and that the two hold each other up. "Sets the law against faith" is the reading his own rule denies.
Minimal fix: "On justification the one Donatist text is Tyconius's third rule, De promissis et lege. With Paul it says no one is justified by works of the law. It also says the law and faith never worked against each other."

### 2. NON-BLOCKING. don.limit.questions-we-never-argued, `statement`
Words: "With Paul, he taught that no one was ever made right by the works of the law, and that the promise is given to those who believe."
Passage: lines 7374-7387 bear this out ("neminem aliquando ex operibus legis iustificari potuisse"; "ut promissio ex fide Iesu Christi daretur credentibus"). But the next clause of the same opening, lines 7375-7376, says there were always some who kept the law and were justified, and lines 7507-7512 say law and faith never worked against each other.
Why: true, but a hearer who asked about "faith set against works" hears only half of the rule. Nothing false.
Fix (optional): add "He also held that the law and faith never worked against each other."

### 3. NON-BLOCKING. don.limit.questions-we-never-argued, `statement` and `use_note.means`
Words: "On faith and works there is one thing of ours." and in `means`: "on faith and works only Tyconius's rule."
Why: a new limit with a count. I found nothing in the vendored files that contradicts it (searched Petilian's quoted words in npnf104 for "works" and "justif", the Monumenta files, Burkitt). The fixer removed "only" elsewhere as a stretch, then added it here. Safer as what the voice can show.
Fix: "On faith and works there is one thing of ours we can show you." Means: "... and on faith and works we can show Tyconius's rule."

### 4. NON-BLOCKING. don.limit.the-room-we-cannot-show-you, `statement`
Words (new): "a few court records".
Why: the count fix is right. Optatus's appendix holds the Felix hearing (optatus_against-the-donatists.txt line 5468, "ACTA PURGATIONIS FELICIS") and the proceedings before Zenophilus (lines 5943-5946), and the 411 acts are vendored. But "records" is used here as evidence, a word the record-talk rule keeps out of emic spoken fields.
Fix: "the written acts of a few court hearings".

### 5. NON-BLOCKING. don.limit.bagai-violence-no-account, `use_note.means`
Words: "No Donatist answer can be shown to specific, dated charges of violence".
Why: the fixer took "dated" out of the statement because the ancient texts give these deeds no years (Letter 185 secs. 26-27, npnf104 lines 19634-19645, names no year). `means` still says "dated". The year "404" stays by the dates rule; only the word "dated" disagrees with the corrected statement.
Fix: "No Donatist answer can be shown to specific charges of violence, such as the near-fatal 404 attack on a bishop at Bagai, and none is supplied."

### 6. NON-BLOCKING. don.limit.bagai-violence-no-account, `statement`
Words (new): "people on a farm said to have been made to take our washing a second time against their will."
Passage: Answer to Petilian II.84, sec. 184, npnf104 lines 17444-17447: "did not Crispinus of Calama ... immerse in the waters of a second baptism no less than eighty souls, murmuring with miserable groans under the sole influence of terror". The range sits inside sec. 184, which begins at line 17419. Supported.
Why: "a second time" is our opponents' frame; our own voice holds that we washed them for the first time. "Said to have been" carries it as a charge, so nothing is false.
Fix (optional): "people on a farm said to have been made to take our washing against their will."

### 7. NON-BLOCKING. don.limit.doubt-and-reception, `sources` locus for Letter 185
Words: "our opponents' own telling of how our people fared after the conference at Carthage, many joining them in feigned reconciliation and some holding out".
Passage: npnf104 lines 19663-19664: "Even of these the greater number communicated in feigned reconciliation ... But those who feigned conformity ... especially after the conference and disputation which took place between us and their bishops at Carthage, were to a great extent brought to a right belief. Yet in certain places ... our difficulties continued somewhat longer."
Why: in the passage the feigned reconciliation comes first; after the conference those people are said to be brought to belief, and some places hold out. The locus puts the feigning after the conference. The spoken change ("in our own words") is right and true.
Fix: "Letter 185, sec. 30: our opponents' own telling of how our people fared, many in feigned reconciliation, more won over after the conference at Carthage, and some places holding out".

### 8. NON-BLOCKING. don.limit.no-ordinary-day-survives, `why_sources_cannot_answer`, against don.limit.the-room-we-cannot-show-you, `statement`
Words: "four short martyr texts written to be read at a graveside" against "three martyr texts".
Why: the fixer of the room record noted the clash and explains it (the Abitinian acts are carried as contested). The spoken fields do not clash; the build field does. Both predate this pass.
Fix: in the why field, "three short martyr texts of ours, and the contested Acts of the Abitinian martyrs".

### 9. NON-BLOCKING. don.demo.woman-authority, front matter
The record has no `use_note` block, so the rule that `use_note.status` turns provisional where spoken fields changed cannot be applied. `status: ready` was left (by rule). Listed for the project lead.

## Dates to restore
None. No AD year or span was removed or changed in this part. Two near-misses, neither a year:
- don.limit.bagai-violence-no-account, `statement`: "they are dated, specific" was removed. That is a claim, not a year, and the texts bear out its removal (finding 5).
- don.limit.no-ordinary-day-survives, `sources` locus for `don.source.passio-donati-sermon`: "the account read aloud at the grave on the twelfth of March" became a chapter I locus. The day rests on the heading "4. Idus Martii" (monumenta-vetera-donatistarum_migne-pl8.txt line 229) and on Monceaux's dating. It is a locus, not a spoken field; listed for the project lead.

## Rulings on the fixers' unsettled items

- don.limit.no-ordinary-day-survives, "Of our women you have one name, Lucilla" and "No child of ours speaks" against the Acts of the Abitinian martyrs. Passage: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt lines 1615-1620 (Victoria: "Nullius, inquit, persuasione profecta sum ... Omnia mea sponte atque voluntate perfeci") and lines 2056-2060 (the boy Hilarianus: "Christianus sum, et mea sponte atque voluntate cum patre meo et cum fratribus meis feci collectam"). Ruling: FAIR as it stands. The acts tell of 304, before the split, and their source record marks the transmission contested ("whether the surviving text is a Donatist or a Catholic transmission is not settled", don.source.acta-saturnini-abitinian-martyrs lines 30-32). Whether the Abitinians count as "ours" is the project lead's. If he rules they do, both sentences become false limits; a true wording would be "Of our women after the split you have one name, Lucilla" and "No child of ours after the split speaks".
- don.limit.no-ordinary-day-survives, "we stood at the grave and heard the account of that death read out again" (restored by the fixer). Ruling: FAIR. Passio Donati ch. I, lines 247-249 ("in honorem martyrum ... anniversaria solemnitate leguntur"); ch. VI-VII, lines 532-536 (the basilica "intra cujus parietes et occisa et sepulta sunt corpora numerosa", where their memory is kept by inscribed names); Passio Marculi lines 1301-1303 and 1345-1347 (the burial honor restored with rejoicing). The sermon does not itself say "at the grave", but the bodies lay in the basilica where the day was kept.
- don.limit.the-room-we-cannot-show-you, "We do not describe a church building of ours in Numidia: no site, no plan, no floor." Ruling: FAIR. The vendored descriptions of a room in Numidia are not ours: Letter 185 sec. 27 (npnf104 lines 19638-19645) is a hostile account of one attack in a basilica "of which the Donatists had taken possession"; the Gesta apud Zenophilum inventory (optatus_against-the-donatists.txt lines 6026-6056) lists the goods of "the house in which the Christians were accustomed to assemble" at Cirta in the persecution, before the split, in an official's record. None gives a plan or a floor.
- don.limit.questions-we-never-argued, why field on Contra Cresconium and Contra Gaudentium "never once have to correct". Build field resting partly on presence-only texts; a policy question, under "For the project lead".
- don.limit.theology-beyond-tyconius, quoted build documents in the why field that state the condemnation unhedged; and OG-31 resting the reported condemnation on Contra ep. Parm. I.1, a presence-only text. Policy questions, under "For the project lead". The spoken sentence "It is reported that a council of ours condemned him" matches OG-31 and the passage (Petschenig file lines 2172-2187, "concilio eorum perhibent esse damnatum") and is no longer tied to the rules: SUPPORTED as hedged.
- don.limit.doubt-and-reception, "the day the Vandals took Carthage": the world's horizon event; no ancient text with a source record tells it. Policy, like a date; under "For the project lead".
- don.demo.woman-authority, held claim "Cebarsussi". Ruling: removal WARRANTED. The name stands only in Contra Cresconium (presence only) and NPNF editors' endnotes; Letter 43 sec. 26 (npnf101 lines 28355-28389, in scope for the unnamed woman) names Maximianus and "some other woman" but no place.

## Matters several records tell (those this part touches)

- 2. Tyconius. don.limit.theology-beyond-tyconius now keeps "It is reported" (perhibent), drops "for it" (the report ties the quarrel to his preaching that the church is spread through the whole world, Petschenig lines 2172-2187, not to the rules), drops the ranking "strongest theological writing" and the verdict "argued well". don.limit.questions-we-never-argued names Tyconius with no title and no ranking. Both consistent with OG-31. Neither record says whether Tyconius drew the conclusion about Africans and the worldwide church.
- 4. Money, not silver. don.demo.woman-authority now says "four hundred pieces" in the spoken text and "four hundred pieces of money" in the locus. Gesta apud Zenophilum, optatus_against-the-donatists.txt line 6198: "the four hundred pieces of money, that were given by the noble woman Lucilla". Consistent.
- 8. The Maximianists. don.demo.woman-authority now says "the later breakaway of Maximian" with no place name; Letter 43 sec. 26 bears out a woman behind it and Augustine's pairing of her with Lucilla. No record in this part says "ordain again", "Bagai" for the condemnation, "310 bishops" or "the deacon".
- 11. The yearly reading. don.limit.no-ordinary-day-survives "the one we read every year" and "Every year ... heard the account of that death read out again": ch. I, lines 247-249, "anniversaria solemnitate leguntur". No kneeling in any record of this part. See the ruling above on "at the grave".
- 15. Numidian dominance. don.limit.no-ordinary-day-survives "In whole regions we were simply the church, most of the people in it" (unchanged): not the editor-note claim "In Numidia we were the dominant church". Fair on Answer to Petilian II.84 sec. 184 (npnf104 line 17440, "the scanty numbers of the Catholics in the place") and Letter 185 secs. 29-30 (lines 19659-19664, "the great masses of the people").
- 17. Women's own words. See the ruling on Victoria and Hilarianus. don.demo.woman-authority "no woman among us left a line" is true: Victoria's words are spoken in the acts, not written by her.

No record in this part tells matters 1, 3, 5, 6, 7, 9, 10, 12, 13, 14, 16 or 18.

New citations of opponents' texts in emic records: none of the ten entries the brief names is in this part. This part adds Letter 185 twice (bagai, doubt-and-reception) and Answer to Petilian once (bagai). In bagai the sentence that rests on them is voiced as our opponents' ("Our opponents bring them, and say some were done to their own bishop and clergy"); "clergy" stands on Letter 185 sec. 30, line 19665 ("the Catholics, and especially the bishops and clergy, have suffered"), inside scope. In doubt-and-reception no positive sentence rests on Letter 185; the entry backs the narrowed limit "in our own words" and is needed for it.

## Second read of unchanged records

This part has one unchanged record; I read it whole.

don.limit.fate-of-those-who-end-their-own-lives (suicide-question record, OG-50 to OG-53). Not changed between `bf700a7e` and `3fa0df13` (empty diff).
- "Optatus, who wrote against us, charged some of our people with seeking death to be counted as martyrs." Optatus III.4, optatus_against-the-donatists.txt line 2014: "those who, out of desire for a false martyrdom, hired men to strike and kill them to their own destruction ... who cast themselves down headlong". Lines 2010-2012 tie them to the Donatist side (Donatus of Bagai's horde). Supported. The locus line number is exact.
- "That was a quarrel over who may be called a martyr. It was not a teaching about the dead." Fair on the same line.
- "In our words that I know, there is no teaching on it." Holds against the Monumenta file (searched "sepul", "tumul", "memori"; no teaching on the fate of the dead); the record discloses that Contra Gaudentium was not read through.
- "It is not mine to judge anyone who has died this way, or to say what has become of them." The voice's horizon; no verdict, no crisis wording.
No finding.

## For the project lead

- don.demo.woman-authority has no `use_note` block (finding 9).
- Whether the Acts of the Abitinian martyrs count as "ours" (Victoria, Hilarianus), which decides two sentences in don.limit.no-ordinary-day-survives.
- don.limit.bagai-violence-no-account keeps "a converted presbyter dragged from his house and beaten" (unchanged). It rests on Letter LXXXVIII sec. 6 (npnf101 lines 36669-36695), which the correspondence source record lists but whose read scope is Letters 43 and 87 only. The fixer added no entry for it. A possible widening.
- Letter LXVI (the Mappalians) is named in the bagai why field and has no source record.
- Contra Cresconium (Petschenig lines 52112-52119, 55754) names the council "apud Cebarsussi": a possible widening if place names are wanted.
- Augustine, On Christian Doctrine III.33.46 (npnf102 lines 53153-53175) reports Tyconius on faith and works; out of the De Doctrina scope.
- Optatus II.12, line 1007 ("You say that you offer the Sacrifice to God on behalf of the Church") could carry a positive sentence on our eucharist; none was added.
- The "twelfth of March" removed from a Passio Donati locus in don.limit.no-ordinary-day-survives (see Dates to restore).
- "the day the Vandals took Carthage" in don.limit.doubt-and-reception rests on the world's window, not an ancient text with a source record.
- The why fields of don.limit.theology-beyond-tyconius quote build documents that state Tyconius's condemnation without a hedge.
- don.limit.questions-we-never-argued why field's "never once have to correct" leans on Contra Cresconium and Contra Gaudentium, which are presence-only.

## For the build thread: same fault elsewhere
- The fixer of don.limit.theology-beyond-tyconius did not check `don.figure.tyconius` and `don.story.tyconius-condemnation` for "condemned him for it" (the rules as cause) or an unhedged condemnation.

## What was searched
- Each record's diff `bf700a7e..3fa0df13` and its working-tree text; each notes file.
- cic/texts/tyconius_liber-regularum_burkitt1894.txt lines 6728-6756 (prologue, rules list) and 7368-7520 (Rule III), and a search for "aduersus promissa", "alteram in alteram", "numquam fidei obfuit", "Inuicem namque", "lex enim et fides".
- cic/texts/optatus_against-the-donatists.txt lines 199, 1007, 2008-2014, 5466-5469, 5940-5947, 6026, 6056, 6195-6200; search for "chalices", "lamps", "house in which the Christians".
- cic/texts/npnf101_augustine-confessions-letters.xml lines 28350-28392 (Letter 43 secs. 25-26).
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 15368, 17405-17448 (Answer to Petilian II.84, secs. 183-184), 19632-19668 (Letter 185 secs. 26-31).
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 225-250, 530-540, 1298-1304, 1340-1350, 1775-1782, 1862-1870; search for "sepul", "tumul", "anniversar", "natalis", "memori".
- cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt lines 1612-1621, 2056-2061.
- Source records: augustine-answer-to-petilian, augustine-correction-of-donatists-letter-185, augustine-donatist-correspondence, optatus-appendix-of-documents, tyconius-liber-regularum, acta-saturnini-abitinian-martyrs (work, kind and scope lines).
- All `records/don` entries for the four newly cited sources, for license values.
- The spoken fields of all seven changed records, scanned for "source", "record", "surviv", "reach us", "evidence", "attested", "documented", "preserved", "modern", "scholar", "what we have", "come down".
- Not checked: the Petschenig file's Contra ep. Parm. I.1 lines (taken from the fixer's quotation, which matches OG-31); Letter LXXXVIII beyond the fixer's lines; the CIL inscription lines in the room record (unchanged sentences).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
