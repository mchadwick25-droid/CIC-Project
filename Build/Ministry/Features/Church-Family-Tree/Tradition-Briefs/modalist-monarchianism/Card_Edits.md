# Card edits: Modalist Monarchianism

The card is `modalist-monarchianism.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`. The census was not edited. The card was checked by putting it, with the brief's three parts, into a copy of the census outside the repo and running `node tools/validate-census.mjs` on the copy.

## Short description

- Old: "Around the year 200, Noetus of Smyrna was called twice before the elders of his church, its priests, for teaching that Christ was the Father himself, and was put out of the church. The same teaching reached Rome, where Hippolytus fought it, and Libya, where Dionysius of Alexandria wrote against it."
- New: "Modalist Monarchianism is the tree's name for a historical grouping of related teachings, not one organized body with a single theology. From around 200, in places from Smyrna to Rome to Libya, Christians held that Christ was the one God, the Father himself, who was born, suffered and died."
- Evidence: the outside review's request; the name is a modern label and the old sources use several (R43, R56, R70, R77); the teaching as the sources give it (R2, R11, R19, R34, R42).

## Sources for the brief (`briefSources`)

- Old: 6 works. New: 22. Kept the six (Hippolytus in English and Greek, Tertullian in English and Latin, Eusebius, Augustine) and added what the brief and the timeline stand on that the list lacked: Hippolytus's Refutation in Greek (Wendland); Novatian in Latin; Origen; Eusebius in Greek; Dionysius in Greek; Athanasius; Basil; Epiphanius; Filastrius; Theodoret; Optatus; Socrates; the council of Constantinople; Rufinus; Niceta; the two chronicles.
- Old title "Against the Heresy of One Noetus and Refutation of All Heresies IX, in English" now also names Novatian and Cyprian, whose letter and treatise stand in the same file.
- Retitled to match what the card cites: Tertullian's English now 'Against Praxeas and the work printed as Against All Heresies'; Eusebius's English 'Church History V-VII'; Augustine 'On Heresies 36 and 41'.
- Evidence: the handover's sources table; each file exists under `cic/texts/` and the validator opens each.

## Open questions (`uncertain`)

- Old: 14 items. New: 22. Every old item kept in substance.
- Added: "What it was" (the outside review's point: related teachings in several places, not one organized church); the Heraclitus charge (R14); the date of Zephyrinus's death (R84); "The simple believers" (Tertullian says they took fright, not that they held Praxeas's teaching, R42); "The charge that it was Jewish" (R48, R75); "Novatian's naming" (R53); "Later accounts of Sabellius's teaching", with the sun and body-soul-spirit images as Epiphanius's report of his own day and the Gospel of the Egyptians (R68, R76, R92 to R94, R97, R100, R101, R109); "Where it was still held" (R67, R77, R78).
- Changed in place: "What they called themselves" now names Cyprian and Filastrius for Patripassians (R56, R69, R70); "Who brought it to Rome" now separates Hippolytus's Book IX and Book X (R15, R31); "Sabellius's home" is widened to "Sabellius's home and teacher" and adds Theodoret, Prosper and the Gallic Chronicle (R70, R71, R74, R91, R110, R111); "What Noetus called himself" now says it is an enemy's charge in every case (R3, R69); "Rome's bishops" adds that the print leaves unclear who first used the "two gods" taunt (R25, R27).
- Evidence: the handover's "Qualifications and disputes" list and the rows named.

## Quotations (`quotationOriginals`)

- Old: 4 entries. New: 5, one for each quotation the brief gives, in the brief's order: Noetus's question; the elders' answer; "We hold to the monarchy,"; Noetus's reason; Zephyrinus's saying.
- Kept unchanged: Noetus's question, "We hold to the monarchy," and Noetus's reason, with their verdicts. The brief's wording is the same word for word.
- Changed: the elders' answer. Old modern wording stopped at "rose on the third day. We say what we have learned" and left out two clauses. The brief now gives every clause, so the entry's modern words are the brief's and its note no longer says words were left out. Its old verdict "minor" was a verdict on the shorter wording and is removed.
- Added: Zephyrinus's saying, "I know one God, Christ Jesus, and besides him no other who was born and could suffer." Printed wording from ANF 5 (Refutation IX, Chapter VI), lines 13619-13623; Greek original from Wendland, lines 18077-18078. The note says the words are Hippolytus's report of them and that the print supplies "do I know" in italics.
- Two entries have no verdict yet: the elders' answer and Zephyrinus's saying await the blind second readings (`tools/list_second_readings.py` lists them). The validator names exactly these two.
- Evidence: the validator opens each printed and original wording in its file at the lines given.

## Timeline

- Old: 6 periods, 35 lines. New: 21 periods, 87 lines, in time order.
- Kept: each old line that holds, with its reference. The old final period, "Later writers, dates unknown", is gone: its lines now sit in the period of their writer (Epiphanius, Basil, Filastrius, Augustine, Theodoret).
- Added periods: Callistus and Sabellius about 217 (R26, R27); after 222, Hippolytus's Book X (R31, R32); Origen (R55); Cyprian in 256 (R56); the 260s (R90); around 320 (R79, R81); 344 (R98); the mid-300s (R89, R94 to R97); about 360 (R91); the 370s (R67, R68, R76, R92, R93, R99 to R103); 381 (R82); the late 300s (R69, R70, R78, R109); the early 400s (R106); about 428 (R77); about 450 (R71, R72); the two chronicles (R110, R111).
- Added to earlier periods, each at its cited line: Heraclitus (R14); the school's Scriptures from Baruch, and the two sayings of Jesus (R10, R13); Epiphanius's Ephesus, ten men, second hearing and death (R63 to R66); Zephyrinus's appointment, Zephyrinus's saying and Sabellius won back (R83, R24, R23); the school's images and Cleomenes's account (R18, R20, R21); Tertullian's account of the teaching, its arguments and the Jewish charge (R34, R40, R41, R44 to R48, R104, R105); Novatian's three further passages (R51, R52, R54).
- Changed in place:
  - The Zephyrinus line said "who died about 218" and counted it from Eusebius. The brief says about 217, the date the research rates Widely Accepted, and Eusebius's own words count to 218 by plain reckoning. The line now gives "about 199 to about 217", and the 218 count moves to the note on Callistus's line and to an open question.
  - The line on Zephyrinus and Callistus facing Hippolytus said Zephyrinus called Hippolytus's side worshippers of two gods. The print does not make plain whether Zephyrinus or Callistus is meant (R25), and the brief tells the taunt from R27. The line now says "someone" and the note says the print is unclear.
  - The Ptolemais lines said "late 250s". They now say "about 257", as the brief does (R58, R85), with the counting in the note.
  - The Epiphanius line was one long line and is now split into the Noetus lines in the first period and the Sabellius lines in the 370s.
  - The Basil line now carries the Jewish charge (R75) and a second line gives his accounts of Sabellius's teaching (R76, R92, R93).
  - Confidence tags were added where the research rates a line Contested or Widely Accepted.
- Kept lines with small changes: the notes on Noetus's first line, the Moses charge (now citing Filastrius 4283-4288 and Epiphanius), the second hearing, and Athanasius on the Pentapolis bishops ("about a century later"); references tightened on the school's argument, the refutations (13302-13309), Praxeas as first bringer (anf03 51036-51041; Kroymann 11710-11729), Dionysius on Ptolemais (Feltoe 5691-5697), Athanasius on the envoys (adds 29727-29731), Theodoret, and Augustine (adds 1715-1717); 'He gives no date' added to the Praxeas line; Novatian's byword line reread from its context (those who call Christ only a man); Rufinus's 'called by us' restored.
- Dates: each follows `standard/rigor.md`. About 199, about 217 and about 257 are counted and say so in the note; "after 222" is the editor's date and says so; the rest are the sources' own phrases or "date unknown".

## Modern works

- Old: 13. New: 22. Added the editions the new lines stand on that the entry did not name: Fausset's Novatian; Wendland's Refutation; Origen in ANF 9; Socrates, Rufinus and the councils in the Nicene and Post-Nicene Fathers; Optatus in English; Burn's Niceta; Mommsen's chronicles. One line each on what it covers. None is used for a claim.
- The Optatus entry gives the translator as the file does, which says the attribution is on outside grounds.

## Not found

Statements on the entry the held sources neither support nor contradict, left as they stand:

- `voices`, Tertullian: "coined much of the Latin vocabulary of the Trinity": a modern judgment; no held source says it.
- `voices`, Sabellius: "whose name stuck to the position longest, on the least evidence": a judgment; no held source says it.
- `livingEvidence.basis`: "believers often reinvent it unprompted": no old source says it.
- `people[0].year` 213 (Tertullian) and `people[1].year` 220 (Hippolytus): no held source gives either year; the sources give only "early 200s" and "after 222".

## Told elsewhere, for Connections

The handover's list, to go under Connections. The entry has no field for it: the page builds Connections from `relationsSummary` and the map's links. Where the list goes is for Mark.

- Callistus's own teaching and his dealings at Rome (R22, R28, R29, R30): roman-church-third-century, on the tree.
- Praxeas turning the bishop of Rome against the New Prophecy, and Montanists who held the teaching (R33, R36, R50, R73): montanism-the-new-prophecy, on the tree. The card keeps the old line on Praxeas and the bishop (R36), which holds.
- Dionysius's letters, Rome's letter against the Sabellians, and Basil's judgment of Dionysius (R57, R59, R61, R62, R87, R88, R91): dionysius-of-alexandria, on the tree. The card keeps Dionysius's own words on Ptolemais (R57, R58) and the name "the Libyan" (R91).
- Hippolytus's lost book against thirty-two heresies (R80): hippolytus-of-rome, on the tree.
- Neocaesarea charged with renewing Sabellius's teaching (R74, R75): anatolian-church-third-century, on the tree. The card keeps Basil's two letters, which carry the Libyan and the Jewish charges.
- Arius and his bishop, and Sabellius's "Son-and-Father" (R79, R81): alexander-of-alexandria, on the tree. The card keeps both lines, as the plan sent them.
- The council of 381 condemning the Sabellians (R82): first-council-of-constantinople-381, on the tree. The card keeps the line, as the plan sent it.
- Hilary's speech made up for Sabellius (R108): hilary-of-poitiers, on the tree. Not on the card.
- Hippolytus's "to this day" among Cleomenes's successors (R31): the card. It is the first line of the "After 222" period (Refutation X 23, anf05 15528-15532).
- The teaching shaped as the Word shown at creation and going back to God (R107): rated Inferential-Thin; neither the brief nor the card.

## Entry fields

Changes the entry needs. None is made here.

- `longDescription`: replace the live text with the brief's three parts, joined by a blank line, as `modalist-monarchianism.brief.txt` has them.
- `briefParts`: three parts, "Before the elders" (8 paragraphs), "We hold to the monarchy" (8) and "Rome, under Zephyrinus" (7).
- `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `modernWorks`: as the card holds them.
- `briefReferences`: its 14 lines describe the old text and its old claims. Replace them from the brief's evidence record, or remove the field.
- `floorNote`: says Patripassianism is "the name Tertullian uses". The Latin of Against Praxeas does not hold the word. It appears in the ANF print only in the editor's notes (anf03 51000, 53471), and the earliest held use is Cyprian's, in 256 (R56). Replace "the name Tertullian uses" with "a name its opponents gave it, first held in Cyprian in 256". The same note says the suffering of the Father is "the conclusion the position resists". Hippolytus has Noetus himself say the Father was born, suffered and died (R2, R11), and Epiphanius agrees (R63), so the sentence is false for Noetus. Only some of those Tertullian answers drew back from it (R46). This is for Mark.
- `end` 270 and `dates` "Around 200 to the late 250s": Epiphanius reports the teaching held in Mesopotamia and around Rome in the 370s (R67). The end year moves the entry on the map, so it is Mark's call.
- `region` "Smyrna, Rome, Libya" and `regions`: the record also reaches Tertullian's city in North Africa and, by Epiphanius, Mesopotamia. Add them if Mark agrees.
- `voices`, `livingEvidence`: see Not found.
- Unchanged: `name`, `why`, `teaser`, `relationsSummary`, `legacy`, `people` (apart from the years above) and `documentedStories`. They hold against the sources.

## After the batch review

The brief was mended in the batch review and then took the checkers' words (Evidence.md, "The batch review"). This pass brings the card in step and applies the final check's changes. Each change is held at its file and lines.

### The final check's changes

None of the seven was in before this pass. All seven are applied now, as the final check gives them, apart from one reference widened so the changed line holds (change 3).

1. `quotationOriginals[1]` (the elders' answer). Old: no `secondReading`. New: `"secondReading": "same"`. Rows: R7; anf05 23162-23172; Lagarde 3197-3200.
2. `quotationOriginals[4]` (Zephyrinus's saying). Old: no `secondReading`. New: `"secondReading": "same"`. Rows: R24; anf05 13619-13623; Wendland 18077-18078.
3. `timeline`, Middle of the 200s, Novatian On the Trinity 12.
   - Text. Old: "In his treatise on the Trinity, Novatian asks why those who call Christ the Father shrink from being joined with the boldness of Sabellius, who says that Christ is the Father." New: "In his treatise on the Trinity, Novatian presses those who say Christ is only a man: if the God who comes is the Father, why do they shrink from being joined with the boldness of Sabellius, who says that Christ is the Father?" Rows: R53; anf05 61477 ("a bare man"), 61487-61489, 61491 ("Christ is merely man").
   - Reference. Old: "lines 61474-61489". New: "lines 61474-61494". The old range stops before 61491, where Novatian's "they" are those who say "Christ is merely man", and the new text stands on that line. The range now ends where his sentence ends. Rows: R53.
4. `timeline`, Early 400s, Rufinus. Old: "on account of the Sabellian heresy, called by Romans the Patripassian," New: "on account of the Sabellian heresy, which his own people call the Patripassian,". Rows: R106; npnf203 56912-56913 ("called by us").
5. `timeline`, Tertullian on Praxeas as first bringer, Latin reference. Old: "tertullian_opera-pars3-lat_kroymann-csel47.txt lines 11707-11726". New: "tertullian_opera-pars3-lat_kroymann-csel47.txt lines 11710-11729". Rows: R35; Kroymann 11710 ("nam iste primus ex"), 11727, 11729 ("breue carceris taedium").
6. `Card_Edits.md`, Timeline and Sources for the brief: the two unlisted-change notes added as the final check words them.
7. `Card_Edits.md`, Entry fields, `floorNote`: "Change it." replaced with the exact wording and the second fault, as the final check words it. For Mark.

With changes 1 and 2, the Quotations note above that two entries await blind second readings no longer holds: all five entries now carry a verdict.

### The card in step with the mended brief

8. `timeline`, Middle of the 200s, headline. Old: "Novatian, a presbyter at Rome, writes against those who say Christ is the Father". New: "Novatian, an elder at Rome, writes against those who say Christ is the Father". Rows: R51, R52; Research.md S5 ("a Roman presbyter") and its Words to explain ("presbyters: the elders who led the church with its bishop"); brief 2.3.3, "Novatian, an elder of the church at Rome". The card already gives the print's "presbyters" of Noetus's hearings as "elders".
9. `timeline`, Middle of the 200s, witness. Old: "Novatian, a presbyter of the church at Rome, an opponent". New: "Novatian, an elder of the church at Rome, an opponent". Rows: as change 8.
10. `Card_Edits.md`, Told elsewhere. Added: "Hippolytus's "to this day" among Cleomenes's successors (R31): the card." It was already on the card, as the first line of the "After 222" period; Card-Handover.md's Told elsewhere table now sends it there. Rows: R31; anf05 15528-15532.
11. `Card_Edits.md`, Entry fields, `briefParts`. Old: "Rome, under Zephyrinus" (8). New: "Rome, under Zephyrinus" (7). Part 3's last paragraph, on Cleomenes's successors after 222, was moved up into the Cleomenes paragraph in the mend, and Mark's choice then cut that sentence; the part now has seven paragraphs. Rows: R31, R27.

### Checked and left

- The short description, `briefSources`, `uncertain` and `modernWorks` repeat none of the changed sentences.
- The five modern renderings equal the brief's word for word, and the printed wordings are unchanged.
- The Dionysius note ("A hypostasis is a real, distinct being") matches the brief's 2.7.2.
- The timeline's "After 222" period stays. The brief no longer tells the date, and Card-Handover.md no longer lists it under Dates, but the card dates the line from the editor's date for Callistus's end, as its note says.
- The timeline lines on Zephyrinus, the school's return to the "mire", the uproar and Sabellius won back keep Hippolytus's claims his, as the mended brief does; their references match the evidence record.
- No British spelling is on the card. "Worshippers" is the brief's spelling.
- `presbyter` stays in the Latin title of Fausset's Novatian, a modern work's own title, and in the lines on Arius and his fellow presbyters, which the brief does not tell.
- `longDescription`: the Entry fields instruction (the three parts as `modalist-monarchianism.brief.txt` has them) stands; that file now holds the mended parts.

## 2026-12-08 — In step with the whole-text listen

- After Zephyrinus died, about 217: "from fear of him" is now "because he feared Hippolytus", as the brief now says (part 3, 3.6.3; R26, "from apprehension of me"). The card's later line already names Hippolytus.
