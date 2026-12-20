Sentences read: 11 | supported+fair: 7 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 3 | held: 1

# alx.contested.desert-attribution

## Changes
- `held_against[0]`. OLD: "The desert tradition is arguably a distinct formation world with its own logic (the planned second build); the prior build held the attribution open through three documents and never resolved it". NEW: "The desert tradition may be a distinct formation world with its own logic. In the Life of Antony, Antony first learns the discipline from an old hermit in the next village and from good men nearby. This world holds the attribution open and does not settle it." Class: rests on no text (build history stated as the ground). Passage now carrying it: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31277-31286, Vita Antonii 3: "there was then in the next village an old man who had lived the life of a hermit from his youth up. Antony, after he had seen this man, imitated him in piety ... if he heard of a good man anywhere, like the prudent bee, he went forth and sought him".
- `held_against[1]`. OLD: "Rubenson's literate-Antony argument cuts against the simple continuation reading from the other side". NEW: "The Life itself is uneven on Antony's learning. It says he had not learned letters, yet it also says he wrote an answer to the emperors." Class: rests on an unvendored modern work (Rubenson is named only in the source record's body, as copyrighted, consult-only). Milder form found in the vendored Life: lines 32982-32984, Vita 72: "although he had not learned letters, he was a ready-witted and sagacious man"; lines 33186-33201, Vita 81: "he consented that they should be read, and wrote an answer approving them".
- `concedes`. OLD: "Real transmission from Alexandria toward the desert (the knowing-impulse, the contemplative-ascent model, the ascetic vocabulary) is well-attested and claimed. What is NOT claimed is the desert's formation logic as Alexandria's own." NEW: "Real ties ran from Alexandria to the desert. Palladius tells of a desert monk, Ammonius, who knew by heart parts of Origen, Didymus, Pierius and Stephen. He also tells that Antony came to see Didymus the Blind in his cell. Palladius counts Didymus among those who grew perfect in the Church of Alexandria. What is NOT claimed is that the desert's way of forming people was Alexandria's own." Class: stretch (three named strands asserted as "well-attested" with no passage; record-talk). Passages: cic/texts/palladius_lausiac-history_clarke1918.txt, line 251, Lausiac History XI.4 (Ammonius): "Having learned by heart the Old and New Testaments and (passages) in the writings of the famous authors Origen, Didymus, Pierius and Stephen"; line 211, IV.1-3 (Didymus): "VERY many indeed of the men and women who reached perfection in the Church of Alexandria ... Among these was Didymus the blind author"; "Into this cell Antony entered for the third time on a visit to me." Palladius is a later teller; the field is etic.
- `sources`: Vita locus given exact lines; `alx.source.palladius-lausiac-history` added with exact loci.
- `use_note.status` reviewed to provisional. Body cut (below).

## Checked and left as it is
- `claim`: the contested claim itself.
- `use_note.means` and the three `not_for` lines: consistent with the revised fields.

## Held claims
- The three named strands of transmission ("the knowing-impulse, the contemplative-ascent model, the ascetic vocabulary"): no passage in any vendored file of this world's source records shows these three as carried from Alexandria to the desert in those terms. Searched the Lausiac History, the Life of Antony (Greek and Syriac files), Palladius's Paradise and Eusebius HE. Would need a passage naming them, or a scholar's judgment carried in a vendored file.
- The modern scholar's name and argument (Rubenson): searched all vendored files listed by records/alx/source/*.md; no hit. Replaced by the milder vendored form above.

## Confidence
None.

## Removed body (verbatim)
```
CROSS-BUILD record: the open question belongs jointly to this world and
the Desert build (spec stage 7's second world), and is resolvable only
there - by discovery, not by this world's assertion. Until then no
Alexandrian gravity, story, or claim rests constitutively on desert
evidence; the Vita and Lausiac History carry the flag on their source
records.
```

## Not settled
- Dates: `use_note.years` 270-362 rests on the standard chronology (Antony's withdrawal, the Life's writing), not on an ancient text read here. Left as it is.

## Round 1 review fixes
- Finding 5 (non-blocking), applied in other words. `held_against[0]` OLD: "and from good men nearby." NEW: "and from other good men he went out to find." The source locus phrase "and from good men nearby" became "and from good men he went forth to seek". Passage: npnf204 lines 31280-31283, Vita 3: "there was then in the next village an old man who had lived the life of a hermit from his youth up ... then if he heard of a good man anywhere, like the prudent bee, he went forth and sought him".
- Finding 6 (non-blocking), applied as worded. `held_against[1]` OLD: "The Life itself is uneven on Antony's learning. It says he had not learned letters, yet it also says he wrote an answer to the emperors." NEW: "The Life says Antony had not learned letters. It also says he wrote an answer to the emperors. It does not say how he wrote it." Passages: npnf204 lines 32982-32984, Vita 72: "although he had not learned letters"; lines 33196-33201, Vita 81: "saying that he did not know how to write an answer ... and wrote an answer approving them". Same words now in alx.contested.ecology-wide-primacy.
- Dates: none to restore. `use_note.years` 270-362 left for the lead.
- Gates: records alx PASS; regate alx PASS; other checks name nothing in this record.
