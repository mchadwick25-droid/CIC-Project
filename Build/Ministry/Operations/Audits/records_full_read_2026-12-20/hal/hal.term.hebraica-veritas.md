Sentences read: 13 | supported+fair: 6 | stretch: 5 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 0

# hal.term.hebraica-veritas

Fields read: plain_meaning (2), quick_meaning (2), false_friend (2), senses.informational (2), senses.evidential, senses.personal, senses.translational, use_note.means, use_note.not_for (3).

## Changes
1. `plain_meaning`, sentence 2. OLD: "It stood closer to what God said than the Greek version the church had long used." NEW: "In this view it stood closer to what God said than the Greek version the church had long used." Class: STRETCH (states Jerome's principle as the voice's own fact; OG-15 and OG-30 and this record's own not_for[1] bar presenting it as our consensus). Passage: Hebrew Questions preface (vii.ii.v), cic/texts/npnf206_jerome-principal-works.xml, lines 46511-46515, "to correct the faults, which evidently teem in the Greek and Latin copies, by a reference to the original authority".
2. `quick_meaning`, sentence 2. OLD: "That conviction drove the whole translation project." NEW: "That conviction drove his translation of the Old Testament." Class: CONTRADICTED in part. The Gospels were revised against the Greek, not the Hebrew: Gospels preface, lines 46714-46716, "revised by a comparison of the Greek manuscripts"; De Viris ch. 135, npnf203 lines 41809-41810, "I translated the New Testament from the Greek, and the Old Testament from the Hebrew".
3. `senses.evidential`. OLD: "The principle's articulation survives almost entirely in Jerome's own prefaces; its contestedness is independently attested - Augustine's letters resist it in his own hand, and a congregation at Oea rioted over one changed word." NEW: "Jerome argues for the principle in his own prefaces and in his letters to Augustine. Augustine's letters push back against it in his own hand. A congregation at Oea broke into a tumult over one changed word." Classes: record-talk ("survives", "attested"); STRETCH "almost entirely in prefaces" (he argues it also in his reply to Augustine); STRETCH "rioted" (the passage says "tumult"; shape (f)). Passages: npnf101 Ep. 71 sec. 4, cic/texts/npnf101_augustine-confessions-letters.xml, lines 32516-32519 ("I would much rather that you would furnish us with a translation of the Greek version"); sec. 5, lines 32540-32556 ("came upon a word in the book of the prophet Jonah ... Thereupon arose such a tumult in the congregation"); Ep. 75 (Jerome's reply) sec. 20, lines 33929-33933 ("rendered the divine words as I found them understood by those who speak the Hebrew language"); Ep. 82 sec. 35, lines 35735-35742.
4. `senses.personal`. OLD: "To hold this was costly: years with teachers outside the faith, the anger of congregations used to the old words, the standing charge of tampering with what the church already trusted." NEW: "To hold this was costly. It meant years with teachers outside the faith. It met the anger of a congregation used to the old words. It drew the standing charge of tampering with what the church already trusted." Class: STRETCH (plural "congregations" for the one case at Oea). The sentence was also split for readability. Passages: Job preface lines 47034-47037 (a paid teacher "amongst the Hebrews reckoned to be in the front rank"); Daniel preface lines 47198-47206 ("much time and energy", "a certain Hebrew who encouraged me"); Gospels preface lines 46641-46644 ("call me a forger and a profane person"); Ep. 71 sec. 5 as above.
5. `use_note.means`. OLD: "The conviction that the Hebrew text of scripture is the truest, held in Jerome's own voice and resisted by Augustine and by congregations." NEW: "The view that the Hebrew text of scripture is the truest, which was Jerome's own and which Augustine and the people at Oea resisted." Class: STRETCH (plural "congregations"). Same passages as 3.
6. `sources`: vulgate-prefaces locus now names the Hebrew Questions and Gospels prefaces with lines; added `hal.source.augustine-letters` (npnf101 Ep. 71 secs. 4-5, Ep. 75 sec. 20, Ep. 82 sec. 35, with lines), license copied from other hal entries for that source (public-domain).
7. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- senses.informational: fair as a statement of the conviction itself (it opens "The conviction that"); Gospels preface "reached us by a descent of three steps" (46655-46660) and the Hebrew Questions preface.
- senses.translational: fair; the fight over which text carried authority is Augustine Ep. 71 sec. 4 and Ep. 82 sec. 35.
- false_friend lines and not_for lines: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from the cleared Doc_06 entry 1 (hal_lex01), wording adapted to
the new schema; the Author Gravity note carried: the principle's content is
single-voice (Jerome), its contestedness independently attested (Augustine,
npnf101). Not CT-tagged - what is separately contested is Jerome's own
Hebrew fluency (hal.contested.hebrew-fluency), a different contest.
```

## Not settled
- The `hal.source.jerome-augustine-letters` entry's locus "Ep. 112 (the defense against Augustine)" points into npnf206, where Ep. 112 is headnote only (world file). Jerome's reply is read here in npnf101 as Ep. 75 under `hal.source.augustine-letters`, now cited. The old entry is left as it is.
- Outside my set: `hal.figure.augustine` still says the Oea congregation's "revolt" (line 32); shape (f) says "tumult".

## Round 1 review fixes
- Finding 1. Field senses.informational, sentence 2. OLD: "The Greek is loved and quoted constantly; but when the two disagree, the Hebrew is heard first." NEW: "The Greek is loved and quoted often. But in Jerome's work, when the two disagree, the Hebrew is heard first." Applied as worded. Passages: Hebrew Questions preface, cic/texts/npnf206_jerome-principal-works.xml, lines 46511-46515, "to correct the faults ... in the Greek and Latin copies, by a reference to the original authority"; Augustine, Ep. 82 sec. 35, cic/texts/npnf101_augustine-confessions-letters.xml, lines 35735-35742 and on, the Septuagint "to which the seal of approbation was given by the apostles themselves".
- Finding 2. Field senses.personal. OLD: "It meant years with teachers outside the faith. It met the anger of a congregation". NEW: "It meant long, hard years of Hebrew. Some of his teachers were Jews. This view met the anger of a congregation". Applied as worded; "This view" replaces "It" only because the new sentence before it would leave "It" unclear. Passages: Ep. 125 sec. 12, cic/texts/npnf206_jerome-principal-works.xml, lines 25508-25520, "a brother who before his conversion had been a Jew" and "What labour I spent upon this task"; Ep. 108 sec. 27, lines 22017-22019, "beginning as a young man have with much toil and effort partially acquired the Hebrew tongue and study it now unceasingly"; Job preface, lines 47034-47036, "a teacher, a native of Lydda, who was amongst the Hebrews reckoned to be in the front rank"; Daniel preface, lines 47205-47206, "a certain Hebrew who encouraged me".
- sources[0].locus: the Job preface (lines 47034-47036) and Daniel preface (lines 47205-47206) added to the existing vulgate-prefaces entry for finding 2. No new entry.
- Ruling 9. Field sources[1].locus (unspoken). OLD: "Ep. 112 (the defense against Augustine)". NEW: "Ep. 112 (the defense against Augustine; headnote only in this edition)". The label is made true, in the form hal.story.oea-gourd already uses; cic/texts/npnf206_jerome-principal-works.xml, from line 22428, gives only the editor's summary. Whether to drop the entry is left for the build thread.

## Round 2 review fixes (applied by the build thread)

- OLD "Daniel preface, 'a certain Hebrew who encouraged me' (lines 47205-47206)" NEW "Daniel preface, 'the expenditure of much time and energy' and 'a certain Hebrew who encouraged me' (lines 47197-47206)" R2 part 3 finding 1 (non-blocking; locus only): npnf206 lines 47198-47200: "I entered on the vigorous study of this language, the expenditure of much time and energy barely enabled me to utter the puffing and hissing words".
