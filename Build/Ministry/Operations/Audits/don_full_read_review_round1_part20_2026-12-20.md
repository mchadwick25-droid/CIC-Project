# Review of the don full-read fix pass, round 1, part 20

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 3 blocking findings, 5 non-blocking findings, 0 dates to restore, 7 changed records read, 1 unchanged record read a second time.

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Every changed record was read whole in the working tree and against `git diff bf700a7e 3fa0df13`. The notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` were treated as the fixer's claims and checked against the vendored texts.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.quote.emeritus-magno-argumento | 1 in `modern_lens_note`; locus widened; status to provisional; body removed | Pass |
| don.quote.petilian-conscience-of-the-giver | 1 old sentence in `modern_lens_note` replaced by 4; locus widened; status to provisional; body removed | Pass |
| don.quote.the-shores-are-covered | 2 in `modern_lens_note`; locus widened; status to provisional; body removed | Pass with non-blocking (findings 4, 5) |
| don.ambient.deo-laudes-as-object | 2 in `detail`; locus widened; body removed | Pass |
| don.ambient.doubled-towns | 1 in `detail`; locus widened; body removed | Pass |
| don.craft.fidelis-voice | 4 (identity, a flavor note, a concern, guard); 1 new `sources` entry; body removed | Revise (finding 1, on words the pass left in place) |
| don.core.donatism | 23 (horizon, formation_logic, thinness, cautions, thin_topics notes); Optatus locus widened | Revise (findings 2, 3); non-blocking finding 6 |

## Findings

### 1. BLOCKING. don.craft.fidelis-voice, `flavor_notes[consistency-pressure].note` and `characteristic_concerns[1]`: "the three times" (matter 1)
- Words: "stands beside the three times this same communion turned to that power when it served the case" and "Held alongside the three times this communion turned to that same power when it served the case".
- The pass left these words. Optatus tells more than three such turns to the emperor. Book I.22, `cic/texts/optatus_against-the-donatists.txt`, lines 255-264: the bishops "addressed a petition to him ... we beseech thee that thy piety may command that we be granted judges from Gaul". I.25, lines 283-287: "Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied". I.26, lines 289-291: "At the same time Donatus also asked that he might be allowed to return". II.16, lines 1063-1065: "Yet this was the man whom you entreated to be allowed to return". Letter LI (`cic/texts/npnf101_augustine-confessions-letters.xml`, lines 29555-29561) adds "a protracted contest in the civil courts" against Felicianus and Praetextatus. The passages bear out "more than once", not a count of three. The fixer's notes grant the I.25 appeal and keep "three" only because the world groups 313 to 315 as one turn. The I.26 request to return is a separate ask of the same kind as the one to Julian, so even that grouping does not give three.
- Fix: "stands beside the times, more than once, that this same communion turned to that power when it served the case" and "Held alongside the times, more than once, that this communion turned to that same power when it served the case".

### 2. BLOCKING. don.core.donatism, `formation_logic` and `cautions` item 8: "three practical exceptions" and "at three points" (matter 1)
- Words: "The refusal had three practical exceptions, so it was not a pure rule of principle. They are the 313 appeal to Constantine and the 361 petition to Julian. The third is ..." (a sentence the pass rewrote) and caution 8: "This communion turned to the power of emperors and proconsuls at three points: 313, 361 and the 390s."
- The passages are the same as in finding 1 (Optatus I.22, I.25, I.26, II.16; Letter LI). The count of three is not borne out. The three named turns are true. The claim that there were only three is not.
- Fix, formation_logic: "The refusal had practical exceptions, more than once, so it was not a pure rule of principle. Among them are the 313 appeal to Constantine and the 361 petition to Julian. Another is the use of imperial and proconsular power against the Maximianists in the 390s." Caution 8: "This communion turned to the power of emperors and proconsuls more than once, among them in 313, in 361 and in the 390s."

### 3. BLOCKING. don.core.donatism, `formation_logic`: a new limit voiced as our own absence
- Words (new in this pass): "Apart from Tyconius, we built no long tradition of how to read scripture."
- The old words were "Formation here does not run through speculative doctrine or a developed interpretive tradition." The rewrite turns that into a flat statement of what we never made. The project lead ruled that a Library gap is never voiced as the tradition's own absence (OG-65, OG-73). The world's in-scope texts also show more than Tyconius reading scripture. Optatus II.2, `cic/texts/optatus_against-the-donatists.txt`, line 829, answers Parmenian's own reading of the church's endowments: "its five Endowments (which you have said to be six)". Line 971 takes up the same matter from "the Canticle of Canticles". Petilian argues from scripture clause by clause, for example Answer to the Letters of Petilian II.6.12, `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, line 15831 ("when the Lord Jesus Christ says, 'Every good tree bringeth forth good fruit'"). The record's own `thinness` puts it rightly as a limit of what can be shown: "Speculative theology and the method of reading scripture are thin beyond Tyconius's single case."
- Fix: "Apart from Tyconius, we cannot show you a long tradition of how to read scripture."

### 4. NON-BLOCKING. don.quote.the-shores-are-covered, `modern_lens_note`: two voices in one field
- Words: "restored to office by the same communion" (left as it was) and then "Augustine quotes the decree to press that gap against us" (new).
- The field speaks of "this communion" from outside, then the new sentence says "us". Nothing is untrue, but the voice shifts within one paragraph.
- Fix: "Augustine quotes the decree to press that gap against this communion."

### 5. NON-BLOCKING. don.quote.the-shores-are-covered, `sources`: a claim with no locus in this record
- Words (left as they were): "with neither their baptism nor their ordination repeated".
- This is true. On Baptism I.1.2, `npnf104`, lines 10830-10831: "those who return, having been ordained before their secession, are certainly not ordained again". I.5.7, lines 10910-10911: "they now acknowledge them as members of their own body, with no other baptism than that which they received in schism". Letter LI, `npnf101`, lines 29567-29573: "in the case of none of them has the rite of baptism been repeated". On Baptism Book I chs. 1 and 5 is in scope. But neither passage is cited in this record.
- Fix: add a locus for `don.source.augustine-on-baptism-against-donatists`, Book I ch. 1 sect. 2 and ch. 5 sect. 7 (lines 10830-10831, 10910-10911), with the license that the record's other entries for that source carry.

### 6. NON-BLOCKING. don.core.donatism, `formation_logic`: the named martyrs
- Words (rewritten in this pass): "Later repressions came at that same rival's urging, among them the Macarian repression of 347-348. They give the named martyrs we keep in memory."
- The change from "two persecutions" to "Persecutions ... Later repressions" is right. The Passio Donati keeps the memory of a persecution named for Caecilian, `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, lines 535-537: "persecutionis etiam Caecilianensis usque in finem memoria prorogatur". But the world also holds named martyrs of Diocletian's persecution: Victoria and the Abitinian martyrs, `cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt`, lines 1589-1615 ("Victoria clarissima martyr Domini"). That source record is marked contested, so this is not blocking.
- Fix: "They give most of the named martyrs we keep in memory."

### 7. NON-BLOCKING. don.ambient.bagai-gathering-scale (unchanged), `detail`: the count rests in scope only on editors' notes
- Words: "In 394, three hundred and ten of our own bishops met at Bagai."
- The cited source is On Baptism, Book I chs. 1 and 5. There, "310" and "Bagai" stand only in the NPNF editors' endnotes (`npnf104`, line 10836: "Primianus, in 394, at the council of Bagai, was recognized by 310 bishops"; line 10909: "The Council of 310 Donatist bishops, held at Bagai in Numidia, A.D. April 24, 394"). Augustine's main text says only "the language of their own Council" (lines 10906-10907). I searched `npnf104`, `npnf101` and the English Optatus for "three hundred and ten" and "310". No ancient main-text hit came up. Augustine's own count stands in Contra epistulam Parmeniani (`cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`, lines 3767-3769, "plenarii concilii trecentorum decem"), but that work is licensed for presence only. Nothing contradicts the count, so it is not blocking. The locus is vague and the record is marked A, verified-direct. See "For the project lead".
- Fix: none until the lead rules on widening. If he does not widen, the locus should say that the count and the place come from the editors' notes to this text.

## Dates to restore

None. The diffs remove or change no AD year and no span. Byzacena, taken out of `don.core.donatism` horizon, is a province name, not a date. It is dealt with under the rulings.

## Rulings on the fixers' unsettled items

don.quote.emeritus-magno-argumento
- Corrected Latin against the OCR at lines 126834-126837: supported. "Magno irgnmento vc-rilas occullaiur; ut cuui ad Inquhritionem noslram niodicum quid ex parte adversa prolatum sit, ca-lera sileanttir" reads as the record's Latin. The record's `divergence_note` already says so.
- Dates (411): policy, left.

don.quote.petilian-conscience-of-the-giver
- Dates (395 to 401): policy, left.

don.quote.the-shores-are-covered
- "Within a few years" (the restoration): fair under the dates rule. Answer to the Letters of Petilian I.10.11 (lines 15508-15514) puts the applause "formerly" and the return after it.
- `speaker_or_author` "three hundred and ten bishops": not a spoken field, left by rule. See finding 7 and "For the project lead".
- Contra Cresconium locus ("the same decree quoted again"): an old entry on a presence-only source that only says the text is there. Left.

don.ambient.deo-laudes-as-object
- No. 17732 "Huc revocavimus dubitantes" (line 3866): fair. The entry itself gives the find spot, "in pilis duabus rep. ... prope Bagai" (OCR "t7132 in pilis dualius rep. Musculus, prope Bogst"). The editors' doubt is about where in the volume the entry belongs. "found near Bagai" is true to the entry.

don.craft.fidelis-voice
- Dates in `identity` ("311 or 312", "It closes in 439, when an invading army took Carthage"): policy. No vendored ancient text in this world tells the capture. Left for the lead.
- "three times": unsupported count. See finding 1.

don.core.donatism
- Dates (c. 311/312, 313, 347-348, 361, the 390s, 393, 439): policy, left.
- After-439 note, "Our knowledge stops at the Vandal capture of Carthage in 439. What came after is beyond what we can tell you.": fair. It is the voice's horizon (time_window 311 to 439), not a claim that the world held nothing later.
- Thesis "These are not four rules that just happen to sit side by side": fair synthesis. Nothing in a vendored text goes against it, and the `divergence_note` names it as the build's synthesis.
- "three points" and "three practical exceptions": unsupported count. See finding 2.
- Caution 7, "The deposed deacon (393)": fair. Nothing contradicts it. In scope it rests only on the NPNF editors' notes (`npnf104`, line 10836, "the deacon Maximianus, who had been deposed by Primianus"). The ancient witness, Contra Cresconium IV ("quem diaconum suum Primianus damnauerat", Petschenig line 51543), is presence-only. For the lead.
- Caution 9, "This communion is one movement, not several": fair within scope. Answer to the Letters of Petilian II.83.184 (`npnf104`, line 17431) names "the Moor Rogatus" only as one who suffered. It does not name a separate body. That the Rogatists were a separate body stands only in the editor's note (line 17429) and in Letter LXXXVII sect. 10, which is outside that letter's sect. 6 scope. For the lead.
- Caution 9, "Nothing tells of a following ... for him": supported under OG-31. The NPNF editor's "leader of a reformatory movement" (line 10816) is an editor's note.
- Readability rewrite of `formation_logic`: I checked it sentence by sentence against the old text in the notes. Apart from findings 2, 3 and 6, it keeps the old claims and adds none, except for "with no exception", which renders "without qualification" faithfully.

## Second read of unchanged records

Only one record in this part was left unchanged, so I read that one: don.ambient.bagai-gathering-scale.
- "They sat as one council, in one place, at one time.": fair. Answer to the Letters of Petilian I.10.11 (`npnf104`, lines 15508-15512) speaks of "the noble decree of that Council of theirs ... recited among them for the purpose of being decreed".
- "In 394, three hundred and ten of our own bishops met at Bagai.": see finding 7 (non-blocking). The year 394 is under the dates rule.
- Its body (build notes) stays, since the record was not changed.

## Matters several records tell (those this part touches)

1. Appeals to imperial power: Optatus I.22, I.25, I.26 and II.16 bear out "more than once". Two records in this part still say three: fidelis-voice (finding 1) and core (finding 2).
3. Macrobius's letter: fidelis-voice now agrees with the passage. Isaac "statim martyrii consummavit effectum" in prison (lines 1626-1628; second copy at line 2349, "Isaac statim"). Maximianus was sunk "vivum pariter cum defuncto" (lines 1741-1744).
8. Maximianists: core caution 8 ("did not reordain or rebaptize them") and the shores record agree with On Baptism I.1.2 and I.5.7 and with Letter LI. Letter LI's "the renewal of ordination was not less necessary for the bishops" (lines 29572-29573) is Augustine's argument from their own practice, not a sign that they reordained. "Its bishops" in place of "Its councils" is right. No in-scope passage tells a council receiving them. "Bagai" and "310" rest on editors' notes in scope (finding 7).
10. Deo laudes against Deo gratias: deo-laudes-as-object does not voice the contrast. Good.
11. Passio Donati: core's "on the set day ... read aloud" stands on the sermon's own opening, line 248 ("in honorem martyrum ... anniversaria solemnitate leguntur"), and ch. IX, line 541 ("anniversalis dies religiosa devotione ... celebratur"). "at the grave" fits lines 534-537, where the dead were killed and buried inside the basilica.
12. How many persecutions: core now says "Persecutions" and "Later repressions". That agrees with lines 535-537 (the persecution named for Caecilian).
13. Julian: core's "the 361 petition to Julian" agrees with Optatus II.16 ("you entreated to be allowed to return").
15. Numidia dominant: core removed "where it has far more people than its rival". I found no in-scope passage that gives such a comparison. "In large regions and periods ... the most members" stays on Optatus VII.1, line 4843: the Catholic Church "in Africa ... is but in few places".
18. Petilian's words: core caution 2 says the 411 transcript holds Donatist bishops' own words. The Petilian quote's `not_for` speaks only of these words. The two agree.

No record in this part tells matters 2 (beyond core caution 9, which is hedged as OG-31 asks), 4, 5, 6, 7, 9, 14, 16 or 17 in a way that needs a change.

## Other checks
- Line ranges of new and changed loci were all printed and checked. Each holds the cited words and starts in the right chapter: Emeritus 126834-126854 (from "50. Emeritus episcopus" to "salva oppellatione recognovi"); Petilian 15788-15796, 15831, 15883-15901; shores 15508-15514 (ch. 10 begins at 15504); CIL 3866-3872, 4563-4566, 24474-24477, 56884-56889; Optatus 185-191, 289-291, 1828-1834 (doubled-towns) and 255-264, 1828-1840, 1996-2000 (core); Passio Isaac 1626-1628, 1741-1744.
- New `sources` entry in fidelis-voice: `don.source.passio-isaac-et-maximiani` is vendored and Donatist. It is not on the barred list and its scope is the letter itself. The license (public-domain) matches every other don entry for that source. There is no duplicate entry.
- No new citation of an opponents' text in an emic record in this part. None of the ten gate entries named in the brief is in this part.
- Front matter: no confidence mark raised. The three changed quote records moved to provisional. `text`, `speaker_or_author` and `license` are untouched. Bodies are empty where the record changed. `modern_rendering` is untouched everywhere. Fidelis keeps its pinned guard line and its OG-21 self-reference note.
- I found no barred word ("survives", "our record", "modern", "evidence" and the like) in a changed emic spoken field. "modern" remains in the quote records' `modern_lens_note`, which is allowed by design.
- No embedded quotation of 8 or more words was added. The longest new one is 7 words: "formerly called forth shouts of unreserved applause".
- No waiver citation was removed.

## For the build thread: same fault elsewhere
- "three times" or "three points" for the turns to imperial power. The core notes say this count is told "across many don records (gravity, term, contested, witness and force records)". Each needs the "more than once" wording of findings 1 and 2.
- "three hundred and ten" bishops at Bagai stands in many don records. In scope it rests only on the NPNF editors' notes (finding 7).

## For the project lead
- Possible widening: Augustine, Contra epistulam Parmeniani (presence only). It carries the Bagai count of 310 (Petschenig lines 3767-3769, 3776-3777, 5428) and the report that a council condemned Tyconius ("concilio eorum perhibent esse damnatum", line 2184). Core caution 9 now voices that report as "it is said", and no in-scope passage carries it.
- Possible widening: Contra Cresconium IV (presence only), for Maximian as Primian's deacon (Petschenig line 51543). Core caution 7 rests on it and on editors' notes.
- Possible widening: Letter LXXXVII sect. 10 (outside the sect. 6 scope), for the followers of Rogatus, which bears on core caution 9, "one movement, not several".
- Byzacena: the fixer took it out of core `horizon`. In scope it stands only in editors' notes and Migne's apparatus. It does stand in Constantine's letter in Optatus's appendix (outside the Books I-VII scope; English file line 7099, "from the provinces of Byzacium, Tripolis, the Numidias and the Mauritanias") and in Augustine's Epistula ad Catholicos, which has no source record. Restoring it needs one of these in scope.
- Dates under the open rule: core (c. 311/312, 313, 347-348, 361, the 390s, 393, 439); fidelis `identity` (311 or 312; 439 and the capture of Carthage, which no vendored ancient text tells); the quote records' `use_note.years`; bagai-gathering "In 394".
- `divergence_note` of don.quote.the-shores-are-covered still says "the reason they survive is that an opponent found them devastating" and "Nothing independent of Augustine preserves the decree". It is not spoken and was left by rule, but it carries the causal link the fixer removed from `modern_lens_note`.
- "Their own name, agonistici" (core caution 4) and "the name they gave themselves" (core thin_topics note): the pass did not change these. Optatus III.4 uses the word (the translator's note at line 2578 gives the Latin "circumcelliones agonisticos"). That it was their own name stands in Augustine's Enarrationes in Psalmos, which has no source record in this world.

## What was searched
- `git diff bf700a7e 3fa0df13` for each of the seven changed records, and each record read whole at HEAD.
- `cic/texts/optatus_against-the-donatists.txt`: I.14-I.27 (lines 180-300), II.2 (829, 971), II.16 (1063-1070), III.1 (1824-1840), III.4 (1994-2001), VII.1 (4843), and "Byzac", "dowr", "Endowment", "Canticle".
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: On Baptism I.1-2 and I.5.7 (10830-10837, 10904-10912); Answer to the Letters of Petilian I.10.11 (15504-15514), II.3-8 (15786-15902), II.83.184 (17429-17438); "Byzac", "Bagai", "three hundred and ten", "310", "Rogatus", "guilty through his own sins".
- `cic/texts/npnf101_augustine-confessions-letters.xml`: Letter LI (29555-29575); "Bagai", "310".
- `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`: 126820-126860; "Byzac" and OCR variants (hits only in Migne's apparatus, lines 72420-76190).
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: the Passio Donati (118-128, 236-252, 526-552) and Macrobius's letter (1618-1632, 1736-1746, 2345-2352); "sepulc", "anniversar", "memoria", "legitur".
- `cic/texts/cil8-supplementum-numidiae_cagnat-schmidt1894.txt`: 30-75 (header), 3862-3876, 4561-4567, 24472-24478, 56882-56890; "laudes" and "lavdes" (no fifth DEO LAVDES).
- Source records `work`, `kind` and scope lines for augustine-answer-to-letters-of-petilian, migne-pl11-collatio-carthaginiensis, npnf104-prolegomena-analysis, augustine-contra-cresconium, deo-laudes-acclamation-cil8, optatus-against-donatists, optatus-against-the-donatists and passio-isaac-et-maximiani. License lines of every don entry for passio-isaac-et-maximiani.
- Barred-word search over the spoken fields of all eight records.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
