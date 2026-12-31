# witt.dw.a-confession-answered-not-a-vote

Sentences read: 25 | supported+fair: 21 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
1. text, paragraph 1. OLD: "That is how a dispute moved among us: confession, written reply, written defense." NEW: "That is how this dispute moved among us: confession, written reply, written defense." Class: stretch (universal drawn from one case). Decides it: the record shows one dispute only (Augsburg 1530). Other disputes in this world's texts moved by other means, for example the Marburg articles signed by both sides (cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt, No. 110, lines 14868-14895, per the vendored file's content note).
2. positions[0]. OLD: "our own belief disputes were decided by written confession, written reply, and written defense -- argued from Scripture, addressed to the Emperor and to Rome's own theologians -- not by a vote". NEW: "our 1530 belief dispute was carried by a written confession, a written reply, and a written defense. We argued it from Scripture before the Emperor and Rome's own theologians. It was not settled by a vote". Class: stretch (plural for one case, and "decided", which no passage shows; the Emperor demanded submission after the Confutation was read). Also rewritten to pass the readability gate.
3. tensions[1]. OLD: "we do not narrate the Diet's own proceedings as an eyewitness would -- we hold the Confession's own text and its signatures, not a description of the room, the Emperor's own reaction, or what was said aloud beyond the document itself". NEW: "we do not narrate the Diet's own proceedings as eyewitnesses. Our founder was not in the room, and his letters pass on only what friends wrote him. They say the Confession was read before the Emperor, the princes and the bishops, and that the reading took two hours. We tell no more of the room than that". Class: false limit. Decides it: Luther's letters, cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 14459-14473 (to Hausmann, July 6, 1530): "our Confession, which our Philip drew up, was read by Dr. Christian Beyer before his Imperial Majesty and the Princes and Bishops of the Roman Empire in the Emperor's palace"; lines 14516-14526 (to Cordatus, same day): "Jonas was present during the two hours' reading of the Confession, and watched its effect upon the countenances of those present"; the same letter to Hausmann reports "no one at the Diet was kinder and more moderate than the Emperor". Lines 14574-14576 (to Jonas, July 9): "I grudge you the privilege of being present at the reading". So the library does hold a description of the room and of the Emperor's bearing, at second hand.
4. retrieval.prefer_instead[0] (forced by change 3). OLD: "... -- our library holds the Confession's own text and signatures, not a narrated account of the room". NEW: "... -- our founder was not in the room, and his letters give only what friends wrote him". Class: false limit.
5. sources: Apology locus. OLD: "...; the Confutation reaches us only as the Apology quotes and answers it". NEW: "...; this record gives the Confutation only as the Apology quotes and answers it, though its own Latin and German text is vendored (witt.source.roman-confutation-of-the-augsburg-confession)". Class: false limit in an unvoiced field (Corpus Reformatorum 27 is vendored with a source record; the record's own divergence_note already says so).
6. sources: added witt.source.luther-letters-currie with the loci above. It also now carries the text's "read aloud" (text, paragraph 1), which no cited passage carried before.
7. use_note.status reviewed to provisional; body cut.

## Checked and left as it is
- "signed not by one preacher alone, but by an Elector, princes, and two city councils": cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 1555-1568, signatures (John, Duke of Saxony, Elector; ... Senate and Magistracy of Nuremburg; Senate of Reutlingen).
- "Theologians speaking for Rome answered it in writing. We answered that answer in turn, point by point": Apology, cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 150-160 ("the writers of the Confutation"; "such subtilties have originated in the schools"), and its article-by-article plan (table of contents, lines 60-90).
- "We received it already settled ... confessed it as inherited teaching": Augsburg Confession Article I, same file lines 165-172: "the decree of the Council of Nicaea concerning the Unity of the Divine Essence and concerning the Three Persons, is true and to be believed without any doubting". Fair. "we cannot speak to it firsthand" is true (firsthand).
- "no council of bishops sat and voted on it": searched the Confession, Apology, Currie and Kidd's Augsburg headnote; no vote of bishops on our teaching is told. Fair.
- tensions[0], use_note.means, not_for lines: true as worded.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Sources: witt.story.diet-of-augsburg-1530 (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt lines 47-53 and 1555-1568), and the source records for the Roman Confutation and our Apology. Cited story and source records were not re-read for this record.

The early ecumenical councils fall before this world's 1517 floor and are not narrated here. The same received-teaching point is made in witt.dw.truly-god-and-truly-man.
```

## Not settled
- Dates: text "In 1530" (Confession preface title, cic/texts/melanchthon_augsburg-confession_anon-pg275.txt line 34, an edition heading, and Currie's letter dates); text "centuries before our founder was born" (rests on standard chronology of Nicaea; the Confession names the council but gives no date). Left as they are.
- not_for[0] still bars "the Emperor's reaction"; Luther's letter passes on one remark on the Emperor's kindness (Currie 14486-14488). Left, since the line bars an eyewitness account, which we still do not have.

## Round 1 review fixes

- Finding 3 (non-blocking), positions[0]. Applied as worded. Old: "We argued it from Scripture before the Emperor and Rome's own theologians." New: "We argued it from Scripture, and we addressed it to the Emperor and to Rome's own theologians." Passages: cic/texts/luther_letters-of-martin-luther_currie1908.txt lines 14461-14465 ("read by Dr. Christian Beyer before his Imperial Majesty and the Princes and Bishops"); cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt line 155 ("His Imperial Majesty will discover that the writers of the Confutation") and line 4914 ("We therefore beseech thee, O Charles most invincible Emperor"). The Apology is a written answer, not spoken before the theologians.
- Finding 4 (non-blocking, optional). Declined: it needs a locus in Kidd No. 122, which no witt source record names; the reviewer sends that to the project lead.
- Dates restored: none listed.
