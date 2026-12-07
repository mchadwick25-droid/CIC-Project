# Card edits: The night the Daisan came (the Edessa flood of about 201)

The story has no card of its own. Its item is made for `documentedStories` on `syriac-edessa-nisibis` in `cic-website/data/world-census.json`, which holds none yet. `edessa-flood-201.card.json` is the item without `text`; the release adds the brief as `text`, one part, final newline removed. Row numbers are those of `Research.md`. Nothing in the census was edited.

## Fields

| Field | Value | Evidence |
|---|---|---|
| title | The night the Daisan came | `edessa-flood-201.titles.txt` |
| when | c. 201 | R1, R17: year 513 of the Greeks, Second Tishrin, worked out to about 201 by the Dates table. No modern scholar's year. |
| tier | 1 | as on the Nicaea story item (council-of-nicaea-325, documentedStories[0]); the engine pages do not define the tiers |
| verification | checked directly against the primary text | the census's own wording, as on the Nicaea item. The Syriac is not held, so the text checked is Cowper's English and Guidi's Latin. |
| teaser | one sentence, written at this step | stands on R4 to R7, R9, R10, R12, R15 and nothing else |
| caveat | one account and whose it is; Cowper's English and Guidi's Latin, not the Syriac; the year worked out; the building worded two ways; the later chronicle's flood about 154 | R16, R17 (one account, the king's, copied about 340 years later); `Research.md` Not held; R1, R17; R8; R24 (told as the chronicle's own words allow: it does not say whether it means this flood). The scan's "9000" (R9) is not told: the quote it touches reads two thousand. |
| sources | two: the archive record of the flood (S1); the Chronicle of Edessa (S2) | `Card-Handover.md`, Sources this brief stands on: the two the brief stands on, with the scribes' names as the record gives them (R16). No other source is told in the brief. |
| quotationOriginals | five, one for each quoted span of the brief | below |
| modernWorks | Cowper's translation; Guidi's edition | editions the quotes were rendered from and checked against (`standard/rigor.md`: a tool, never a witness). One line each on what it covers, none on what it argues. |
| briefReferences | left out | Nicaea's item carries them in place of `sources`, to name where its passages sit. This item has `sources`, and each quote carries its file and lines. |

## The quotes

Each `modern` is the brief's own span, copied from `edessa-flood-201.brief.txt`. Each `printed` was copied from the file and line cited (`cic/texts/chronicle-of-edessa_cowper.txt`) and found there as one run of text. The Syriac is not held, so no `original` is given; Guidi's Latin is named in each `uncertain` note, with its lines, as the check. Every quote is six words or more, so the second reading is "same" in each case, from the blind reading of each rendering.

| modern (the brief) | printed (Cowper) | lines |
|---|---|---|
| out of its day and out of its month. | the Daisan (river) came, neither in its day, nor in its month. | 53 |
| outside the city walls like a great sea, | the waters rose like a great sea beyond the walls of the city. | 53 |
| the water came suddenly on many of them as they slept in the night, and they drowned. | upon many of whom as they slept in the night the waters came suddenly, and they were drowned, | 53 |
| was filled with the sound of mourning. | and the city was filled with the sound of lamentation. | 53 |
| No tax was asked of them for five years, until the city was full of people again and crowned with buildings. | and tribute was not demanded from them for five years, until the city was enriched with men, and was crowned with buildings. | 57 |

The brief no longer quotes the church line (R8), so it has no entry.

## Told elsewhere, and what this item holds

The handover sends six pieces to "the card" (R14, R18, R20, R22, R24, R23/R26/R27). A story item has no timeline, connections or open-questions field, so only R24 has a place on it: the caveat. See the report to the caller for the gap. R19, R25, R29 and R21 have their homes on other entries and are not touched.

## Entry fields

Changes the `syriac-edessa-nisibis` entry's other fields need because of this story. Listed, not made.

1. `timeline`, period "About 201", line 1, `note`: it says Guidi's Latin has the waters "burst into its nave, the part of the church where the people stood". Guidi's word is "templum", and the part-of-the-church wording is the editor's own bracketed gloss, which the research keeps out. Say that Guidi's Latin has the waters burst into "the temple of the sacred house of the Christians", beside Cowper's "the temple of the church". (R8)
2. `uncertain`, the item "The flood and the church": the same nave wording, the same change. (R8)
3. `sources`, "The Chronicle of Edessa", `note`: "the first dated notice of the Christians' church at Edessa" is a modern judgment, the one the research keeps out ("earliest dated church building on record"). Replace it with what the chronicle holds: it tells a flood in November of the year 513 that struck a building of the Christians. (R8)
4. `entry.tile` ("lived from the flood of 201 to the year 410"), `dates` ("c. 201 to c. 410") and `start` (200): the sources show a Christians' church building at Edessa in November 201 and do not say when the community began, so a start taken from the flood is the tree's choice, not the sources'. Also "the flood of 201" states as fixed a year the sources let us work out only as "about". Mark's call: it moves the entry on the map. (`Card-Handover.md`, Census leads)
5. `timeline`, period "About 201": three lines the handover sends to the card, if Mark wants them on the tradition's timeline: after the flood, a winter house at Tabara and a new palace at the spring (R14); in year 517, about 205, Abgar builds palaces in his own town (R20); in the one manuscript the chronicle opens with the flood record, before its year-list (R18).
6. `timeline`, period "The 100s" or a note on the "About 201" line: a later chronicle (about 846) sets a flood of Edessa that killed more than a thousand people beside year 465, about 154, and does not say whether it means this flood (R24). Contested against R1, R9, R17.
7. `timeline`, before the period: Abgar son of Ma'nu began to reign about 177 by Elias of Nisibis's list, and Severus in 193 (R22). It would need a line in the period that holds the 100s.

Not changed: `longDescription` (the locked tradition brief says only that a church stood about 201 and a flood broke into it, which the story agrees with), `shortDescription`, `relationsSummary`, `briefSources`, `modernWorks`, `quotationOriginals`.
