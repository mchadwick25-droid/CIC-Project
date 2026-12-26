# witt.term.hymn

Sentences read: 26 | supported+fair: 17 | stretch: 4 | unsupported: 1 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 1 | changed: 10 | held: 1

## Changes
1. `retrieval.prefer_instead`, `use_note.not_for` (third line) and `confidence.divergence_note`. OLD: "our library holds only openings and fragments"; "a specific hymn's full text, since we hold only openings and fragments"; "no hymn text beyond a few openings has been read in this build, every English line is a single translator's rendering". NEW: prefer_instead "the participant wants a specific hymn's full text rather than what our hymns were for"; not_for line replaced by the record's own false_friend claim "'A Mighty Fortress' as a battle-anthem first sung at Worms"; divergence_note "the hymn texts stand in our library in German with English renderings by several translators, but no tune in notation and no parish record is there". Class: false limit. Passage: cic/texts/luther_hymns_bacon-allen.txt, lines 3660-3720, hymn XXVI, all four English stanzas ("1. Strong tower and refuge is our God ... The kingdom ours remaineth.") then the German "1. Ein' feste Burg ist unser Gott"; hymn III "TRANSLATION from R. Massie" (line 123), hymn IV "TRANSLATION by Arthur Tozer Russel" (line 135). The file holds 72 numbered hymn headings.
2. `false_friend` third line. OLD: "'A Mighty Fortress' heard as a battle-anthem sung defiantly at Worms -- our own translator's footnote refuses that legend". NEW: "'A Mighty Fortress' heard as a battle-anthem first sung at Worms, a tale later tellers both tell and doubt". Class: rests on an editor's note voiced as our own. Passages: Heine, quoted in Bacon's introduction, luther_hymns_bacon-allen.txt, lines 597-600: "The hymn which he composed on his way to Worms, and which he and his companion chanted as they entered that city"; Bacon's footnote 2, lines 857-866: "The popular impression that the hymn ... was produced in these circumstances is due, doubtless, to a parallel". Added the coleridge-heine source with that locus.
3. `senses.translational`. OLD: "... or 'A Mighty Fortress' as a defiant anthem at Worms: we mean teaching set to memorable tunes, a household work-song, a burial comfort, and a weapon against the devil." NEW: four short sentences without the Worms clause. Same class as 2; also brought the field under the readability ceiling (old FK 16.3).
4. `plain_meaning`. OLD: "Old tunes often carry new, Christian words." NEW: "Some old tunes carry new, Christian words." Class: stretch (frequency). Passage: funeral-hymn preface, luther_hymns_bacon-allen.txt, lines 1009-1019: "we have taken the sweet music or melodies which under popish rule are in use at wakes, funerals and masses for the dead, some of which we have printed ... we have set other words thereto". No ancient passage in the world's files says this was usual for the hymns at large.
5. `senses.evidential`. OLD: "Attested at the hymnal prefaces, the confession, and one late reminiscence (Walter) -- the fullest non-founder voice in our library, though evidentially thin (no tune, one witness, decades on)." NEW: "Set down in the hymnal prefaces and in our confession. Beside them stand Walter's memories, written some forty years on, and Spangenberg's praise of Luther's hymns." Class: stretch (ranking "fullest") and false limit ("one witness": Spangenberg's preface also stands, lines 556-571). Walter: lines 743-790, "Some forty years ago, when he would set up the German Mass at Wittenberg". Also removed the record-talk word "Attested".
6. `senses.personal`. OLD: "This is the register with the widest reach among our own people -- teaching set to old tunes so the unlearned may learn or pray while the learned keep their Latin." NEW: "This is teaching that reaches the common people. Our songs are set to tunes so the unlearned may learn and pray. The learned keep their Latin." Class: stretch (ranking "widest reach"). Passages: Apology XXIV, melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 8509-8515: "we retain the Latin language on account of those who are learning and understand Latin, and we mingle with it German hymns, in order that the people also may have something to learn"; Walter, luther_hymns_bacon-allen.txt, lines 777-780: "The most profitable songs for the common multitude are the plain psalms and hymns ... but the Latin songs are useful for the learned".
7. Exact loci added to the hymns, Walter and Spangenberg source entries.
8. `use_note.status` reviewed to provisional.

## Checked and left as it is
- Informational quotations: hymnal preface, lines 909-924 ("to make a good beginning ... amorous and carnal songs"); Augsburg Confession XXIV, melanchthon_augsburg-confession_anon-pg275.txt, lines 788-791; Apology, line 8513; Small Catechism Appendix I ("with joy go about your work and perhaps sing a song", luther_small-catechism_smith1994.txt, lines 563-564); funeral preface lines 983-986 and 1017-1019. All match.
- "a weapon against the devil": hymn XXVI, lines 3667-3690 ("Right goodly shield and weapon", "Though earth all full of devils were"); funeral preface line 1008 ("against death, hell, the devil"). Fair synthesis.
- `plain_meaning` first two sentences and `quick_meaning`, `use_note.means`: Augsburg Confession XXIV and Apology lines above. Supported.

## Held claims
- "evidentially thin (no tune ...)" in the spoken field: taken out. A vendored edition with Luther's own notation would be needed to say anything about tunes; the Bacon file names melodies but writes none out. Searched luther_hymns_bacon-allen.txt for Melody and notation.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 4.9 (hymn / German singing, Tier 1 ↑ from Doc_03's estimate of 2). Register emic. Doc_06 tags: [SC][RT][DR]. Author Gravity: none -- both voices, plus the fullest non-founder attestation in the build. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Reported-Experience Status (Doc_06 §5 entry 4.9): reported as our own self-understanding, not assessed for historical accuracy; the hymn's formative work is central by our own account and by the register's reach, while what was actually sung, where, and to what tune is thinly attested -- one late participant, no tune, no parish record.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Not settled: dates. `use_note.years` 1523 to 1545 left as is.


## Round 1 review fixes

Review: witt_full_read_review_round1_part7_2026-12-20.md. No dates removed; none to restore. Body already empty.

- Review result PASS. `senses.evidential` checked under the brief's evidential item: no build or record talk. No change.
