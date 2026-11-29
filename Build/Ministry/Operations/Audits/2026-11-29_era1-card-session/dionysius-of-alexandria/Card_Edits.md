# Card edits: Dionysius of Alexandria

Card written to `dionysius-of-alexandria.card.json`. The census, the starting card and the brief are untouched. Checked on a census copy kept outside the repository: `tools/validate-census.mjs` gives 0 errors once the second reading is set (it is left out here, as card.md says; release sets it), and `tools/check_spelling.py` finds nothing. Files are under `cic/texts/`; EUS = `npnf201_eusebius-church-history-life-of-constantine.xml`, ANF6 = `anf06_...`, ATH = `npnf204_athanasius-select-works-letters.xml`, BAS = `npnf208_basil-letters-select-works.xml`, JER = `npnf203_theodoret-jerome-gennadius-rufinus.xml`, C7 = `npnf214_seven-ecumenical-councils.xml`. Every cited line was re-read at its range.

## 1. New (what the brief brings)

- **quotationOriginals** (three, as in the brief): the modern wording of each equals the brief's quotation word for word. Printed wording and lines re-read: quote 1 EUS 37729-37733 (ANF6 10873-10877); quote 2 EUS 41106-41110 (ANF6 11516-11521); quote 3 ANF6 8119-8124 (EUS 41453-41458). The original Greek is held only in a damaged scan, so the card prints the English alone. Kept as they were except the next line.
- **secondReading removed** from all three (each is six words or more): old `"same"`, new none; release sets it.
- **briefSources** (new field): Eusebius, Church History, Books 6 and 7 (EUS); Dionysius, extant fragments and letters (ANF6, the printed wording of quotes 2 and 3 as well as quote 3's second print); Athanasius, On the Opinion of Dionysius (ATH); Basil, Letter 9 (BAS). All four files exist. Rufinus, Jerome and the Chronicle stay in `sources` only; the brief draws on none of them by name.
- **Outline items sent to the card** (the brief cut them): the officer's blindness, Ephesus's two monuments, Valerian's exile, the Arsinoe conference, Nepos, Novatian, Rufinus, and what came of him 2 to 4. They are in the timeline (lines below) and, where an open question, in `uncertain`.

## 2. Clearly wrong (fewest words changed)

| Field | Old | New | Evidence |
|---|---|---|---|
| legacy.remembered[1] | "wrote a defense of him a century later, when the Arians claimed him" | "nearly a century later, when the Arians, the followers of Arius, who taught that there was once a time when the Son did not exist, claimed him" | Brief: "Nearly a century later"; Source Sheet header (about ninety years); ATH 29988-29989 for the gloss (Part 1: explain the name) |
| legacy.remembered[0] | "the great bishop of the Alexandrians" | "the great bishop of Alexandria" | EUS 39132-39134 (the old wording is not in the file) |
| legacy.remembered[2] | "charged him with sowing the seeds of the Anomoean heresy, Blomfield Jackson notes. Jackson adds that Lumper put the charge down to Basil's imperfect knowledge" | "says that, as far as he knows, Dionysius first gave men the seeds of the Anomoean impiety, the later teaching that the Son is unlike the Father. Blomfield Jackson, who translated the letter, adds that Westcott quotes Lumper as putting the charge down to ..." and "in Letter 188" | BAS 23712-23721 (Basil's own words; "impiety", "as far as I know"); the note at BAS 14429-14437 (Westcott quotes Lumper; Letter 188 gives "the Great"); gloss from the Source Sheet's Anomoeans entry. Old text named Jackson for what the note gives through Westcott |
| uncertain[5] | "in a later letter he calls them certain persons from Mareotis" | "in an earlier letter, to Domitius and Didymus" | EUS 40395-40400; McGiffert's note EUS 40361-40380: that letter was written some years before the letter to Germanus. The sheet's word "later" is wrong |
| briefReferences[4] | "VII.11.1 and 11.18-23, from the same letter" (Germanus) | "VII.11.1 and 11.18-19, from his letter to Germanus ... VII.11.20-23, from his letter to Domitius and Didymus" | EUS 40353-40361 and the note at 40361-40380 (VII.11.20 opens a different letter) |

## 3. The standard (layout, Part 1, date rule)

- **shortDescription** (new, fresh): two sentences, from the brief's heart (bishop from about 247, the letters, the Arians' claim, Athanasius's answer).
- **Field order** follows the layout: shortDescription, knownFor, otherNames, datesNote, placeNote, role, timeline, keyWorks, legacy, uncertain, sources, briefSources, briefReferences, quotationOriginals.
- **otherNames**: "Dionysius the Great" (plain string) became `{name, note}` with note "Eusebius calls him the great bishop of Alexandria, and Basil of Caesarea calls him the great Dionysius". Evidence: EUS 39132-39137; BAS 34880-34883 (and the note at 14429-14437). The note says what the form is, so it is not read as his name.
- **datesNote**: "Bishop from about 247; died ..." became "Bishop from about 247, in the third year of the emperor Philip, which McGiffert dates from the summer of 246 to the summer of 247; died ... after seventeen years as bishop, about 264 or 265; ...". Evidence: EUS 37071-37080 and its note; EUS 41901-41913 (date rule: the old source's own reckoning beside the "about" year).
- **keyWorks[1]**: "against Nepos, with his study of who wrote the Revelation of John" became "against Nepos, a bishop in Egypt who taught that Christ would reign on this earth a thousand years in bodily luxury, with his study of who wrote the Revelation of John, the last book of the Bible" (Part 1: explain Nepos and the Revelation). EUS 41288-41295; JER 40842-40880 ("a thousand years reign in the body").
- **legacy.traces** (new): three entries. Eusebius opens his seventh book with Dionysius's own words (EUS 39132-39137); Eusebius on the Revelation and the two tombs (EUS 18011-18016, 18150-18156, 20530-20533, 20548-20550); the Council in Trullo, 692, canon 2 (C7 26731-26744).
- **uncertain**: [2] gloss "the Revelation of John, the last book of the Bible"; [8] "against Sabellius, who taught that the Father and the Son were one and the same" (ATH 29604-29608, Part 1); four added: no date for Nepos, Arsinoe or On Promises (EUS-ed 41271-41278); whether he kept the school as bishop (EUS-ed 37532-37535); McGiffert on the letter to Domitius and Didymus and the desert place (EUS-ed 40361-40380, 37749-37752); McGiffert on Eusebius and the two Johns (EUS-ed 20550-20553, credited to him, not stated as the card's own).
- **sources**: modern notes taken out of old-source titles: "Church History, Books 6 and 7, with McGiffert's notes" -> "Church History, Books 3, 6 and 7" (the card now cites Book 3); "Defence of Dionysius, with Robertson's introduction" -> "On the Opinion of Dionysius (Defence of Dionysius)"; "Letter 9, to Maximus the Philosopher, with Jackson's notes" -> "Letter 9, to Maximus the Philosopher". The three works move to modernWorks (below). Added to `sources.about`: "Canons of the Council in Trullo, canon 2" (Council in Trullo; C7), which the card cites in the Trullo period and legacy.traces[2].
- **timeline** (new): 14 periods, 56 lines, each with its reference (work and section, file, lines) directly after the point, drawn only from the sheet lines I re-read. Dating: "About" only where the old source fixes it by reckoning or the year is Widely Accepted (about 247 from Philip's third year; about 250 for Decius's edicts; about 264 or 265; About 251 for Novatian's letter, with McGiffert's reasoning from Novatian's election in the note; 692 for Trullo; about 397 and about 402 for Rufinus and Jerome, the dates the sheet gives). Otherwise "Date unknown", "Under Valerian", "After the war", "Nearly a century later", "About a century later". Each period names its witness once at its head.
- **Left as it was:** knownFor, placeNote, role, keyWorks[0] and [2], legacy.remembered[3] and [4], uncertain [0], [1], [3], [4], [6], [7], the rest of [5] and [8], briefReferences except the one above, sources.ownWords and sources.about except the three titles.

## 4. Dates withheld (rest only on an editor's guess, so not written)

- Head of the school "231 or 232" (McGiffert; Jerome's editor "232"): the timeline says "Date unknown".
- The quarrel over the Son "about 260" (Robertson, ATH 29228): the timeline says "Date unknown"; the brief gives no year.
- The conference at Arsinoe "254 or 255" (Hefele and Dittrich, named by McGiffert, EUS 41271-41278): not used.
- "Exiled 257" under Valerian (Jerome's editor, JER 40842): the timeline says "Under Valerian".

## 5. Not found (left in place or not written)

- keyWorks[0], "the lapsed": held. EUS 38944-38951 (VI.46.1): his letter to the brethren in Egypt on Repentance sets out "what seemed proper to him in regard to those who had fallen". "Rebaptism" is held: JER 40842-40846. Left in place.
- Role, "Bishop and head of the school": the school headship while bishop is not held (McGiffert, EUS 37532-37535: "we do not know"). Left in place; now in `uncertain`.
- Eusebius "built much of Books 6 and 7 on his letters" (outline What came 2): only the opening of Book 7 is held at a cited line (EUS 39132-39137), so the card says that and no more.
- Robertson's "put an end to the controversy" stays as the existing `uncertain` line (ATH 29244-29245, credited to him).
- "The letter's recipients" for the Libyan letter: ATH 29870-29875 names Euphranor and Ammonius; used as it stands.
- No pagan account of the plague is held (the existing line stays).

## 6. Entry fields (release applies what the final check passes)

- **teaser**: no change. "Bishop of Alexandria through the persecutions of Decius and Valerian and the plague, whose letters Eusebius of Caesarea kept." says no more than knownFor and the brief (the Valerian persecution is held: EUS 40128-40174). `why` and `relationsSummary` are not in `Entry.existing.json`; none read, none changed.
- **dates / start / end / activeYear**: no change (place him on the map only).
- **modernWorks** (new; none listed on the entry), each moved word for word from the old source titles above and given one line on what it covers:
  1. title "Translator's notes to Church History, Books 3, 6 and 7, in Nicene and Post-Nicene Fathers, second series, vol. 1"; author "Arthur Cushman McGiffert"; year "1890"; note "Covers the dates, persons and places in Dionysius's letters, and where the date is only an editor's reckoning."
  2. title "Introduction and notes to On the Opinion of Dionysius, in Nicene and Post-Nicene Fathers, second series, vol. 4"; author "Archibald Robertson"; year "1892"; note "Covers the dispute over Dionysius's words on the Son, with the editor's view of Athanasius's defense."
  3. title "Notes to Letter 9 and On the Holy Spirit, in Nicene and Post-Nicene Fathers, second series, vol. 8"; author "Blomfield Jackson"; note "Covers Basil's charge against Dionysius and the other uses of his name."
  All three are public-domain Library editions (CORPUS-USE rights rules). The outline used no other modern work to clarify an old text or find one (the Hefele and Bardy/Loofs files were set aside).

## Timeline check applied

- Finding 1: timeline line "The quarrel over the Son" line 5 now reads "writes back at once, and inscribes his books" (applied).
- Finding 2: "Trial and exile" line 2 now says the prefect chose Cephro at the emperors' command, and the ban follows (applied).
- Finding 3: period `when` and all seven line `when` values changed from "About 263" to "After the war"; line 1 note kept (applied).
- Finding 3: Card_Edits.md section 3, removed "about 263 for the plague letter;" and added "After the war" to the phrases (applied).
- Finding 4: added the legacy.remembered[0] row to the section 2 table and changed "Left as it was" to remembered[3] and [4] (applied).
- Finding 5: section 5 entry for keyWorks[0] "the lapsed" replaced with the "held" wording (applied).
- Finding 6: added the Council in Trullo entry to `sources.about` after the Chronicle, and listed it in section 3 under sources (applied).
- Not applied: none.

## Final check applied

- keyWorks[1].about: "who taught that Christ would reign on this earth a thousand years in bodily luxury" changed to "who taught that there would be a thousand years of bodily luxury on this earth" (applied).
- Entry fields: none worded in Final_Check.md.
- The three `secondReading` values (same, minor, minor) are for release, not applied here.

## Not applied

- None. The optional timeline note (Sabinus) was not applied, as instructed.

## Aligned to the brief (Mark's ruling 2026-11-29)

Mark's ruling: keep recording and brief as is; change the card to align, and use "about" if a date is not clear. The brief says: "When plague came, about 263, many Christians, he wrote, nursed the sick without fear and caught it themselves". The card now gives the plague year as "About 263", with a note on how it is reached. The brief itself gives no reckoning; the note is taken from the held source (Eusebius, Church History VII.22.1 and the note to it, lines 41026-41031).

| Field | Old words | New words | Brief sentence it matches |
|---|---|---|---|
| `timeline[7]` ("War, then plague") period `when` | "After the war" | "About 263" | "When plague came, about 263, ..." |
| `timeline[7].lines[0..6]` `when` (all seven plague lines) | "After the war" | "About 263" | same |
| `timeline[7].lines[0].note` | "Eusebius gives no year here. McGiffert dates the letter shortly before Easter of 263 (lines 41028-41031)." | "Eusebius gives no year here. The year is reached by reckoning, and the old sources do not fix it: McGiffert reasons that the letter to Hierax, written while the war was still going on, belongs to 262, and that this one, written after the war closed, belongs to shortly before Easter of 263 (lines 41026-41031). It is told as about 263." | same |

Order and headline are as before the check: the period sits between "The quarrel over the Son" and "Old age and death", headline "War, then plague", witness and every line text and reference unchanged. The census card carries the same changes, with each `secondReading` as it was. `Card_Edits.md` section 3 listed "After the war" as a phrase in place of about 263; this section supersedes that for the plague letter.
