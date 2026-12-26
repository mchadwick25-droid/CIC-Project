# ijc full-read fix pass: independent review, round 1, part 1

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`. Set: 8 changed doctrinal witness records; the unchanged list was empty.

VERDICT: REVISE. 6 blocking findings, 2 non-blocking findings, 0 dates to restore.

| Record | Changes the notes report | Result |
|---|---|---|
| ijc.dw.ancient-custom | 8 (text 5, positions 1, tensions 2, not_for 1) plus sources | REVISE (finding 1; non-blocking 7, 8) |
| ijc.dw.baptism-threshold | 6 (text 4, tensions 2) plus sources | REVISE (findings 2, 3) |
| ijc.dw.bread-made-body | 2 (tensions 1 reworded, 1 held) | PASS |
| ijc.dw.collections-discipline | 3 (text 1, tensions 2) | PASS |
| ijc.dw.how-we-read | 4 (text 3, tensions 1) | REVISE (finding 6, from the fixer's unsettled item) |
| ijc.dw.jesus | 3 (text 2, tensions 1) | PASS |
| ijc.dw.marriage-ranked | 6 (text 1, tensions 2, not_for 2) plus sources | REVISE (finding 4) |
| ijc.dw.original-sin-transmitted | 1 (positions 1) plus sources | REVISE (finding 5) |

Front matter in all eight: no confidence mark changed; `use_note.status` is provisional in each; every body is empty; each `means` is one sentence; no `not_for` list has more than four lines; no record-talk word or "modern" appears in a changed spoken field. Every new `license:` value matches what other ijc entries for that source carry (augustine-confessions, augustine-city-of-god, theodoret-he, sozomen-he, jerome-de-viris: public-domain; paulinus-vita-ambrosii: referenced-only). No entry lacks `source_id` or `locus`, and no entry is duplicated.

## Findings

### 1. BLOCKING. ijc.dw.ancient-custom, `text` and `tensions[0]`: the order of the letters is reversed

Record, `text`: "The claim of ancient custom was also a tool. Julius used it in a live dispute, and the Eastern bishops wrote back against him."
Record, `tensions[0]`: "When Julius claimed Rome's custom, the Eastern bishops wrote back against him."

Both say the Eastern reply answered Julius's custom claim. The sources put it the other way round. Julius's words "the custom has been for word to be written first to us" (Athanasius, Apol. c. Ar. 35, `cic/texts/npnf204_athanasius-select-works-letters.xml` lines 23549-23551) are in his letter to the bishops at Antioch, and that letter answers their letter. Sozomen III.8 (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 31253-31285), the passage the fixer cites, has the Antioch bishops reply to an earlier letter of Julius: "forwarded the letter of Julius to the bishops of the East. The bishops could scarcely brook such documents, and they assembled together at Antioch, and framed a reply to Julius". Sozomen III.10 (lines 31361-31372) then has Julius answer that reply: "He replied at the same time to the letter of the bishops who were convened at Antioch, for just then he happened to have received their epistle, and accused them ... of having violated the laws of the Church, by neglecting to invite him". Socrates II.17 (same file, lines 6463-6470) agrees: "Julius first replied to the bishops who had written to him from Antioch". So the Easterns' letter came first and the custom claim was Julius's answer to it. The rewrite adds a contrast link that the passages turn around.

Fix, `text`: "The claim of ancient custom was also a tool. Julius used it in a live dispute, in answer to the Eastern bishops, who had written against him."
Fix, `tensions[0]`: "In our custom-claims, \"ancient\" sometimes means older than the dispute at hand. It need not mean truly from the apostles. Julius claimed Rome's custom in answer to the Eastern bishops, who had written against him." Add Sozomen III.10 (lines 31361-31378) to the Sozomen locus.

### 2. BLOCKING. ijc.dw.baptism-threshold: new Augustine claims rest on Confessions I.11 and IX.6, outside the source record's scope

New `sources` entry: `ijc.source.augustine-confessions`, locus "Confessions I.11.18 ... ; IX.6.14 (baptized, worry over his past life left him and he wept at the church's hymns; npnf101 lines 13717-13735)".
New `text` sentences: "Yet Augustine tells how his own felt. Worry over his past life left him, and he wept at the hymns of the church."
New `tensions[1]` sentence: "Augustine also tells how his own crossing felt."

`records/ijc/source/ijc.source.augustine-confessions.md` line 17: "Confessions, Book 9 ch. 7 and Book 8 ONLY"; its body: "The license does not extend to the rest of the Confessions." Book I ch. 11 and Book IX ch. 6 are outside it. The passage says what the record says (npnf101 lines 13717-13735: "solicitude about our past life left us ... How greatly did I weep in Thy hymns and canticles"), so softening the old limit "We did not write how it felt" was right. But the new positive sentences and the new entry rest on an unlicensed passage.

Fix, `text`: replace "If you mean a felt inward rebirth, we pointed first to the washing itself. Yet Augustine tells how his own felt. Worry over his past life left him, and he wept at the hymns of the church." with "If you mean a felt inward rebirth, we pointed first to the washing itself. We tell less of how it felt."
Fix, `tensions[1]`: "We mostly tell who crossed the threshold and when. We tell less of how the crossing felt."
Remove the `ijc.source.augustine-confessions` entry. For the project lead: Confessions I.11.18 and IX.6.14 as a possible widening.

### 3. BLOCKING. ijc.dw.baptism-threshold, `tensions[0]`: rests on City of God XIII.4, outside the source record's scope

New `sources` entry: `ijc.source.augustine-city-of-god`, locus "City of God XIII.4 (the infants presented for baptism; npnf102 lines 23899-23901)".
New sentence: "Augustine speaks of infants presented for baptism."

`records/ijc/source/ijc.source.augustine-city-of-god.md` line 17: "used here for Book V.24-26 ... and Book XIX.17"; its body: "NOT DRAWN ON HERE. The other twenty books". Book XIII is one of them.

Fix: a passage inside a licensed scope carries the same point. Paulinus, Vita Ambrosii 48 (`cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 5761-5767): "many baptized infants as they were coming from the font saw him, so that some ... others pointed him out with their fingers to their parents". The record's Paulinus entry already stands. Reword: "Deferred baptism sat beside the baptism of children in the same church. Paulinus tells of baptized children coming from the font at Easter and pointing to their parents. So the custom was not one settled practice." Add "48" to the Paulinus locus. Remove the City of God entry. (See ruling R3 on why "children" and not "infants".) If the lead prefers not to use Paulinus 48, cut the middle sentence and keep the other two.

### 4. BLOCKING. ijc.dw.marriage-ranked: new household sentences rest on Confessions IX.9, outside the source record's scope

New `sources` entry: `ijc.source.augustine-confessions`, locus "Confessions IX.9.19 ... npnf101 lines 13969-14009".
New `text` sentences: "Augustine does tell of one household from the inside. His mother bore a hot-tempered husband with patience, and there was no strife between them."

Book IX ch. 9 is outside "Book 9 ch. 7 and Book 8 ONLY" (source record line 17). The old limit ("What we did not leave you is any household's own account of an ordinary marriage from the inside") was false against IX.9.19, so softening it was right. Building a positive claim on IX.9 was not.

Fix, `text`: replace the two sentences with "We tell little of an ordinary marriage from inside the household." Keep "Our treatises tell where our teachers ranked marriage, and why." Remove the Confessions entry. `not_for[2]` as rewritten can stay. For the project lead: Confessions IX.9.19 as a possible widening.

### 5. BLOCKING. ijc.dw.original-sin-transmitted: new City of God entry outside the source record's scope

New `sources` entry: `ijc.source.augustine-city-of-god`, locus "City of God XIII.14 (we all were in that one man ...; npnf102 lines 24330-24345); XVI.27 (infants born in sin ...; npnf102 lines 31218-31237)".

Books XIII and XVI are outside "Book V.24-26 ... and Book XIX.17" and fall under "NOT DRAWN ON HERE. The other twenty books". The notes say the entry "also carries `positions[0]`". It does not need it. Leo, Ep. LIX.4 (`cic/texts/npnf212_leo-great-gregory-great.xml` lines 7396-7400): "after the transmission of original sin to their descendants, no one would have escaped the punishment of condemnation". That carries "prior to and apart from any individual's own act" as fair synthesis. The cut of "Our engagement with it is real but occasional" stands. A vendored text contradicts it whether or not that text is licensed, and the cut adds nothing.

Fix: remove the City of God entry. For the project lead: City of God XIII.14 and XVI.27 as a possible widening.

### 6. BLOCKING. ijc.dw.how-we-read, `text`: false limit on the canon of scripture (the fixer's unsettled item)

Record: "Which books counted as scripture we leave aside; we say nothing on it."

Eusebius, Church History III.25 (`cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`), chapter titled "The Divine Scriptures that are accepted and those that are not" (line 17817): "First then must be put the holy quaternion of the Gospels" (line 17996); "These then belong among the accepted" (line 18016); "Among the disputed" (line 18020); "Among the rejected writings" (line 18031). "We say nothing on it" is contradicted. Book III is outside the Eusebius source record's licensed books ("Books VIII-X ... earlier books used only as background"), so the passage cannot carry a new claim. But under the rule for limits, a vendored text still makes the old limit false.

Fix: "Which books counted as scripture we leave aside here." `not_for[0]` ("a claim that our texts take up the fixing of the biblical canon") is false for the same reason. Reword it to "a claim about which books counted as scripture".

### 7. NON-BLOCKING. ijc.dw.ancient-custom: new Jerome locus may fall outside the source record's scope (for the project lead)

New locus: "De Viris Illustribus 100 (Hilary wrote a book of Hymns and mysteries; npnf203 lines 41329-41347)". New sentence: "Jerome says Hilary of Poitiers had already written a book of hymns, a generation earlier."

The passage says it (npnf203 lines 41346-41347: "also a book of <i>Hymns and mysteries</i>"). But `records/ijc/source/ijc.source.jerome-de-viris.md` licenses "notices of this world's own figures" and its body says "this record licenses De Viris Illustribus's notices of ijc figures only". Hilary has no figure record in `records/ijc/figure/`. He is, however, the author of an ijc source record (`ijc.source.hilary-de-synodis`) and is voiced in five other ijc records. The scope's aim is to keep Jerome's own wider corpus out, and a De Viris notice of a world participant fits that aim. I grade this in scope but list it for the lead to confirm. If the lead rules it out, the fix is "Hilary of Poitiers wrote hymns a generation earlier," which rests on the Hilary source record's work line.

### 8. NON-BLOCKING. ijc.dw.ancient-custom, `text`: the span is hung on Jerome

Record: "Jerome says Hilary of Poitiers had already written a book of hymns, a generation earlier."

Jerome gives the book and says Hilary "died at Poictiers during the reign of Valentinianus and Valens" (npnf203 lines 41352-41353). "A generation earlier" is the record's own span, kept under the dates rule. As written, it is put in Jerome's mouth. Fix: "Jerome says Hilary of Poitiers wrote a book of hymns. Hilary wrote a generation earlier."

## Dates to restore

None. No AD year or span was removed or changed in a spoken field of these eight records. "386", "a generation earlier", "in 380 ... fifteen years before his death", "in 325", "A century of councils", "Leo's 449 letter" and every `use_note.years` are as they were. The removed body of ijc.dw.collections-discipline held the editors' "6th of July". Bodies had to be emptied, and the editors' dating stays in the locus.

## Rulings on the fixers' unsettled items

- R1. ijc.dw.ancient-custom, dates ("386", "a generation earlier", years 325-386): a policy question under the dates rule; listed for the project lead, left as is.
- R2. ijc.dw.baptism-threshold, dates ("in 380 ... fifteen years before his death", years 337-380): policy; listed for the lead.
- R3. ijc.dw.baptism-threshold, Paulinus 48 "baptized infants": FAIR if worded as children. Lines 5763-5766 have them "coming from the font" and pointing "to their parents", which fits children, whatever `infantes` means. "Infants" would be a stretch. This passage can carry finding 3's fix.
- R4. ijc.dw.bread-made-body, `not_for[3]` on authorship: policy; for the lead. It forces no false statement.
- R5. ijc.dw.bread-made-body, `positions[2]` "No live 4th-century dispute over this claim itself is known to us": FAIR. The fixer's search found no such dispute, and I found none in Ambrose, Socrates, Sozomen or Theodoret. "known to us" leans toward an archivist's voice. Optional rewording: "We know of no live dispute in our own century over this claim itself."
- R6. ijc.dw.bread-made-body, dates (years 385-390): policy; for the lead.
- R7. ijc.dw.how-we-read, "Which books counted as scripture we leave aside; we say nothing on it." and `not_for[0]`: CONTRADICTED. See finding 6.
- R8. ijc.dw.how-we-read, "We barely said how someone who could not read received all this.": FAIR. Ambrose, Sermon against Auxentius 34 (`cic/texts/npnf210_ambrose-select-works-letters.xml` lines 42636-42642, "So they all have become teachers, who scarcely could be disciples") says a little, which "barely" allows.
- R9. ijc.dw.how-we-read, 'of one being' in quote marks: FAIR. It renders homoousios and is not offered as Hilary's words. Hilary's translator has "of one substance" (De Synodis). Optional: drop the quote marks, or use "of one substance".
- R10. ijc.dw.how-we-read, dates (years 325-451): policy; for the lead.
- R11. ijc.dw.jesus, `tensions[0]` "for two reigns": SUPPORTED. Socrates tells the "like the Father" establishment under Constantius (npnf202 line 9409, "the Son was like the Father") and Valens. A Socrates entry would make it explicit, but the sentence was not changed.
- R12. ijc.dw.jesus, dates ("in 325", "A century of councils", years 325-451): policy; for the lead.
- R13. ijc.dw.marriage-ranked, `ijc.limit.marriage-money`: see "same fault elsewhere".
- R14. ijc.dw.marriage-ranked, dates (years 377-396): policy; for the lead.
- R15. ijc.dw.original-sin-transmitted, dates ("Leo's 449 letter", years 449): policy; for the lead.
- R16. ijc.dw.collections-discipline, dates (years 440-451): policy; for the lead.

## Checked and found sound

- ijc.dw.ancient-custom: the Paulinus sentence in `tensions[1]` matches Vita 13 (lines 3617-3619, "At this time antiphons, hymns, and vigils began first to be practiced in the church of Milan"), and Paulinus's scope (Ambrose's whole life) covers it. "Augustine ... does not call the singing antiphonal" is true of Confessions IX.7.15 (npnf101 lines 13770-13772). The new opening, the "older than anyone could remember" sentence, and "At least one was new" are fair on Nicaea Canon 6 (npnf214 line 22686) and Confessions IX.7.15. Removing the Hilary de Synodis entry was warranted, since that locus was the editor's introduction. The held claim ("the world's own opponents said so") is rightly held. Sozomen III.8 and III.10 and Socrates II.15 and II.17 argue honor, canon and precedent, not the meaning of "ancient".
- ijc.dw.baptism-threshold: "Theodoret gives the same reason later" matches HE I.30 (npnf203 lines 8287-8289, "which he had intended to have deferred until he could be baptized in the river Jordan"). The Sozomen VII.25 sentence matches lines 42193-42195 ("forbade him to enter the church, and excommunicated him") and line 42164 ("not worthy, without repentance, to enter"). The Paulinus 9 sentence matches lines 3326-3327 ("on being baptized he is said to have fulfilled all the ecclesiastical offices and on the eighth day was consecrated").
- ijc.dw.bread-made-body: the new tension is true. There is no "transubstantiation" in npnf210, and IX.50 reads "by blessing nature itself is changed" (line 33205). Holding the authorship tension was warranted, since it rested only on the editor's introduction and used "modern".
- ijc.dw.collections-discipline: Sermon IX and X lines match (13612, 13649, 13721, 13733, 13738, 13759). The edition's note on "six Sermons de Collectis" (line 13508) makes the old "only two ... survive" a false limit. Only Sermons IX and X are in the file (titles at lines 13503 and 13707), so "at least two sermons" is true.
- ijc.dw.how-we-read: the De Synodis loci match (lines 7962-7963, "they are not contained in the divine Scriptures"; lines 8149-8151). The removed "deepest", "everything else" and "the whole fight" were stretches. The Peter sentence is unchanged (world entry 47).
- ijc.dw.jesus: the Tome loci match (lines 5275-5277, 5364-5372, 5486-5490). "equally perilous" is kept (entry 43). The limit was softened to "Our councils did not write devotional memoirs". That is true, and no new Confessions entry was added. The fixer graded Confessions Book VIII, which is licensed, as devotional memoir too.
- ijc.dw.marriage-ranked: `tensions[1]` on money matches Concerning Widows XI.67 (npnf210 lines 39892-39899). That passage speaks of widows "who have been in the habit of giving", and "a widow need not marry again to meet her needs" is a fair synthesis of it. The "whole argument" stretch was rightly cut.

## Consistency

- Same event, two tellings: none within the set. The Damasus line in ijc.dw.ancient-custom ("Jerome says Damasus wrote verse") follows De Viris 103 and claims no tomb inscriptions. No record in the set says Constantine stopped hunting the church, names Julian at the altar of Victory, or says the Tome "settled" anything.
- Inside ijc.dw.baptism-threshold, once finding 2 is fixed, `use_note.not_for[0]` ("a claim that this world pointed to a felt inward experience, rather than baptism, as the crossing") agrees with the text.

## For the build thread: same fault elsewhere

- `ijc.limit.marriage-money` (`records/ijc/honest_limit/ijc.limit.marriage-money.md`, `text`): "What we still cannot give you is a wedding, or a family's daily life from inside." and "What a poor believer's purse looked like from inside, or a married couple's life, we still cannot tell you." Confessions IX.9.19 (npnf101 lines 13969-14009) tells of Monica's married life from inside, so "cannot tell you" is a false limit. Soften it to "we tell little of". Add no claim from IX.9, which is outside the license. Its `why_sources_cannot_answer` also uses "the record" and "corpus" (record-talk). That field is not spoken.

## Second read of unchanged records

None. The unchanged list for this part (`ijc_R1_unchanged.txt`) is empty.

## For the project lead

- Possible widening of `ijc.source.augustine-confessions`: I.11.18 (deferred baptism), IX.6.14 (Augustine's own baptism and its feeling), IX.9.19 (Monica's marriage). Fixers built claims on all three (findings 2 and 4).
- Possible widening of `ijc.source.augustine-city-of-god`: XIII.4 (infants presented for baptism), XIII.14 and XVI.27 (inherited sin) (findings 3 and 5).
- Possible widening of `ijc.source.eusebius-historia-ecclesiastica` to III.25 (the books accepted, disputed and rejected), should the canon of scripture be voiced (finding 6).
- Whether Jerome's De Viris notice of Hilary (ch. 100) is within "notices of this world's own figures" (finding 7).
- The dates listed in R1, R2, R6, R10, R12, R14, R15 and R16, under the open dates question.
- ijc.dw.bread-made-body `not_for[3]`, which now guards an authorship point the record no longer voices.

## What was searched

- Diffs `09aa8fc1..2b2fa4e6` for all eight records; each record read whole; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- The `work:` line and body of every ijc source record (`records/ijc/source/*.md`) for stated scopes.
- Passages opened: npnf204 23515-23555 (Apol. c. Ar. 35); npnf202 31245-31290 (Sozomen III.8), 31340-31400 (III.10), 6455-6500 (Socrates II.17), 42160-42200 (Sozomen VII.25); npnf203 41325-41356 (De Viris 100), 41378-41388 (De Viris 103), 8280-8292 (Theodoret I.30); Paulinus 3318-3330 (ch. 9), 3540-3625 (ch. 13), 5755-5770 (ch. 48); npnf101 13755-13778 (Confessions IX.7); npnf210 33199-33272 (De Mysteriis IX), 39885-39918 (Concerning Widows XI-XII), 42628-42643 (Sermon c. Aux. 34); npnf212 13503-13512, plus grep hits for the Collections sermons, 5270-5278, 5364-5372, 5484-5491 (Tome), 7394-7411 (Ep. LIX.4); npnf209 7955-7965 and 8147-8154 (De Synodis); npnf201 17817-18031 (Church History III.25).
- Greps: "Julius" in npnf202 and npnf204; "transubstan" in npnf210; Collections sermon titles in npnf212; "infant" in npnf210; "Hilary" across `records/ijc`; license values for every source across `records/ijc`; record-talk words and "modern" in the eight records' fields.
- Nothing was run beyond read-only shell commands. No git command that changes anything was used.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
