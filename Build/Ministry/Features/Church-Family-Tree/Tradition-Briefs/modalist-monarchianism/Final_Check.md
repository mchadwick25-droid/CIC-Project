# Final check: Modalist Monarchianism card

**FIX, 7 changes.** Five are to `modalist-monarchianism.card.json` and two are to `Card_Edits.md`. With changes 1 to 5 applied to a scratch copy of the census, along with the brief's three parts, `node tools/validate-census.mjs` gives 0 errors and 4 warnings. The four warnings are other entries' shortName lengths.

## Changes to the card

1. **Elders' answer, `quotationOriginals[1]`.** Add `"secondReading": "same"`. The source checker rendered this from Lagarde 3197-3200 as "We too know one God truly. We know Christ. We know the Son, who suffered as he suffered and died as he died, and rose on the third day, and is at the Father's right hand, and comes to judge the living and the dead. And we say these things, which we learned." The brief's rendering keeps every clause and has the same sense. The checker's F1 finding was about the two clauses the earlier draft cut, and the brief now gives both. The printed wording matches anf05 23162-23172 word for word, with the note removed. The Greek is a damaged scan, but the ANF print is held, so the printed wording stays on the card.
2. **Zephyrinus's saying, `quotationOriginals[4]`.** Add `"secondReading": "same"`. The checker's rendering from Wendland 18077-18078 is "I know one God, Christ Jesus, and apart from him no other who was born and could suffer." The only difference from the brief is "apart from" for "besides". The printed wording matches anf05 13621-13623, and the original matches Wendland 18077-18078.
3. **Timeline, Novatian, On the Trinity 12 (bar 30, bar 7).** The line is kept from the old card, but its source does not hold it. In anf05 61440-61496, Novatian's "they" are people who call Christ "merely man". He argues that if they grant the God who comes is the Father, they should not shrink from Sabellius. They are not people who call Christ the Father.
   - Old: "In his treatise on the Trinity, Novatian asks why those who call Christ the Father shrink from being joined with the boldness of Sabellius, who says that Christ is the Father."
   - New: "In his treatise on the Trinity, Novatian presses those who say Christ is only a man: if the God who comes is the Father, why do they shrink from being joined with the boldness of Sabellius, who says that Christ is the Father?"
4. **Timeline, Rufinus (bar 30).** The print at npnf203 56912-56913 reads "the Sabellian heresy, called by us 'the Patripassian'". "By Romans" is not held. It also blurs the Long-lined Creed's own contrast between Romans and easterners.
   - Old: "on account of the Sabellian heresy, called by Romans the Patripassian,"
   - New: "on account of the Sabellian heresy, which his own people call the Patripassian,"
5. **Timeline, Tertullian says Praxeas was the first to bring the teaching (bar 30).** The new Latin reference stops before the passage it cites. "nam iste primus ex" is at line 11710, "Asia hoc genus ... Romanae humo" at 11727, and "breue carceris taedium" at 11729.
   - Old: "tertullian_opera-pars3-lat_kroymann-csel47.txt lines 11707-11726"
   - New: "tertullian_opera-pars3-lat_kroymann-csel47.txt lines 11710-11729"

## Changes to `Card_Edits.md`

6. **Changes it does not list (bar 2).** Add the following under Timeline, after "Changed in place:":
   - "Kept lines with small changes: the notes on Noetus's first line, the Moses charge (now citing Filastrius 4283-4288 and Epiphanius), the second hearing, and Athanasius on the Pentapolis bishops ("about a century later"); references tightened on the school's argument, the refutations (13302-13309), Praxeas as first bringer (anf03 51036-51041; Kroymann 11710-11729), Dionysius on Ptolemais (Feltoe 5691-5697), Athanasius on the envoys (adds 29727-29731), Theodoret, and Augustine (adds 1715-1717); 'He gives no date' added to the Praxeas line; Novatian's byword line reread from its context (those who call Christ only a man); Rufinus's 'called by us' restored."

   Also add under "Sources for the brief":
   - "Retitled to match what the card cites: Tertullian's English now 'Against Praxeas and the work printed as Against All Heresies'; Eusebius's English 'Church History V-VII'; Augustine 'On Heresies 36 and 41'."
7. **Entry fields, `floorNote`.** Replace "Change it." with exact wording, and add the second fault:
   - Old: "`floorNote`: says Patripassianism is "the name Tertullian uses". The Latin of Against Praxeas does not hold the word; the earliest held use is Cyprian's, in 256 (R56). Change it."
   - New: "`floorNote`: says Patripassianism is "the name Tertullian uses". The Latin of Against Praxeas does not hold the word. It appears in the ANF print only in the editor's notes (anf03 51000, 53471), and the earliest held use is Cyprian's, in 256 (R56). Replace "the name Tertullian uses" with "a name its opponents gave it, first held in Cyprian in 256". The same note says the suffering of the Father is "the conclusion the position resists". Hippolytus has Noetus himself say the Father was born, suffered and died (R2, R11), and Epiphanius agrees (R63), so the sentence is false for Noetus. Only some of those Tertullian answers drew back from it (R46). This is for Mark."

## Each step

- **1, evidence and bar 1 to 9.** Two old lines fail: Novatian (change 3) and the Latin reference (change 5). The new Rufinus line also fails (change 4). Every new uncertain item and line I tested holds at its cited lines. I tested the lines from Epiphanius, Filastrius, Optatus, Niceta, Augustine, Theodoret, the Gallic Chronicle, the council's canon, Socrates, Arius, Basil and Origen. The short description holds and says the name is the tree's own.
- **2, nothing unlisted.** See change 6.
- **3, plan items.** Every item the plan sent to the card is on it. This includes R3/R69, R64-R66, R6/R63, R14, R15/R31/R72, R38, R49, R48/R75, R70/R71/R110/R111, R68, R53, R96, R89, R77/R78, the later accounts (R76, R92-R95, R97, R109) and the "modern label" point.
- **4, quotes.** All five modern renderings equal the brief's. All five printed wordings are as printed at their files and lines. The Kroymann 11834 original and the Wendland 18077-18078 original are as printed.
- **5, second readings.** Noetus's question: same (kept). Elders' answer: same (change 1). "We hold to the monarchy," stays "checked at card", since it is under the length that is read blind. Noetus's reason: minor (kept), because the checker notes "also" is dropped. Zephyrinus's saying: same (change 2). No quote changes meaning.
- **6, timeline and headlines.** All 21 headlines hold. Lines hold apart from changes 3 to 5.
- **7, census rules.** The modern works each get one line on what they cover. Quotation marks go only around a source's words. No audit file, review or ruling is named, and the spelling is American. The validator passes.

## The card hand's three flags, ruled on the evidence

- **Zephyrinus's death.** The card holds. Eusebius gives the first year of the Antoninus who followed Macrinus (npnf201 35480-35482). Counted on the emperors' years, that is 218. The research rates 217 Widely Accepted (R84). The print's note shows Eusebius's own table also gives 217 and agrees with the Liberian catalogue (35486-35507). The card tells "about 217", gives 218 in the note on Callistus's line, and keeps an open question on it. No change.
- **`floorNote` "the name Tertullian uses".** Not held: see change 7. The fix is to an entry field, so it is for Mark.
- **`end` 270.** The evidence does not hold an end in 270. Epiphanius reports many in Mesopotamia and around Rome holding the teaching in the 370s (R67). In 375 Basil charges Neocaesarea with renewing it (R74). The council of 381 condemns the Sabellians (R82). No held source says when it ended, and Optatus says the names were unknown in Africa in the late 300s (R78). If Mark agrees, the evidence supports "Around 200 to at least the 370s", with an end of about 375 to 381. Where the entry sits on the map is his call.

## After the batch review

**PASS.** The check covers the eleven changes in `Card_Edits.md`, "After the batch review", and each card field that restates the mended brief.

- **Nothing unlisted.** The card's diff in this pass holds changes 1 to 5, 8 and 9 and nothing else.
- **1 and 2, second readings.** Both hold. For the elders' answer, the brief's rendering and the source checker's rendering from Lagarde 3197-3200 have the same sense and every clause. The printed wording matches anf05 23162-23172, with the note removed. The ANF print is held, so the printed wording stays. For Zephyrinus's saying, the only difference from the checker's rendering is "besides" for "apart from". The printed wording matches anf05 13621-13623, and the original matches Wendland 18077-18078.
- **3, Novatian, On the Trinity 12.** Holds. At anf05 61477 he says "a bare man", at 61487-61489 "If the Father, why do they shrink from being associated with the boldness of Sabellius, who says that Christ is the Father?", and at 61491 "Christ is merely man". The sentence ends at 61494, so the widened range is right. The period's headline, "writes against those who say Christ is the Father", still stands on R51 and R52 (anf05 62899-62909, 63441-63453).
- **4, Rufinus.** Holds. npnf203 56911-56913 reads "added in our Church ... called by us 'the Patripassian'". "His own people" is the church of Aquileia. The card no longer mixes this up with the brief's 344 line, where Romans and easterners are set side by side.
- **5, Kroymann reference.** Holds. "nam iste primus ex" is at 11710, "Asia hoc genus ... Romanae humo" at 11727, and "breue carceris taedium" at 11729.
- **6 and 7, `Card_Edits.md`.** Both are in, word for word as the final check gave them.
- **8 and 9, "elder".** Both hold. The brief (2.3.3) says "Novatian, an elder of the church at Rome". Research.md S5 says "a Roman presbyter", and its Words to explain gives presbyters as "the elders who led the church with its bishop".
- **10, Told elsewhere.** Holds. The "After 222" period opens with the line at anf05 15528-15532, and Card-Handover.md's Told elsewhere table sends R31 to the card.
- **11, `briefParts`.** Holds. Part 3 has seven paragraphs, and parts 1 and 2 have eight each. The titles match `modalist-monarchianism.titles.txt`.
- **Fields that restate the brief.** Each of the five quotes' modern renderings appears word for word in `modalist-monarchianism.brief.txt`, and the brief is the three parts joined. The Zephyrinus timeline line gives the brief's rendering of his saying. The Dionysius note ("a real, distinct being") matches the brief's 2.7.2. The lines on Cleomenes, Zephyrinus, the uproar and Sabellius won back keep Hippolytus's claims his, as the mended brief does. The changed text is in American spelling.
