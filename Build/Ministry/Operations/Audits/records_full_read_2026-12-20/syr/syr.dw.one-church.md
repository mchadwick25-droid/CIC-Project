# syr.dw.one-church

Sentences read: 20 | supported+fair: 16 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 1

## Changes
1. text. OLD: "Later came Mani's missionaries." NEW: "Later came the teaching of Mani and its preachers." Class: UNSUPPORTED SPECIFIC ("missionaries"). Decides: Ephrem, Prose Refutations, cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt, line 959 ("he is the last of all"), line 991 ("Mani and Marcion, the one before, the other after, with Bardaisan in the middle") and line 683 ("the advocates of Error, that is, its Preachers").
2. text. OLD: "We would not share their communion." NEW: "We set the Church apart from their teachings." Class: UNSUPPORTED SPECIFIC (no passage on communion). Decides: Prose Refutations, line 1541 ("To the true Scriptures of the Church all the Teachings bear witness ... as for the Scriptures belonging to the Teachings, only the Teachings bear witness") and line 1015 ("HULE ... is found in all of them, for it is only in the Church that it is not found").
3. text. OLD: "Their teaching we answered by name, in prose and in song." NEW: "Their teaching we answered by name in prose. Later tellers say our poet also met their songs with songs of his own." Class: STRETCH (no vendored hymn of ours names them; the song answer is told by later historians). Decides: Sozomen III.16, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32085-32103 ("Harmonius ... introduced some of these sentiments into the lyrical songs ... Ephraim ... composed similar poems in accordance with the doctrines of the Church"); Theodoret IV.26, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 15057-15066 ("Ephraim adopted the music of the songs, but set them to piety"). Searched npnf213 Ephrem hymns for Marcion, Bardesanes, Bardaisan, Mani: one hit only, an editor's note (line 22242).
4. use_note.means. OLD: "We say rival Christ-invoking communities shared our streets and were met with refutation and refused communion, while we saw ourselves as one people under Christ's name." NEW: "We say rival groups that called on Christ lived among us; we answered them and kept apart as one people in Christ's name." Class: UNSUPPORTED SPECIFIC (same as 2); also brought under the readability gate (old FK 15.0, new 9.3).
5. sources: Prose Refutations locus given exact lines; Sozomen and Theodoret source entries added.
use_note.status reviewed to provisional.

## Checked and left as it is
- Marcion's "stranger God": Prose Refutations, line 582 ("Marcion's teaching; the heavens of the stranger") and line 1551. "smaller Bible": fair synthesis of line 1541 and of the Marcionites setting the Maker's prophets apart (lines 1551-1609).
- Bardaisan's circle had their songs: Prose Refutations, lines 981-983 ("the praises which Bardaisan uttered concerning Space"); Sozomen III.16 (above).
- "one God, the whole of Scripture, the body's resurrection": fair synthesis of the Refutations' argument.
- The one-name line and "across two empires and beyond": Book of the Laws, anf08 lines 68966-68980 (Gaul, Parthia, Judaea, Persia, Media, Edessa, Hatra).
- "not with councils or force, in these years": no vendored passage shows force or a council against these groups between 200 and 373 (chronicle entries checked, lines 39-105).

## Held claims
- "We would not share their communion" (the communion specific). Searched ephraim_prose-refutations, npnf213 (Ephrem and Aphrahat) for "communion", "fellowship"; none applies. Would need a passage of ours on refusing communion to these groups.

## Confidence
None.

## Removed body (verbatim)
```
The one-name line is verbatim in the vendored BLC text; its provenance (the comparandum's own dialogue) is stated in tensions. living_tradition_flag is true: the living-tradition question is routed to the doorway.
```

## Not settled
None.

## Round 1 review fixes

- Finding 8 (non-blocking): applied as worded. `text` OLD "Later tellers say our poet also met their songs with songs of his own." NEW "Later tellers say our poet also met the songs of Bardaisan's son with songs of his own." Passages: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, Sozomen III.16, lines 32084-32101, "Harmonius, his son ... composed similar poems in accordance with the doctrines of the Church"; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, Theodoret IV.26, lines 15057-15066, "Harmonius the son of Bardesanes had once composed certain songs ... Ephraim adopted the music of the songs, but set them to piety".
- Gate readability (m1_world): `positions[2]` OLD "its self-understanding was one people under one name, across every border it knew" NEW "we were one people with one name, across every border we knew". Same claim.
