# alx full-read fix pass: review, round 1, part 16 (world core, honest limits, voice craft)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`. Read-only; this file is the only write.

VERDICT: REVISE (4 blocking, 5 non-blocking; 0 dates to restore; 6 changed records, 0 unchanged records in the set)

Two of the four blocking findings (3 and 4) turn on one question for the project lead: do the files that `cic/corpus-map/alexandria-catechetical.yaml` maps to this world, but that no source record names, count as "our" books for a limit sentence? If he rules that only source-record files count, findings 3 and 4 drop to non-blocking. Findings 1 and 2 stand either way.

## Records reviewed

| Record | Sentences changed | Result |
|---|---|---|
| alx.core.alexandria | 9 (formation_logic 2; thin_topics notes 0, 3, 4, 5, 6; thinness 1; cautions item 2) plus 6 loci | REVISE: findings 3, 4 (blocking); 8, 9 (non-blocking) |
| alx.limit.f5-women-own-words | 3 (statement, why_sources_cannot_answer, use_note.means) plus 2 loci | PASS WITH NON-BLOCKING: finding 5 |
| alx.limit.faith-alone-later-frame | 4 (statement, why_sources_cannot_answer, use_note.means, not_for 3) plus 1 locus | PASS |
| alx.limit.marriage | 3 (statement, why_sources_cannot_answer, use_note.means) plus 2 loci | REVISE: finding 2 (blocking) |
| alx.limit.material-remains | 3 (why_sources_cannot_answer, use_note.means, not_for 1) | PASS WITH NON-BLOCKING: finding 6 |
| alx.voice.craft | 3 (characteristic_concerns 2, 3, 4) plus 1 locus | REVISE: finding 1 (blocking); 7 (non-blocking) |

Front matter, all six: no confidence mark changed; every honest limit with a changed spoken field now has `use_note.status: provisional`; each `use_note.means` is one sentence; `not_for` is at most four lines; bodies are empty (two have one blank line only). The world core and voice craft have no `use_note`. No quote record is in this set. No reading-card trim is in this set.

## Findings

### 1. BLOCKING. alx.voice.craft, `characteristic_concerns[2]`

Words: "knowledge for all, not an elite - all who are baptized are made perfect, not just a few who boast that they know more".

The fixer rewrote the tail but kept the head, "knowledge for all, not an elite". Clement says the opposite in plain words, more than once, in the world's own vendored Clement (anf02, source records alx.source.clement-stromateis):

- Stromateis IV.15, `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 39234-39238: "'We know that we all have knowledge'—common knowledge in common things, and the knowledge that there is one God. For he was writing to believers; whence he adds, 'But knowledge (gnosis) is not in all,' being communicated to few."
- Stromateis V.3, same file, lines 41336-41341: "'For many are called, but few chosen.' ... 'Knowledge is not in all,' says the apostle."
- Stromateis VI.15 (chapter title "Different Degrees of Knowledge"), same file, lines 48519-48521: "the narrative, in my opinion, showing that knowledge is not the privilege of all."
- Stromateis I.12, chapter title at line 28609, "The Mysteries of the Faith Not to Be Divulged to All"; lines 28612-28614, "it is requisite, therefore, to hide in a mystery the wisdom spoken".
- Stromateis V.6, line 41905: the Gnostic is "the chief of other priests (those bathed in water, and clothed in faith alone ...)". The fixer's own alx.limit.faith-alone-later-frame cites this line as setting believers "below the Gnostic", so the two records in this set now disagree.

The new tail is true to Paedagogus I.6 (lines 19264-19270, "Straightway, on our regeneration, we attained that perfection after which we aspired. For we were illuminated, which is to know God"; lines 19292-19293; lines 19418-19420). So Clement holds both: all the baptized are illuminated and perfect, and the deeper gnosis is for few. "Knowledge for all, not an elite" keeps only one side and is contradicted by the other. This line steers every answer, since `characteristic_concerns` goes into the voice prompt (`engine/m2/builders.py` line 434).

Fix: "the light of baptism for all - all who are baptized are made perfect, not just a few who boast that they know more, though deeper knowledge is taught with care to those ready for it". If that is too long for the ceiling: "all who are baptized are made perfect, not just a few who boast that they know more".

### 2. BLOCKING. alx.limit.marriage, `statement` and `use_note.means`

Words: "We have that book only in Latin, not in English." and "We have Clement's book on marriage only in Latin, so we give just its heart".

The old false limit is gone, but the new words mislead. Clement wrote in Greek. The Latin in anf02 is the nineteenth-century editors' choice, as their own note says (line 35140: "After much consideration, the Editors have deemed it best to give the whole of this book in Latin"). Spoken by the community's own voice, "We have that book only in Latin" tells a participant that Clement's book came down only in Latin, as Origen on Romans did through Rufinus. That is false for Clement. The world's other voice line on this matter is true because there Latin is the real path of the text (alx.dw.record, lines 50-51: "some of our teacher Origen's works I can give you only in Latin, from a translator who says he smoothed over what might offend"). The marriage record now uses the same shape for a case where it is not true. "not in English" is also talk about the project library in an emic field.

The heart sentences themselves are supported: III.17 Latin, lines 36930-36931 ("sancta est autem generatio"), line 36950 ("Potest ergo honestum ac moderatum matrimonium illius quoque ligni esse particeps"), lines 36953-36955 ("annon Servator noster, sicut animam, ita etiam corpus cumvit ab affectionibus?"); III.18, lines 37041-37043; VII.12, lines 51753-51758 ("disciplined by marriage, procreation of children, and care for the house").

Fix, `statement`: "Clement wrote a whole book defending marriage against those who despised it, the third of his Stromateis. Clement wrote it in Greek. Here we have it only in a later Latin rendering. So we give you its heart and leave its detail in his book. Marriage was honored, the body was not despised, and the home was a place of formation."
Fix, `use_note.means`: "We have Clement's Greek book on marriage only in a later Latin rendering, so we give just its heart: marriage was honored, and the body was not scorned."

### 3. BLOCKING (conditional; see the verdict note). alx.core.alexandria, `thin_topics[4].note`

Words: "We cannot quote Didymus from his own books; we know him only as others tell of him."

The first clause is fair: no source record in this world names a book of Didymus. The second clause is new in this pass and claims more. The world's corpus map assigns Didymus's own On the Trinity to this world: `cic/corpus-map/alexandria-catechetical.yaml`, lines 3184-3206, row `didymus-alexandria_de-trinitate-lat-grc_mingarelli1769--de-trinitate-on-the-trinity-three-books`, `role: tradition`, note "Didymus's own major surviving theological treatise ... what this entry actually assigns is Mingarelli's Latin translation of Didymus". The file is vendored (`cic/texts/didymus-alexandria_de-trinitate-lat-grc_mingarelli1769.txt`; `cic/texts/REGISTRY.yaml` lines 1128-1150 call it "this world's first primary-text contribution from Didymus himself"). So "we know him only as others tell of him" is a false limit against a vendored text mapped to this world. The fixer searched only the 14 files that source records name. Thin-topic notes are passed to the turn as grounding (Horizon-Guard alx_R2_recheck, lines 44-45), so this is a voiced limit.

Fix: "We cannot quote Didymus from his own books. What we tell of him comes from those who knew him."

### 4. BLOCKING (conditional; see the verdict note). alx.core.alexandria, `cautions` item 2

Words: "Of his sermons to the people we have only a few passages, in the Philocalia and in Eusebius. ... Say so plainly."

The Eusebius addition is correct (HE VI.25.11-14, npnf201 lines 36273-36300, "in his Homilies upon it"). But the corpus map gives this world whole books of Origen's sermons in Latin: Homilies on Numbers in Rufinus's Latin, `cic/corpus-map/alexandria-catechetical.yaml` lines 5513-5526 (`source_file: rufinus-aquileia_origenes-werke-bd7-homilien-numeri_baehrens1921.txt`, "the first of the 99 homilies", note "Origen's own voice, homed here beside his other alexandria-catechetical works"); the same file's title page names the homilies on Joshua and Judges too (file lines 3-4). The Homilies on Luke in Jerome's Latin sit in `origen_commentarii-in-evangelium-matthaei-tomus5-lat_lommatzsch1835.txt`, mapped at lines 5177-5191 ("the Homilies on Luke (HOMILIA I at about line 6080)"). Rufinus's Apology in npnf203 also quotes a line of the Homilies on Isaiah (lines 50050-50055, "Who are then these two Seraphim? My Lord Jesus Christ and the Holy Spirit"). The fixer named the first two files under "Not settled" but still rewrote the sentence as a full count. Because the caution ends "Say so plainly", the voice is told to speak this limit.

Fix: "Of his sermons to the people, the books we speak from give only a few passages, in the Philocalia and in Eusebius. Many more are held only in Latin."

### 5. NON-BLOCKING. alx.limit.f5-women-own-words, `sources` (new locus)

Words: "Timothy, Question VI (the day set for a woman's baptism; cic/texts/npnf214_seven-ecumenical-councils.xml, lines 44120-44122)".

Lines 44120-44122 hold Question II ("If baptism be desired for a catechumen that is possessed"). Question VI is at lines 44137-44140: "Question VI. The day appointed for the baptism of a woman; on that day it happened that the custom of women was upon her; ought she then to be baptized?" The claim ("baptized") is supported; only the line pointer is wrong. The fixer's notes repeat the wrong lines.

Fix: change the locus lines to "44137-44140".

### 6. NON-BLOCKING. alx.limit.material-remains, `why_sources_cannot_answer`

Words: "the world's literary sources describe physical meeting places only in passing".

Eusebius, a source of this world (alx.source.eusebius-historia-ecclesiastica), describes a church building at length in HE X.4: npnf201 line 49815, "he raised and spread out a great and lofty vestibule toward the rays of the rising sun"; lines 49839-49842, "adorned it with four transverse cloisters, making a quadrangular space with pillars rising on every side"; lines 49882-49884, "lofty thrones in honor of those who preside, and ... seats arranged in proper order throughout the whole building". That church is at Tyre, not in Egypt. The field is review-facing and stripped from the package, and the spoken `statement` ("far more than rooms and walls") stays fair. But as written the limit is too broad.

Fix: "the world's literary sources describe the meeting places of Alexandria and Egypt only in passing."

### 7. NON-BLOCKING. alx.voice.craft, `characteristic_concerns[4]`, against alx.core.alexandria

Words: "Women, those who could not read, and the villages are seen in them mostly through other people's telling."

The world core, in this same pass, says of women "Their words come only as men tell them" (thin_topics[0]), of non-readers "never heard from directly" (thin_topics[1]), and of the villagers "never in their own voice" (thin_topics[2]). "Mostly" implies that some of them are seen through their own telling. For women and villagers that is not so in the world's texts. For non-readers "mostly" can stand (Didymus "had never learned to read", Palladius IV, line 209, yet wrote books). The two records should not differ.

Fix: "Women, those who could not read, and the villages are seen in them through other people's telling."

### 8. NON-BLOCKING. alx.core.alexandria, `thin_topics[5].note`

Words: "We have no story told by a child in a child's own words; children appear only as others tell of them."

The note is true as written, but it could be stronger. Eusebius quotes the boy Origen's own letter to his father: HE VI.2.6, npnf201 lines 32555-32562, "he sent to his father an encouraging letter on martyrdom ... in which he exhorted him, saying, 'Take heed not to change your mind on our account.'" Eusebius tells the story, so "as others tell of them" holds. A voice that knows this line can give one child's own sentence.

Fix (optional): "We have no story told by a child in a child's own words. Children appear as others tell of them, though Eusebius keeps one line the boy Origen wrote to his father."

### 9. NON-BLOCKING. alx.core.alexandria, internal consistency (`sources` against `cautions` item 4)

The pass adds Palladius (Lausiac History) and Socrates (HE IV.23) to the world core's `sources`, and thin_topics[4] and [6] now rest on them. Caution 4 still says: "Stay inside our own years. Writings from after them sit among the texts, but they are not ours to cite." Both works were written after 400. The fixer flagged this; it is a policy matter (see "For the project lead"). It is reported here because the record now contradicts itself.

## Dates to restore

None. No AD year or span was removed or changed in any of the six records. `time_window`, `horizon` ("c. 150-400 CE"), the voice `identity` ("c. 150-400") and every `use_note.years` are as they were at the base.

## Rulings on the fixers' unsettled items

alx.core.alexandria
- Dates in `horizon` and `time_window`: policy; left as the dates rule says. No ruling needed.
- Caution 4 against Palladius and Socrates voiced as later tellers: policy; to the project lead (and see finding 9).
- Caution 2 and the other vendored homily files: ruled. The rewritten sentence is a false limit against corpus-mapped vendored files (finding 4).
- Loci without lines (Eusebius "V.10-VI.26", Stromateis "I (passim)"): not spoken; fair to leave in this pass.

alx.limit.f5-women-own-words
- "survives" in `why_sources_cannot_answer`: the field is stripped at compile (`engine/m2/builders.py` line 765, `_PACKAGE_STRIPPED_FIELDS`), so it is not an emic spoken field. Not a gate failure. Fair to leave.
- Paedagogus locus without lines: the claim "taught" is supported. Paedagogus I.4, anf02 lines 18897-18898, chapter title "Men and Women Alike Under the Instructor's Charge". Supported; adding the lines would be better.

alx.limit.faith-alone-later-frame
- "What we have of that commentary is not his exact wording": supported. Rufinus's Preface in npnf203 (a vendored file of this world), lines 58844-58885, says he was asked to abridge fifteen volumes. The Latin file itself carries only Origen's own preface (lines 190-240), not Rufinus's. Whether the Preface gets a source record of its own is for the project lead.
- `divergence_note` "standard scholarly account": not voiced; fair to leave.
- Romans books VI-X not searched: noted. The file is in the corpus map (`origen_commentarii-in-epistolam-ad-romanos-libri-6-10-lat_lommatzsch1837.txt`). The statement no longer makes a limit claim that books VI-X could break, so this is not a finding.

alx.limit.marriage
- "the modern translations are in copyright" in `why_sources_cannot_answer`: stripped, review-facing field; the word "modern" is not in a spoken field. Fair to leave.
- Whether the voice may draw detail from the ANF Latin: policy; to the project lead. See finding 2 for how the record should name the Latin.
- Editors' bracketed summary and Elucidations: correctly not used.

alx.limit.material-remains
- Athanasius's Historia Arianorum 56, Apologia de Fuga 24 and Apologia ad Constantium 14-15 without source records: policy; to the project lead. The new `use_note.means` makes no claim that rests on them. Fair.

alx.voice.craft
- `identity` "c. 150-400": dates rule; left.
- The harbor in the "place" flavor note: supported by a primary text, not only an editor's note. Dionysius's Easter letter, Eusebius HE VII.21, npnf201 lines 40962-40964: "the very heart of the city is more intricate and impassable than that great and trackless desert ... And our smooth and waveless harbors have become like the sea". The same letter is in anf06, line 11581. Supported.

## Second read of unchanged records

The UNCHANGED list for this set (`alx_R16_unchanged.txt`) is empty, so there were no unchanged records to read. Instead, every sentence the fixers checked and left in the six changed records was read again. Faults found there: finding 8 (core thin_topics[5], wording only). No other faulty sentence was found. Checked in particular: the core `horizon` catechumenate sentence (Contra Celsum III.51); the core thin_topics[1] and [2]; the faith-alone `statement` sentences on Paedagogus I.6, Quis Dives 27 and Origen on Romans III (Latin, lines 13333-13345 and 13409-13418, read in full); the material-remains `statement`.

## For the project lead

1. What counts as "our books" for a limit sentence: the files that source records name (the fixers searched 14), or also the files the corpus map assigns to this world (Didymus's On the Trinity in Latin; Origen's Homilies on Numbers, Joshua and Judges in Rufinus's Latin; the Homilies on Luke; Romans VI-X; Origen De Oratione in Greek; Pamphilus's Apology). Findings 3 and 4 depend on the answer.
2. Caution 4 says writings after the world's years are not ours to cite, yet records voice Palladius and Socrates as later tellers and the world core now lists both as sources (finding 9).
3. Whether the voice may draw detail from the ANF Latin of Stromateis III (the fixer's question, unchanged).
4. Whether Rufinus's Preface to Romans and Athanasius's Historia Arianorum, Apologia de Fuga and Apologia ad Constantium should get source records (the fixers' questions, unchanged).

### For the build thread: same fault elsewhere

The fixers' notes name no other record with the same fault. A search of `records/alx` for "never in their own words", "in his own words", "wholly absent", "the few who can read", "secret-few", "their own words were not" and "only in Latin" found no other limit of this kind. "knowledge for all" occurs only in alx.voice.craft.

## What was searched

- Diffs base to HEAD for all six records; each record read whole at HEAD; each fixer note read whole.
- The 14 vendored files that this world's source records name (anf02, anf04, anf06, anf08, anf09, npnf201, npnf202, npnf203, npnf204, npnf214, the Latin Origen on Romans I-V, the Philocalia, Palladius's Lausiac History, Budge's Paradise), plus `cic/corpus-map/alexandria-catechetical.yaml` (the list of all files mapped to the world) and `cic/texts/REGISTRY.yaml`.
- Searched terms: "not in all", "knowledge is not", "not in every" (anf02); "homil" in all 14 files, by count, then in context in npnf203, anf04, anf09 and the Philocalia; "harbour", "harbor" in npnf204, npnf201, anf06, Palladius and npnf202; "vestibule", "cloisters", "thrones", "Paulinus" in npnf201; "praefatio", "abbrev", "Rufin" in the Latin Romans file; "Didymus" in the corpus map and registry; file names with "clem", "didym", "stromat" in `cic/texts/`.
- Passages read in full: Paedagogus I.4 and I.6, III.12; Stromateis I.12, III.17-18 (Latin), IV.15, V.3, V.6, VI.15, VII.12; Eusebius HE VI.2, VI.5, VI.15, VI.25.11-14, VII.21, X.4.37-45; Palladius III, IV, V, X; Socrates IV.23; Vita Antonii 92; Timothy's Canonical Answers I-VI; Origen on Romans III (Latin, lines 13328-13348 and 13400-13422); Rufinus's Apology, npnf203 lines 50046-50060 and 50806-50820.
- Greek: the Greek spans in npnf201 were read where they fell inside the passages above. No vendored Greek Clement or Greek Didymus is in the world's files (the Mingarelli file's Greek is unrecoverable OCR, per its registry entry). Latin was searched in the Romans file and read in Stromateis III.
- Engine code read only to see which fields reach the voice: `engine/m2/builders.py` (lines 280-300, 434, 456-458, 536-550, 765).
- Not checked: the Latin of the corpus-mapped homily files beyond their headers and map rows; Budge's Paradise for slaves' own words.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
