Sentences read: 10 | supported+fair: 7 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# hal.quote.a-man-truly-catholic

## Changes
- `use_note.means`. OLD: "Sulpitius Severus, writing in Gaul around 404, calls Jerome truly Catholic and notes ..." NEW: "In the Dialogues of Sulpitius Severus, written in Gaul around 404, the traveler Postumianus calls Jerome truly Catholic and notes ..." Class: stretch (wrong speaker; the sentence stands inside Postumianus's account of his travels in the East). Passages: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 2859-2870, Dialogue I.7 (div ii.iv.i.vii), first-person traveler's narrative ("Accordingly, when I came to Alexandria"); lines 2948-2952, Dialogue I.9 (div ii.iv.i.ix): "Let rather, Postumianus, your discourse to us about the East, so well begun, now be resumed. 'Well,' says he, 'as I had commenced to relate, I stayed with Hieronymus six months'".
- `confidence.divergence_note`. OLD: "Sulpitius Severus is writing in Gaul, admiringly and at a distance, inside the Origenist controversy - and the sentence records ..." NEW: "Sulpitius Severus is writing in Gaul, admiringly, inside the Origenist controversy, and gives the words to the traveler Postumianus, who had stayed with Jerome - and the sentence records ..." Class: stretch ("at a distance"; the speaker had lived six months with Jerome, I.9 lines 2951-2952, and knew him from a former journey, I.8 lines 2892-2893).
- `use_note.not_for[1]`. OLD: "... rather than a distant admirer's view". NEW: "... rather than an admiring traveler's view". Same class and passages.
- `modern_lens_note`, second sentence. OLD: "The sentence is also a small piece of evidence about how reputations moved in this world: what made Jerome trustworthy to this writer was that he had changed his mind publicly." NEW: "The sentence also shows how reputations moved in this world: what weighed with this speaker was that a man so skilled in the holy law, once thought to follow Origen, now condemned all his writings." Class: stretch (added causal link: the passage says this fact "influenced me greatly" in judging Origen, not that it made Jerome trustworthy); also drops the record-talk word "evidence". Passage: lines 2859-2862 (the quote itself).
- `sources[0].locus`: the Dialogue I.9 span (lines 2948-2952) added to the existing Sulpitius entry; no new entry. I.9 is inside the source record's scope.
- `use_note.status` reviewed to provisional.
- Body cut whole: it held no sentence citing the passage.

## Checked and left as it is
- `text` matches the vendored file verbatim at lines 2859-2862, Dialogue I.7. I.7 lies outside the Sulpitius source record's scope (I.8-9); this is one of the records the world file says keeps what it has (lead decision pending). Nothing added that rests on I.7.
- `modern_rendering`: faithful; "orthodox" for "Catholic" is the lead's wording (OG-19).
- `modern_lens_note` first sentence: a gloss on the word; left. "modern" stands in this field by its nature (horizon gate 0).
- `divergence_note` "the sentence records a REVERSAL" and "a contemporary's view ... not Jerome's own account": supported by the quote.
- `not_for[0]`, `not_for[2]`: consistent.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F3-T, served by hal.dw.one-church alone, which cites this dialogue for
"a man truly Catholic" and could not show it.

Kept as an OUTSIDE view deliberately, and its register field says emic only because Sulpitius
belongs to the same Latin ascetic movement. He is not of Bethlehem, he is writing in Gaul, and the
distance is part of what the quote is evidence for.
```

## Not settled
- Dates: `use_note.means` "around 404" and `use_note.years` 393-404 rest on the standard chronology; kept.
- `speaker_or_author` reads "Sulpitius Severus, Dialogues"; within the dialogue the words are Postumianus's. Not changed (never-change field). `hal.quote.always-at-his-books` names Postumianus in that field; the lead may want the two to match.
- Sulpitius I.7 scope widening is already on the lead's list.

## Round 1 review fixes
- No finding or ruling in the part 13 review asks for a change to this record, and the other part reviews raise nothing about it that calls for one (grep of all part files). Shared matters it touches were checked against the passage and agree; no change made.
