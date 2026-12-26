# alx.story.arsinoite-conference

Sentences read: 38 | supported+fair: 35 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 3 | held: 0

Other: one quoted span did not match the vendored text character for character (counted under changed, not in the classes above).

## Changes
1. `text`. OLD: "He wrote afterward that he loved Nepos - his faith, his hard work in the Scriptures, his psalms - 'but the truth should be loved and honored most of all.'" NEW: "He wrote afterward that he loved Nepos for his faith, his hard work in the Scriptures and his psalms. Even so, he wrote, 'the truth should be loved and honored most of all.'" Class: quoted span not verbatim (the file has a capital "But"; the quote now starts after it). Passage: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41316-41318, HE VII.24.4: "with which many of the brethren are still delighted; and I hold him in the more reverence because he has gone to rest before us. But the truth should be loved and honored most of all." The dashes also go.
2. `absent_detail`. OLD: "Nepos's book itself is lost - it is known only through the man who refuted it, and a telling should say so." NEW: "Nepos's book itself we know only through the man who refuted it, and a telling should say so." Class: rests on editor ("This work of Nepos has entirely perished" is McGiffert's footnote at HE VII.24.2, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41296-41299, not Eusebius or Dionysius). The kept limit was tested: I searched every vendored file named by an alx source record for "Nepos". Hits: npnf201 (HE VII.24 and editor notes only), anf06 (Dionysius's own fragments and their editor notes, lines 7815-7990), npnf203 line 40866 (Jerome on Dionysius's books "Against Nepos"), and unrelated Nepos hits in anf02 line 30402 and anf04 line 18467 (Cornelius or Julius Nepos). No text of Nepos's book appears anywhere; every report of it comes through Dionysius.
3. `reading_card.whose_view`. OLD: "Only Dionysius's side survives; Nepos's book is lost." NEW: "We hear only Dionysius's side; Nepos's book we know only through him." Class: rests on editor (same footnote), and "survives" is a record-talk word. Same search as item 2.
4. `use_note.status`: reviewed to provisional (spoken fields changed).

## Checked and left as it is
- Nepos taught a thousand-year kingdom "of bodily luxury upon this earth" in "a more Jewish manner"; his book was titled Refutation of Allegorists; he had died ("gone to rest before us"): cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41290-41318, HE VII.24.1-4. "plainly read" and "plenty" are fair renderings.
- "his book ruled whole congregations": fair, from HE VII.24.6 "this doctrine has prevailed for a long time, so that schisms and apostasies of entire churches have resulted" and VII.24.4 "they rely confidently" on the book (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41310-41348).
- Calling together presbyters and teachers of the villages with such brethren as wished; three days morning to evening; correcting the book: HE VII.24.6-7, lines 41348-41360.
- Rejoicing over the constancy, sincerity, docility of the brethren; changing opinions: VII.24.8, lines 41360-41372.
- Coracion "author and mover of this teaching", recanting "in the hearing of all the brethren"; some of the other brethren glad at the "spirit of conciliation and harmony": VII.24.9, lines 41372-41382.
- `telling` sentence "We know his book only from the bishop who answered it": a limit, true by the search in item 2.
- `reading_card.historians_conclude` is named as McGiffert's ("a decided victory for Dionysius", "chiliasm still prevailed in some of the outlying districts of Egypt for a number of generations"), cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41251-41259. Named as the editor's, so left.
- `reading_card.open` quote "schisms and apostasies of entire churches" matches line 41350.
- `modern_contrast`, `use_note.means`, `use_note.not_for`: fair; not_for line 3 is true by the item 2 search.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Serves three cells honestly: F1-E (how disputed belief was actually
decided - by patient open argument, here), F4-T (the end-times cell:
this world read the promises spiritually against chiliasm), F6-I (what
troubled them, handled inside the household). Companion records:
alx.quote.dionysius-nepos, alx.contested.allegory-from-within.

The sources locus (VII.24, npnf201 lines 41290-41382) covers Nepos's
identification and the Refutation of Allegorists material (41290-41320)
as well as the conference narrative itself ("three successive days,"
line 41358; Dionysius's rejoicing, line 41361; Coracion named, line
41375). The vendored HE VII.24.8-9 has Dionysius's own stated rejoicing
(§8) directed at "the constancy, sincerity, docility, and intelligence of
the brethren... as we considered in order and with moderation the
questions and the difficulties and the points of agreement" - i.e. over
the manner of the three days' arguing, which comes before Coracion's
recantation, not after. The satisfaction at the harmonious final outcome
("the spirit of conciliation and harmony which all had manifested") is
attributed in §9 to "some of the other brethren," not claimed by
Dionysius for himself. The text keeps Dionysius's own rejoicing over the
brethren's manner during the examining, placed before Coracion's
recantation, with the satisfaction at the outcome attributed to "some of
the other brethren" per the vendored text.
```

## Not settled
- Dates: `use_note.years` 248 to 265 rests on the standard chronology of Dionysius's episcopate, not on a sentence in the record; left as it is.
- `modern_contrast` says "This world's own record frames it"; "record" there is close to record-talk. Not changed, since it states no false claim and the gates pass.

## Round 1 review fixes

Review: alx_full_read_review_round1_part11_2026-12-20.md.

- Finding 5 / ruling, `modern_contrast`. Old: "This world's own record frames it as neither". New: "This world's own telling frames it as neither". Record-talk word; claim unchanged. Applied as worded.
- `use_note.years` 248 to 265: left for the project lead. Dates restored: none. Body: already empty.
