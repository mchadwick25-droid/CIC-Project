# Final check: The night the Daisan came (the Edessa flood of about 201)

**Verdict: FIX** (14 changes, below). Once they are applied, the card and the nine Entry-fields changes pass.

Read: `Engine/steps/card-check.md`, `Engine/Bar.md`, the five pages in `Engine/standard/`, `Engine/steps/card.md` and `Engine/kinds/story.md` (The card, M17; The tier, M18). Also the brief (`edessa-flood-201.brief.txt`), the card (`edessa-flood-201.card.json`), `Card_Edits.md`, `Source-Check.md`, `Plan.md`, `Research.md`, `Card-Handover.md`, and the `syriac-edessa-nisibis` entry in `cic-website/data/world-census.json` as it now stands. I opened these sources at the lines cited: `chronicle-of-edessa_cowper.txt` 30-67 and 250-256; `chronica-minora-pars-prior-versio-lat_guidi1903.txt` 542-600, 604-712, 1448-1466, 7300-7318, 9130-9165, 10700-10845 and 15376-15440; `elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` 4440-4502; and `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` 43585-43610.

## Findings

| # | Where | Bar | Finding |
|---|---|---|---|
| 1 | card, `teaser` | 2 | "drowning more than two thousand people" makes every death a drowning. The record says more than two thousand were killed, and that many of them drowned in their sleep (Cowper 53, "killed by that occurrence"; Guidi 637, "perierunt"). The source check found the same fault in the brief, and the brief now says "killed". |
| 2 | card, `caveat` | 30 | The plan sent "The guard's penalty in the two translations; Guidi's break (R28)" to the card. It is not on the card, and `Card_Edits.md` gives no reason for leaving it off. R28 is rated Contested, and the brief tells one side of it, Guidi's penalty. |
| 3 | card, `sources[0].note` | 30 | The plan sent "When the record was closed (R16)" to the card. It is not on the card, and no reason is given. |
| 4 | card, `quotationOriginals[4].uncertain` | 30 (census rule) | The quotation marks around "Again" enclose a word of our own rendering, not a source's own words. |
| 5 | card, `quotationOriginals[4].secondReading` | step 5 | Set to "minor". See the second readings below. |
| 6 | `Card_Edits.md`, Entry fields, item 2 | 30 | It says "the same replacement", but the sentence in `uncertain` is not the same as the one in item 1: it reads "the part where the people stood", where item 1 reads "the part of the church where the people stood". Item 2 must quote its own old text, so the release can apply it word for word. |
| 7 | `Card_Edits.md`, Entry fields, item 6, `reference` | 30 | The line's claim that there is one manuscript rests on Guidi's preface: "Chronicon tantum in Codice Vatic. Syr. CLXIII ... asservatur", with Assemani's change of order, at lines 562-565. Its note's claim that Assemani moved the record rests on Assemani's preface in Cowper's English: "put by us into their proper place" (line 32) and "I shall first restore the events to their own place and order" (line 36). The reference cites none of these lines. |
| 8 | `Card_Edits.md`, Entry fields, item 7, `text` | 7 | "Elias of Nisibis's list of the kings of Edessa" and "His list of the Roman emperors" make Elias the maker of the lists. Elias cites them. The Abgar entry comes from a "Series regum Edessae" (line 4447). The Severus entry comes from "Tempora regum Theonis" (line 4472). |
| 9 | `Card_Edits.md`, Entry fields, item 8 | 3, 1 | "The later chronicle names the Chronicle of Edessa among its sources" is not in the chronicle. It is the modern editor's list of the chronicle's sources, in the preface: "Inter fontes recensenda sunt ... Chronicon Edessenum" (Guidi 9152-9155). A claim that only a modern work makes stays off the card. (`Research.md` S5 has the same error.) |
| 10 | `Card_Edits.md`, Entry fields, item 9 | 30, 1 | "one with famous in place of holy" gives a Latin translator's word as the Syriac chronicle's own. "Famous" is Chabot's Latin, "vir praeclarus" (Guidi 7316). Jacob's chronicle has "vir sanctus" in Brooks's Latin (15387). The Syriac of neither is held. R26, the evidence for this item, says so ("Chabot's Latin has 'famous' ... the Syriac is not held"). |

Items 11 to 14 in the FIX list below keep `Card_Edits.md` in step with findings 2, 3 and 5.

## FIX

Each change is exact. The old text appears once in its file.

**1.** `edessa-flood-201.card.json`, `teaser`
- old: `drowning more than two thousand people`
- new: `killing more than two thousand people`

**2.** `edessa-flood-201.card.json`, `caveat`
- old: `neither says more than that the water struck it.`
- new: `neither says more than that the water struck it. They also differ on anyone who heard the water at night and raised no alarm: Guidi's Latin lays a penalty on him for scorning the king's order, and Cowper's English says the waters should drown his contempt. Guidi's Latin breaks off just before, so neither says what the guards were to do on hearing the water.`

**3.** `edessa-flood-201.card.json`, `sources[0].note`
- old: `and lodged in Edessa's archive.`
- new: `and lodged in Edessa's archive. It tells of the five years without taxes, so it may have been closed some years later; it does not say when.`

**4.** `edessa-flood-201.card.json`, `quotationOriginals[4].uncertain` (as it stands in the file)
- old: `\"Again\" in the rendering`
- new: `The word again in the rendering`

**5.** `edessa-flood-201.card.json`, `quotationOriginals[4]`
- old: `"lines": "57",` followed on the next line by `"secondReading": "same",`
- new: `"lines": "57",` followed on the next line by `"secondReading": "minor",`

**6.** `Card_Edits.md`, Entry fields, item 2
- old: `2. `uncertain`, "The flood and the church": the same replacement, ending "Guidi's Latin says they burst into the temple of the sacred house of the Christians." (R8)`
- new: `2. `uncertain`, "The flood and the church": replace the sentence "Guidi's Latin says they burst into its nave, the part where the people stood." with "Guidi's Latin says they burst into the temple of the sacred house of the Christians." (R8)`

**7.** `Card_Edits.md`, Entry fields, item 6, `reference`
- old: `lines 604-692; Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt line 39"`
- new: `lines 562-565, 604-692; Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt lines 32, 36, 39"`

**8.** `Card_Edits.md`, Entry fields, item 7, `text`
- old: `Elias of Nisibis's list of the kings of Edessa has Abgar son of Ma'nu begin to reign in this year. His list of the Roman emperors has Severus begin in the year 504.`
- new: `Elias of Nisibis, citing a list of the kings of Edessa, has Abgar son of Ma'nu begin to reign in this year. Citing another list, he has Severus begin to reign over the Romans in the year 504.`

**9.** `Card_Edits.md`, Entry fields, item 8
- old: `The later chronicle names the Chronicle of Edessa among its sources and tells no flood under Severus.`
- new: `The later chronicle tells no flood under Severus.`

**10.** `Card_Edits.md`, Entry fields, item 9
- old: `Two Syriac chronicles carry the same note, one with famous in place of holy.`
- new: `Two Syriac chronicles carry the same note; the Latin translation of one has famous in place of holy.`

**11.** `Card_Edits.md`, Fields, `caveat` row (follows FIX 2)
- old: `the building worded two ways; the later chronicle's flood about 154 | R16, R17 (one account, the king's, copied about 340 years later); `Research.md` Not held; R1, R17; R8; R24`
- new: `the building worded two ways; the penalty for raising no alarm worded two ways, and Guidi's break; the later chronicle's flood about 154 | R16, R17 (one account, the king's, copied about 340 years later); `Research.md` Not held; R1, R17; R8; R28; R24`

**12.** `Card_Edits.md`, Fields, `sources` row (follows FIX 3)
- old: `with the scribes' names as the record gives them (R16). No other source is told in the brief. |`
- new: `with the scribes' names as the record gives them (R16). S1's note says the record may have been closed some years later, and does not say when (R16, R15). No other source is told in the brief. |`

**13.** `Card_Edits.md`, Fields, `teaser` row (follows FIX 1)
- old: `| teaser | one sentence, written at this step |`
- new: `| teaser | one sentence, written at this step; "killing", since many, not all, drowned (R9) |`

**14.** `Card_Edits.md`, The quotes (follows FIX 5)
- old: `Every quote is six words or more, so the second reading is "same" in each case, from the blind reading of each rendering.`
- new: `Every quote is six words or more, so each is read blind. The card check sets the second reading: "same" for the first four, "minor" for the fifth.`

## The second readings (step 5)

Each rendering compared with the source checker's own, in `Source-Check.md`:

| Quote | The source checker | Second reading |
|---|---|---|
| out of its day and out of its month. | came neither on its day nor in its month | same |
| outside the city walls like a great sea, | the water rose like a great sea outside the city walls | same |
| the water came suddenly on many of them as they slept in the night, and they drowned. | on many of whom, as they slept at night, the waters came suddenly, and they drowned | same |
| was filled with the sound of mourning. | the city was filled with the sound of lament | same |
| No tax was asked of them for five years, until the city was full of people again and crowned with buildings. | no tax was asked of them for five years, until the city grew rich in people and was crowned with buildings | minor: "full of people again" for "grew rich in people". The checker calls it fair, and the account's own aim, to restore the city's former welfare (Cowper 57, Guidi 683-684), holds "again". The meaning is unchanged, so this is not a bar 8 finding. |

Counts: 4 same, 1 minor, 0 changes meaning.

Damaged scans: the Syriac is held only in Assemani's unreadable scan. But each `printed` is Cowper's English, a clean held print, and Guidi's Latin, a second held print, confirms each one. So the printed wordings stay on the card, and no `original` is given.

## What passes

- **Quotes (step 4).** Each `modern` is the brief's span, character for character. Each `printed` stands as one run at Cowper 53 or 57 (I read it at the file and confirmed it with the validator's check). Each Guidi line number in `uncertain` is right: 619-620, 625, 637-638, 638-639 and 686-687.
- **Fields.** `title` matches `edessa-flood-201.titles.txt`. `when` "c. 201" is held: year 513, November, worked out as the date rule allows. `verification` uses the census's wording, and the caveat says that the texts read were translations. The `sources` and the `modernWorks` hold (each line says what the work covers). With FIXes 1 to 5 applied, the teaser and the caveat meet bars 1 to 9. The caveat's sentence on the Chronicle of 846 is held at Guidi 10711-10715. Under Severus (10780-10838) that chronicle tells no flood.
- **Tier (M18).** Tier 1 holds. The story stands on one documentary record that its named scribes signed (Cowper 59, Guidi 687-690), written at the time and lodged in the archive. It is not community tradition collected (tier 2), not hagiography or attributed tradition (tier 3), and not a reconstruction (tier 4). That the chronicler who copied it is anonymous does not change this, because the story takes the signed record.
- **Entry-fields changes.**
  - Item 1 is held at Guidi 635-636: "in templum (h. e. partem ecclesiae ubi populus locum habebat) aedis sacrae Christianorum irruperunt". The words in brackets are the editor's gloss.
  - Item 3 is held by R8. The old sentence was a modern judgment.
  - Item 4 is held at Cowper 57 and Guidi 677-683.
  - Item 5 is held at Cowper 61 and Guidi 712. That it is the same Abgar follows by plain counting from Elias, whose next king of Edessa begins in year 530 (line 4500).
  - Item 6, with FIX 7, is held: Cowper 39, Guidi 604-692, and the prefaces.
  - Item 7, with FIX 8, is held at Elias 4447-4473. "About 177" and "193" are right for years 489 and 504.
  - Item 8, with FIX 9, is held at Guidi 10711-10715.
  - Item 9, with FIX 10, is held at Jerome 43602-43603, which sits between Macrinus's accession and his death, so "about 218" is right. It is also held at Guidi 7316 and 15383-15387.
  - Each new line was checked against the whole timeline and is not already there.
  - The order is time order: in "The 100s", about 154, then about 177, then the Tatian line. In "About 201", the flood, the record, "After the flood", year 517, the four floods, then the manuscript line.
  - Period headlines: "About 201" ("A flood at Edessa breaks into the Christians' church") still holds with Guidi's wording. "The 100s" needs no change.
- **Nothing unlisted.** `Card_Edits.md` lists every field the item carries and every change to the entry. The item adds no field beyond `text`, which the release sets.
- **Plan items.** These six are placed: R14 (item 4), R20 (5), R18 (6), R22 (7), R24 (the caveat and item 8), and R23, R26 and R27 (9). R1/R17 and the Syriac not being held are in the caveat. R8's wording is in the caveat and items 1 and 2. These are given a reason: the 9000 (R9), because the quote it touches reads two thousand, and the later floods of R17, which are on the waiting list, with the flood of 303 already on the timeline. After FIXes 2 and 3, R28 and R16 are placed.
- **Census rules.** American spelling throughout. No audit file, review or ruling is named. Modern works are kept apart, each with what it covers. A census copy with the story item, the nine changes and FIXes 1 to 10 applied passes `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree` with 0 errors.

## Notes, not blocking

- Item 4's note, "The chronicle says nothing of the Christians' church being rebuilt", only says what is missing. It guards against a Do not say wording (R8, R14), and bar 17 is outside the card check's bars.
- `Research.md` S5 says that the Chronicle of 846 "names the Chronicle of Edessa among its sources". That is the editor's preface, not the chronicle. The same error is behind finding 9.
