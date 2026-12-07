# Final check: the Alexandrian Catechetical tradition

**FIX.** 14 changes, all in `alexandria-catechetical.card.json`. The brief, the census and `Card_Edits.md` need none.

A scratch census with the card merged in and the four readings below set passes `node tools/validate-census.mjs` with 0 errors. That run checked each printed wording, each original and each timeline reference at its file and lines.

## 1. Each quote's `secondReading` (step 5)

The card carries no `secondReading`, so each is added. Each rendering equals the brief's (step 4). Each is compared with the source checker's own rendering in `Source-Check.md`.

| Quote | Source checker | Brief | Reading |
|---|---|---|---|
| R17 | "The all-kind Word first urges us, then trains us, and last of all teaches us." | "The kind Word first urges us on, then trains us, and last of all teaches us." | minor: "all" is dropped |
| R55 | "...visited the sick without guarding themselves, served them without tiring, and cared for them in Christ." | "...visited the sick without fear, and cared for them without stopping, serving them in Christ." | minor: ἀφυλάκτως is "without guarding themselves", and the brief follows the printed "fearlessly" |
| R21 | "Its handbook, rough and divine at once..." | "Its handbook, plain and divine at once..." | minor: "plain" for "rough" |
| R35 | "If the reasoning won, we were not ashamed to be persuaded and agree." | "If the argument convinced us, we were not ashamed to change our minds and agree with others." | same |

None changes meaning.

1. Old: `"lines": "18726-18729",` New: `"lines": "18726-18729",` + newline + `   "secondReading": "minor",`
2. Old: `"lines": "41084-41087",` New: `"lines": "41084-41087",` + newline + `   "secondReading": "minor",`
3. Old: `"lines": "26369-26372",` New: `"lines": "26369-26372",` + newline + `   "secondReading": "minor",`
4. Old: `"lines": "41368-41369",` New: `"lines": "41368-41369",` + newline + `   "secondReading": "same",`

## 2. Timeline lines their sources do not hold (bars 30, 7, 3, 1)

5. **Bar 7.** Eusebius gives the twelve years to Agrippinus, not Julian (npnf201 28474-28479: "after Agrippinus had held the office for twelve years").
   Old: `after Agrippinus, and holds the office twelve years.`
   New: `after Agrippinus had held the office twelve years.`

6. **Bar 7.** The chair "preserved there until the present" is the chair of Jerusalem (Hermon, npnf201 43146-43154), not Alexandria's.
   Old: `"text": "Eusebius writes that the apostolic chair at Alexandria has been preserved there until the present, down to the persecution in his own day.",`
   New: `"text": "Eusebius, listing the bishops of his own time, writes of the persecution in his own day.",`

7. **Bar 3.** R47 gives no date for the Exhortation. The research rates modern dates for Clement's works Dominant Modern Reconstruction (Not for the brief). The other Clement lines say "date unknown".
   Old: `"when": "late second century",`
   New: `"when": "date unknown",`

8. **Bar 30.** The widow's sale stands at evetts 11721-11723, past the cited lines.
   Old: `lines 11716-11720;`
   New: `lines 11716-11723;`

9. **Bar 1.** No source says what Eusebius knew. The source shows only that he does not tell it.
   Old: `"note": "A hostile writer about 150 years on. Eusebius knows nothing of it.",`
   New: `"note": "A hostile writer about 150 years on. Eusebius does not tell it.",`

10. to 12. **Bar 30.** Lines 105 to 107 of the timeline are the Arsinoe events. They are dated "while Dionysius was bishop", yet line 106's note and `uncertain` 7 both say no held source tells whether he was yet bishop. R33 gives no date: Dionysius says only "When I was in the district of Arsinoë". The lines take the card's own stated uncertainty. Lines 102 to 104 stay, since they date what he wrote in a book that S9 places while he was bishop.
   - Old: `"when": "while Dionysius was bishop",` + newline + `     "text": "Dionysius sits with the elders` New: `"when": "date unknown",` + newline + `     "text": "Dionysius sits with the elders`
   - Old: `"when": "while Dionysius was bishop",` + newline + `     "text": "Dionysius writes that they held back` New: `"when": "date unknown",` + newline + `     "text": "Dionysius writes that they held back`
   - Old: `"when": "while Dionysius was bishop",` + newline + `     "text": "Coracion, who led that teaching` New: `"when": "date unknown",` + newline + `     "text": "Coracion, who led that teaching`

## 3. The card's own text (bar 7)

13. `uncertain` 3 gives the name Theotecnus to Pamphilus. Photius's summary prints it (photius 11481-11485, "It is said"), and the timeline's own note rightly says "Photius writes Theotecnus".
   Old: `and calls the bishop Theotecnus where Eusebius writes Theoctistus.`
   New: `and Photius names the bishop Theotecnus where Eusebius writes Theoctistus.`

## 4. Census rules (`modernWorks`)

14. Bardy's article appeared in 1937, in Recherches de science religieuse 27. A bibliographic index lookup confirms it. 1932 is wrong.
   Old: `"year": "1932",`
   New: `"year": "1937",`

## Held, with no change

- Item 1: every `Card_Edits.md` row checks out against its rows and lines. This includes the `voices[0]`, `legacy`, `floorNote`, aliases, topic, tile and `sources[2]` edits. The kept "not found" claims are listed, as `steps/card.md` allows.
- Item 2: a diff against the census entry shows no change that is not listed.
- Item 3: every plan item sent to the card is on it (R5, R10/R39, R11/R45, R46, R77, R14/R81/R82, R51/R92, R103/R105/R112, R30-R36). Told elsewhere is under `connections`, one home each.
- Item 4: all four renderings match the brief word for word. The printed and original wordings stand at their lines, as the validator confirms. The Greek of R35 is the Schwartz scan with its faults named, McGiffert's English confirms it, and the census already keeps it that way.
- Item 6: the other timeline lines and all eight period headlines were tested against their lines and hold. The spot-reads covered Pantaenus, the bee, Alexander, the five pupils, Potamiaena, VI.8, Photius, Epiphanius, the History of the Patriarchs, Cephro, Peter, Rufinus, Palladius, Jerome and the council of 553.
- Item 7: the short description names the tree's own label. Quotation marks surround only source words, no audit file or ruling is named, and spelling is American.
