# Card edits: Modalist Monarchianism

The card is `modalist-monarchianism.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`. The census was not edited. The card was checked by putting it, with the brief's three parts, into a copy of the census outside the repo and running `node tools/validate-census.mjs` on the copy.

## Short description

- Old: "Around the year 200, Noetus of Smyrna was called twice before the elders of his church, its priests, for teaching that Christ was the Father himself, and was put out of the church. The same teaching reached Rome, where Hippolytus fought it, and Libya, where Dionysius of Alexandria wrote against it."
- New: "Modalist Monarchianism is the tree's name for a historical grouping of related teachings, not one organized body with a single theology. From around 200, in places from Smyrna to Rome to Libya, Christians held that Christ was the one God, the Father himself, who was born, suffered and died."
- Evidence: the outside review's request; the name is a modern label and the old sources use several (R43, R56, R70, R77); the teaching as the sources give it (R2, R11, R19, R34, R42).

## Sources for the brief (`briefSources`)

- Old: 6 works. New: 22. Kept the six (Hippolytus in English and Greek, Tertullian in English and Latin, Eusebius, Augustine) and added what the brief and the timeline stand on that the list lacked: Hippolytus's Refutation in Greek (Wendland); Novatian in Latin; Origen; Eusebius in Greek; Dionysius in Greek; Athanasius; Basil; Epiphanius; Filastrius; Theodoret; Optatus; Socrates; the council of Constantinople; Rufinus; Niceta; the two chronicles.
- Old title "Against the Heresy of One Noetus and Refutation of All Heresies IX, in English" now also names Novatian and Cyprian, whose letter and treatise stand in the same file.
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
- The teaching shaped as the Word shown at creation and going back to God (R107): rated Inferential-Thin; neither the brief nor the card.

## Entry fields

Changes the entry needs. None is made here.

- `longDescription`: replace the live text with the brief's three parts, joined by a blank line, as `modalist-monarchianism.brief.txt` has them.
- `briefParts`: three parts, "Before the elders" (8 paragraphs), "We hold to the monarchy" (8) and "Rome, under Zephyrinus" (8).
- `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `modernWorks`: as the card holds them.
- `briefReferences`: its 14 lines describe the old text and its old claims. Replace them from the brief's evidence record, or remove the field.
- `floorNote`: says Patripassianism is "the name Tertullian uses". The Latin of Against Praxeas does not hold the word; the earliest held use is Cyprian's, in 256 (R56). Change it.
- `end` 270 and `dates` "Around 200 to the late 250s": Epiphanius reports the teaching held in Mesopotamia and around Rome in the 370s (R67). The end year moves the entry on the map, so it is Mark's call.
- `region` "Smyrna, Rome, Libya" and `regions`: the record also reaches Tertullian's city in North Africa and, by Epiphanius, Mesopotamia. Add them if Mark agrees.
- `voices`, `livingEvidence`: see Not found.
- Unchanged: `name`, `why`, `teaser`, `relationsSummary`, `legacy`, `people` (apart from the years above) and `documentedStories`. They hold against the sources.
