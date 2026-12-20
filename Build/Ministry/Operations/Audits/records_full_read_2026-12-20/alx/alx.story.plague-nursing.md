# alx.story.plague-nursing

Sentences read: 33 | supported+fair: 28 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 0

Quote-accuracy fault also fixed: 1 (a quoted span that did not match the vendored file).

## Changes
1. `modern_contrast`. OLD: "This world's own record frames the nursing as witness, not philanthropy: the letter's own language ('died with them most joyfully') roots the act in resurrection hope and the imitation of Christ's self-giving death, not a charitable program pursued for its own sake (see alx.dw.suffering)." NEW: "Dionysius tells the nursing as witness, not philanthropy. He says they served the sick in Christ, and died with them most joyfully. Such a death, he says, seemed to lack nothing of martyrdom. It was not a charitable program pursued for its own sake." Class: stretch (added purpose: the letter does not speak of resurrection hope or of imitating Christ's death). Passage: Dionysius's letter in Eusebius HE VII.22.7-8, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41084-41110: "visited the sick fearlessly, and ministered to them continually, serving them in Christ. And they died with them most joyfully ... this form of death, through the great piety and strong faith it exhibited, seemed to lack nothing of martyrdom." The first sentence ("A modern reader ...") kept.
2. `reading_card.reads_differently_today`. OLD: "The letter roots the nursing in resurrection hope and in sharing Christ's self-giving death." NEW: "The letter calls it serving the sick in Christ, and a death that lacked nothing of martyrdom." Same class and passage.
3. `reading_card.contributes`. OLD: "a death 'lacking nothing of martyrdom'." NEW: "a death that seemed 'to lack nothing of martyrdom'." Class: quoted span did not match the vendored file ("lacking" for "to lack"); line 41110.
4. `absent_detail`. OLD: "Dionysius names no individuals among the dead; how many died, and the disease's identity, are not recoverable." NEW: "Dionysius names no one among the dead. He gives no count of the dead, and he does not name the disease." Class: limit restated as what Dionysius says rather than as a claim about what can be known (the old wording leaned on outside knowledge; Dionysius's earlier letter, VII.21.9-10, lines 41004-41016, gives a census comparison of the city's loss, so "how many died ... not recoverable" was too broad). Searched VII.21-22 and the anf06 Dionysius fragments for names, counts and a named disease: none.
5. `sources[1].locus` ("the plague letter") given the exact lines for the changed sentences. `use_note.status` reviewed to provisional.
6. Body emptied (below).

## Checked and left as it is
- "every house had its dead": VII.22.3, lines 41047-41049 (Exodus applied by Dionysius).
- Written at the approach of the feast to the brethren: VII.22.1, lines 41026-41028. "while the plague still raged": VII.22.2 ("wailings resound daily through the city because of the multitude of the dead and dying").
- Most of the brethren visited the sick fearlessly, ministered continually, served them in Christ; many died having drawn the sickness to themselves, "most joyfully": VII.22.7, lines 41084-41096. "had not run" is fair against the heathen's flight in §10.
- Bodies taken "in their open hands": VII.22.9, lines 41111-41117. "buried its dead with open hands" is fair synthesis of carrying and laying out the dead.
- The heathen deserted those beginning to be sick and fled from their dearest friends: VII.22.10, lines 41120-41126.
- `reading_card.historians_conclude` and `open`: given as the editor's dating (lines 41028-41037).

## Held claims
None.

## Confidence
None.

## Not settled: dates
- `text` and `telling`: "By about the Easter of 263"; `reading_card.open` "before Easter 263"; `use_note.years` 262-263. The year rests on McGiffert's note (lines 41028-41030); Eusebius says only "at the approach of the feast".

## Removed body (verbatim)
```
Every element in the text is in the letter (the fearless visiting, the
joyful dying, the pagan contrast, the festival occasion); nothing is
invented. Companion quote: alx.quote.dionysius-plague.
```

## Not settled
- `absent_detail` keeps "which a telling should not sharpen further", an instruction-like phrase in a spoken field; left because it is true and gates pass.
- `sources[1]` (alx.source.dionysius-extant-fragments) locus now points to Eusebius's text for the plague letter; the source record's own edition was not reread.

## Round 1 review fixes

Review file: alx_full_read_review_round1_part10_2026-12-20.md.

- Finding 8 (applied as worded, then trimmed for the card ceiling). Field `reading_card.open`. Old: "McGiffert dates it before Easter 263. Names, numbers and the disease are unknown." New: "Dionysius names no one, gives no count of the dead, and does not name the disease." Passage: Eusebius HE VII.21.9, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41004-41010 ("why this great city no longer contains as many inhabitants ... as it formerly contained"), which shows the loss was not wholly unknown; VII.22.7-10 (lines 41084-41127) names no one and no disease. With the new wording the card ran 125 words (ceiling 120). I dropped "McGiffert dates it before Easter 263." from `open`, since `historians_conclude` already says "The editor dates it just before Easter of 263"; no claim is lost. `reading_card.sources.open` changed from "McGiffert's note to HE VII.22.1, npnf201 lines 41020-41030; alx.story.plague-nursing, absent_detail" to "alx.story.plague-nursing, absent_detail" to match. Card now passes the reading-card check.
- Finding 9 (applied as worded). `sources[1]` (alx.source.dionysius-extant-fragments) locus. Old: "the plague letter; serving the sick in Christ, and a death that seemed to lack nothing of martyrdom (Eusebius VII.22.7-8, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41084-41110)". New: "the plague letter; tending the sick for their healing in Christ, and a death that came in nothing beneath martyrdom (cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 11484-11521)". Passage: anf06 line 11489: "and treated them for their healing in Christ"; line 11521: "appeared to come in nothing beneath martyrdom itself." The npnf201 lines 41084-41110 now sit under `sources[0]` ("VII.22.7-8 for serving the sick in Christ and a death that seemed to lack nothing of martyrdom").
- Finding 9, second part (applied as worded). `sources[0]` locus. Old: "reaching ''buried its dead with open hands'' at line ~41112 (§9)". New: "reaching the bodies of the saints taken up in open hands at lines 41111-41112 (§9)". Passage: npnf201 lines 41111-41112: "And they took the bodies of the saints in their open hands and in their bosoms". The quotation marks are gone.
- Ruling 11 (applied as worded). Field `absent_detail`. Old: "His letter contrasts the community's conduct with 'the heathen' - a bishop's rhetorical frame written for his own churches, which a telling should not sharpen further." New: "His letter contrasts the community's conduct with 'the heathen'. That contrast is a bishop's frame, written for his own churches." Passage: npnf201 line 41119-41120: "But with the heathen everything was quite otherwise." The instruction stays in `use_note.not_for`.

## Round 2 and round 3 recheck fixes

Applied by the build thread, 2026-12-20.

- Round 2 part 10, non-blocking: `sources[0].locus` line numbers for the open-hands passage corrected to npnf201 lines 41112-41113.
