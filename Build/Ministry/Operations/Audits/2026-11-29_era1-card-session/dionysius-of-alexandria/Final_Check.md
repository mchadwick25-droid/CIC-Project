# Final check: Dionysius of Alexandria

Review 3 of 3. Kind: person, era 1. The brief is settled and approved; this run checks the quotes and the card brought into the new layout.

## Blind renderings

Rendered from the printed English at the lines given (the requests name no original language). The scan is clean at each passage.

**dionysius-of-alexandria-01** (npnf201, lines 37729-37733, 48 words): "Then I understood why they had come. I cried out, begging and pleading with them to go away and leave us alone. And I asked them, if they wanted to do me any kindness, to get ahead of the men who were taking me away and cut off my head themselves."

**dionysius-of-alexandria-02** (anf06, lines 8119-8124, 56 words, ending at "brother of James"): "So I do not deny that this man was called John, and that this book was written by a John. I also agree that it was the work of a holy and inspired man. But I could not easily agree that this was the apostle, the son of Zebedee, the brother of James."

**dionysius-of-alexandria-03** (npnf201, lines 41108-41110, 21 words): "so that this kind of death, because of the great devotion and strong faith it showed, seemed to fall short of martyrdom in nothing."

## Quotes

Each "our wording" in `Second_Reading_Key.md` stands word for word in the brief and equals its card entry's `modern`. Each `printed` wording was read verbatim at its file and lines (npnf201 37729-37733; anf06 8119-8124, ending at "the brother of James,"; npnf201 41108-41110). The second prints named in each `uncertain` (anf06 10873-10877 and 11516-11521; npnf201 41453-41457) read as the card quotes them. No quotation is under six words, so none is "checked at card".

| id | rating | reason |
|---|---|---|
| dionysius-of-alexandria-01 | SAME | "act before the men leading me away" is "anticipate those who were carrying me off"; "do a kindness" is "benefit me"; the order of the clauses moves, the sense does not. |
| dionysius-of-alexandria-02 | MINOR | "I will not dispute" for "I do not deny", "For I agree" for "And I admit further", "inspired by God" for "inspired"; the card's note gives the Greek basis for each, and the listener hears the same grant and the same refusal. |
| dionysius-of-alexandria-03 | MINOR | "which came from great devotion" for "through the great piety ... it exhibited": a death that came about through devotion, against one that showed it; the judgment, nothing short of martyrdom, is the same. |

Counts: SAME 1, MINOR 2, MEANING 0.

Card `secondReading` for release: [0] "same", [1] "minor", [2] "minor". No `original` to correct (the card prints the English alone, as the damaged Greek scan requires).

## What changed (the brief)

The brief is settled and unchanged in this session, so no sentence is marked. Heard once as the listener against the card (bar 27): the card's dates (about 247; about 264 or 265), the flight, the Revelation, the quarrel over the Son, the plague and Athanasius's answer all agree with the brief, and nothing on the card contradicts or outruns it. No finding.

## The card

Read with `Card_Edits.md` and `Card.existing.json`. A field-by-field diff of the two cards shows every change listed in `Card_Edits.md` and nothing else moved: shortDescription, briefSources, timeline and legacy.traces added; datesNote, otherNames[0], keyWorks[1].about, legacy.remembered[0]-[2], uncertain[2], [5] and [8], four uncertain lines added, three titles in sources.about and the Trullo entry, briefReferences[4], and `secondReading` removed from all three quotations. Every other field is word for word.

Census rules: allowed keys only; three `quotationOriginals` for the brief's three quoted spans; every cited file is in `sources`; no audit named; `tools/validate-census.mjs` on a scratch census copy with the second readings set gives 0 errors; `tools/check_spelling.py` finds no British spelling. `briefReferences` all name what the brief still tells.

Each changed or added field, each timeline line and each headline was read against its cited lines (EUS, ATH, BAS, JER, RUF, C7). All hold except one:

1. **BLOCKING, bar 27 (and bar 1).** keyWorks[1].about says Nepos "taught that Christ would reign on this earth a thousand years in bodily luxury". Neither cited source names Christ: Eusebius has "a certain millennium of bodily luxury upon this earth" (npnf201 41288-41292), and Jerome "a thousand years reign in the body" (npnf203 40842-40880), with no one named as reigning. The card's own timeline line keeps to Eusebius.
   - File: `dionysius-of-alexandria.card.json`, keyWorks[1].about
   - Old: `against Nepos, a bishop in Egypt who taught that Christ would reign on this earth a thousand years in bodily luxury, with his study of who wrote the Revelation of John, the last book of the Bible`
   - New: `against Nepos, a bishop in Egypt who taught that there would be a thousand years of bodily luxury on this earth, with his study of who wrote the Revelation of John, the last book of the Bible`

Entry fields: teaser unchanged and held (Valerian persecution, EUS 40128-40174); dates, start and end unchanged; the three `modernWorks` (McGiffert 1890, Robertson 1892, Jackson) are the editions' own notes moved from the old source titles, each note saying what it covers. They pass.

Notes (optional, not findings):
- Timeline, "Under Decius", line 1 note: McGiffert says Sabinus "seems to have been prefect of Egypt" (npnf201 37645-37647). Old: `McGiffert takes Sabinus to be the prefect of Egypt (lines 37645-37649).` New: `McGiffert says Sabinus seems to have been the prefect of Egypt (lines 37645-37649).`
- `Card_Edits.md` section 1 numbers the quotes in an order that differs from the card (it calls the plague quote "quote 2" at 41106-41110 and the Revelation quote "quote 3"); the card itself is right. Noted only.

## Verdict

**FIX.** One card change, given above (keyWorks[1].about), applied word for word, plus the three `secondReading` values for release. No quote changes meaning, and the brief stands as settled.
