# Review of the don full-read pass, round 1, part 13 (figures)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 1 blocking, 1 non-blocking. 0 dates to restore. 6 changed records read, 2 unchanged records read again.

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. I read the brief, the world file, each record whole, each diff, each notes file, and the passages the notes cite.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.figure.optatus-of-milevis | bridge_line s2; sources[0].locus; body cut | Pass |
| don.figure.optatus | bridge_line s2; sources[0].locus; body cut | Pass |
| don.figure.parmenian | bridge_line s2; sources[0].locus; body cut | REVISE (finding 1) |
| don.figure.primian | bridge_line s1 ("restored" to "cleared"); new sources entry; body cut | Pass, one non-blocking (finding 2) |
| don.figure.purpurius | bridge_line s3 split into two; sources[1].locus; body cut | Pass |
| don.figure.silvanus-of-cirta | bridge_line s2; sources[0].locus; body cut | Pass |

## Findings

### 1. BLOCKING. don.figure.parmenian, `bridge_line` sentence 2, and `sources[0].locus`

Record words: "He wrote to Tyconius, a man of keen mind on our side, and warned him not to dare preach that the church is spread through the whole world." Locus adds: "Tyconius a man of keen mind and rich speech, warned not to dare preach the church spread through the whole world (... lines 2126-2187)".

Passage: cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2129-2131: "epistula quam scribit ad Tychonium, hominem quidem et acri ingenio praeditum et uberi eloquio, sed tamen Donatistam". Lines 2185-2187: "epistulae itaque Parmeniani quam scripsit ad Tychonium reprehendens eum, quod ecclesiam praedicaret toto orbe diffusam, et ammonens ne facere auderet". The range 2126 ("I. 1. Multa quidem") to 2187 is right, and the Latin says what the record says.

Why it fails: "a man of keen mind" is new in this record. It is Augustine's own estimate of Tyconius ("acri ingenio praeditum"), now voiced as our own, and it rests on Contra epistulam Parmeniani. The world file lists that work as presence or dating only, no claim drawn. The source record `don.source.augustine-contra-epistulam-parmeniani` licenses "the Maximianist schism's own conciliar sentences ... and Parmenian's own position". Augustine's praise of Tyconius is neither. Under rule (b) a new positive detail on an out-of-scope passage comes out. The fixer was right to drop the ranking "the best interpreter of Scripture". The swap brought in a new judgment from the same opponent's text.

Minimal fix: bridge_line sentence 2: "He wrote to Tyconius, one of ours, and warned him not to dare preach that the church is spread through the whole world." Locus: "Contra Epistulam Parmeniani I.1 - the letter to Tyconius and its warning (cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2126-2187)". The warning itself was already voiced here, and in other records, before this pass. Whether I.1 may carry it is under "For the project lead".

### 2. NON-BLOCKING. don.figure.primian, `sources[0].locus` (unchanged)

Locus words: "the Maximianist affair - the rival primate at Cebarsussi against him, and the reception afterward".

Passage: On Baptism I.5.7, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 10906 and the clause after note 1157: "the condemnation of the party of Maximianus, and their restoration after they had been condemned ... to use the language of their own Council". Neither "Cebarsussi" nor a rival primate stands in Augustine's text there. Bagai and "310 Donatist bishops" stand only in the editor's endnote 1157 (line 10909). Since this pass, the rival ordination rests on the new Letter 43.26 entry. The locus was not changed, so this is not blocking.

Minimal fix: "On Baptism I.5.7 - the condemnation of the party of Maximianus by their own council, and their reception afterward".

## Checks on each changed record

don.figure.optatus-of-milevis (etic). The new "Much of what can be told of how the division began comes through the book he wrote to prove we were wrong" holds. Optatus tells the beginnings in Book I chs. XIII-XXVII (cic/texts/optatus_against-the-donatists.txt, line 173 "XIII. The originators of the Donatist schism were Betrayers." through line 306, before "XXVIII. The end of this First Book." at line 307). Augustine's Letter 43.3 and 43.26 tell parts of the same matters, so "Almost everything" was too strong. "he chose to attach": line 183, "in the Appendix to these books I have subjoined the whole number of these documents to certify the truth of my statements." The locus range 173-306 is right, and I.14 is at line 183. I found no new ranking or link. The license lines are unchanged. The body cut removed the homonym note on Optatus Gildonianus. That caution still stands in `don.core.donatism`, caution 7 (line 163), so nothing is lost to the voice.

don.figure.optatus (emic, draft). "Much of what can be shown of our early history is in his account." True on the same passage. "Most" could not be shown. The locus range is right. There is no record-talk wording.

don.figure.primian. "whom a rival council deposed and a larger one cleared": Letter 43.26 (cic/texts/npnf101_augustine-confessions-letters.xml, lines 28354-28389; the range starts at "26. Let them at last" and ends at "just?") says "having gathered a faction of bishops, he pronounced sentence against Primianus in his absence, and had himself ordained as a rival bishop in his place". It also says "Primianus was delivered by the other bishops of his communion in Africa from the sentence", and the faction of Maximianus was small "when compared with that of Primianus". "Cleared" fits "delivered from the sentence" better than "restored". Nothing says he was ever out of the see. The new entry is a context-row citation from the gate list. Letter 43 is read in full, and the source record licenses it for "the broader Donatist-Caecilianist exchange". Section 26 is also licensed for the woman behind the council against Primian, and this sentence uses the same paragraph's account of that council, so it is inside scope. The sentence voices our own church's history as our own. It takes Augustine's narrative fact (a sentence passed and lifted), not his argument from it, so that is acceptable. The entry is needed: On Baptism I.5.7 does not tell the rival ordination. The license `public-domain` matches the three other don entries for this source. There is no duplicate entry. Sentences 2 and 3 are unchanged. The mandate at lines 122188-122197 lists seven names, Primian first.

don.figure.purpurius. "He wrote to Silvanus that he knew the deacon's accusation was true." Line 6202-6204: "I know that the things which were written in the bill of accusation that was handed to me are true". The bill is Nundinarius's: "he has handed to me a petition written by his hand concerning the affair". "He told the clergy and elders of Cirta that no one must learn of it." Line 6208: "Be careful that no one knows the story of this conspiracy." The fixer is right that "What is contained in the bill of accusation is true" in the second letter is Du Pin's emendation (note 52, line 6966: "vera sunt ... the vestra sunt of the MS., which Ziwsa preserves"). Moving "true" to the Silvanus letter answers matter 14 correctly. The locus range 6202-6208 is right. This agrees with `don.story.gesta-apud-zenophilum`'s telling ("In the same letter he said he knew the charges were true").

don.figure.silvanus-of-cirta. "A court found that he had been a betrayer in the persecution, back when he was a sub-deacon." Line 6228: "it is clear that Silvanus is a Betrayer"; line 6236: "He did betray, but not in my presence"; line 6244: "The persecution broke out when Paul was Bishop; Silvanus was then a sub-deacon." The locus range 6226-6244 is right. On matter 14, I read the municipal acts too (lines 6050-6140). Silvanus "brought forth a silver casket and a silver candlestick" (line 6070) and said "All that was here we have thrown out". The magistrate asks "Marcuclius and Silvanus" "Why have you given us only one codex?", but "Catullinus brought forth one very large codex" (lines 6088-6094). Silvanus and Carosus point the officials to the notaries who know the lectors (lines 6126-6132). No line has Silvanus himself handing over scriptures, so "handed over the scriptures" was an unsupported specific. The removal is warranted and is not an over-removal. This agrees with `don.demo.undiscovered-traditor` and the Gesta story.

Front matter, all six: no confidence mark changed, and the bodies are empty. These figure records carry no `use_note`, `not_for` or quote fields. There are no record-talk words in the changed spoken sentences. No date, `dates`, `names` or `status` field was touched. No new quoted span of 8 or more words.

## Dates to restore

None. No AD year or span was removed or changed in this part.

## Rulings on the fixers' unsettled items

- optatus-of-milevis and optatus: date spans and the twins' disagreement ("fl. c. 366-385" against "fl. c. 366-393"). These are not spoken sentences, and the dates rule applies. Listed for the project lead.
- optatus-of-milevis: `divergence_note` archivist wording. Not spoken; the lead's field.
- parmenian: dates and `divergence_note` wording. Not spoken; the lead's fields.
- primian: the On Baptism locus naming Cebarsussi. Ruled: unsupported in I.5.7. See finding 2.
- primian: Monceaux "strategy of silence" in `divergence_note`. Not spoken; the lead's field.
- purpurius: `divergence_note` ("he writes that the accusation ... is true and urges that no one be allowed to find out"). Fair across the two letters (lines 6204 and 6208). Not spoken.
- purpurius: Acts of Cirta are the editor's translation from Contra Cresconium III.27 (lines 7231-7235). Ruled: sentence 1 stands on Optatus I.14, line 183 ("taunted by Purpurius not for having escaped, but for having been set free after he had remained for a long time amongst the soldiers"). Supported.
- silvanus: dates. The dates rule applies.
- petilian, secundus: see below.

## Second read of unchanged records

There were two unchanged records, so I read both.

don.figure.petilian. Sentence 1, "whose letters Augustine quotes, clause by clause, in the book he wrote to answer them": fair. Book II of the Answer is built as "Petilianus said" then "Augustin answered". Sentences 2 and 3: Gesta I.144-145, cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 122208-122236. Marcellinus asks "sedere dignemini". Petilian declines: "non erubescimus ... te residente, vir nobilis, libenter adsistere. Siquidem hoc nec Christus Dominus noster vitaverit cum ante praesidem stetisse dignatus est". Supported. No finding. The record also bears out matter 18: Petilian speaks in the 411 acts, not only inside Augustine.

don.figure.secundus-of-tigisis. All three sentences rest on Optatus I.14, cic/texts/optatus_against-the-donatists.txt, line 183: "These Bishops, on being questioned by Secundus of Tigisis, acknowledged that they had been Betrayers"; "taunted by Purpurius"; "Then said Secundus 'Sit down all.'" Supported. No finding. Its `divergence_note` (not spoken) says the account "survives only through a writer telling it to argue..."; Letter 43.3 (lines 27617-27627) also tells it. That is listed for the lead.

## Matters several records tell

- Matter 2 (Tyconius): see finding 1. The parmenian record says nothing of the condemnation, recanting or a following, and it uses no ranking after the fix. The same passage (lines 2152-2155) says Tyconius "non uidit quod consequenter uidendum fuit, illos uidelicet in Africa christianos pertinere ad ecclesiam toto orbe diffusam". So Tyconius did not draw that conclusion himself; Augustine did. No record in my set says otherwise.
- Matter 8 (Maximianists): in my set only primian touches it. Cebarsussi does not stand in On Baptism I.5.7 or Letter 43.26. Bagai and "310" stand only in the NPNF endnote 1157. Maximian "a deacon" stands only in endnote 1648 of Letter 43 (line 28358). None of these is in an in-scope primary line. The spoken bridge_line names none of them.
- Matter 14: the passage supports the purpurius and silvanus changes, as above.

## For the project lead

- Contra epistulam Parmeniani I.1 (lines 2126-2187) as a possible widening. The world file lists the work as presence or dating only. Its source record licenses "Parmenian's own position". Parmenian's rebuke and warning to Tyconius is voiced from this passage in `don.figure.parmenian`, `don.figure.tyconius`, `don.story.tyconius-condemnation` and `don.dw.what-we-argued-among-ourselves`. Does "Parmenian's own position" cover his letter's warning, as Augustine reports it?
- Twin Optatus records disagree on his floruit ("c. 366-385" against "c. 366-393"). They are draft duplicates (OG-33).
- `don.figure.secundus-of-tigisis` `divergence_note` "survives only through a writer telling it": Letter 43.3 also tells it. The same "only through Optatus" point is open on `don.story.council-of-cirta` and `don.contested.cirta-reserved-to-the-lord`.
- `divergence_note` fields in primian ("reaches us"), purpurius ("preserved verbatim"), parmenian ("do not survive"), petilian and silvanus ("in what survives") carry archivist wording. Not spoken; the lead's fields.
- primian `dates.display` gives 393, 394, Cebarsussi and Bagai. These rest on editor's notes. Dates rule.

## For the build thread: same fault elsewhere

None found from these notes.

## What was searched

- `git diff bf700a7e 3fa0df13` for the six changed records. All eight records read whole. All eight notes files read.
- cic/texts/optatus_against-the-donatists.txt: chapter heads (grep), line 183, lines 5950-6300 (every line naming Silvanus, books, Scripture or codices), lines 6190-6250, 6964-6968, 7228-7240, 7300-7312.
- cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2110-2190.
- cic/texts/npnf101_augustine-confessions-letters.xml, lines 28350-28392.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10890-10920.
- cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 122205-122240.
- Source records: augustine-contra-epistulam-parmeniani, augustine-donatist-correspondence, augustine-on-baptism-against-the-donatists, both Optatus ids, optatus-appendix-of-documents (scope lines).
- grep across records/don for "keen mind", "not to dare", "whole world", "spread through", "Silvanus" with betray or scripture, "Purpurius" with true or quiet, "Gildonianus", and licenses of the Donatist correspondence entries.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
