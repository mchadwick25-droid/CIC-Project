# Card edits: The night the Daisan came (the Edessa flood of about 201)

The story has no card of its own. Its item is made for `documentedStories` on `syriac-edessa-nisibis` in `cic-website/data/world-census.json`, which holds none yet. `edessa-flood-201.card.json` is the item without `text`; the release adds the brief as `text`, one part, final newline removed. Row numbers are those of `Research.md`. Nothing in the census was edited.

## Fields

| Field | Value | Evidence |
|---|---|---|
| title | The night the Daisan came | `edessa-flood-201.titles.txt` |
| when | c. 201 | R1, R17: year 513 of the Greeks, Second Tishrin, worked out to about 201 by the Dates table. No modern scholar's year. |
| tier | 1 | Under `kinds/story.md`, The tier: the story stands on one text with named authors, the archive record signed by the scribes Mar Yahab bar Shemesh and Qayoma bar Magartat (R16), which a chronicler of Edessa copied whole. It is not a collection (tier 2), a hagiographic or attributed tradition (3) or a reconstruction (4). The copier is anonymous, but the story takes the signed record, not his own entries. |
| verification | checked directly against the primary text | the census's own wording, as on the Nicaea item. The Syriac is not held, so the text checked is Cowper's English and Guidi's Latin. |
| teaser | one sentence, written at this step; "killing", since many, not all, drowned (R9) | stands on R4 to R7, R9, R10, R12, R15 and nothing else |
| caveat | one account and whose it is; Cowper's English and Guidi's Latin, not the Syriac; the year worked out; the building worded two ways; the penalty for raising no alarm worded two ways, and Guidi's break; the later chronicle's flood about 154 | R16, R17 (one account, the king's, copied about 340 years later); `Research.md` Not held; R1, R17; R8; R28; R24 (told as the chronicle's own words allow: it does not say whether it means this flood). The scan's "9000" (R9) is not told: the quote it touches reads two thousand. |
| sources | two: the archive record of the flood (S1); the Chronicle of Edessa (S2) | `Card-Handover.md`, Sources this brief stands on: the two the brief stands on, with the scribes' names as the record gives them (R16). S1's note says the record may have been closed some years later, and does not say when (R16, R15). No other source is told in the brief. |
| quotationOriginals | five, one for each quoted span of the brief | below |
| modernWorks | Cowper's translation; Guidi's edition (kept; the map shows them under the sources) | editions the quotes were rendered from and checked against (`standard/rigor.md`: a tool, never a witness). One line each on what it covers, none on what it argues. |
| briefReferences | left out | Nicaea's item carries them in place of `sources`, to name where its passages sit. This item has `sources`, and each quote carries its file and lines. |

## The quotes

Each `modern` is the brief's own span, copied from `edessa-flood-201.brief.txt`. Each `printed` was copied from the file and line cited (`cic/texts/chronicle-of-edessa_cowper.txt`) and found there as one run of text. The Syriac is not held, so no `original` is given; Guidi's Latin is named in each `uncertain` note, with its lines, as the check. Every quote is six words or more, so each is read blind. The card check sets the second reading: "same" for the first four, "minor" for the fifth.

| modern (the brief) | printed (Cowper) | lines |
|---|---|---|
| out of its day and out of its month. | the Daisan (river) came, neither in its day, nor in its month. | 53 |
| outside the city walls like a great sea, | the waters rose like a great sea beyond the walls of the city. | 53 |
| the water came suddenly on many of them as they slept in the night, and they drowned. | upon many of whom as they slept in the night the waters came suddenly, and they were drowned, | 53 |
| was filled with the sound of mourning. | and the city was filled with the sound of lamentation. | 53 |
| No tax was asked of them for five years, until the city was full of people again and crowned with buildings. | and tribute was not demanded from them for five years, until the city was enriched with men, and was crowned with buildings. | 57 |

The brief no longer quotes the church line (R8), so it has no entry.

## Told elsewhere, and what this item holds

The story item is the story's card (`kinds/story.md`, The card). It holds R24 in the caveat. The other pieces the handover sends to "the card" become changes to the Syriac card, below. R19, R21, R25 and R29 have their homes on other entries and are not touched. R17's later floods wait on the list in `Card-Handover.md`; the 303 flood is already on the timeline.

## Entry fields

Changes the `syriac-edessa-nisibis` entry's fields need because of this story, checked against the census as it now stands (the tile already reads "Syriac-speaking Christians had a church in Edessa by about 201, when the city's chronicle tells of a flood", and 200 stays as the placing year, so nothing is listed for them). Listed, not made. Lines are in the shape of the entry's own timeline lines. Each new line was checked against the whole timeline and is not already there. The timeline already holds Bardaisan's birth (R19), Qona's church about 313 (R21) and the second flood about 303.

1. Period "About 201", line 1, `note`: replace the sentence "Guidi's Latin says they burst into its nave, the part of the church where the people stood." with "Guidi's Latin says they burst into the temple of the sacred house of the Christians." "Nave" is the editor's bracketed gloss of Guidi's "templum", which the research keeps out. (R8)
2. `uncertain`, "The flood and the church": replace the sentence "Guidi's Latin says they burst into its nave, the part where the people stood." with "Guidi's Latin says they burst into the temple of the sacred house of the Christians." (R8)
3. `sources`, "The Chronicle of Edessa", `note`: replace "Its entry on the flood of about 201 is the first dated notice of the Christians' church at Edessa." with "Its entry on the flood of about 201 tells of a building of the Christians struck by the water." The old sentence is a modern judgment. (R8)
4. Period "About 201", new line after "at the time" (the scribes' line), before the four-floods line. (R14)
   - when: "After the flood"
   - text: "King Abgar has a winter house built for himself at Tabara, and lives there all winter. In summer he comes down to a new palace built for him at the head of the spring. His nobles build houses near him, in the upper market called Beth Sahraye."
   - reference: "Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt line 57; Chronicle of Edessa, Latin, cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt lines 677-683"
   - note: "The chronicle says nothing of the Christians' church being rebuilt."
5. Period "About 201", new line right after item 4's. (R20)
   - when: "\"the year 517\" of the Greeks"
   - text: "Abgar builds palaces in his own town."
   - reference: "Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt line 61; Chronicle of Edessa, Latin, cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt line 712"
   - note: "Worked out to about 205. Cowper's English has one palace in his citadel, with a question mark over the word. Guidi's Latin has palaces in his own town. The line names Abgar only; the flood record names him as the son of Ma'nu."
6. Period "About 201", new last line, after the four-floods line. (R18)
   - when: "date unknown"
   - text: "In the one manuscript, the chronicle opens with the flood record. Its list of years begins after it: \"In the year 180 kings began to rule in Edessa.\""
   - reference: "Chronicle of Edessa, Latin, cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt lines 562-565, 604-692; Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt lines 32, 36, 39"
   - note: "Assemani, and so Cowper, set the flood record in year order. Guidi keeps the manuscript's order."
7. Period "The 100s", new line after "The chronicle records that Bardaisan was born." (about 154) and before the Tatian line. About 177 falls between them. (R22)
   - when: "\"the year 489\" of the Greeks"
   - text: "Elias of Nisibis, citing a list of the kings of Edessa, has Abgar son of Ma'nu begin to reign in this year. Citing another list, he has Severus begin to reign over the Romans in the year 504."
   - reference: "Elias of Nisibis, Chronography, cic/texts/elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt lines 4447-4473"
   - note: "Elias wrote at Nisibis more than eight hundred years later, from older lists he names. Worked out to about 177 for Abgar and 193 for Severus."
8. `uncertain`, new item after "The flood and the church", for the later chronicle's flood. The timeline does not take it, because the chronicle does not say it means this flood and a dated line would tell it as a second event. (R24)
   - "A second flood. A chronicle finished about 846 tells of a flood of Edessa in those times, set beside the year 465 of the Greeks, which is about 154, and says it killed more than a thousand people. The Chronicle of Edessa dates its flood to November of the year 513, about 201, and counts more than two thousand dead. The later chronicle tells no flood under Severus. It does not say whether it means the same flood."
9. `uncertain`, new item after item 8, for Africanus's Abgar. It stays off the timeline: the note names no flood and no faith, and a dated line would place it at the wrong event. As an open question it states the limit and tells nothing as fact. (R23, R26, R27)
   - "Abgar, the holy man. Julius Africanus, as Jerome carries him, says that Abgar, a holy man, reigned at Edessa. The note sits beside the reign of Macrinus, about 218. Two Syriac chronicles carry the same note; the Latin translation of one has famous in place of holy. None says which Abgar is meant or what holy meant, and none names the flood or says he was a Christian."

Checked on a census copy with the story item and changes 1 to 9 applied: `node tools/validate-census.mjs` gives 0 errors.

Not changed: `longDescription` (the locked tradition brief says only that a church stood about 201 and a flood broke into it, which the story agrees with), `shortDescription`, `relationsSummary`, `briefSources`, `modernWorks`, `quotationOriginals`, the tile, `dates` and `start`.
