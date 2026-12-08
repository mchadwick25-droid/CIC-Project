# Card edits: The Church of Roman Palestine before Constantine

The card is `palestinian-church-pre-constantinian.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`; none appears on the card. The census was not edited. The validator was run on a scratch copy of the census, with the brief's three parts set as `longDescription` and `briefParts`; its only errors are the four missing `secondReading` verdicts, which the card check sets.

There are 22 edits.

## Short description

1. Old: "At Caesarea in Roman Palestine, the teacher Origen settled about 231, and the church elder Pamphilus later gathered a library there that held Origen's books. When persecution came, Pamphilus's friend Eusebius wrote down the martyrs of the province by name."
   New: the bishops of Caesarea and Jerusalem writing to the churches about Easter, and many believers confessing one God and Christ as king in a persecution of eight years; then a second sentence saying "the church of Roman Palestine" is the tree's own name and the record speaks of the bishops of Palestine and of two seats, Caesarea and Jerusalem.
   Evidence: R1 to R3, R61, R92. The tree's own name: no held line names this church so. The old text told the library first, which the brief tells inside part one's whole picture.

## Sources for the brief (`briefSources`)

2. Old: 8 works. New: 17. One title is reworded: "Letter to Origen and Origen's Letter to Africanus, in English" now also names Against Celsus, which the same file holds and the timeline cites (R134). The old Aristides entry now reads "Epistle to Aristides and fragments of the Chronography" (R42 to R45). Added: the Passion of Procopius (R130 to R133); Pamphilus's Apology, Book I, in Rufinus's Latin (R52 to R57); Photius, Library 118 (R114, R115, R138); Origen's Commentary on John (R135, R136); Gregory's Oration (R46 to R51); Firmilian's letter in Latin and in English (R137); Epiphanius, Panarion 64 (R138, R139); Sozomen V.21 (R146). The Syriac chronicle entry is kept. Evidence: each file exists under `cic/texts/` and each quotation's file is among them.

## Open questions (`uncertain`)

Old: 12 items. New: 24. Eight kept as they stood: when Origen moved; how long he taught; the year Pamphilus died (two sentences split, no change of fact); the library at Caesarea; where the Hexapla was kept; where Africanus lived; when Africanus and Origen wrote; Alexander's library.

3. Changed, "When the persecution began": adds that Eusebius places it near the feast of the passion (R58).
4. Changed, "Whether Pamphilus taught Eusebius": adds that Eusebius calls Pamphilus his master in the longer form of the Martyrs of Palestine (R93).
5. Changed, "One main witness": now says what Eusebius saw himself (the churches torn down, the Scriptures burned, some martyrs) and that he lived in Pamphilus's house; for other events he is a later reporter (R71, R96, R79).
6. Replaced, "Leaders and others": by two items, "Jerusalem and Caesarea" and "The rest of Palestine". Both state only what the held lines show (R5, R15, R46, R102, R130, R63, R73, R90, R144, R101; R40 for the Lord's relatives), and that the lines say little of ordinary believers outside Caesarea.
7. Added, "Who ordained Origen": Eusebius, Jerome and Photius differ on the bishop's name (R18, R20, R22, R103, R140).
8. Added, "Where Origen died": Eusebius no place; Jerome Tyre; Photius two reports and prefers Tyre (R113, R115, R142).
9. Added, "What Epiphanius says of Origen": told only by a hostile writer (R138, R139).
10. Added, "Narcissus's age": 116 or 110 (R11).
11. Added, "The two forms of the Martyrs of Palestine": the Homer line and Procopius's day (R59, R130 to R133).
12. Added, "How many died at Phaeno": thirty-nine or forty (R91).
13. Added, "How the persecution ended": eight complete years, the recantation, mild decrees; the held lines give neither its text nor its date, nor any later act of Maximinus; Jerome's phrase "the persecution of Maximinus" for Pamphilus's death (R92, R122).
14. Added, "Who taught Pamphilus": Photius on Pierius against Eusebius on Achillas (R129, R147).
15. Added, "What Pamphilus wrote": letters only, or five books of the Defense (R114, R120, R122, R125).
16. Added, "What Eusebius leaves out": the divisions before and in the persecution, no person or place named (R88, R97).
17. Added, "Whether this church continued as the church of Jerusalem": the tree's rating, Inferential-Thin, and that no held line makes the tie; this is the entry's own `livingEvidence`, restated here.

## Quotations (`quotationOriginals`)

The entry had none. New: 4, one for each quotation the brief gives.

18. The bishops' closing words on the passover (R3). Printed English only; Book V of the Church History in Greek is not held.
19. Alexander and Theoctistus to Demetrius (R17). Printed wording is the Greek of Schwartz, with the printed English beside it.
20. Africanus to Origen, "I have struck the blow" (R31). Printed English only.
21. Pamphilus on Origen's rule (R54). Printed wording is Rufinus's Latin; Pamphilus's Greek is lost.

No `secondReading` is set. The four are six words or longer, so they await the blind second readings (`tools/list_second_readings.py`); the validator names exactly these.
The plan's list also named a fifth quotation, the martyr's second answer (R83). The brief no longer quotes it, so it has no entry; the timeline tells it without quotation marks.

## Timeline

22. Old: 6 periods, 42 lines. New: 18 periods, 144 lines, in time order, every line with its reference. The old card's claims are all carried except as listed below; wording was rebuilt from the rows so that each line stands on its cited lines.
   - Changed: Procopius's day. The old card gave June 7; the shorter form gives June 7 and the Latin Passion July 7, so both are told, rated Contested (R59, R133).
   - Changed: the persecution's month, now both months (R58).
   - Added to carry the plan's card list: the shorter and longer forms (R130 to R133); Origen's move and the bishops' names (R20, R21, R140); Narcissus's age (R11); Epiphanius (R138, R139); Photius and Pamphilus's authorship (R114, R120, R128, R129); Firmilian's report on Jerusalem (R137); the end of the persecution and Maximinus (R75, R91, R92).
   - Added, the wider Palestinian landscape from held lines only: Tyre and Ptolemais at the passover meeting (R2); Scythopolis, its church, and Procopius's three services (R130, R131); Gaza (R63, R73, R90); Ascalon (R144); Emmaus (R27, R28); Bethlehem, the Jordan and Jericho in Origen's own words (R134, R135, R143); Paneas and its statue (R101, R146); Jerusalem's own line of bishops and its chair of James (R5, R6, R102, R109).
   - Added, the martyrs and other pieces the plan sends to the card, each at its cited line: Alphaeus and Zacchaeus (R61); Romanus (R62); Timotheus of Gaza (R63); Aedesius and Pamphilus's school (R67, R145); Agapius the martyr (R68); Theodosia, Silvanus and Domninus (R69, R70); the maimed (R72); the women of Gaza and Caesarea (R73); Paul (R74); the market and bath decrees (R75); Antoninus, Zebinas, Germanus and Ennathas (R76); the weeping pillars (R77); the Egyptians at Ascalon and Peter with Asclepius the Marcionite (R144, R78); the twelve with Valens, Seleucus, Theodulus and Julian (R81, R85, R86, R95); Eusebius's silence and Meletius (R88, R97, R108); the Marcionite and the three at Caesarea under Valerian (R98); the bishops before and after Origen (R103 to R107, R109, R112); Alexander's prison letter (R14) and the letter to Origen (R13); Dionysius's letters (R111, R112); Marinus and Astyrius (R99, R100); Africanus's Chronography and the desposyni (R40 to R45); Pamphilus's Defense (R52 to R57); the library's later fortunes (R121 to R125, R141).
   - Dates: each follows `standard/rigor.md`. About 189, about 220, about 231, about 250, about 304, about 306, about 307, about 310 and about 311 are counted from reigns or from the spring of 303 and say so in the note; the rest are the sources' own phrases or "date unknown". Confidence is marked only where the research rates a row Contested.

## Modern works

Unchanged: the four editions the entry names (Schwartz and Mommsen, Fotheringham, Hilberg, Guidi). The card also cites editions of Lommatzsch (Pamphilus), Holl (Epiphanius), Hartel (Cyprian), Ruinart, Freese (Photius) and the Ante-Nicene and Nicene volumes; their titles and publishers are not given in the files the Library holds, so none was added and none was invented.

## Not found

Statements on the entry that the held sources neither support nor contradict, left as they stand:

- "Taught there for the last twenty years of his life" (`longDescription`, `why`, `relationsSummary`, `voices`): no old source gives the number of years (R21, R113).
- "The best Christian library in the ancient world" and "the Hexapla sat here" (`longDescription`, `why`, `legacy`): not in the held lines.
- "Pamphilus spent his fortune" and "spent everything" (`longDescription`, `voices`, a documented story): held only as sharing his possessions with the needy (R79) and Jerome's "at great cost" (R121).
- "The library survived into the seventh century": not held.
- Africanus "soldier", "had been to the court at Edessa", "designed a library for the emperor in Rome", "lived at Emmaus", and the story's "c. 240": not held (R27, R28).
- Alexander "fellow student of Origen" (`voices`): the held lines show only that he names Pantaenus and Clement as his masters (R13).
- Porphyry "eighteen" and "a slave or servant Pamphilus had taught to write": held only as a young man of Pamphilus's household (R84).
- Apphianus "had studied law at Beirut": held only as a secular Greek education at Berytus (R65).
- Eusebius as "Pamphilus's student": contested, see open questions (R71, R93, R123, R128).
- "Quotes texts that survive nowhere else", "set the frame for each history of the world written in the Middle Ages" (`legacy`): not checked against a held line.

## Told elsewhere, for Connections

The handover's list, to go under Connections. The entry has no field for it: the page builds Connections from `relationsSummary` and the map's links. Where the list goes is for Mark.

- Live homes: ebionite-nazoraean-current (Jerusalem's church of the circumcision, the Lord's relatives); syriac-edessa-nisibis (Abgar); origen; pamphilus-of-caesarea; eusebius-of-caesarea; hieronymian-ascetic-literary; jerusalem-liturgical-pilgrimage-christianity (the chair of James); sozomen (the Paneas statue); irenaeus-of-lyon and cyprian-of-carthage (the passover quarrel); antiochene-church-third-century, alexandria-catechetical and novatianism; anatolian-church-third-century (Gregory and the pupils).
- No home yet: Alexander of Jerusalem, Narcissus of Jerusalem and the bishops of Caesarea, Julius Africanus (person briefs); Origen's teaching in depth (teaching segment); Apphianus, Pamphilus and the twelve, Marinus (story briefs).
- On the card, in the timeline above: the martyrs of Caesarea and Gaza not named in the brief, Eusebius's passing on of wonders, his silence on the divisions, Meletius of Pontus.

## Entry fields

Changes the entry needs. None is made here.

- `longDescription`: replace the live text with the brief's three parts, joined by a blank line, as `palestinian-church-pre-constantinian.brief.txt` has them.
- `briefParts`: three parts, "A letter to every church" (8 paragraphs), "The school at Caesarea" (7) and "The eight years" (9).
- `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`: as the card holds them.
- `modernWorks`: unchanged.
- Unchanged, but see Not found: `why`, `teaser`, `relationsSummary`, `voices`, `legacy`, `documentedStories` and `people`. `livingEvidence` and `sourcing` hold against the sources.

## For Mark

- The brief's part one says the bishop Theotecnus cared for the poor with a generous hand. Church History VII.32.24 (lines 43003-43007) says this of Agapius, who succeeded Theotecnus; "him too" follows Theotecnus's own praise. The card tells it of Agapius. The brief itself was not touched and needs the same correction.
- The handover says Narcissus's age is 116 in the Greek. I did not confirm that in the Greek of Schwartz, whose apparatus I saw lists a reading "a hundred and sixteen" for two manuscripts, E and R, and I did not read the main text's own wording; the card gives the English of Eusebius and Jerome (116) against the English of the Ante-Nicene Fathers (110).
