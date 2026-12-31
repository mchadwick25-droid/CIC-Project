# don full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Part 2: nine changed records, no unchanged records.

VERDICT: REVISE. 3 blocking findings, 7 non-blocking findings, 0 dates to restore.

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| don.dw.the-books-they-came-for | 4 | Pass |
| don.dw.the-creed-we-shared | 8 | Pass with non-blocking (6) |
| don.dw.the-emperor-and-the-church | 16 | Pass with non-blocking (1, 2) |
| don.dw.the-line-we-actually-drew | 8 | REVISE (B1); non-blocking (4) |
| don.dw.the-test-we-took-from-the-text | 9 | Pass |
| don.dw.the-word-catholic-and-no-door-today | 9 | Pass with non-blocking (3, 7) |
| don.dw.two-churches-in-one-town | 11 | Pass with non-blocking (2, 5) |
| don.dw.walking-to-one-font | 7 | REVISE (B2) |
| don.dw.washed-for-the-first-time | 10 | REVISE (B3) |

Front matter in all nine: no confidence field changed; `status` unchanged; `use_note.status` is provisional; body empty; `means` is one sentence; `not_for` has at most four lines; no record-talk word in a changed spoken sentence ("record" in walking-to-one-font para 3 and 4 is a verb and "your record", not evidence talk). No new quoted span of 8 or more words. No new citation of an unvendored source record. All new `license` lines read `public-domain`, as other don entries for the same sources do. Every new or changed locus with line numbers was printed and checked; the only range fault is non-blocking finding 1.

## Blocking findings

B1. `don.dw.the-line-we-actually-drew`, `text` para 3 (and the same limit in `positions[2]`, `tensions[2]`, `use_note.means`).
- Words: "He did not say where each person washed by them would end, and it would be easy and dishonest to make him say it." `tensions[2]`: "Our bishop came close when he said the rival communion destroys souls, but he did not say where each person it washed would end".
- Passages: Answer to Petilian II.73.161, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 17238-17239, Petilian turns Christ's woes on the rival clergy: "ye compass sea and land to make one proselyte; and when he is made, ye make him twofold more the child of hell than yourselves." II.91.198, line 17584, Petilian: "you scatter thorns and tares, not seeds of corn so that you ought to be burned together with them at the last judgment."
- Why: Petilian did speak of where the rival's convert ends ("the child of hell") and of the rival clergy burning "at the last judgment". The hedge "each person" keeps the words narrowly true, but the sentence and "it would be easy and dishonest to make him say it" tell the hearer that he never spoke of their end. That is a misleading limit that a source record in this world (Answer to Petilian, no scope limit) contradicts. The fixer's own notes cite II.91.198 and still wrote the limit.
- Minimal fix, `text`: "He turned Christ's words on their clergy, that they make a convert twofold more the child of hell. He named no one person's end, and it would be dishonest to make him do so." `positions[2]`: "Our bishop did warn that the rival communion destroys souls. He named no one person's end." `tensions[2]`: "Our bishop came close when he said the rival communion destroys souls and that its clergy would burn at the last judgment." `use_note.means`: "... and its bishop warned that the rival communion destroys souls, naming no one person's end." Add II.73 and II.91 to the Petilian locus (lines 17238-17239, 17584).

B2. `don.dw.walking-to-one-font`, `text` para 4 (changed sentence) and `positions[3]`.
- Words: "And when a council of ours took back clergy it had condemned in harsh words, it took them back without repeating anything". `positions[3]`: "our own council received clergy it had condemned".
- Passages: Answer to Petilian III.39.45, same file line 18842: "after being condemned by the sentence of a Council of 310 bishops; ... after being driven forth from the basilicas ... were yet again received with all honor by you". I.10.11, lines 15502-15514: the council's decree, then "Optatus Gildonianus advancing with a military force ... sucking back Felicianus and Praetextatus once again within their pale".
- Why: the in-scope texts say a council condemned them and that the party later received them back. None says the condemning council took them back. Searched npnf104 (Answer to Petilian, On Baptism I) for Maximianus with council, receiv, restor: no such passage. This is matter 8 told the wrong way.
- Minimal fix, `text`: "And when we took back clergy that a council of ours had condemned in harsh words, we took them back without repeating anything". `positions[3]`: "we received clergy our own council had condemned, without repeating either baptism or ordination."

B3. `don.dw.washed-for-the-first-time`, `text` para 5 (fixer's "Not settled" item; ruling: contradicted).
- Words: "The end of the world we cannot speak to at all."
- Passages: Tyconius, Liber Regularum, cic/texts/tyconius_liber-regularum_burkitt1894.txt lines 8948-8949: "nam de nouissima carnis resurrectione neminem Christianum credimus dubitare"; line 9740, the falling away "ut reueletur homo peccati"; lines 10128-10169 on the last hour. Petilian, Answer to Petilian II.91.198, npnf104 line 17584: "burned together with them at the last judgment".
- Why: a false limit. Tyconius has a source record in this world with no scope limit, and the record itself now cites his rules. The world rule (OG-65) is that the voice never says it lacked what it held. The rest of the paragraph (not making him our voice on the last things) can stand.
- Minimal fix: "On the end of the world we can tell you little." The next sentences stay.

## Non-blocking findings

1. `don.dw.the-emperor-and-the-church`, Optatus locus "I.22-26 ... (lines 255-297)". Line 297 is in ch. XXVII ("But since two persons on the Catholic side..."); ch. XXVI ends at line 293. Right range: 255-293.
2. Passio Donati loci in `don.dw.the-emperor-and-the-church` ("VII-VIII hands stretched out, eyes closed ... lines 520-537") and `don.dw.two-churches-in-one-town` ("VII-IX ... lines 520-545"). The lines are right. In this OCR the hands stand in ch. VI ("Manus contra innocuas ad Dominum extensas armantur fustibus", cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt line 521, after "VI. Ad ultima veniamus" at line 499; "VM." [VII] begins at line 526; the closed eyes are at line 533). Fix: "VI-VII" and "VI-IX".
3. `don.dw.the-word-catholic-and-no-door-today`, `positions[3]` (unchanged words in a changed line): "Our one dissenting interpreter". "One" is a universal no passage gives. Fix: "A dissenting interpreter of ours is reported to have been cut off".
4. `don.dw.the-line-we-actually-drew`, `use_note.means`: "... not around it at outsiders, and whose bishop warned ..." does not parse. Fix: "and its bishop warned". (Fold into B1's wording.)
5. `don.dw.two-churches-in-one-town`, `text` para 3: "three hundred and ten bishops met at Bagai in one year, condemned a rival bishop, and later received two of his bishops back." The subject makes the same 310 bishops do the receiving; see B2's passages. Fix: "condemned a rival bishop. Later we received two of his bishops back."
6. `don.dw.the-creed-we-shared`, `sources`: two entries for `don.source.augustine-answer-to-petilian` (lines 32 and 46 of the record). The duplicate stood at base `bf700a7e`; the pass added loci to the first. Merge the second locus ("three books of argument on validity, and no argument about the creed") into the first.
7. `don.dw.the-word-catholic-and-no-door-today` (fixer's "Not settled"; ruling: supported, locus missing). "a council of three hundred and ten bishops" stands in Answer to Petilian III.39.45, npnf104 line 18842 ("a Council of 310 bishops"), in scope. The record's only Augustine entry is On Baptism, whose Book I.5 text gives no count (the 310 is in the NPNF endnote, line 10909). Fix: add the Answer to Petilian entry with that locus.

## Dates to restore

None. No AD year or span was removed or changed in the nine records (checked every removed line of each diff for digits, "century", "hundred", "year"). "half a century", "Three hundred years", "a century", "By about 400", "law of 405", "in 417", "in the first year", "in 313", "summer of 411", "From 405" and every `use_note.years` stand as before.

## Rulings on the fixers' unsettled items

- books-they-came-for: dates, readability of `positions[0-1]`, `divergence_note` ("reaches us"): not spoken-sentence matters; lead.
- creed-we-shared: "The emperor's law of 405 then placed us beside the Manichaeans." Supported by the vendored text (cic/texts/theodosianus-16_mommsen-meyer1905.txt lines 87341-87347, CTh 16.5.38 "Nemo Manichaeum, nemo Donatistam"), but outside the read scope of `don.source.codex-theodosianus-book-16` (only 16.5.52 read). Boyd does not carry it: Boyd's 405 paragraph (cic/texts/boyd_ecclesiastical-edicts-theodosian-code_1905.txt lines 6768-6771) names no Manichaeans, and Boyd's "sive Donatistae sint sive Manichaei" is 16.5.41 (line 6878), not the law of 405. Old sentence: lead (possible widening).
- emperor-and-the-church: dates; `divergence_note` "three exceptions": lead.
- line-we-actually-drew: "Whether we thought outsiders were going to hell, we will not say": fair. It is a refusal about outsiders, not a limit; Petilian's hell language (II.14.31, II.73, II.91) is aimed at rival Christians. But see B1 for the limit on those washed by the rival.
- test-we-took-from-the-text: the gratias/laudes contrast stands in two records outside the set; see "For the build thread".
- word-catholic-and-no-door-today: the 310 count: supported; non-blocking 7. Tyconius's reported condemnation from Contra ep. Parm. I.1: old sentence; lead (scope). `divergence_note` on the pun now contradicts OG-34: lead.
- two-churches-in-one-town: "Bagai" as the place of the 310 council rests on editors (NPNF endnotes, npnf104 lines 10909 and 15506 "That of Bagai"); Augustine's text read gives the 310 without a place. Lead. `citation_specificity: A` not raised by the pass.
- walking-to-one-font: `positions[3]` "without repeating either baptism or ordination": fair. On Baptism I.1, in scope, npnf104 lines 10830-10838: "those who return, having been ordained before their secession, are certainly not ordained again", with Felicianus "not held by the Donatists themselves to have lost either the sacrament of baptism or the sacrament of conferring baptism". The council part of that line is wrong: B2.
- washed-for-the-first-time: "The end of the world we cannot speak to at all": contradicted, B3. Tyconius told to stop preaching (Contra ep. Parm. I.1): old sentence; lead (scope). "Whole imperial edicts": supported by Boyd, now cited, lines 6998-7025 ("the edicts which forbid repetition of sacred baptism"; Honorius "issued three edicts against the rebaptizers").

## Second read of unchanged records

None. `don_R2_unchanged.txt` is empty.

## New emic citation of an opponent's or context text in this set

`don.dw.washed-for-the-first-time` cites Boyd (the only one of the ten in my set). Inside scope: the Boyd source record bars only CTh 16.5.52's text and the word agonistici; lines 6998-7025 are Boyd's account of the rebaptism edicts with Valentinian's and Gratian's words quoted. The sentence it carries ("Whole imperial edicts were written against that single act") is voiced as our own knowledge of what the emperors did, with none of Boyd's judgments in it. The entry is needed: the codex source record read only 16.5.52, and the rebaptism laws stand at CTh 16.6.

## Matters several records tell (those my set touches)

1. Appeals to imperial power. The passages bear out "more than once": the petition for judges (Optatus I.22, cic/texts/optatus_against-the-donatists.txt line 265), Donatus's appeal after Rome (I.25, line 285), Constantine's letter on the appeal after the bishops' inquiry (appendix, lines 7133-7135; Augustine Letter 43, cic/texts/npnf101_augustine-confessions-letters.xml line 28148, "they preferred again to appeal to the Emperor himself"), the Julian petition (Answer to Petilian II.93, npnf104 line 17670), the proconsuls' orders against the Maximianists (II.58, line 17035). No record in my set still says "three times".
2. Tyconius. In my set his condemnation is "reported" everywhere; no "never received back" remains (removed in word-catholic; warranted, no passage on readmission). "Told to stop preaching" matches Contra ep. Parm. I.1 ("ammonens ne facere auderet", cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt lines 2184-2187), but that text is presence only: old sentences, lead. Augustine there says Tyconius did NOT draw the conclusion that the Africans belong to the worldwide church ("non uidit quod consequenter uidendum fuit, illos uidelicet in Africa christianos pertinere ad ecclesiam toto orbe diffusam", lines 2152 and 2174, split by a page break); Parmenian saw it. No record in my set says Tyconius drew it. No ranking of Tyconius in my set.
4. Silver against money. washed-for-the-first-time now says "money", matching line 6198 ("four hundred pieces of money"). Note: the same English appendix says "four hundred pieces of silver" at line 6572. The world's choice of "money" rests on line 6198 and its note; the translation itself uses both.
5. The 411 count. two-churches now says "by one count" and "answered"; the acts have each bishop answer "Praesto sum" at the roll (cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt lines 118533, 118940). 286 against 279 is the Migne editors' summary (line 73364; line 138459 "adfuisse episcopi Catholici 286"); the acts' own subscription figure for the Catholics reads 266 in the OCR (line 124991, "ducenti sexaginta sex"). "By one count" covers it.
8. The Maximianists. Condemnation by a council of 310 and later reception by the party: Answer to Petilian III.39.45 and I.10.11. walking-to-one-font tells the council as receiving them (B2); two-churches nearly does (non-blocking 5); word-catholic tells it right. "Bagai" and the deacon Maximian rest on NPNF endnotes (npnf104 lines 10836, 10909); no record in my set says "Cebarsussi" or "ordain again".
9. The catholica turn is the sermon's own: Passio Donati, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 648-651 ("ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur"). word-catholic now says so.
10. Deo laudes against Deo gratias. Held in test-we-took-from-the-text and two-churches; warranted. Augustine's text (Answer to Petilian II.65.146, npnf104 line 17126) gives "Praises be to God" as the cry of armed men with no rival phrase; the contrast is in the NPNF endnote citing Enarr. in Ps. 132.6, which has no source record. Searched Optatus English, Ziwsa TEI and Petschenig for "deo laudes": none.
11. Passio Donati. Hands stretched out, eyes closed, clubs: lines 521-533. "read aloud every year": ch. I, lines 247-248 ("anniversaria solemnitate leguntur"); the day kept: ch. IX, line 541. "at a martyr's grave" (two-churches, unchanged) is fair: the dead lie within the basilica walls (line 534). No kneeling remains in my set.
13. Julian: emperor-and-the-church says "our confiscated basilicas back", matching II.93 ("begging that the basilicas should be restored to you").
15. Numidia: removed from two-churches. The milder form stands on Optatus VII.1, line 4843 (the Catholic Church in Africa "is but in few places"). I did not search further for an ancient passage on Numidia.

## For the project lead

- Possible widenings: CTh 16.5.38 for "the law of 405 beside the Manichaeans" (creed-we-shared). Contra ep. Parm. I.1 for Tyconius's rebuke and reported condemnation (word-catholic-and-no-door-today, washed-for-the-first-time). A source record for Gennadius, De viris illustribus 18 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml), if the Apocalypse notice is to return (held in washed-for-the-first-time; warranted).
- "Bagai" as the place of the 310 council rests on editors' notes (two-churches text and its On Baptism locus).
- `divergence_note` fields that now disagree with corrected spoken fields: books-they-came-for ("reaches us"), creed-we-shared ("survives", no writing on substitution), emperor-and-the-church ("three exceptions", "only"), line-we-actually-drew (refuses nullity as damnation), test-we-took-from-the-text (nothing on scriptural violence), word-catholic-and-no-door-today (pun "rests on a modern editor's annotation", against OG-34), two-churches-in-one-town ("survives"), walking-to-one-font ("survives"), washed-for-the-first-time (the Apocalypse notice).
- Base readability failures the fixers noted (positions in books, creed, test, word-catholic, two-churches, walking, washed).

## For the build thread: same fault elsewhere

- `don.quote.deo-laudes` (`modern_rendering`, `use_note`) and `don.term.deo-laudes` (`plain_meaning`, `quick_meaning`) still set "Deo gratias" as the rival's word (fixer's notes, test-we-took-from-the-text).

## What was searched

- Diffs `bf700a7e..3fa0df13` for all nine records; each record read whole; each notes file read.
- Optatus English (cic/texts/optatus_against-the-donatists.txt) lines 136-231, 253-299, 1896-1906, 4841-4845, 6198, 6418-6438, 6550-6578, 7123-7137, 7218-7226; grep for Arles, Deo laudes, Deo gratias, Praise(s) be to God.
- npnf104 (Augustine): Answer to Petilian chs. I.10, II.58, II.65, II.73, II.86-88, II.91, II.93, II.101-102, III.39, III.51; On Baptism I.1 and I.5; grep for "three hundred and ten", 310, Felicianus, Maximian with council/receiv/restor, last judgment, hell, "Emperor to do with the Church".
- npnf101: Letter 43, appeals after Arles (lines 28140-28160).
- Passio Donati, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 240-250, 330-352, 495-548, 615-655; chapter heading lines.
- Tyconius (Burkitt) lines 6732-6814 (prologue, Rule I), last things (grep nouissim, antichrist, discessio; lines 8944-8952).
- Petschenig, Contra ep. Parm. I.1, lines 2140-2190.
- Boyd lines 6760-6800, 6870-6885, 6990-7028.
- pl11 Gesta Collationis: counts (279, 286, 266, ducenti), "Praesto sum".
- Source records: tyconius-liber-regularum, augustine-answer-to-petilian, codex-theodosianus-book-16, boyd-ecclesiastical-edicts-theodosian-code, augustine-contra-epistulam-parmeniani, optatus-against-the-donatists, optatus-appendix-of-documents; source-record list for Gennadius, Enarrationes, Apocalypse (none).
- License lines of every don entry for Tyconius and Answer to Petilian; duplicate `source_id` check in all nine records.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
