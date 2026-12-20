# ijc.dw.room-for-hesitation: full read, 2026-12-20

Sentences read: 20 | supported+fair: 15 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 5 | held: 0

## Changes
1. `text`. OLD: "There was room for hesitation, at the highest level, about the deepest things." NEW: "There was room for hesitation, at the highest level, about the faith itself." Class: stretch (ranking "deepest").
2. `text`. OLD: "A private believer's quiet doubt is something none of us wrote down. Our doubters are bishops with pens." NEW: "A private believer's quiet doubt we seldom hear. The doubters we hear are mostly bishops with pens." Class: false limit. Passage: Augustine, Confessions VI.4.6, cic/texts/npnf101_augustine-confessions-letters.xml, lines 9077-9078: "For all this time I restrained my heart from assenting to anything, fearing to fall headlong"; VII.19.25, lines 11390-11392: "But I thought differently, thinking only of my Lord Christ as of a man of excellent wisdom". Augustine wrote down his own doubt from before his baptism. Source entry added (augustine-confessions, kind vendored).
3. `text`. OLD: "But refusing the enforced confession could cost a man his position, under any of this era's governments." NEW: "But refusing the enforced confession could cost a man his position, under Constantine and under Constantius alike." Class: stretch (universal over every government, including Julian's, which recalled exiles). Passages: Socrates I.8, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 2963-2966: "an edict of the emperor sent Arius himself into exile, together with Eusebius and Theognis"; Socrates II.36-37, lines 8425-8463: the bishops who withstood the demand at Milan, and "The emperor on being apprised of what had taken place, sent these three bishops into exile". Locus of the socrates-he entry made exact.
4. `tensions[1]`. OLD: "ordinary believers' private doubt is unrecorded - the record's doubters all hold office". NEW: "ordinary believers' private doubt is seldom heard - the doubters we hear mostly held office". Same finding as change 2, plus record-talk.
5. `use_note.not_for[0]`. OLD: "a claim that anyone wrote down ordinary believers' private doubt". NEW: "a claim that we often hear ordinary believers' private doubt". The old guard forced a false statement (same passage as change 2).
6. `use_note.status` reviewed to provisional. Body cut (below).

## Checked and left as it is
- Eusebius signed, wrote home, explained the defining word; Socrates gives the motive "impugn his motives" (quoted span matches): Socrates I.8, npnf202 lines 2972-2978 ("who had held aloof for a short time, after mature consideration ... that no one might impugn his motives on account of his previous hesitation"); the letter's explanation, lines 3093-3110. "He explained, carefully, why he had hesitated" also stands under Open Gaps entry 37.
- "For decades afterward, serious men confessed differently about the Son and argued their case from scripture": Hilary, De Synodis (the creeds of the councils after Nicaea, set out and argued).
- The closing sentences on the price of doubt depending on who held power: fair synthesis of the exiles above.
- positions and tensions[0]: fair.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Eusebius's letter is preserved in Socrates I.8. The office-holder scope
limit (ijc.contested.office-holder-scope) applies and is audible in the
text.
```

## Not settled
- Dates: "For decades afterward" (span) left as it is.
- The Hilary locus reads only "De Synodis"; the record is marked citation_specificity A and I did not fix exact lines for the "for decades afterward" sentence, which I did not change.

## Round 1 review fixes

Review: ijc_full_read_review_round1_part2_2026-12-20.md (part 11 names the same entry under "same fault elsewhere").

- Finding 1 (blocking), applied as worded. Field `sources`. Removed the whole new entry: `source_id: ijc.source.augustine-confessions`, locus "VI.4.6 (npnf101 lines 9077-9078) and VII.19.25 (npnf101 lines 11390-11392), Augustine's own early doubt in his own words", license public-domain. Why: `records/ijc/source/ijc.source.augustine-confessions.md` line 17 reads "Confessions, Book 9 ch. 7 and Book 8 ONLY". Book VI and Book VII lie outside it. Kept, under rule (a): text "A private believer's quiet doubt we seldom hear. The doubters we hear are mostly bishops with pens."; tensions[1]; not_for[0]. The old limit ("none of us wrote down") is contradicted by Augustine's own lines, so the softened limit stays. Book 8 offers no in-scope ground for a doubt of belief, so no entry replaces it.
- Ruling, Hilary locus "De Synodis" not line-exact: non-blocking, no concrete fix; left as it is.
- Dates: none to restore. "For decades afterward" stays (for the project lead).

### Possible widening for the project lead
- cic/texts/npnf101_augustine-confessions-letters.xml, line 9077 (Confessions VI.4.6): "all this time I restrained my heart from assenting to anything,". Augustine's own withheld assent.
- Same file, lines 11390-11392 (VII.19.25): "But I thought differently, thinking only of my Lord Christ as of a man of excellent wisdom". Augustine's own early wrong belief about Christ.
