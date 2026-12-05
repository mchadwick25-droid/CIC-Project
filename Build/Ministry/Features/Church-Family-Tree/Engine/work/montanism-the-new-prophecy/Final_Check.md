# Final check: Montanism (the New Prophecy)

**Verdict: FIX.** Nine fixes, eight to the card and one to `Card_Edits.md`. Each is given below as file, old text and new text. With them applied, nothing else blocks.

Checked: `steps/card-check.md` steps 1-7, against `Bar.md`, `standard/`, `steps/card.md`, the brief, `Plan.md`, `Source-Check.md`, `Research.md`, `Card_Edits.md`, the card, the entry's existing card in `cic-website/data/world-census.json`, and the Library at the lines cited. The card, merged into a scratch copy of the census with the brief as `longDescription`, passes `node tools/validate-census.mjs` (0 errors). It still passes with fixes 1 and 2, since "same" is an allowed verdict.

## Step 5: second readings

Each brief rendering compared with the source checker's own rendering in `Source-Check.md` (Quotes table).

| # | Quote | Source checker's rendering differs by | Second reading |
|---|---|---|---|
| 1 | Psychics | none ("from the Psychics") | same (fix 1) |
| 2 | Now the world is ruined and will perish. | none | same |
| 3 | Look, a human being is like a lyre... | "fly" for "swoop", "keep awake" for "stay awake" | minor |
| 4 | I am the Lord God Almighty, dwelling in a human being. | "I, the Lord God, the Almighty" | minor |
| 5 | I am driven away from the sheep like a wolf... | commas only | same |
| 6 | Do not listen to me; listen to Christ. | "but listen" | minor |
| 7 | Today there is a sister among us... | "granted", "undergoes", "Lord's-day rites", "even with the Lord" | minor |
| 8 | in Christ Jesus there is neither male nor female. | "for" before it | same |
| 9 | Christ came to me in the form of a woman... | word order; "comes down" for "will come down" | minor |
| 10 | will lead you into all truth | none | same |
| 11 | in part | none | same (fix 2) |
| 12 | The church can forgive sins, but I will not do it... | "pardon a sin", "as well" | minor |
| 13 | lions in peace, deer in battle. | none | same |
| 14 | Do not seek to die in bridal beds... | "in a martyr's death" | minor |

No quote changes meaning. Every rendering equals the brief's word for word, and every printed wording stands at its file and lines (step 4). The lyre and Lord God printings are partial only where the scan breaks them, and each note gives the rest: lines 17452-17453 hold the lyre saying's last sentence, and ἐγὼ stands at line 18089. The validator needs one unbroken span per printing, so the notes are the right place for the rest.

## Fixes

### 1. Bar 30 (step 5). Quote 1 second reading

File: `montanism-the-new-prophecy.card.json`, in the entry whose `"modern"` is `"Psychics"`.

- Old: `"secondReading": "checked at card"`
- New: `"secondReading": "same"`

### 2. Bar 30 (step 5). Quote 11 second reading

File: `montanism-the-new-prophecy.card.json`, in the entry whose `"modern"` is `"in part"`.

- Old: `"secondReading": "checked at card"`
- New: `"secondReading": "same"`

### 3. Bar 30. Line 3.13: a change `Card_Edits.md` does not list, and a reference that does not hold the line

`Card_Edits.md` keeps old line 2.9 "word for word", but its reference moved from 51038-51054 to 51044-51057. The new range drops line 51038, the only one that holds "who had brought his own teaching to Rome from Asia". The old range holds the whole line, so the old reference goes back.

File: `montanism-the-new-prophecy.card.json`

- Old: `"reference": "Tertullian, Against Praxeas 1, cic/texts/anf03_tertullian.xml lines 51044-51057",`
- New: `"reference": "Tertullian, Against Praxeas 1, cic/texts/anf03_tertullian.xml lines 51038-51054",`

### 4. Bars 30 and 25. Period 7 headline: one prisoner told as "some"

Line 7.5 gives one prisoner of the sect at Smyrna: Eutychian in the Greek, the woman Macedonia in one Latin copy (Gebhardt 5196-5200; R102, R130).

File: `montanism-the-new-prophecy.card.json`

- Old: `"headline": "Outsiders weigh their teaching and baptism, and some of them are held in prison",`
- New: `"headline": "Outsiders weigh their teaching and baptism, and one of them is held in prison at Smyrna",`

File: `Card_Edits.md`, the Periods table, last row (the same words):

- Old: `200s / Outsiders weigh their teaching and baptism, and some of them are held in prison`
- New: `200s / Outsiders weigh their teaching and baptism, and one of them is held in prison at Smyrna`

### 5. Bar 3. Line 5.7: a modern placing and a modern dispute

"Probably from Rome" and "The date of the list is disputed" are modern judgments. The list itself gives only that Hermas wrote "very recently in our times in the city of Rome, while his brother bishop Pius sat in the chair of the Church of Rome" (anf05 60178-60180).

File: `montanism-the-new-prophecy.card.json`

- Old: `"text": "A list of accepted writings, probably from Rome, refuses the writings of the founder of the Asian Cataphrygians along with those of Marcion and Basilides.",`
- New: `"text": "A list of accepted writings refuses the writings of the founder of the Asian Cataphrygians along with those of Marcion and Basilides.",`
- Old: `"reference": "Muratorian fragment, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml lines 60186-60189",`
- New: `"reference": "Muratorian fragment, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml lines 60178-60180, 60186-60189",`
- Old: `"note": "The date of the list is disputed."`
- New: `"note": "The list says Hermas wrote \"very recently in our times in the city of Rome\", while Pius was bishop there. It gives no other date or place."`

### 6. Bar 1. Line 8.6: a place no source gives

No held line puts Athanasius at Alexandria when he wrote these works. This is the fault fixed for Augustine in round 6, where the writer's place is told as the place of the telling.

File: `montanism-the-new-prophecy.card.json`

- Old: `"text": "Athanasius, at Alexandria, says the Phrygians`
- New: `"text": "Athanasius, bishop of Alexandria, says the Phrygians`

(Only the opening words change; the rest of the line stays.)

### 7. Bar 3. Line 11.18: a modern work named for its date

The canon gives no date (npnf214 14975-14996). Only the translator's note dates it.

File: `montanism-the-new-prophecy.card.json`

- Old: `"note": "The translation's note puts this canon decades after 381."`
- New: `"note": "The canon gives no date of its own."`

### 8. Bar 30, census rule (American spelling). Line 12.1

File: `montanism-the-new-prophecy.card.json`

- Old: `Montanists among the town councillors must keep`
- New: `Montanists among the town councilors must keep`

### 9. Bar 30. Changed references that `Card_Edits.md` does not list

The old-line table gives old and new words, dates and notes, but not references, and many of these changed. Old line 2.2 is marked "kept word for word", but its reference went from 29716-29738 to 29721-29738. The new references checked hold their lines, apart from 3.13 (fix 3), so this fix only lists them.

File: `Card_Edits.md`, the paragraph under "Lines of the old card":

- Old: `Every old line is in the table: kept word for word, kept with a changed note or date, reworded, split or moved. "The elder" is "the writer" throughout, because the old line never calls the anonymous writer an elder (S2).`
- New: `Every old line is in the table: kept word for word, kept with a changed note or date, reworded, split or moved. "The elder" is "the writer" throughout, because the old line never calls the anonymous writer an elder (S2). References were cut again to the lines that hold each new line. The old lines whose reference changed are 1.3, 1.5, 2.2 (29716-29738 becomes 29721-29738, because 29716-29719 now stand under 3.2), 2.4, 2.5, 2.7, 3.1, 3.4, 4.1, 4.2, 4.3, 4.5, 4.7, 4.8, 4.9, 4.10, 5.1, 5.2, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 7.2, 7.3, 8.1, 8.2 and 8.4. Each new reference is on the card.`

## What holds

- **Step 1.** The short description meets bars 1-9. It says the name is the tree's own, gives the movement's own name, and gives the center. The uncertain items and Connections tell each claim as its witness's, and the Do not say list is kept throughout. Lines tested at their sources hold, apart from fixes 3, 5, 6 and 7. Tested: 1.5, 1.6, 2.2, 2.6, 2.7, 3.2-3.3, 3.5, 3.13, 5.7, 7.3, 8.6, 8.10, 11.4, 11.6, 11.16, 11.18, 12.5, 12.6 and 14.1. The rest were tested against their research rows.
- **Step 2.** The old card's text, dates and notes changed only as `Card_Edits.md` lists, apart from the references (fixes 3 and 9). The other kept lines (2.3, 4.4, 6.1, 8.3) are identical.
- **Step 3.** Every item the plan sent to the card is on it, where `Card_Edits.md` says.
- **Step 6.** Period dates follow the research's dates table and `standard/rigor.md`. The headlines hold, apart from period 7 (fix 4).
- **Step 7.** Modern works: none, as the research names none. Quotation marks go only around a source's own words. No audit file, review or ruling is named. The card passes the validator. Entry fields are listed in `Card_Edits.md` and not applied.

## Left unclear by the step page

- Step 5 says to write same, minor or changes meaning, but the validator also accepts "checked at card" for a quote under six words. This check wrote a verdict for every quote (fixes 1 and 2).
- The step page and the validator give no way to cite a printed wording that a scan breaks across non-adjacent lines. The card puts the rest in the note, which this check accepts.
