lines checked 56; held 47; not held 9; headlines checked 14; headlines held 13; card findings 3

# Timeline check: Dionysius of Alexandria

Checked: `dionysius-of-alexandria.card.json` against `Card.existing.json`, `Card_Edits.md`, the brief, `Outline.md` and `Source_Sheet.md`. Each source was opened only at the lines cited. EUS = `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, ATH = `cic/texts/npnf204_athanasius-select-works-letters.xml`, C7 = `cic/texts/npnf214_seven-ecumenical-councils.xml`. Periods are in time order. Every line has its reference after the point. Each period names its witness once at its head, and notes appear where there is a wonder, a contested point, a late source or a worked-out year. The 9 lines not held are 1 in finding 1, 1 in finding 2 and the 7 plague lines in finding 3. The headline not held is the plague period's date (finding 3); all 14 headline texts hold.

## Timeline findings

### 1. Bar 1 (and 2): who gave the books their title

- Card, timeline period "The quarrel over the Son", line 5: "Dionysius of Alexandria answers at once with his books, which Athanasius gives the title \"a Refutation and a Defence.\""
- Source: ATH 29881-29883 (On the Opinion of Dionysius 13): "And the latter straightway wrote back, and inscribed his books 'a Refutation and a Defence.'" Dionysius gave the books their title. Athanasius only reports it.
- Change. Old: `Dionysius of Alexandria answers at once with his books, which Athanasius gives the title \"a Refutation and a Defence.\"` New: `Dionysius of Alexandria writes back at once, and inscribes his books \"a Refutation and a Defence.\"` (The rest of the line, the reference and the note stay as they are.)

### 2. Bar 7: the emperors' command moved from the place onto the ban

- Card, timeline period "Trial and exile, and the answer to Germanus", line 2: "In the record of the hearing that he copies, the order is given that it shall by no means be permitted Dionysius or any others, by the command of the emperors, to hold assemblies or to enter the so-called cemeteries."
- Source: EUS 40219-40222 (VII.11.10): "But ye shall be sent into the regions of Libya, to a place called Cephro. For I have chosen this place at the command of our sovereigns, and it shall by no means be permitted you or any others, either to hold assemblies, or to enter into the so called cemeteries." The prefect says the emperors' command is the reason he chose the place. The card puts that command onto the ban.
- Change. Old: `In the record of the hearing that he copies, the order is given that it shall by no means be permitted Dionysius or any others, by the command of the emperors, to hold assemblies or to enter the so-called cemeteries.` New: `In the record of the hearing that he copies, the prefect says he has chosen Cephro at the command of the emperors, and that it shall by no means be permitted Dionysius or any others to hold assemblies or to enter the so-called cemeteries.`

### 3. Bar 4: "About 263" rests on one editor's reckoning

- Card, timeline period "War, then plague": period `when` "About 263", and `when` "About 263" on all seven lines.
- Source: EUS 41026-41031 (VII.22.1). Eusebius gives no year, only "After these events a pestilential disease followed the war, and at the approach of the feast he wrote again". The year is McGiffert's: "This letter seems to have been written shortly before Easter of the year 263; for the festal epistle to Hierax ... was written while the war was still in progress (i.e. in 262)". That is the editor's own reckoning from his own dating of the war. It is not a year the old sources fix, it is not rated Widely Accepted (the outline's Setting marks it "editor's date"), and it is not worked out by plain counting from a reign. Part 1's date rule says such a date "is told as roughly as the old sources allow ... or left out". The card's own Card_Edits §4 withholds "257" and "about 260" on the same ground.
- Change. Old: period `"when": "About 263"`. New: `"when": "After the war"`. Old: each of the seven lines' `"when": "About 263"`. New: `"when": "After the war"`. Keep line 1's note ("Eusebius gives no year here. McGiffert dates the letter shortly before Easter of 263 (lines 41028-41031).") as it is: it credits the year to the editor. Update `Card_Edits.md` §3 to match: remove "about 263 for the plague letter;" from the list of "About" dates and add "After the war" to the record's phrases.
- For routing: the settled brief also says "When plague came, about 263". That is outside this card check.

## Card findings (final-check section 4)

### 4. Bar 27 (item 2): a field changed that Card_Edits.md does not list

- Card, `legacy.remembered[0]`: "Eusebius calls him the great bishop of Alexandria." The starting card reads "Eusebius calls him the great bishop of the Alexandrians." `Card_Edits.md` §3 says "Left as it was: ... legacy.remembered[0], [3] and [4]".
- Source: EUS 39132-39134 (VII, introduction): "the great bishop of Alexandria, Dionysius". The new wording holds, and the old wording does not appear in EUS. So the change itself is right, but it is not listed.
- Change, in `Card_Edits.md`. Add a row to the §2 table: `| legacy.remembered[0] | "the great bishop of the Alexandrians" | "the great bishop of Alexandria" | EUS 39132-39134 (the old wording is not in the file) |`. In §3 "Left as it was", old: `legacy.remembered[0], [3] and [4]`. New: `legacy.remembered[3] and [4]`. The card stays as it is.

### 5. Bar 27 (item 5): a claim listed as not found is held

- `Card_Edits.md` §5: "keyWorks[0], \"the lapsed\": no held line says he wrote on the lapsed. EUS 38975-38979 says only that a different letter was \"possibly\" an argument about them, and that letter is lost."
- Source: EUS 38944-38951 (VI.46.1), in Eusebius's own text, not the note: "He wrote also an epistle to the brethren in Egypt on Repentance. ... In this he sets forth what seemed proper to him in regard to those who had fallen, and he describes the classes of transgressions." So the card's "the lapsed" is held. The card stays as it is.
- Change, in `Card_Edits.md` §5. Old: `keyWorks[0], "the lapsed": no held line says he wrote on the lapsed. EUS 38975-38979 says only that a different letter was "possibly" an argument about them, and that letter is lost. "Rebaptism" is held: JER 40842-40846. Left in place.` New: `keyWorks[0], "the lapsed": held. EUS 38944-38951 (VI.46.1): his letter to the brethren in Egypt on Repentance sets out "what seemed proper to him in regard to those who had fallen". "Rebaptism" is held: JER 40842-40846. Left in place.`

### 6. Bar 27 (item 4): a cited old-source file is missing from `sources`

- The card cites C7 (`cic/texts/npnf214_seven-ecumenical-councils.xml`, lines 26731-26744) in the timeline period "His canons sealed by a council" and in `legacy.traces[2]`. C7 is in neither `sources.ownWords` nor `sources.about`.
- Source: C7 26742-26744 (Council in Trullo, canon 2): "the Canons [i.e. the decretal letters] of Dionysius, formerly Archbishop of the great city of Alexandria".
- Change, in the card's `sources.about`: add after the Chronicle entry `{"title": "Canons of the Council in Trullo, canon 2", "author": "Council in Trullo", "date": null, "language": "English translation", "file": "cic/texts/npnf214_seven-ecumenical-councils.xml"}`. List it in `Card_Edits.md` §3 under **sources**.

## Items checked and held (no finding)

- Each other `Card_Edits.md` edit holds at its evidence: remembered[1] and [2] (BAS 23712-23721 and the note at 14429-14437), uncertain[5] "earlier" (EUS 40361-40380, 40350-40351, 40402-40405), briefReferences[4], datesNote (EUS 37071-37080, 41901-41913), otherNames (EUS 39133, BAS 34882), keyWorks[1] (EUS 41288-41292, JER 40842-40880), legacy.traces, the uncertain additions, the source titles, and secondReading. Every other field matches the starting card word for word.
- No modern view is stated as the card's own content. Every view of McGiffert, Robertson, Jackson and Lumper is credited to its author, and the three modern works go to the entry's `modernWorks` with notes on what they cover.
- briefReferences: each entry is still told by the brief. There are three quotationOriginals, one for each quote in the brief. All card keys are allowed by `tools/validate-census.mjs`. Spelling is American; "Defence" appears only in printed titles. No audit file is named on the card.
