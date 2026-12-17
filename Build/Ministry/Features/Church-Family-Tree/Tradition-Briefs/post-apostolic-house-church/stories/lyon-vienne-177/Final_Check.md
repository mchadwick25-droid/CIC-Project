# Final check: the witnesses of Vienne and Lyon, about 177

**FIX: 9 changes** (10 edits: fix 4 falls in two files). All are worded fixes. None needs the brief or the card rebuilt, and no start or end year moves. One stop goes to Mark: the words "a list of forty-eight names", since Gregory's list gives forty-five. The tier, the verification, the second readings, the count of ten, the carry-over table and the entry fields are ruled here, and none of them is a stop.

## What holds

- **Edits and fields (step 1).** Title, `when`, tier, verification, the four sources' works and notes, the five quotes and the three modern works hold against their rows and lines, except for the fixes below. The teaser holds except for one Do not say crossing (fix 1). Every sentence of the caveat was read at its lines: the one account and its writers (26870-26873); what Eusebius kept and left out (26739-26766, 26876-26877, 27234, 27479, 27590, 27741-27753); nothing from the governor's side (Research, Not held); "falsely" as the letter's word (27024); the Greek and English read; the year (26706-26738) and the Chronicle (Fotheringham 42977-42987, set at Marcus's seventh and eighth years, about ten years before); ten named and no number (below); Gregory's list (MGH 40315-40324); the wonder and the four readings (27041-27043, 27118-27133, 27295-27301, 27332-27337); the three ages (27174, 27953-27954, NPNF 40173 and Migne 53558); the ashes (27482-27486; MGH 40374-40382). It fails once (fix 2). I read every edit and every new line of the home card at its cited lines: the letter in McGiffert (26870-27653) whole, Eusebius's own words (26677-26813, 27612-27619, 27655-27680, 27726-27753, 27953-27956), Gebhardt (1866-1884, 1976-1983, 2143-2152, 2286-2294, 2320-2340, 2376-2384), Routh (15646-15662, 16661-16665, 17136-17141, 18574-18585, 18734-18749, 18936-18995, 19672-19694), Jerome's Lives in English and Latin, his Chronicle, his Letter 70 in English and Latin, Sulpicius, Gregory's History and Glory of the Martyrs 48-49, the Passion of Epipodius and Alexander, and the Oecumenius passage in ANF 1 and Routh. The card's own text meets bars 1 to 9 except for the fixes below. No card text uses a wording on the Do not say list, apart from fix 1: no "in 177", no season or month, no "girl", no "brother" for Ponticus, no "martyrs" for all of them outside a later writer's voice, Irenaeus nowhere in Rome at the time, the healing, the cross and the Beast kept in the letter's voice, "most" of the fallen.
- **Nothing unlisted (step 2).** The item is new, and the census is unedited (`git status` shows the card and `Card_Edits.md` untracked and no change to `world-census.json`). Every change to the home card is listed with old words, new words and evidence. The nine existing lines of the period "About 177" match the census word for word as the old words given.
- **Plan items (step 3).** Every piece the plan sent to the card is on it: the number of the dead (2.3, 5.2, 5.3, open question 27, caveat), Vettius's end (1.8, open question 29, caveat), Gregory's ashes (5.4, open question 31, caveat), the year against the Chronicle (1.1, 2.1, 3.1, open question 28, caveat), Pothinus's age (1.23, 2.7, 3.2, open question 30, caveat), and "and Gaul" (Entry fields 1). Every row of the plan's Out table and every Told elsewhere row has its line, including the three pieces the source check added to the Details row: Eusebius's cause (2.1), "through the grace of Christ" (1.20) and the burners' account of the Christians' hope (1.44). The two live homes carry their pointers by their census names (Irenaeus of Lyon, Montanism (the New Prophecy)). R48 is rightly placed nowhere.
- **Quotes (step 4).** Each `modern` is the brief's own span: paragraphs 6, 7, 9, 13 and 18. Each `printed` stands at its NPNF lines (27089-27090, 27101, 27186-27187, 27547, 27502-27504). Each `original` stands at its lines: Gebhardt 1873 ("παρ’ ἡμῖν οὐδὲν φαῦλον γίνεται") and 1882; Routh 17141, 18745 and 18579-18582. Routh's 18579 and 18745 lie outside the Routh source's cited lines (fix 3).
- **Second readings (step 5).** Set from the source checker's renderings (`Source-Check.md`, The quotes, rendered from the Greek), by the rule the other final checks use: only synonyms or word order give "same"; an added or dropped word, or a changed construction, gives "minor".
  - Blandina: **same**. The checker has "among us nothing wicked is done"; the brief moves "among us" to the end. Word order only.
  - Sanctus: **same**, word for word.
  - Pothinus: **same**, word for word.
  - The confessors: **minor** (fix 4). The checker has "But we are modest, humble confessors." The brief drops "But" (δέ) and has "plain" for "modest". The checker's own "same sense" agrees with minor: the sense holds and a word is dropped.
  - The taunt: **same**. The checker has "rise" and "rescue them from"; the brief has "rise again" and "take them out of". Each is another English for the same Greek verb (ἀναστήσονται, ἐξελέσθαι), as the checker says of "again"; no clause is added or dropped.

  No quote changes meaning, so there is no bar 8 finding. Two originals are rightly given in part. Blandina's first words are damaged in both prints (Gebhardt 1872 "Χριστιανή εἰμε xoi"; Routh 16663 "Χριστιανὴ eiu"), so the original starts at the clean clause. In the taunt, both prints damage the article of "their God" (Routh 18582 "*ó Θεὸς"; Gebhardt 2291 "καὶ δὲ δύναται … 6 ϑεὸς"), so the original stops just before it. In each case a held print confirms the words given, so none is left off.
- **Timeline and headlines (step 6).** Every line from 1.1 to 6.4 was read at its cited lines. Four fail on reference or note (fixes 5-8). The period `when` values, headlines and witnesses hold, and each new period sits where its time falls.
- **Census rules (step 7).** The three modern works each have one line on what they cover; one line is unclear about whose Greek is meant (fix 9). No quotation marks stand in the card's own text. No audit file, review or ruling is named. Spelling is American; "Rhône" is the river's name. The keys the validator reads (`tier`, `verification`, `quotationOriginals`, `secondReading`, `modernWorks`) pass by reading. `node tools/validate-census.mjs` was not run, because this check is read-only. The writer's run on a temporary copy is recorded in `Card_Edits.md`, and the release runs it again.
- **The tier (step 7). Tier 1 holds.** The template's tier 1 is "Documented Historical Narrative": "Tell as historical narrative with the author and source named", the author's limits acknowledged. Tier 3 tells "the tradition's own account of what a formed life looks like", "not as historical fact about specific events". The letter is the two churches' own account, written soon after the deaths by people who lived through them, kept in a named author's named book (Church History V.1-3). Every row of it is rated Documented. Its one wonder (Sanctus's healing) and its readings stay in the letter's voice, on the card and in the brief, and the later tradition (Gregory's appearance and basilica, the Oecumenius passage) is kept apart and marked Contested. Setting tier 3 would tell the arrests, trials and deaths as not historical fact, against the research's ratings. "Named author" is not met to the letter, since the letter names no writer, but the census sets anonymous records on the same ground at tier 1: Justin's trial, the Scillitan martyrs, and the Pergamum account, which also carries a wonder. No FIX. Mark may confirm. It is not a stop.
- **Verification. "checked directly against the primary text" holds.** The primary text is the letter, and its Greek is held twice and was read: the source check read every quote and many of the brief's sentences in Gebhardt or Routh, and R73 is ruled from the Greek against the English. Only Eusebius's own frame is read in English, and the caveat says so. The grandsons of Jude check read the same pattern the same way.
- **The count of ten named prisoners. It holds.** The surviving parts of the letter name exactly ten people of the two churches: Vettius Epagathus (26918), Sanctus, Maturus, Attalus, Blandina (27056-27069), Biblias (27136), Pothinus (27172), Alexander (27373), Ponticus (27403) and Alcibiades (27633). The other names in the parts are Zacharias and Stephen, from Scripture, and Christ. Irenaeus and Eleutherus are named only in the separate letter to Eleutherus and in Eusebius. Nine of the ten are told as held: in prison, condemned, or brought in from prison. Vettius is told only as "taken into the order of the witnesses" (26964-26971), which the card reads as one of those held. That reading stands on the letter's own use of "witnesses" for those in its catalogue (27741-27744). A listener is not misled, so there is no finding (see Notes).
- **Entry fields (step 8).** Item 1 holds. "Gaul" stands on R1, R3 and R6. `checkPlaceLabel` (`tools/validate-census.mjs` 896-919) finds "Antioch" and then "Asia Minor" in order in "Antioch, Asia Minor, Rome, Africa and Gaul". The two `modernCountries` places are still on the label. No start or end year moves (about 177 lies inside 70 to 200). Item 2 holds. The census now has `retiredStories`, and the validator (996-1015) needs id, date, reason and `replacedBy`, with `replacedBy.story` equal to an item title in the home. "The witnesses of Vienne and Lyon" is that title. No census entry or story names `blandina-and-the-martyrs-of-lyon` in its `relatedIds`, and its one other copy, the map page `cft-website/index.html`, is the page `atlas-sync` writes and CI compares (`--atlas cft-website/index.html`). The retirement waits until the brief is live, as the handover says. Item 3 holds: `irenaeus-of-lyon` is already in `people`, and both pointers name live entries.
- **The old story's carry-over and drop table. It holds.** Each row was read against the census item `blandina-and-the-martyrs-of-lyon` and against the sources. Every dropped claim is one no held source gives, or a modern view: the summer, "largely immigrants", "enslaved girl", "the center of the account", "almost whole", "the only reason the event is known", Irenaeus in Rome at the time, "generally accepted", the net and bull as shaping, the Gnostic and Marcion ties, and Musurillo and Oxford. Every carried claim stands at its new line. The forty-eight carries only as Gregory's. One field is not in the table (see Notes).

## Fixes

Each change is given as old text and new text, each occurring once in its file.

**1. Bar 9 (Do not say R9, R11: "All the Christians were arrested").** "The Christians of Lyon and Vienne … are arrested" tells them all as arrested. The letter says the most devoted of both churches were gathered and others stayed free and stood by the prisoners (26995-26998, 27005-27009). The word count stays at 63.
- File: `lyon-vienne-177.card.json`, `teaser`
- Old: `About 177, the Christians of Lyon and Vienne in Gaul are arrested`
- New: `About 177, many Christians of Lyon and Vienne in Gaul are arrested`

**2. Bars 1 and 22: the caveat on Vettius.** The whole letter held a catalogue of who was beheaded, who was thrown to the beasts and who died in prison (27741-27744), and it is lost. What is held is that the surviving parts do not say how he died, as line 1.8's note and open question 29 already say.
- File: `lyon-vienne-177.card.json`, `caveat`
- Old: `The letter does not say how Vettius Epagathus died.`
- New: `The surviving parts do not say how Vettius Epagathus died.`

**3. Bar 30: the Routh source's lines.** Routh's Greek and Latin of the letter run from 15941 to the Alcibiades passage, which ends at 18995. The notes begin at 19115. The cited 15941-18300 stops in the Latin of Blandina's last day, so it does not hold the originals of the confessors (18745) or the taunt (18579-18582), or line 1.45's Routh lines (18738-18745).
- File: `lyon-vienne-177.card.json`, `sources[2].lines`
- Old: `"lines": "15941-18300"`
- New: `"lines": "15941-18995"`

**4. Step 5: the confessors' second reading** (above). In two files:
- File: `lyon-vienne-177.card.json`, `quotationOriginals[3]`
- Old:
  ```
        "originalLines": "18745",
        "secondReading": "same",
  ```
- New:
  ```
        "originalLines": "18745",
        "secondReading": "minor",
  ```
- File: `Card_Edits.md`, The quotes, the confessors' row
- Old: `| Routh 18745 | same |`
- New: `| Routh 18745 | minor |`

**5. Bar 30: line 3.2's Latin reference.** The line's second sentence (Pothinus crowned as a martyr, Irenaeus put in his place) is from the Latin, as the note says. Its Latin, "martyrio coronato, in locum ejus substituitur", stands at Migne 53613, outside 53553-53558.
- File: `Card_Edits.md`, line 3.2
- Old: `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt lines 53553-53558. note: This is from the Latin.`
- New: `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt lines 53553-53558, 53613. note: This is from the Latin.`

**6. Bar 30: line 5.1's reference.** "Suffered for" ends Dalton 1067, and "the name of Christ" is at 1077, after the page break.
- File: `Card_Edits.md`, line 5.1
- Old: `gregory-tours_history-of-the-franks-v2_dalton1927.txt lines 1060-1068`
- New: `gregory-tours_history-of-the-franks-v2_dalton1927.txt lines 1060-1077`

**7. Bars 7 and 9 (Do not say R59: "The streets ran with blood"): line 5.2's note.** In Gregory, the multitude killed and the streets running with blood belong to the persecution in which Irenaeus died (Dalton 1081-1089), and the forty-eight come after him. The note places only the forty-eight. On a card about 177, a reader would take the streets of blood as this persecution's.
- File: `Card_Edits.md`, line 5.2
- Old: `note: Gregory sets the forty-eight after Irenaeus's death, in a later persecution.`
- New: `note: Gregory sets this killing in a later persecution, in which Irenaeus died, and the forty-eight after Irenaeus.`

**8. Bar 18: line 5.3, Biblis.** The census and the card spell her Biblias. Gregory's list has "Biblis" (MGH 40319), and line 5.3 gives it with no word that it is the same woman. The handover's spelling item asks for both spellings to be kept apart this way, as line 5.1's note does for Photinus.
- File: `Card_Edits.md`, line 5.3
- Old: `note: The list comes four centuries after the letter.`
- New: `note: The list comes four centuries after the letter. Biblis is Gregory's spelling of Biblias.`

**9. Bar 22 and census rule (one line on what it covers): McGiffert's modern-works note.** "His Greek" reads as McGiffert's Greek. Eusebius's Greek of Books I to V is the work not held (Research, Not held).
- File: `lyon-vienne-177.card.json`, `modernWorks[0].note`
- Old: `his Greek for this book is not in our Library.`
- New: `Eusebius's Greek for this book is not in our Library.`

## Stops for Mark

1. **"A list of forty-eight names."** This does not reopen Mark's ruling: the number of the dead and Gregory's forty-eight stay on the card. The point is the words. Gregory heads his list "Quadraginta octo … martyrum nomina" (MGH 40315), but the names printed under that heading are forty-five (40316-40324: twenty-four, then five given to the beasts, then sixteen who died in prison, ending with the bishop). The card says "A list of forty-eight names" in the caveat, in line 2.3's note and in open question 27, and line 5.3 says "gives the names of the forty-eight". A reader holding these words would believe forty-eight names are given. Words the evidence holds, for Mark to choose:
   - Caveat: old `A list of forty-eight names comes from Gregory of Tours, about four hundred years later.` new `Gregory of Tours, about four hundred years later, gives a list he heads as forty-eight martyrs, with forty-five names.`
   - `Card_Edits.md`, line 2.3: old `A list of forty-eight names comes from Gregory of Tours about four hundred years later (lines 5.2 and 5.3).` new `Gregory of Tours, about four hundred years later, gives a list he heads as forty-eight martyrs, with forty-five names (lines 5.2 and 5.3).`
   - `Card_Edits.md`, open question 27: old `A list of forty-eight names comes from Gregory of Tours about four hundred years later, and he sets them after Irenaeus's death.` new `Gregory of Tours, about four hundred years later, gives a list he heads as forty-eight martyrs, with forty-five names, and he sets the forty-eight after Irenaeus's death.`
   - `Card_Edits.md`, line 5.3: old `In another book Gregory gives the names of the forty-eight said to have suffered at Lyon.` new `In another book Gregory gives a list headed as the names of the forty-eight said to have suffered at Lyon. It holds forty-five names.`

   If Mark keeps the words as they are, the card stands without them.

## For Mark (to confirm or choose; not stops)

Ruled here on `Card_Edits.md`'s Needs Mark:

1. **The tier:** 1 holds (above). To confirm only.
2. **The retirement of the old story:** holds as an entry-field change through `retiredStories`, made when the brief is live (above).
3. **The region line:** holds (above).
4. **The second readings:** set here. Four "same", one "minor" (fix 4).
5. **Pointers to Eusebius of Caesarea, Jerome, Gregory of Tours and Sulpicius Severus:** the handover does not send them, and the card names each writer on its own lines. None is needed for this card. Mark's choice.
6. **The waiting list:** `Tradition-Briefs/Waiting-List.md` has no line for this story. Whether to add a closed line is Mark's choice. It does not block the card.
7. **The damaged scans:** looked at again (Second readings, above). Both partial originals hold.
8. **The ten named:** holds (above).

## Notes, not blocking

- The old story's `confidence: "Documented"` has no row in the carry-over table. It is carried in substance by the item's tier 1 and its verification.
- Line 1.8: "The letter calls him the Christians' advocate". The letter says he was called that ("being called the Advocate of the Christians", 26971). "The letter says he was called the Christians' advocate" would match it.
- Line 1.19's note says the second sentence is "the letter's own reading of what the others saw in him". The letter gives it as what Christ showed through him (27118-27122), not as what the others saw. The brief's "His brothers saw" is the plan's wording. The line's text itself is the letter's.
- The taunt's `uncertain` note says the scans "damage the end of the sentence". The damage is one word, the article of "their God". Routh's last words (18582-18585) are clean.
- Blandina's `uncertain` note says "two letters misread" in Gebhardt 1872. There "I am a Christian" has one misread letter (εἰμε), and "and" two more (xoi).
- Line 1.40 renders "her hope and firm hold upon what had been entrusted to her, and her communion with Christ" (27427-27429) as "her hope and her closeness to Christ". The middle clause is dropped.
- Vettius among "the prisoners": the letter never shows him in prison (count of ten, above). "Ten of those held" or "ten of the accused" would match the letter more closely.

## Applied

Each fix was applied word for word as given above. The card JSON loads (`python3` `json.load`).

1. Teaser, "many Christians" (`lyon-vienne-177.card.json`): applied.
2. Caveat, "The surviving parts do not say how Vettius Epagathus died." (`lyon-vienne-177.card.json`): applied.
3. Routh source lines, "15941-18995" (`lyon-vienne-177.card.json`): applied.
4. The confessors' second reading, "minor": applied in both files (`lyon-vienne-177.card.json` `quotationOriginals[3]`, and the quote table in `Card_Edits.md`).
5. Line 3.2, Migne 53613 added (`Card_Edits.md`): applied.
6. Line 5.1, Dalton 1060-1077 (`Card_Edits.md`): applied.
7. Line 5.2 note, the later persecution and the forty-eight after Irenaeus (`Card_Edits.md`): applied.
8. Line 5.3 note, "Biblis is Gregory's spelling of Biblias." (`Card_Edits.md`): applied.
9. McGiffert note, "Eusebius's Greek" (`lyon-vienne-177.card.json`): applied.

Second readings: Blandina, Sanctus, Pothinus and the taunt stay "same", as ruled; the confessors set to "minor" (fix 4).

Stop 1, "A list of forty-eight names": applied as a card fix, MGH 40315 (Gregory heads the list as forty-eight martyrs and prints forty-five names). The production coordinator ruled it a correction of a false statement, not a change to Mark's ruling; the count stays on the card. The words above were applied in the caveat (`lyon-vienne-177.card.json`) and in line 2.3's note, open question 27 and line 5.3 (`Card_Edits.md`). The same fix was applied to Period 5's headline (`Card_Edits.md`): old `Gregory of Tours gives forty-eight names, a night appearance and a basilica.` new `Gregory of Tours gives a list he heads as forty-eight martyrs, with forty-five names, and tells of a night appearance and a basilica.` The card JSON has no timeline headline; its only "forty-eight" is the caveat, already fixed.
