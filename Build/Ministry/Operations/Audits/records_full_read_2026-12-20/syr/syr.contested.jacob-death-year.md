# syr.contested.jacob-death-year

Sentences read: 12 | supported+fair: 8 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 1 | changed: 5 | held: 1

Files searched: cic/texts/chronicle-of-edessa_cowper.txt; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml (HE II.26 and Jackson's introduction); cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml (Nisibene Hymns XIII-XVII and Gwynn's introduction to Ephraim, div iii.iii.ii); grep for "Paschal"/"Chronicon Paschale" across the world's vendored files (the Chronicon Paschale itself is not vendored and has no source record).

## Changes

1. `held_against[0]`. OLD: "the Chronicle of Edessa itself independently records his death ...". NEW: "the Chronicle of Edessa itself records his death ...". Class: stretch ("independently" stands on no passage). Passage: chronicle-of-edessa_cowper.txt, line 77: "17. In the year 649, died Mar Jacob, bishop of Nisibis."
2. `held_against[1]` (OLD): "the Chronicon Paschale records him defending Nisibis again in 350, incompatible with a 338 death - a real, vendored-adjacent witness for the 350 pole". Removed. Class: rests on an unvendored text, and the vendored edition contradicts it. Gwynn reports that the Paschal Chronicle records the sieges of 338 and 350 and cites the letter of Valgesh, and that Valesius read it as making Valgesh, not Jacob, bishop in 350; it is Theodoret who puts Jacob at the river-flood siege. Passages: npnf213, lines 11989-12000 (div iii.iii.ii.v): "The siege in which St. Jacob was within the city took place in the year 338, and he died the same year. The attempt of Sapor to employ the intercepted waters of the Mygdonius for the destruction of its walls, belongs to a later siege—the third, of the year 350 ... These two sieges are expressly recorded in the 'Paschal (otherwise Alexandrine Chronicle)'"; lines 12185-12199: "the Alexandrine (Paschal) Chronicle makes Vologeses (Valgesh), not Jacob, Bishop of Nisibis in 350 ... It was replied (and with justice) that the Chronicle ... does not say that he was Bishop at the time of the siege."
3. New `held_against[1]`: "Ephrem's Nisibene Hymn XIII sets three bishops in 'the three dark seasons of siege', and Gwynn names them Jacob, Babu and Valgesh; on that reading Jacob kept only the first siege, which also tells for the 338 pole". Passages: npnf213, lines 14690-14704 (Nisibene Hymn XIII, "Concerning Mar Jacob and his Companions"): "Three illustrious priests ... have carried on and handed down one to another, the See and the Hand and the Flock ... and set them in the three dark seasons of siege that have been"; lines 12095-12098 (note 285): "Hymn XVII. 2, where the three are named, Jacob, Babu ... and Valgesh"; lines 12197-12199: "Our Nisibene Hymns ... make it plain that Valgesh was bishop in 350".
4. New `held_against[2]`: Theodoret as the witness for the 350 pole, with Gwynn's dating of the breaching and the charge of confusion. Passages: npnf203, lines 11065-11187 (HE II.26, "Of the siege of the city of Nisibis"): Jacob is bishop; Constantius "was at Antioch"; the Persians dammed the Mygdonius and "launched it like an engine against the wall"; no year is given. npnf213, lines 12100-12107: "In confusing this siege (of 350, in the time of Valgesh), with the previous one (of 338, in the time of Jacob), our biographer ... has been misled by following Theodoret's narration". npnf203, lines 4027-4035 (Jackson's introduction): "the siege of Nisibis in 350 confounded with that of 359 ... According to Valerius Volagesus, and not Jacobus, was bishop of Nisibis in 350."
5. `concedes`, sentence 2. OLD: "Two named primary witnesses (the Chronicle of Edessa for 338; the Chronicon Paschale for 350) directly conflict, and the question stays open on that ground alone - neither date is to be silently adopted." NEW: "The witnesses conflict - Theodoret's story against the Chronicle of Edessa and Ephrem's hymns - and the later editors of both volumes side with 338. Neither date is to be silently adopted." Class: contradicted (see change 2).
6. `use_note.means`. OLD: "... since one account gives 338 and another gives 350." NEW: "... since one account gives his death in 338 while another sets him at a later siege that editors date to 350." Class: stretch (no vendored account gives 350 for Jacob; Theodoret gives no year).

Sources: Theodoret locus given exact lines; added three loci (Nisibene Hymn XIII; Gwynn's introduction under syr.source.ephrem-nisibene-hymns; Jackson's introduction under syr.source.theodoret-historia-ecclesiastica). `use_note.status` set from reviewed to provisional.

## Checked and left as it is
- `held_against[3]` (old [2]): "even which siege its story belongs to is open (338, 346 and 350 are candidate years)". Supported: npnf213, lines 11982-11998: "in the reign of Constantius (337–361), Nisibis was three times besieged by Sapor ... the intervening siege of 346".
- `concedes` sentence 1: Nicaea, npnf213 line 10766 area ("Nicæa (a.d. 325), Jacob took Ephraim with him") and Theodoret HE I (npnf203 lines 6250-6256, James of Nisibis raised the dead); remembered intercessor, HE II.26 ("by beseeching the Lord of all within the church").
- `use_note.not_for` (four lines): true.

## Held claims
- "the Chronicon Paschale records him defending Nisibis again in 350 ... a real, vendored-adjacent witness for the 350 pole" (old held_against[1] and the same claim in old `concedes`). Searched the files above; the only vendored report of the Paschal Chronicle (Gwynn) says the opposite. Would need: a vendored Chronicon Paschale with a source record, read at the siege of 350.

## Confidence
None.

## Removed body (verbatim)
```
This date stays genuinely open (a closer critical-edition pass on
Theodoret's Historia Religiosa is the path to resolution if it ever
becomes load-bearing). canon_cells is empty: a dating question with no
participant-facing cell; the figure and story records carry the honest
hedge.
```

## Not settled
- Dates: "c. 309" (episcopate), "325", "337/338 CE", the candidate years, and `use_note.years` 338-350 left as they are.
- The vendored editors (Gwynn, and Valesius as Jackson reports him) treat 338 as settled ("It is certain ..."). The record's Contested standing now rests on Theodoret alone against the Chronicle of Edessa and Ephrem. The project lead may wish to revisit `formation_confidence: Contested`; I did not change it.
- Gwynn's introduction sits in div iii.iii.ii, outside the div (iii.iv) that syr.source.ephrem-nisibene-hymns names.
- The `claim` field fails the readability floor at base (unchanged).

## Round 1 review fixes

Finding 3 (blocking), applied in slightly other words. Field `held_against[2]`, last clause.
OLD: "Gwynn, and the charge reported by Theodoret's own editor, hold that he confused the sieges"
NEW: "Gwynn holds that he confused that siege with Jacob's siege of 338. Theodoret's own editor reports the view that Volagesus, not Jacob, was bishop in 350"
Passages: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 11989-11994: "The siege in which St. Jacob was within the city took place in the year 338, and he died the same year.  The attempt of Sapor to employ the intercepted waters of the Mygdonius ... belongs to a later siege, the third, of the year 350"; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 4027-4035 (note 127): "(e) the siege of Nisibis in 350 confounded with that of 359 ... According to Valerius Volagesus, and not Jacobus, was bishop of Nisibis in 350." The reviewer wrote "Valesius's view"; the vendored note spells the name "Valerius", so I name no one rather than correct the editor.
Field `concedes` (finding 3 and finding 7 together), applied as worded.
OLD: "Theodoret's story against the Chronicle of Edessa and Ephrem's hymns - and the later editors of both volumes side with 338."
NEW: "Theodoret's story against the Chronicle of Edessa and Ephrem's hymns as Gwynn reads them - and Gwynn, the editor of Ephrem's volume, sides with 338."
Passages: npnf213 lines 11989-11991 (Gwynn: 338); npnf203 note 127 gives no year for Jacob's death and does not name 338; Gwynn's naming of the three bishops, npnf213 lines 12095-12098 (note 285).
Dates: none restored.
