# desert.story.antony-secret-burial

Sentences read: 45 | supported+fair: 43 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Passage: Athanasius, Life of Antony, SS89-92, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33436-33555 (divisions "How, when now 105 years old, he counselled the monks...", "Of his sickness and his last will.", "Of Antony's death."). Jerome, Life of Paulus, prologue, cic/texts/npnf206_jerome-principal-works.xml, lines 29750-29752.

## Changes
1. text. OLD: "He divided his few belongings between them: one sheepskin and the cloak ..." NEW: "He told them how to divide his few garments: one sheepskin and the cloak ..." Class: stretch (small misstatement). SS91, lines 33521-33525: "And divide my garments. To Athanasius the bishop give one sheepskin ... To Serapion the bishop give the other sheepskin, and keep the hair garment yourselves". He orders the division, and it is among three parties, not "between them".
2. absent_detail, third sentence. OLD: "No account in their own words was kept of how they experienced carrying out this instruction, or of the years afterward when they alone knew where the desert's most famous monk was buried." NEW: "We are not told, in their own words, how they carried out this order, or what the years were like when they alone knew where Antony lay." Class: stretch (ranking "the desert's most famous monk", which no passage sets as a ranking; SS93's heading and text speak of his fame filling the world, not of a rank among monks) and archivist wording ("No account ... was kept"). The limit itself was tested: searched the Vita (npnf204), Jerome's Life of Paulus (npnf206, the only Amathas passage, lines 29750-29752), Palladius (clarke1918, ch. XXI line 345, which names "Macarius and Amatas, who also buried him"), Budge vol. 1 and vol. 2 for "Amathas", "Amatas" and the burial; none gives the two men's own account of the burial or the years after.
3. use_note.status reviewed to provisional.

## Checked and left as it is
- text and telling: the last visit, "near a hundred and five years old", the charge to live as dying daily and shun Meletians and Arians, the Egyptian custom (SS90), the return to the inner mountain and sickness after a few months, the two who "had remained in the mountain fifteen years ... attending on Antony on account of his age", the order to hide the body underground, the division of garments, the burial, and "no one knows to this day where it was buried, save those two only" (SS92) all stand on lines 33440-33547.
- absent_detail sentences 1-2: Athanasius names neither attendant (SS91-92); Jerome, lines 29750-29752: "Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in the grave".
- modern_contrast: SS90-92 support it, including SS92 "each of those who received the sheepskin ... guards it as a precious treasure".
- use_note: fair. not_for[2] ("which no text gives"): searched as in change 2; true.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
This record reconciles `cic-website/atlas-v3.html`'s desert-monasticism
`documentedStories` entry "Antony Has Himself Buried Where No One Will
Find Him" against this world's own registered records: no other
`records/desert/story/*.md` record covers this episode.

Verified directly against the vendored file
cic/texts/npnf204_athanasius-select-works-letters.xml, lines
33437-33549 (Vita SS89-92), rather than carried forward from the live
site's own prose unchecked. This record's own `text` field is a fresh
B2-register retelling grounded in that passage, not a copy of the
site's own prose.

Relation to desert.gravity.withdrawal: that gravity's own description
names withdrawal as "a lifelong deepening, not a single decisive act."
This episode is this world's own final instance of the same pattern -
Antony retreats yet further (leaving even the outer-mountain monks
permanently for the inner mountain) shortly before death, and his
burial instructions extend the logic of withdrawal from ordinary life
into a withdrawal from being memorialized at all. Declared `illustrates`
rather than `associated-with` on that basis; reciprocal `illustrated-by`
relation added on desert.gravity.withdrawal in the same pass. Reciprocal
`associated-with` relation also added on desert.figure.antony, matching
that record's own existing convention of listing every story it is
associated with.
```

## Not settled
- Quoted speech in `telling` ("Bury my body and hide it underground yourselves," "Keep my words, so that no one may know the place but you alone.") renders Ellershaw's "Bury my body, therefore, and hide it underground yourselves, and let my words be observed by you that no one may know the place but you alone" (lines 33519-33521). Faithful rendering kept; the verbatim-versus-rendering rule for tellings needs the project lead's ruling.
- absent_detail's Jerome sentence stands on desert.source.jerome-life-of-paulus (kind: vendored), which is not in this record's `sources`. I did not add it because I did not change that sentence; it could be added with locus "prologue (cic/texts/npnf206_jerome-principal-works.xml, lines 29750-29752)".
- Palladius ch. XXI (line 345) says both Macarius and Amatas buried Antony; Jerome says Amathas laid him in the grave. Not a contradiction of the record, noted for whoever holds the figure record.
- modern_contrast carries a section marker "(SS92)" in a spoken field. Not a factual fault; left.
- Dates: `use_note.years` {from: 355, to: 356}; divergence_note's 561 discovery and later translations rest on the editor's endnote 1145 (lines 33521-33530), in an unvoiced field. Left as they are.

## Round 1 review fixes

Review: desert_full_read_review_round1_part9_2026-12-20.md.

- Finding 5 (non-blocking), applied as worded. `sources`: added desert.source.jerome-life-of-paulus (kind vendored), locus "prologue - Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in the grave (cic/texts/npnf206_jerome-principal-works.xml, lines 29750-29752)", license public-domain. Passage lines 29750-29752: "Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in the grave". Supports the unchanged `absent_detail` sentence 2.
- Finding 6 (non-blocking), applied as worded. Field `modern_contrast`. Old: "guarding them as a treasure (SS92), so it does not say". New: "guarding them as a treasure, so it does not say".
- Rulings on this record's unsettled items: telling speech fair; Amathas/Palladius attribution supported; no change.
- Body: already empty; nothing cut.
