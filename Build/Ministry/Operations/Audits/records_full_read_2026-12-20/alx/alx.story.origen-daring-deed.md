# alx.story.origen-daring-deed

Sentences read: 42 | supported+fair: 32 | stretch: 3 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 6 | changed: 10 | held: 6

## Changes
1. `text`. OLD: "At the same time, he used Origen's ordination by the bishops of Caesarea and Jerusalem as fresh grounds for attack." NEW: "He also accused the bishops of Caesarea and Jerusalem, who had made Origen a presbyter." Class: stretch (Eusebius says Demetrius accused the ordaining bishops with Origen, not that he made the ordination a new charge; "at the same time" is not his order). Passage: Eusebius HE VI.8.4-5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 33215-33233: "the bishops of Cesarea and Jerusalem ... ordained him a presbyter ... But Demetrius, having nothing else that he could say against him, save this deed of his boyhood, accused him bitterly, and dared to include with him in these accusations those who had raised him to the presbyterate."
2. `telling`. OLD: "He also attacked Origen's ordination by the bishops of Caesarea and Jerusalem." NEW: same sentence as change 1. Same class and passage.
3. `text` and `telling`. OLD: "Origen himself later judged the verse differently. He wrote against reading it so literally." NEW: removed (held). Class: rests on the NPNF editor's note (lines 33187-33189: "That he afterward repented his youthful act ... is clear from what he says in his Comment. in Matt. XV. 1") and on a Greek text with no source record. See Held claims.
4. `telling`. OLD: "Eusebius says Origen wanted no one to accuse him of wrong, so he took a hard verse from Matthew in the most literal sense." NEW: "Eusebius says Origen took a hard verse from Matthew in the most literal sense. He meant to keep the Savior's word, and also to give unbelievers no cause for scandal." Class: stretch (made avoiding scandal the sole cause; Eusebius gives two aims). Passage: VI.8.1, lines 33196-33201: "in too literal and extreme a sense. And in order to fulfill the Saviour's word, and at the same time to take away from the unbelievers all opportunity for scandal".
5. `absent_detail`. OLD: "Eusebius alone reports this. No account from Origen himself describes the act; only his later Commentary on Matthew argues against reading the same verse literally. Whether the act happened as told, or at all, we cannot settle. What changed Demetrius's mind, and when, Eusebius does not say beyond the passing of years and Origen's growing fame." NEW: "Eusebius alone tells of this. No account from Origen himself tells of the act. Whether it happened as told, or at all, we cannot settle. Eusebius says only this of the bishop's change of mind. He saw Origen do well, and he gave way to human weakness." Classes: the Commentary clause held (change 3); "does not say ... beyond the passing of years" CONTRADICTED (Eusebius says "soon afterward" and names "human weakness" as well as Origen's success). Passage: VI.8.4, lines 33215-33219: "But soon afterward, seeing that he was prospering, and becoming great and distinguished among all men, the same Demetrius, overcome by human weakness, wrote of his deed as most foolish". Rewritten in short sentences to pass the readability gate.
6. `modern_contrast`. OLD: "...as evidence of a young man's dangerous self-harm - and Eusebius himself already held both readings at once, calling the act "immature" in the same breath he called it faithful. This world's own record does not resolve that tension into one verdict: it keeps the admiration and the discomfort together, and it states plainly, on the strength of Origen's own later writing, that he came to judge the verse differently himself." NEW: "...as a sign of a young man's dangerous self-harm. Eusebius himself held both readings at once. He called the act "immature" in the same breath he called it faithful. We do not settle that into one verdict. We keep the praise and the unease together." Class: held clause (change 3); record-talk removed; readability.
7. `use_note.not_for`. OLD line: "claiming Origen never revised his view of the verse". NEW: line removed. Class: the guard forced the held claim.
8. `reading_card.open`. OLD: "Origen later argued against the literal reading. Whether, or how, it happened is disputed." NEW: "Whether, or how, it happened is disputed." Held clause.
9. `reading_card.reads_differently_today`. OLD: "...Eusebius already held both readings, and Origen later judged the verse differently." NEW: "...Eusebius already held both readings." Held clause.
10. `sources[0].locus` extended with exact lines for changes 1, 4 and 5. `use_note.status` reviewed to provisional. The record had no body.

## Checked and left as it is
- "at this time while Origen was conducting catechetical instruction at Alexandria"; immature yet "the highest proof of faith and continence"; the verse quotation; men and women together; tried to keep it secret and could not; Demetrius first admired it and urged him to keep teaching; later wrote of it as most foolish to bishops throughout the world: VI.8.1-4, lines 33135-33219. Quotation "have made themselves eunuchs for the kingdom of heaven's sake" matches lines 33196-33198 (with the record's ASCII apostrophe).
- "day and night": VI.8.6-7, lines 33235-33240.
- "Eusebius alone tells of this": searched all alx source-record files (npnf203 incl. De viris 54, npnf202, palladius Clarke and Budge, npnf204, npnf214, anf04, anf06) for the act; only Eusebius tells it. "No account from Origen himself tells of the act": no vendored Origen text with a source record describes it.
- `reading_card.historians_conclude`: given as scholars' and McGiffert's view, with "unimpeachable testimony" matching line 33149.

## Held claims
- "Origen himself later judged the verse differently. He wrote against reading it so literally." (text, telling), and the same claim in absent_detail, modern_contrast, use_note.not_for, reading_card.open and reading_card.reads_differently_today. Searched for Origen on Matt 19:12 in every alx source-record file: anf09 (Matthew Commentary books X-XIV in English; the only "eunuchs" hit is the Diatessaron, line 6009), anf04 (De principiis, Contra Celsum portion), origen_philocalia_lewis1911.txt, the Lommatzsch Romans files: nothing. The passage is in cic/texts/origen_commentarii-in-evangelium-matthaei-tomus3-grc-lat_lommatzsch1834.txt (Commentary on Matthew XV, around lines 19500-19910), which has no source record in alx. Needed: a source record for that file, or another vendored text with a source record.

## Confidence
None.

## Not settled: dates
- `use_note.years` 203-231 left; rests on the standard chronology.

## Removed body (verbatim)
No body text.

## Not settled
- Possible new source record: cic/texts/origen_commentarii-in-evangelium-matthaei-tomus3-grc-lat_lommatzsch1834.txt (Commentary on Matthew XV.1, Greek and Latin). With it, the held claim could return.
- `narrative_tier_justification` (unvoiced) says "from Alexandrian church memory"; Eusebius does not say that. Left.

## Round 1 review fixes

Review file: alx_full_read_review_round1_part10_2026-12-20.md.

- Finding 5 (applied as worded). Field `telling`. Moved the sentence "He meant to keep the Savior's word, and also to give unbelievers no cause for scandal." from before "It speaks of those who ..." to after the quoted verse, so "It" again follows "a hard verse from Matthew". Passage: Eusebius HE VI.8.1, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 33196-33200: "in order to fulfill the Saviour's word, and at the same time to take away from the unbelievers all opportunity for scandal". Word count unchanged (173).
- Finding 6 (applied in other words). Field `text`. Old: "He taught men and women together, day and night, and wanted no one to accuse him of wrongdoing because of it." New: "He taught men and women together, day and night. He wanted to keep the Savior's word, and to give unbelievers no cause for scandal." Same passage, lines 33196-33201 ("for, although young, he met for the study of divine things with women as well as men"). The reviewer's "since he taught men and women together" would repeat the sentence just before it, so I kept that sentence and gave the two aims in a second one.
- Finding 7 (applied as worded). Field `reading_card.sources.open`. Old: "alx.story.origen-daring-deed, absent_detail; McGiffert's note, npnf201 lines 33180-33190". New: "alx.story.origen-daring-deed, absent_detail". The note (lines 33186-33189) is on Origen's later repentance, which the card no longer uses.
- Ruling 10 (applied as worded). Field `narrative_tier_justification`. Old: "written decades after the event from Alexandrian church memory, not a first-person account." New: "written decades after the event; Eusebius does not say here where he learned it. Not a first-person account." Checked: Eusebius VI.8 (npnf201 lines 33135-33240) names no informant; the hits for "report", "learn" and "say" there are McGiffert's endnote or Demetrius learning of the deed (line ~33211).
- Ruling 9: for the lead. No change.
