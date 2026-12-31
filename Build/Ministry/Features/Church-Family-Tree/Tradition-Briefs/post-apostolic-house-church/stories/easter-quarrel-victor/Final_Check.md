# Final check: the Easter quarrel under Victor of Rome

**FIX: 12 changes.** All are worded fixes to `Card_Edits.md` and one to the card. None needs the brief or the card rebuilt, and no start or end year moves. One matter goes to Mark: the "Pamfilus clause" the writer could not find (`Card_Edits.md`, Needs Mark 6). The tier, the readings, the spelling "pascha" and the verification are ruled here, and none is a stop.

## What holds

- **Edits and fields (step 1).** Title, `when`, tier, verification, teaser, caveat, sources and modern works hold against their rows and lines. The teaser stands on R5, R11, R14 and R16. Each sentence of the caveat holds: the three late accounts are each named with their writer and Contested, and Victor's act is Documented as Eusebius tells it. I read every edit to the home card at its cited lines: Eusebius V.22 to V.25 (npnf201 31002-31697), III.31 (19075-19077), IV.26 (25470-25476, 25782-25787, 25807-25816), VI.13 (34260-34266), Constantine (64606-64614, 64677-64681; Heikel 11416-11421), ANF 8 (72491-72513, 72575-72637, 72660-72670), ANF 1 (54615-54645), Jerome's Lives (51552-51558, 53460-53463, 53633-53641, 54696-54718, 55123-55203), his Chronicle (43322-43330, 43382-43397), Epiphanius (18900-18911, 18978, 18988-18996), ANF 6 (14742-14749, 15096-15127), Socrates (16224-16238; Hussey 8986-8990), Sozomen (41760-41784), Michael (14841-14866), Hippolytus (ANF 5 13066-13094, 25157-25171), Firmilian (39576-39582), Athanasius (56507-56510, 60566-60571), Antioch (Pedalion 37997-38003), the Book of the Popes (Duchesne 107115-107124), Clement (ANF 2 55493-55511) and Otto (21359-21368, 22684-22692). The card's text meets bars 1 to 9, except for the fixes below. No card text uses a wording on the research's Do not say list. "Excommunicated", "with the Jews", "Polycarp of Ephesus", "Victor and Polycarp", "Theophilus of Alexandria" and Bacchylus "for all Achaia" appear only in their late writers' voices, each with a note. "Quartodecimans", "Nisan", "pope", "Easter Sunday" and "the Jews" in our own English do not appear.
- **Nothing unlisted (step 2).** The item is new. Every change to the home card is listed in `Card_Edits.md` with old words, new words and evidence. The census is unedited (`git status` shows no change to it).
- **Plan items (step 3).** Every piece in Card-Handover, Sent to the card, is placed where `Card_Edits.md`'s table says: the three late endings (I.2, F.3, H.2, the caveat, open question 9), Socrates and Jerome (F.1, E.4), Victor's years (20.2, E.1, E.2, G.1, open question 13), the other bishops' names, each side's reason at a remove (I.3, B.2), the plate, the leaven, "forty", the thanksgiving, the pun and V.25's heading, the clause after 325 (D.5, with D.4's note that the canon does not say the fourteenth day), Rufinus's "those with them" (20.20) and the spelling. "Nisan" is not used. "No outsider source" is rightly not placed: nothing is held, and the caveat already says whose words the record is. The peace of Polycarp and Anicetus stays in its own period and is never told as the end of Victor's quarrel. Every Told elsewhere row has its line, and each pointer names an entry by its census name. Five pointers name an entry that does not tell the thing pointed to (fixes 6, 8, 10, 11, 12).
- **Quotes (step 4).** Each `modern` is the brief's own span, the first two joined across "he wrote to Victor" and "they wrote", as the validator joins them: 8 spans, 6 entries. Each `printed` stands at its NPNF 2.1 lines (31324-31325, 31694-31696, 31387, 31398-31400, 31521-31522, and 31610-31612 with 31655-31656, the translator's note between). The two `original` entries stand at their lines: ANF 8 72579-72581, and npnf201 31616-31619, whose four words are clean. The garbled letters in that note lie outside them.
- **Second readings (step 5).** The writer's readings stand, and none changes. I compared each with the source checker's rendering (`Source-Check.md`, My renderings of the quotes). By the rule the other final checks use, only synonyms or word order give "same", and an added or dropped word or a changed construction gives "minor":
  - "Without tampering": same. The only difference is "unaltered" for "without tampering", a synonym.
  - The Palestinian letter: same. The only difference is "pass" for "go".
  - The seven relatives: same, word for word.
  - "Not frightened": minor. Beside the synonyms, the checker has "me" where the brief has "us", which changes whom the threat reaches.
  - The fast: minor. The brief adds "our".
  - Anicetus: minor. The brief drops "with each other" and "from each other", and turns "yielded the thanksgiving to Polycarp" into "gave way to Polycarp in the thanksgiving".

  The checker's "same in sense" for the fourth and fifth agrees with "minor": the sense is the same and the wording differs. No quote changes meaning, so there is no bar 8 finding. The fourth quote's Greek is held only in the damaged scan beside Jerome, and it is rightly left off: the card gives our English, with the held print in `printed`.
- **Timeline (step 6).** Every line, period `when`, headline and witness holds at its source, except for the fixes below. A.1 holds: Melito's words are at npnf201 25782-25787 and Otto 21366-21368. E.3's "fourth year of Severus" is the Chronicle's placing, and the line says so. Period D's headline holds on Epiphanius, the one writer in it who names the fourteenth day.
- **Census rules (step 7).** The nine modern works each have one line on what they cover. Two census rules are broken: a period name in quotation marks (fix 4) and a note that tells the card's own edit history (fix 3). No audit file, review or ruling is named. Spelling is American. The keys the validator reads (`verification`, `quotationOriginals`, `secondReading`, `modernWorks`) pass by reading. `node tools/validate-census.mjs` was not run, because this check is read-only. The release runs it.
- **Verification.** "Checked against the primary text in translation" holds. The letters and Eusebius's account are read in McGiffert's English, since the Greek of Church History I to V is not held. Greek is read only in single phrases in editors' notes and in the scan beside Jerome.
- **The tier (step 7).** Tier 1 holds. The template's tier 1 is a named author's text with its book and chapter: "Tell as historical narrative with the author and source named", the author's limits acknowledged. The story stands on letters by named bishops (Polycrates, Irenaeus, the bishops under Theophilus and Narcissus), as one named author, Eusebius, copies them in a named book (Church History V.22 to V.25). Each row the brief tells is rated Documented. The brief names Eusebius and says he wrote more than a century later. Tier 2 is "community tradition": a collection whose authority stands in place of any one telling ("They say of..."). Nothing here rests on a collection's authority. Each letter is a dated, signed document, and the tier names the text it reaches us in. The Contested matter, how the break ended, is held at the card's late lines and is not in the telling. No FIX. It is not a stop.
- **Entry fields (step 8).** Item 1 holds. "Wrote to him" is what the record gives (R22, Irenaeus's letter). "Who kept Rome's day himself" stands on R16 (he "maintained" the Lord's day only) and R20 (Rome's own custom), and "visitors" on R20 ("those who came to them"). The new sentence is 26 words, one chain. Items 2 and 3 hold: `people` lists Irenaeus, Polycrates and Polycarp, and every pointer names an entry that exists under that name. No start or end year moves.
- **The spelling "pascha".** It holds as written: once, lower case, in the note on line 20.4. It is cited there as the Greek word (πάσχα is a common noun in the Greek the line cites, Otto 22689 and Holl 18993), not as an English name for the feast. The tree's own word for the Christian feast stays "Easter". The overlap tool reads only capitalized words (`tools/check_tree_overlap.py` line 35), so the lower case also keeps it from being misread as Pascal or Pasha.
- **The waiting list.** The card now holds what both lines asked. The line from `greek-apologists-second-century` ("the Easter quarrel story": Laodicea, and the fourteenth day at ANF 8 72494-72496) is met by A.1 and A.2. The line from `polycarp-of-smyrna` (the Easter dispute in depth: Asia's custom, Polycrates, Victor's attempt, Irenaeus's plea, with Socrates, Sozomen and Michael) is met by the brief and by 20.4 to 20.21, F.1 to F.3 and H.2. Closing them is the coordinator's matter. The Victor and Anicetus lines stay open.

## Fixes

Each change is to `Card_Edits.md` unless the file is named. Where one change falls in two places, both are given.

**1. Bar 30: line 20.2's reference.** "Victor succeeded Eleutherus" runs over 31002-31003 and 31038, and the verb is at 31038. The writer's own evidence says so.
- Old: `| line 31003 | lines 31002-31003 | R28:`
- New: `| line 31003 | lines 31002-31003, 31038 | R28:`
- Old: `lines 31002-31003. note: About 189`
- New: `lines 31002-31003, 31038. note: About 189`

**2. Bar 30: line 20.3's reference.** Theophilus is named at 31061, outside the lines cited.
- Old: `lines 31074-31076, 31093-31094, 31124-31125. note: Eusebius sets them`
- New: `lines 31061, 31074-31076, 31093-31094, 31124-31125. note: Eusebius sets them`

**3. Bar 30, census rule.** The note on line 20.11 tells the card's edit history, which no live text may carry.
- Old: `lines 31385-31387. note: The old line gave these words with his years; they are kept as they were. (R10)`
- New: `lines 31385-31387. (R10)`

**4. Bar 30, census rule: quotation marks only around a source's own words.** "In Anicetus's time" is the card's period name, not a source's words.
- Old: `Irenaeus goes on to Polycarp's stay at Rome in Anicetus's time, which is told under "In Anicetus's time". |`
- New: `Irenaeus goes on to Polycarp's stay at Rome in Anicetus's time, which is told in the earlier period of that name. |`
- Old: `Irenaeus goes on to Polycarp's stay at Rome in Anicetus's time, which is told under "In Anicetus's time". (R20, R21)`
- New: `Irenaeus goes on to Polycarp's stay at Rome in Anicetus's time, which is told in the earlier period of that name. (R20, R21)`

**5. Bar 30: line 20.22's reference.** The line says what chapter V.25 quotes and leaves out. 31675-31677 holds only the heading. The chapter runs to 31697.
- Old: `lines 31675-31677. note: No source of the time says how it ended.`
- New: `lines 31675-31697. note: No source of the time says how it ended.`

**6. Bars 22 and 30: line A.1's pointer.** `greek-apologists-second-century` names Melito and tells his petition to the emperor. It never tells the Laodicea quarrel or his On the Passover (no "Laodicea", "Passover" or "Easter" in the entry). As written, a reader would go there for Laodicea and find nothing. The pointer is true of Melito.
- Old: `More of this is told under The Second-Century Greek Apologists. (R13)`
- New: `More of Melito is told under The Second-Century Greek Apologists. (R13)`

**7. Bar 18: a name not spelled as the census spells it.** The census spells the bishop of Hierapolis "Apollinaris" ("Apollinaris, bishop of Hierapolis" in `greek-apologists-second-century`, and "Apollinaris of Hierapolis" four times). "Apolinaris" appears nowhere on the tree.
- In the period A paragraph and lines A.2 and A.3 (nine places: one in the period's `witness`, five in A.2, three in A.3):
- Old: `Apolinaris`
- New: `Apollinaris`

**8. Bars 4 and 22: line D.5's date note and pointer.** The Panarion itself gives Epiphanius's time. Two chapters before, he counts "the twelfth year of the reign of Valentinian and Valens" (Holl 17225-17227). By plain counting from their accession in 364, that is about 375, so "the 370s" holds on an old source and not on "the date given". The `when` stays "In the 370s". The Epiphanius entry tells his Panarion, but never the fourteenth-day keepers.
- Old: `lines 18900-18911, 18978. note: Epiphanius is hostile to them. He wrote about fifty years after Nicaea, so by his account some still kept the fourteenth day then. The year is not in the lines cited; the 370s is the date given for the Panarion. More of this is told under Epiphanius of Salamis. (R39)`
- New: `lines 18900-18911, 18978; his own time, Panarion 48, lines 17225-17227. note: Epiphanius is hostile to them. He wrote about fifty years after Nicaea, so by his account some still kept the fourteenth day then. Two chapters earlier he gives his own time as the twelfth year of the emperors Valentinian and Valens, about 375. More of Epiphanius and his Panarion is told under Epiphanius of Salamis. (R39)`

**9. Bar 30: the Epiphanius source's `lines`, so that its note "Written in the 370s" is held (fix 8).** File: `easter-quarrel-victor.card.json`, `sources[9].lines`.
- Old: `"lines": "18900-18911, 18978"`
- New: `"lines": "17225-17227, 18900-18911, 18978"`

**10. Bars 22 and 30: line F.1's pointer.** The Socrates entry tells nothing of Easter or Victor.
- Old: `More of this is told under Socrates of Constantinople. confidence: Contested. (R40)`
- New: `confidence: Contested. (R40)`

**11. Bar 30: line F.2's reference and pointer.** Sozomen's sentence is at 41769-41771. Lines 41766-41768 hold only a translator's note. The Sozomen entry tells nothing of Easter, Victor or Polycarp.
- Old: `lines 41766-41768. note: Irenaeus pairs`
- New: `lines 41769-41771. note: Irenaeus pairs`
- Old: `has the names wrong. More of this is told under Sozomen. confidence: Contested. (R48)`
- New: `has the names wrong. confidence: Contested. (R48)`

**12. Bars 22 and 30: line F.3's pointer.** As in fix 11.
- Old: `the quarrel ended. More of this is told under Sozomen. confidence: Contested. (R60)`
- New: `the quarrel ended. confidence: Contested. (R60)`

## For Mark

1. **The "Pamfilus clause"** (`Card_Edits.md`, Needs Mark 6). The writer found no definition of it in any file read, and added none. I found none either. Mark to say what it is. It does not block the card.

Settled here, so they do not go to Mark: the tier (1, above), the second readings (as set), the spelling "pascha" (holds), the A.1 pointer (fix 6), and Epiphanius's date (fix 8). The item's place beside the Scillitan item, and closing the two waiting-list lines, are the coordinator's matter.

## Notes, not blocking

- The note on line 20.4 ends "This card says Easter for the Christian feast and Passover for the Jewish one." Lines A.3 ("the Lord's true Passover"), B.2 and I.3 ("the Lord's mystery of the Passover") and period A's headline use Passover in the writers' Christian sense. The sentence could be dropped.
- Line 20.7 now reads "the churches of Asia, which decided to hold to the old custom". Eusebius says the bishops decided (R5, 31310-31312). "The bishops of Asia, who decided" would match him.
- Line 20.3 says "Eusebius names the bishops of that time" and gives four. The same chapter also names Victor, Serapion of Antioch and Demetrius of Alexandria (31002-31061).
- The card now spells Rome's bishop "Eleutherius" (line 20.1, existing) and "Eleutherus" (G.1). The census uses both, 16 and 22 times.
- Line 20.25 says "a fragment". It stands on two (ANF 2 55495-55505 and 55509-55511).
- Line E.3's reference begins at 43382, an earlier entry of the Chronicle. The line stands on 43388-43397.
- Line 20.20's note on the Greek and Rufinus stands on ANF 1 54640-54642, and its note on the sense stands on 31553-31589. Both lie outside the line's reference, though inside the card's sources.

## Applied

Each fix was applied word for word. The brief, `Evidence.md`, `Center.txt` and `Short-Telling.txt` are unchanged.

1. Line 20.2's reference: applied, in the table row and in line 20.2.
2. Line 20.3's reference: applied.
3. Line 20.11's note: applied.
4. "In Anicetus's time" in quotation marks: applied, in the table row and in line 20.20.
5. Line 20.22's reference: applied.
6. Line A.1's pointer: applied.
7. "Apolinaris" to "Apollinaris": applied in the nine places named (one in period A's `witness`, five in A.2, three in A.3). The one other "Apolinaris", in the Told elsewhere table row "Apolinaris of Hierapolis on the Passover", is outside the places the fix names and is left as it was.
   - Later, on the coordinator's instruction, that row was changed too: "Apolinaris of Hierapolis on the Passover" now reads "Apollinaris of Hierapolis on the Passover". "Apolinaris" no longer appears in `Card_Edits.md`.
8. Line D.5's date note and pointer: applied.
9. `easter-quarrel-victor.card.json`, `sources[9].lines`: applied. The JSON parses.
10. Line F.1's pointer: applied.
11. Line F.2's reference and pointer: applied.
12. Line F.3's pointer: applied.

The "Pamfilus clause" (`Card_Edits.md`, Needs Mark 6) is settled by Mark's ruling of 2026-12-15 in `Decision-Log.md` ("Add Pamfilus clause and the Nicaea clause"). It is not changed here.
