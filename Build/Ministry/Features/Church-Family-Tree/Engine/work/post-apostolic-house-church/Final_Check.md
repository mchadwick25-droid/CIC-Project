# Final check: Post-Apostolic Household-Church Christianity (the Scattered Households)

**FIX: 4 findings, 6 changes.**

## What holds

- **Quotes (check 4).** The card has five quotes, the same five the brief speaks. Each `modern` matches the brief word for word. Each `printed` matches its file and lines: anf01 29309-29311, 2775-2777, 8503-8504 and 3990-3992, and anf07 12966-12968. The Greek given beside three of them is at its lines: gebhardt 1347-1348 and 745-746, and lake 393-394.
- **Second readings (check 5).** Compared with the source checker's own renderings in `Source-Check.md`:
  - Justin at his trial: minor (the bath's name is left out and "bath" becomes "baths").
  - Diognetus 6: same.
  - Ignatius to Smyrna: same.
  - Didache 9: same.
  - Polycarp at his trial: same.

  The prefilled values stand. No quote changes meaning.
- **Plan items (check 3).** Every item the plan and the handover sent to the card is on it:
  - Dates: R86 at 1.1, R52 at 11.2, R64 at 10.1, R42 at 13.6, R80 at 17.1, R77 at 19.1.
  - R5, R58 and R69 at 2.6, 10.3 and 18.1, and R24 at 7.3 and 7.4.
  - R31 at 7.11, R2 and R4 at 2.2 and 2.4, R109 at 18.2.
  - R59 to R63 at 10.4 to 10.9, R107 at 8.2, R33 at 8.3, R28 at 7.7.
  - R83 at 14.5 and 14.6, R68 at 14.4, R89 at 6.1, R84 at 16.2 and 16.3, R25 at 7.5, R36 at 8.4.
  - R29, R14, R101, R105, R96 and R27, and R46, R45, R76, R47 and R8.
  - The manual's rows at 3.6 to 3.13, R9 at 2.10, R108 at 7.10, R98 at 5.2.
  - The tree's label, under Open questions.
- **Timeline lines (checks 1 and 6).** I read every added and changed line against its cited lines, and each holds. The lines kept from the old card are unchanged, and I compared the old and new timelines field by field: 36 lines are kept exactly, and 17 are changed, as `Card_Edits.md` lists them. Each confidence value matches the research row it stands on: R86, R103, R52, R42, R80, R77 and R69. Domitilla (1.2) is told in the wording the research's Do not say list allows.
- **Census rules (check 7).**
  - No modern work is named for its argument.
  - The short description says the name is the tree's own.
  - Quotation marks stand only around source wording, and each such phrase was found at its lines.
  - No audit file, review or ruling is named. No British spelling was found.
  - `directLine` matches the census edges.
  - A copy of the census with the brief and the card fields passes `node tools/validate-census.mjs`: 0 errors, and 4 warnings on other entries.

## Findings and changes

### 1. Bar 30 (bar 7): a period date the source does not hold

Period 14 is dated "When Soter was bishop of Rome". Two of its lines do not fall in Soter's time:

- 14.1: Hegesippus stays at Corinth on his way to Rome.
- 14.2: Hegesippus's words on every succession.

Hegesippus says he came to Rome and "remained there until Anicetus", and then names Soter and Eleutherus as later bishops (`npnf201_eusebius-church-history-life-of-constantine.xml` 24641-24644, 24716-24717). A reader would take his visit to be in Soter's time. Line 14.3 keeps its own date, "when Soter was bishop of Rome".

**Change 1.** File: `post-apostolic-house-church.card.json`

Old:
```
   "when": "When Soter was bishop of Rome",
```
New:
```
   "when": "Date unknown; Dionysius wrote while Soter was bishop of Rome",
```

**Change 2.** File: `Card_Edits.md`

Old:
```
| 14 | When Soter was bishop of Rome | Visitors and letters pass between Corinth and Rome | kept |
```
New:
```
| 14 | Date unknown; Dionysius wrote while Soter was bishop of Rome | Visitors and letters pass between Corinth and Rome | when: "When Soter was bishop of Rome" to "Date unknown; Dionysius wrote while Soter was bishop of Rome". Hegesippus came to Corinth on his way to Rome, stayed there until Anicetus, and names Soter and Eleutherus after him (npnf201 lines 24641-24644, 24716-24717) |
```

### 2. Bar 30: a change `Card_Edits.md` does not list (Open questions)

The old fourth item, "Pliny's account is a hostile outsider's…", gained two sentences on the card: "His word for the women is ministrae, servers. The translator's English calls them deaconesses." `Card_Edits.md` says only the third and fifth items changed. The evidence for the new words is R88 and Do not say ("Two deaconesses").

**Change 3.** File: `Card_Edits.md`

Old:
```
The five old items stay in their old order. Changed: the third gains "Eusebius dates the start of Clement's time, and the letter gives no year"; the fifth gains "Each side held its custom to be the older one".
```
New:
```
The five old items stay in their old order. Changed: the third gains "Eusebius dates the start of Clement's time, and the letter gives no year"; the fourth gains "His word for the women is ministrae, servers. The translator's English calls them deaconesses." (R88; Do not say, "Two deaconesses"); the fifth gains "Each side held its custom to be the older one".
```

### 3. Bar 30: a change `Card_Edits.md` does not list (`briefSources`)

`Card_Edits.md` says "The old five stay", but two of the five have new titles:

- The Apostolic Fathers volume (anf01). Old title: "Rome's letter to Corinth, Ignatius's letters, Polycarp's letter, Justin's First Apology and Irenaeus's Against Heresies, in English". The new title adds works.
- The Church History (npnf201). Old title: "Church History, Books III to V, in English, with Pliny's letter in an editor's note". The new title names other works.

**Change 4.** File: `Card_Edits.md`

Old:
```
Jerome's Chronicle; Athanasius). Evidence: `Card-Handover.md` (Sources this brief stands on) and the references on the timeline.
```
New:
```
Jerome's Chronicle; Athanasius). Two of the old five have new titles. The Apostolic Fathers volume now reads "Rome's letter to Corinth, Ignatius's letters, Polycarp's letter, the Martyrdom of Polycarp, the Epistle to Diognetus, Justin's two Apologies and the trial of Justin, the Epistle of Barnabas and Irenaeus's Against Heresies, in English". The Church History now reads "Church History, in English, with Dionysius of Corinth, Irenaeus's letter to Victor, the letter of the churches of Vienne and Lyons, Hegesippus, and Pliny's letter with Trajan's reply in an editor's note", naming the works the timeline now takes from it. Evidence: `Card-Handover.md` (Sources this brief stands on) and the references on the timeline.
```

### 4. Bar 30 (bar 3): an entry-field edit its evidence does not hold (`sourcing`)

The new words drop the modern years. They keep "one contested corpus … whose authorship and year are disputed", which `Card_Edits.md` itself records as "a modern one" under Claims kept with no support found. The edit's own evidence is `standard/rigor.md`. That page keeps out of the card and the entry's short texts any judgment that only a modern work makes, so the same rule removes the dispute too.

**Change 5.** File: `Card_Edits.md` (the Entry fields row for `sourcing`, New words column)

Old:
```
| Moderate to rich for communal life — letters, church order, worship — but its most vivid material leans on one contested corpus: Ignatius of Antioch's seven letters, whose authorship and year are disputed. Individual, first-person voice stays thin throughout: few women speak
```
New:
```
| Moderate to rich for communal life — letters, church order, worship — and much of its most vivid material comes from Ignatius of Antioch's seven letters. Individual, first-person voice stays thin throughout: few women speak
```

Also in that row's Evidence column, old:
```
| `standard/rigor.md` (a date only a modern work makes stays out); R79 and R111
```
New:
```
| `standard/rigor.md` (a date or judgment only a modern work makes stays out: the year and the dispute over authorship are both modern); R79 and R111
```

**Change 6.** File: `Card_Edits.md` (Claims kept with no support found). Delete this row:
```
| `sourcing` | "Ignatius of Antioch's seven letters, whose authorship and year are disputed", and "one contested corpus". The held print is the shorter Greek recension in English (S3). The dispute is a modern one. | Searched the research rows and the cited lines |
```
