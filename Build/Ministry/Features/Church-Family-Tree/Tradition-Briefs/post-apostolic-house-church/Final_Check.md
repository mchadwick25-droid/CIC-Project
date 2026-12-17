# Final check: The Scattered Households

**FIX: 7 fixes, below, all blocking. One point goes to Mark. Three notes, not blocking.**

In plain words: the card holds its evidence and changes only what `Card_Edits.md` lists. Seven things need mending before release. Two quotes need their second-reading verdict. One timeline line adds a word no source gives. One summary sentence, one topic note and one source note would leave a reader believing something false. Twelve timeline notes point to line numbers from other cards, which lead nowhere here or to the wrong line. The people list's years for Clement and Ignatius are modern years. Changing them is Mark's call.

Each card text is a JSON string value, quoted here without its JSON escapes. The brief is the one-file trial, so `longDescription` taking the brief and `briefParts` going are not findings. The rendering for step 5 was compared against `Source-Check.md`, Renderings; for Diognetus also against `Recheck.md`, Renderings, which reads the brief's present wording.

## What holds

- **Step 1, the edits.** Each row of `Card_Edits.md`, Changes to the existing card, stands on its cited lines. The new 1 Clement 54 line matches `anf01` 2228-2236: the noble-minded one speaks, "if on my account". The new Martyrdom of Justin 5 line matches `anf01` 29396-29406: the sentence, the usual place, the secret burial. The new open questions hold. The Aristides heading names Hadrian and the address gives Antoninus Pius's style (`aristides_apology-syriac-grc-eng_harris-robinson1893.txt` 2136-2141). Justin says only that Urbicus had Ptolemaeus led away to punishment (`anf01` 16810-16826). Eusebius's "so-called Teachings of the Apostles" is R187, Athanasius's list R125, and Justin's "one place" against his trial is R94 against R99. The Blandina note now points to the line above, which is her words.
- **Step 2, nothing unlisted.** Against the census entry: three timeline lines change, all listed. The other 396 lines and all 53 periods are word for word. Two open questions change and four are added, at the places listed; the other 31 keep their order and words. `briefSources` loses the Muratorian list, Jerome's Chronicle and Celsus, and gains Justin's Second Apology in Greek and the Scillitan Acts. The other 11 are unchanged. The quotes change as listed.
- **Step 3, plan items.** Each item the plan sent to the card is on it, where `Card_Edits.md` says. The plan's line on Irenaeus's order of Rome's leaders (R114) is not in that list but is on the card: the period "In Clement's time, Irenaeus says", line 16, gives Clement as third, and Irenaeus's count to Eleutherius stands in the period "Near the end of the 2nd century", line 1. Every research row from R1 to R193 has a timeline line at its file and lines, R87 through its Greek.
- **Step 4, quotes.** Each `modern` is the brief's quoted span word for word. Each `printed` and `englishPrinted` stands at its file and lines. The Greek of Diognetus is printed with Lake's colon, as the card has it. Hermas's print is given without its footnote marker, and the footnote's reading is in `uncertain`. The Greek of Hermas and of the Teaching is not in the Library, so their English stands alone.
- **Step 7, census rules.** The short description keeps "the tree's own name". It names no audit file or ruling and uses American spelling. Quotation marks are used only around a source's own words. The connections name live homes; the two homes not yet on the tree say so.
- **Step 8, entry fields.** `why`, `sourcing`, `floorNote`, the Baptism, Bible, Church leaders and Martyrs topic notes, and legacy paragraphs 1 and 3 hold on their rows. The `floorNote` holds: Nicaea's creed in 325 is Widely Accepted. The dropped sentence was a judgment no held source makes, in a "not a departure" turn. No start or end year changes.

## secondReading (step 5)

| Quote (its `modern` begins) | Set | Against the source checker's rendering |
|---|---|---|
| "They live in their own homelands" | same (fix 1) | "resident foreigners" for "resident aliens", "take part in" for "share in", "strangers" for "foreigners"; a semicolon for a full stop. `Recheck.md` judges the same wording: every clause kept. |
| "As this broken bread" | same (stands) | "gathered from" for "gathered together from"; the clause and its sense are kept. The earlier card check judged it same against the earlier rendering. |
| "Instead of fields, then" | same (fix 2) | "fields" for "lands", "in trouble" for "in distress", "each as you are able" for "as each of you is able", "overlook" for "neglect"; the print's own "and" before "visit". |

Same 3, minor 0, changes meaning 0. No printed wording rests on a damaged scan.

## Fixes

### 1. Diognetus quote: `secondReading` (validator error)

- File: `post-apostolic-house-church.card.json`, `quotationOriginals[0]`
- Old: `"englishLines": "2735-2737"` followed by the closing `}`
- New: `"englishLines": "2735-2737",` then a new line `"secondReading": "same"` before the closing `}`
- `Card_Edits.md`, the row "the same: `secondReading`" under Diognetus: new-words cell `removed: the wording changed, and the quote is six words or more` becomes `"same" (set at the card check)`.

### 2. Hermas quote: `secondReading` (validator error)

- File: `post-apostolic-house-church.card.json`, `quotationOriginals[2]`
- Old: `"uncertain": "The Greek of Hermas is not held, so the English stands alone. A note in the printed English gives another reading from the Vatican copy: acquit widows, and do justice to orphans."` followed by the closing `}`
- New: the same line ending in `,` then a new line `"secondReading": "same"` before the closing `}`
- `Card_Edits.md`, the row "the same: `secondReading`" under Hermas: new-words cell `removed, as for Diognetus` becomes `"same" (set at the card check)`.

### 3. Timeline, "In Clement's time, Irenaeus says", line 5 (bars 1, 30)

The cited lines (`anf01` 605-615, 1932-1943, 2053-2055) give the removal, the elders' blameless service, envy and "one or two persons". None says the elders led together. "Together" carries the reading of a council of elders leading, which `Card_Edits.md` itself takes out of `entry.summary` as modern (Research, Not for the brief).

- File: `post-apostolic-house-church.card.json`, `timeline[2].lines[4].text`
- Old: `Corinth has removed some of its elders, the senior men who led the church together.`
- New: `Corinth has removed some of its elders, the senior men who led the church.`
- `Card_Edits.md`, Claims with no support found: old `None found among the lines and fields touched. The timeline line "Corinth has removed some of its elders, the senior men who led the church together" stands as it was: no held source contradicts it, but no research row says "together". It is listed for the card check.` new `None found among the lines and fields touched.` And add a row to Changes to the existing card: `| \`timeline\`, Rome's letter, the line from 1 Clement 3, 44 and 47 | "...the senior men who led the church together." | "...the senior men who led the church." | anf01 605-615, 1932-1943, 2053-2055: no line says the elders led together. |`

### 4. `entry.summary`, sentence 5 (bar 22)

Sentence 4, which stands, says Ignatius "urged one bishop with elders beside him". Sentence 5 then gives Rome's letter "overseers". A reader takes these as two different offices, and so believes Rome's letter does not speak of bishops. It does: the card's own timeline line from 1 Clement 42 says "bishops and deacons" (R8; Research, Do not say, the row on bishops).

- File: `post-apostolic-house-church.card.json`, `entryFields["entry.summary"]`
- Old: `Rome's letter speaks of overseers and elders, and Hermas of the elders who lead the church at Rome.`
- New: `Rome's letter speaks of bishops and elders, and Hermas of the elders who lead the church at Rome.`
- `Card_Edits.md`, Entry fields, the `entry.summary` row: in the Needs cell, the same change.

### 5. `entry.topics`, Communion, note (bars 9, 25)

`Card_Edits.md` mends the Baptism, Bible and Church leaders notes for telling one source as everyone, and leaves this one. "Households gave thanks" tells the household as the place of worship everywhere, which Do not say bars: at Rome Justin knew one meeting, at Martinus's, and his Apology says all from town and country gathered in one place (R94, R99). "An order that varied by place" makes the difference one of place, but the Teaching's place is unknown (R20). The card's own open question says it plainly: "The witnesses describe it differently."

- File: `post-apostolic-house-church.card.json`, `entryFields`: after the line `"entry.topics.Baptism.note": ...`, add `"entry.topics.Communion.note": "Believers gave thanks over bread and cup; the witnesses describe the thanksgiving differently.",`
- `Card_Edits.md`, Entry fields: add the row `| \`entry.topics\`, Communion, note | "Households gave thanks over bread and cup, in an order that varied by place." | "Believers gave thanks over bread and cup; the witnesses describe the thanksgiving differently." | Do not say, the row on meeting in houses; R94, R99; the Teaching's place is unknown (R20); \`uncertain\`, "The thanksgiving". |`, and take "the other topic notes" in the Not changed paragraph to read "the other topic notes, except Communion".

### 6. `sources`, Justin Martyr, First Apology, note (bars 3, 22)

"The earliest detailed ... description" is a modern judgment no held source makes, of the kind Research's Census leads lists for Clement. "Outside" makes Justin an outsider. He writes as a Christian, "myself being one of them" (`anf01` 13962-13969).

- File: `post-apostolic-house-church.card.json`, `entryFields`: after the new Communion line, add `"sources.Justin Martyr, First Apology.note": "An open defense addressed to the Roman emperor and Senate; it tells what the Christians at Rome did when they gathered on Sunday.",`
- Census field it sets: the `sources` item whose `work` is `Justin Martyr, First Apology`, its `note`. Old: `An open defense addressed to the Roman emperor and Senate; contains the earliest detailed outside description of what a Christian Sunday gathering actually looked like.`
- `Card_Edits.md`, Entry fields: add the row `| \`sources\`, Justin Martyr, First Apology, note | "...contains the earliest detailed outside description of what a Christian Sunday gathering actually looked like." | "...it tells what the Christians at Rome did when they gathered on Sunday." | anf01 13962-13969 (Justin writes as one of the Christians); R92, R94, R95; "earliest" is a modern judgment. |`, and take \`sources\` out of the Not changed paragraph.

### 7. Timeline notes that point to other cards' line numbers (bars 22, 30)

`Card_Edits.md` mends one note because "line 1.16" points to nothing on this card. Twelve more pointers of the same kind came in from the story cards. The site numbers lines within each period and does not number periods. These numbers lead nowhere here, or to the wrong line: "line 1.1" would send a reader to the grandsons of Jude, and "line 5.3" to Pliny. Each pointer is taken out, and one is replaced with words. File for each: `post-apostolic-house-church.card.json`, the `note` of the line named.

| Period (`when`, headline) and line | Old | New |
|---|---|---|
| Date unknown, Carpus, Papylus and Agathonice die at Pergamum, line 21 | `at greater length (12.23), and Carpus has other last words (12.24).` | `at greater length, and Carpus has other last words.` |
| the same, line 23 | `a different prayer (12.21).` | `a different prayer.` |
| the same, line 24 | `another prayer (12.21), and` | `another prayer, and` |
| the same, line 25 | `after they die (12.27).` | `after they die.` |
| the same, line 28 | `unjust decrees (12.26).` | `unjust decrees.` |
| About 177, The churches of Vienne and Lyon are shut out, accused and tested, line 1 | `about ten years earlier (line 3.1).` | `about ten years earlier.` |
| the same, line 8 | `forty-eight martyrs (line 5.3).` | `forty-eight martyrs.` |
| Before Victor's time, Earlier writers in Asia take up the Passover, line 1 | `who sleeps at Laodicea (line 20.9).` | `who sleeps at Laodicea.` |
| Early in the 4th century, about 130 years later, Eusebius dates the persecution and keeps parts of the letter, line 3 | `with forty-five names (lines 5.2 and 5.3).` | `with forty-five names.` |
| the same, line 7 | `The letter says more than ninety (line 1.23).` | `The letter says more than ninety.` |
| Late in the 4th century, Jerome carries the martyrs of Gaul and Irenaeus's errand into Latin, line 1 | `The two differ, and the year in line 1.1 is the History's.` | `The two differ, and the year given for Vienne and Lyon, about 177, is the History's.` |
| Date unknown, A later Passion and a late commentator remember Lyon, line 4 | `to Biblias (line 1.21).` | `to Biblias.` |

`Card_Edits.md`, Changes to the existing card: add one row, `| \`timeline\`, twelve notes | the pointers (12.21), (12.23), (12.24), (12.26), (12.27), line 3.1, line 5.3, line 20.9, lines 5.2 and 5.3, line 1.23, line 1.1, line 1.21 | taken out; "the year in line 1.1" becomes "the year given for Vienne and Lyon, about 177" | They point to other cards' lines, not to lines on this card. |`

The pointers in words ("the line above", "the Armenian line below", "told above", "given below", "the periods below") each lead to the right place on this card and stand.

## To Mark

The census `people` list gives Clement of Rome the year 96 and Ignatius the year 107. The held sources give neither year, and the research's Do not say bars both as modern. The site does not show these years today. A tradition's list shows only person entries, and both rows are named voices. The validator needs a whole year for every named voice and keeps the list in date order. So the choice is yours:

- Ignatius: the list already holds his person entry, `ignatius-of-antioch`, so the named-voice row `{"name": "Ignatius", "year": 107, ...}` repeats him. Recommended: take that row out. The entry's own start and end are untouched.
- Clement: no year can be given that a held source holds. Either keep 96 as an unshown sort key, or take the row out. The row is his only place in the list.

Neither change moves this entry on the map.

## Notes, not blocking

1. Timeline, "Under Antoninus Pius, and after him", line 22: "Rusticus sentences those who refused to sacrifice to the gods and obey the emperor's command to be scourged and beheaded" can be read at first as "the emperor's command to be scourged". If wanted: "Those who refused to sacrifice to the gods and obey the emperor's command, Rusticus rules, are to be scourged and beheaded."
2. Open question "What became of Ptolemaeus": "The lines held do not say that he was put to death" uses the tree's working word "held". If wanted: "Justin does not say that he was put to death."
3. `entry.topics`, Baptism: "The Teaching says" names the handbook without its plain sense, where the Sin and forgiveness note says "One community's manual". If wanted: "The Teaching, a church handbook, says: ...".

## Weighed and left

- `entry.intro` says "the household churches". It is the entry's own name, which stays unless Mark renames the entry.
- Legacy paragraph 1 keeps "Almost every Christian tradition claims a root in these early gatherings", which no research row holds. Under `steps/card.md` it stays, and `Card_Edits.md`, Claims with no support found, could list it as not found.
- The Church leaders note's "helpers" is a plain word, and in a note of one line it reads as an office beside overseer and elders.
- The Didache's `secondReading` stays "same" (table above).

## The validator

`node tools/validate-census.mjs` on a copy of the census outside the repo, with the card's five fields set on the entry, the brief in `longDescription`, `briefParts` removed and the entry fields applied:

- As the card stands: "631 movements, 738 edges, 10 eras — 2 errors, 4 warnings". The two errors are the missing `secondReading` on `quotationOriginals[0]` and `[2]`.
- With fixes 1 to 7 applied: "631 movements, 738 edges, 10 eras — 0 errors, 4 warnings". The four warnings are other entries' short names, as on the census itself.

The census was not edited.
