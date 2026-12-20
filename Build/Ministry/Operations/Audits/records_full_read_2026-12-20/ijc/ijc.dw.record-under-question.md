# ijc.dw.record-under-question: full read, 2026-12-20

Sentences read: 19 | supported+fair: 11 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 7 | held: 1

## Changes
1. `text`. OLD: "The Homoian church that once ran the empire we know mostly from its enemies' histories." NEW: "The Homoian church that once held the emperors' favor we know mostly from its enemies' histories." Class: stretch (the church did not run the empire). Passage: Sozomen VII.13, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 41170-41200 (Book VII, ch. 13): the law by which "all who conformed to the doctrines set forth at Ariminum and ratified at Constantinople were exhorted to convene boldly". Source entry added (sozomen-he, kind vendored).
2. `text`. OLD: "Ordinary believers we hardly know at all." NEW: "Ordinary believers we mostly see through other men's eyes." Class: false limit. Passage: Augustine, Confessions IX.7.15, cic/texts/npnf101_augustine-confessions-letters.xml, lines 13764-13768: "The pious people kept guard in the church, prepared to die with their bishop, Thy servant. There my mother, Thy handmaid, bearing a chief part of those cares and watchings, lived in prayer." Source entry added (augustine-confessions).
3. `text`. OLD: "Some documents carry Damasus's name, and not every one is certainly his." Removed (held). Class: rests on a modern scholars' doubt; the world file's standing decision says this doubt is not voiced and `ijc.contested.damasine-decretals` carries it.
4. `text`. OLD: "Some founding stories are told twice and disagree. The emperor's vision and the emperor's dream are both told. They are not the same story." NEW: "A founding story can be told twice in ways that differ. Lactantius tells of the emperor's dream. Eusebius gives the emperor's own report of a cross of light in the sky, and then a dream." Class: stretch (plural for one case; and "not the same story" when Eusebius tells both a vision and a dream in one sequence). Passages: Lactantius, De Mortibus 44, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10620: "Constantine was directed in a dream to cause the heavenly sign to be delineated on the shields of his soldiers"; Eusebius, Life of Constantine I.28, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 61195-61209: "since the victorious emperor himself long afterwards declared it to the writer of this history ... he saw with his own eyes the trophy of a cross of light in the heavens"; I.29, lines 61266-61280: "in his sleep the Christ of God appeared to him". Two source entries added. The army's sight is kept as Constantine's report (Open Gaps entry 41).
5. `positions[0]`. OLD: "is unusually strong and checkable". NEW: "is strong and checkable". Class: stretch (comparative ranking with no comparison in any text).
6. `positions[1]`. OLD: "the losing side, the ordinary believer, the doubtful attributions, and the founding accounts that differ". NEW: "the losing side, the ordinary believer, and the founding accounts that differ". Same reason as change 3.
7. `positions[2]`. OLD: "what was kept tracks who had archives and motive - the shape of what was kept is itself a sign of who held the archives". NEW: "what was kept leans toward the side that kept it - the shape of what we hold is itself a sign of who held power". Class: stretch (added causal mechanism about archives that no passage sets out); the milder form restates the text's own "kept by the winners".
8. `tensions[0]`. OLD: '"well-documented" and "fairly documented" are different claims; this world''s record is the first and not the second'. NEW: '"well told" and "fairly told" are different claims; what we tell is the first and not the second'. Class: wording rule (record-talk "documented", "record"; ruling of 2026-12-16 that limits say what we tell). No change of claim.
9. `use_note.not_for`: removed "a claim that every document attributed to Damasus is genuine" (same reason as change 3; the record no longer speaks to the Damasus documents).
10. `use_note.status` reviewed to provisional. Body cut (below).

## Checked and left as it is
- Acts with signatures, canons, laws, letters between named men: Chalcedon acts (npnf214 Sessions IV and XVI); Theodoret II.17 and V.10-11 copy Damasus's synodical letters whole (npnf203 lines 10196, 16066, 16132).
- "The Homoian church ... we know mostly from its enemies' histories": fair. The Homoian creeds and acts in the world's files come through Hilary, Socrates, Sozomen, Theodoret and Ambrose; Socrates gives the Homoian creeds in full (II.37, npnf202 line 8557; II.41, lines 9484-9485 and the creed at 9540-9545), and Hilary's De Synodis gives the Sirmium creed (the editor's introduction, npnf209 line 1743, says he cites it at full length); Auxentius's letter is unvendored and is not their only self-testimony. [Line corrected in round 1, finding 8.]
- "nearly all of it was kept by the winners" and "the events and documents are solid, the coverage is narrow, and the framing is interested": fair synthesis of the above.

## Held claims
- "Some documents carry Damasus's name, and not every one is certainly his." Searched: all vendored files of the world's source records (Theodoret, Socrates, Sozomen, Jerome, Ambrose, Leo, Chalcedon acts) for doubt about Damasus's documents in an ancient voice; none. The doubt is a modern scholars' judgment and stays in `ijc.contested.damasine-decretals` by the world's own decision.

## Confidence
None changed.

## Removed body (verbatim)
```
The same territory is covered at the mechanism level by
ijc.force.transmission-archival and ijc.contested.damasine-decretals.
```

## Not settled
- The `theodoret-he` entry (II.17; V.10-11) now supports only the general "letters between named men" sentence, since the Damasus sentence is held. I left the entry as it is.

## Round 1 review fixes

Review: ijc_full_read_review_round1_part2_2026-12-20.md.

- Finding 2 (blocking), applied as worded. Field `positions[2]`. OLD: "what was kept leans toward the side that kept it - the shape of what we hold is itself a sign of who held power". NEW: "what was kept leans toward the side that kept it. The shape of what we tell is itself a sign of who held power". Why: "what we hold" speaks of the community's words as a store of documents (ruling of 2026-12-16 in WORLD_ijc.md). Same field already said "what was kept"; no passage changes.
- Same fault, same record (rule 3). Field `use_note.not_for[0]`. OLD: "a claim that what we kept covers the whole church fairly or evenly". NEW: "a claim that what we tell covers the whole church fairly or evenly". Why: archivist wording; now matches tensions[0] ("what we tell is the first and not the second").
- Finding 8 (notes only), applied in other words: the "Checked and left as it is" line on the Homoian church is corrected in place above (marked "[Line corrected in round 1, finding 8.]"). Passages: npnf202 line 8557 (Socrates II.37, "like to the Father who begat him, according to the Scriptures"); lines 9484-9485 (II.41 heading, "the Acacians assemble at Constantinople, and confirm the Creed of Ariminum"); lines 9540-9545 (the creed). The spoken sentence "we know mostly from its enemies' histories" stays true.
- Ruling on the `theodoret-he` entry: keep it; left as it is.
- Scope check (rule b): the confessions entry cites IX.7.15 (npnf101 lines 13764-13768), inside "Book 9 ch. 7". Lactantius 44, Vita Constantini I.28-29 and Sozomen VII.13 have no narrower scope. No entry removed.
- Dates: none to restore.
