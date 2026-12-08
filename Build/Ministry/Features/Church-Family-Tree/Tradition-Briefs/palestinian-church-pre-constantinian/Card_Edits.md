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

## After the batch review

The brief changed after the card was made: the batch review's mend and Mark's choice of the checkers' words, 2026-12-08 (Evidence.md, "The batch review", with its Card touches and Card follow-ups). These edits bring the card in step. There is no Final_Check.md for this brief, so no FIX item was applied. Plan.md's "To the card" list and the handover's Told elsewhere list are unchanged since the card was made, so nothing new is sent to the card. No quotation changed. The card stays valid JSON. There are 17 edits, on 18 lines.

1. `shortDescription` (follow-up, line 2: it opened on the Easter letter and did not carry the center).
   Old: "In the Roman province of Palestine, the bishops of Caesarea and Jerusalem wrote to the churches about Easter. In a persecution of eight years, many believers confessed one God and Christ as king and were killed. The church of Roman Palestine is the tree's own name; the record speaks of the bishops of Palestine and of two seats, Caesarea and Jerusalem."
   New: "In Roman Palestine, above all at Caesarea, Christians such as the church elder Pamphilus gave themselves to the Scriptures and to those in need. In the persecution that began in 303 and lasted eight years, many of them confessed one God and Christ Jesus as king, and died for it. The church of Roman Palestine is the tree's own name; the record speaks of the bishops of Palestine and of two seats, Caesarea and Jerusalem."
   Evidence: the mended part 1, paragraphs 1 and 2 (Pamphilus opening; the center in the checkers' words). Rows R15, R79, R106, R119, R122 (Pamphilus and the center's first sentence); R58, R61, R91, R92 (303, eight years, the confession and the deaths). The name sentence is unchanged.

2. `timeline`, period head `when` (touch, line 108).
   Old: "In the time of Victor, bishop of Rome, from about 189"
   New: "In the time of Victor, bishop of Rome from about 189"
   Evidence: part 1, paragraph 3, sentence 2 now reads "bishop of Rome from about 189"; the comma made "from about 189" date the meeting, which is not dated, where the Dates table counts only Victor's accession. Rows R1, R2.

3. `timeline`, Africanus's argument on Susanna, `text` (follow-up, line 218: older English in the card's own words).
   Old: "Africanus argues that in Greek the words for holm-tree, saw asunder, mastich-tree and rend sound alike, but in Hebrew they are quite distinct. All the books of the Old Testament, he adds, were translated from Hebrew into Greek."
   New: "Africanus writes that in the story Daniel asks Susanna's two accusers apart where they saw her. One says under a holm oak, and Daniel answers that the angel will saw him in two; the other says under a mastic tree, and Daniel threatens him with being split in two. In Greek, Africanus says, each threat sounds like the tree's name, but in Hebrew the words are quite distinct. All the books of the Old Testament, he adds, were translated from Hebrew into Greek."
   Evidence: part 2, paragraph 4, sentences 4 and 5 as mended; `anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` 35082-35095 ("asked them severally where they saw her", "Under a holm-tree" and "saw him asunder", "Under a mastich-tree" and "rent asunder", "in Greek ... sound alike; but in Hebrew they are quite distinct", "all the books of the Old Testament have been translated from Hebrew into Greek"). Row R30.

4. The same line, `reference` (follow-up, line 219: R30 widened).
   Old: "... anf04_tertullian4-minucius-felix-commodian-origen1-2.xml lines 35090-35095"
   New: "... anf04_tertullian4-minucius-felix-commodian-origen1-2.xml lines 35082-35095"
   Evidence: R30 as widened in the checkers' words (Evidence.md). Row R30.

5. `timeline`, Eusebius's sight of the edicts carried out, `text` (follow-up, line 609; American spelling).
   Old: "... and the Scriptures burned in the market-places."
   New: "... and the Scriptures burned in the marketplaces."
   Evidence: part 1, paragraph 8 ("marketplaces"); the card's own words, not a quotation. Row R96.

6. `timeline`, Antoninus, Zebinas, Germanus and Ennathas, `text` (American spelling, the same word).
   Old: "... dragged her through the market-places of Caesarea ..."
   New: "... dragged her through the marketplaces of Caesarea ..."
   Evidence: the card's own words, not a quotation; the brief spells it "marketplaces". Row R76.

7 to 17. `timeline` and its notes: "presbyter" in the card's own words now "elder", as the brief has it (follow-up, line 545; batch review point 5 left the brief one plain word, "church elder" or "elder", and no gloss of "presbyter"). None is a quotation; the printed wording in `quotationOriginals` is untouched.

7. Origen preaches before ordination (Church History VI.19.16). Old: "though he was not yet ordained a presbyter, a church elder." New: "though he was not yet ordained an elder of the church." Evidence: part 2, paragraph 3, sentence 1 uses these words. Row R16.
8. The bishops ordain Origen (Church History VI.8.4-5). Old: "ordained him a presbyter. Demetrius made accusations, and dared to include in them those who had raised him to the presbyterate." New: "ordained him an elder. Demetrius made accusations, and dared to include in them those who had raised him to the rank of elder." Row R18.
9. Origen ordained on his way to Greece (Church History VI.23.4). Old: "was ordained presbyter at Caesarea" New: "was ordained an elder at Caesarea". Row R19.
10. Jerome on the ordination (Lives of Illustrious Men 54). Old: "was ordained presbyter by Theoctistus" New: "was ordained an elder by Theoctistus". Row R140.
11. Eusebius comes to know Pamphilus (Church History VII.32.25; follow-up line 545). Old: "Pamphilus, a presbyter of Caesarea," New: "Pamphilus, a church elder of Caesarea,". Evidence: part 1, paragraph 1 ("Pamphilus, a church elder"). Row R107.
12. Achillas (Church History VII.32.30). Old: "Achillas, appointed presbyter at Alexandria" New: "Achillas, appointed an elder at Alexandria". Row R147.
13. Silvanus condemned to the mines (Martyrs of Palestine 7.3). Old: "Silvanus, then a presbyter and confessor," New: "Silvanus, then a church elder and confessor,". Row R69.
14. Pamphilus on Origen's life (Apology I). Old: "Pamphilus says Origen's presbyterate in the church and his" New: "Pamphilus says Origen's service as an elder in the church and his". Evidence: part 2, paragraph 7, sentence 2 ("he served the church as an elder"); the Latin "honore presbyterii in ecclesia". Row R26.
15. The twelve and their ranks (Martyrs of Palestine 11, longer form). Old: "held the rank of presbyter among them" New: "held the rank of elder among them". Row R95.
16. Pamphilus, the glory of Caesarea (Church History VIII.13.6). Old: "Eusebius calls Pamphilus, a presbyter, the great glory" New: "Eusebius calls Pamphilus, a church elder, the great glory". Row R118.
17. The Maronite Chronicle on Pamphilus (`text`), and the note on Photius and Pierius (`note`). Old: "A presbyter there named Pamphilus" New: "A church elder there named Pamphilus" (row R128); old: "made presbyter with Pierius" New: "made an elder with Pierius" (rows R129, R147).

### Entry fields, as they now stand

This replaces the `briefParts` line under Entry fields above: three parts, "Pamphilus, the letter and the edicts" (9 paragraphs), "The school at Caesarea" (7) and "The eight years" (9), as `palestinian-church-pre-constantinian.titles.txt` and the three part files have them. `longDescription`: the brief's three parts as `palestinian-church-pre-constantinian.brief.txt` now has them. `shortDescription`: as the card now holds it.

### Left as they stand

- The card's other lines that restate the brief already hold the mended facts at their cited lines: Pamphilus sharing his possessions and his devotion to the Scriptures (R79), his lending of copies to women as well as men (R119), the eight complete years (R92), Alphaeus and Zacchaeus confessing "one only God and Christ Jesus as king" (R61).
- The period headed "Spring 303" names Eusebius "who lived through the persecution and saw part of it"; it is a witness head, not the brief's removed "tells much of it" clause, and is held (R96).

### Final check, applied

Each FIX in `Final_Check.md`, word for word, numbered as there. Every old text was found as given. The card stays valid JSON.

1. `quotationOriginals[1]`, `printed`. Old: "ἐπιτήδειοι πρὸς τὸ ὠφελεῖν τοὺς ἀδελφούς, καὶ παρακαλοῦνται τῷ λαῷ προσομιλεῖν ὑπὸ τῶν ἁγίων ἐπισκόπων". New: "ὅπου γοῦν εὑρίσκονται οἱ ἐπιτήδειοι πρὸς τὸ ὠφελεῖν τοὺς ἀδελφούς, καὶ παρακαλοῦνται τῷ λαῷ προσομιλεῖν ὑπὸ τῶν ἁγίων ἐπισκόπων".
2. `timeline`, "Early third century", Narcissus leaves, `text`. Old: "Narcissus had long followed the philosophic life, a strict, simple life of study and prayer. He left the whole body of the church and hid for many years in desert and secret places." New: "The people of Jerusalem tell that base men spread a terrible slander against Narcissus and swore to it with oaths, though the believers knew his life too well to be moved. He could not endure their wickedness, and since he had long followed the philosophic life, a strict, simple life of study and prayer, he left the whole body of the church and hid for many years in desert and secret places." `reference`: old "Eusebius, Church History VI.9.6, ... lines 33368-33372"; new "Eusebius, Church History VI.9.4-6, ... lines 33353-33372".
3. The same period, Narcissus returns, `text`. Old: "... thought it best to ordain another bishop. In that bishop's time Narcissus appeared again, ..." New: "... thought it best to ordain another bishop, Dius. Germanio followed him, and then Gordius, in whose time Narcissus appeared again, ..."
4. The same period, Alexander to the Antinoites, `text`. Old: "who held the bishopric there before him". New: "who held the bishopric of Jerusalem before him".
5. "About 220 and after", Origen's inquiry, `text`. Old: "Origen says he asked not a few Jewish teachers for the Hebrew words behind the play on words," New: "Origen says he asked not a few Jewish people for the Hebrew words behind the play on words,".
6. "In the reign of the emperor Alexander", Origen's pupils, `reference`. Old: "... lines 36568-36571". New: "... lines 36568-36571, 36676-36684".
7. The jar at Jericho. a. `reference`: old "Eusebius, Church History VI.16.3, ... lines 34711-34713"; new "... lines 34705-34713". b. The whole line moved from the period "In the reign of the emperor Alexander, about 231, and after" to the end of "Early third century", after the line on the library at Aelia. c. That period's `headline`: old "Narcissus and Alexander lead the church at Jerusalem together"; new "Narcissus and Alexander lead the church at Jerusalem together, and Origen finds a translation of the Psalms at Jericho".
8. "About 251 to the 260s", Dionysius and the synod at Antioch, `text`. Old: "Dionysius, bishop of Alexandria, writes to Helenus, bishop of Tarsus, and others with him. They are Firmilian, bishop in Cappadocia, and Theoctistus of Palestine. He asks them to meet at the synod in Antioch, where some persons were trying to establish the schism of Novatus." New: "Dionysius, bishop of Alexandria, writes that Helenus, bishop of Tarsus, and others with him, Firmilian, bishop in Cappadocia, and Theoctistus of Palestine, invited him to meet them at the synod in Antioch, where some persons were trying to establish the schism of Novatus." `reference`: old "lines 39034-39057"; new "lines 39022-39057".
9. The same period, the three martyrs under Valerian, `text`. Old: "Eusebius says three men in Caesarea in Palestine, conspicuous in their confession of Christ, were adorned with divine martyrdom, becoming food for wild beasts. They say these men, who lived in the country, at first acted in a cowardly manner. A woman with them is reported to have belonged to the sect of Marcion, a separate Christian group." New: "Eusebius says three men in Caesarea in Palestine, Priscus, Malchus and Alexander, conspicuous in their confession of Christ, were adorned with divine martyrdom, becoming food for wild beasts. They say these men, who lived in the country, at first seemed careless and cowardly, holding back lest they seize the crown of martyrdom too soon; then they hastened to Caesarea and went before the judge. In the same persecution and the same city a woman endured the same, but she is reported to have belonged to the sect of Marcion, a separate Christian group."
10. "The decades before 303", Pamphilus's catalog. `text`: old "he gives a catalogue of the library Pamphilus collected."; new "he gives a catalog of the library Pamphilus collected." `note`: old "The catalogue is not held."; new "The catalog is not held."
11. The same period, Achillas, `reference`. Old: "... lines 43172-43201". New: "... lines 43172-43204".
12. "The first year of the persecution", Procopius before Flavianus, `note`. Old: "The shorter form does not give the line of Homer." New: "The shorter form gives the same line of Homer, in Greek."
13. "The third to the fifth year", Apphianus. `when`: old "after Apphianus's death"; new "the third year, the second of Xanthicus". `reference`: old "Eusebius, Martyrs of Palestine 4.14-15, ... lines 46438-46451"; new "Eusebius, Martyrs of Palestine 4.8-15, ... lines 46389-46458".
14. The same period, Pamphilus jailed, `reference`. Old: "Eusebius, Martyrs of Palestine 7.4-5, ... lines 46694-46702". New: "Eusebius, Martyrs of Palestine 7.4-6, ... lines 46694-46709".
15. "February, about 310", the Egyptians seized, `reference`. Old: "... lines 47106-47113". New: "... lines 47106-47117".
16. The same period, the prophets' names, `reference`. Old: "Eusebius, Martyrs of Palestine 11.9-12, ... lines 47151-47180". New: "Eusebius, Martyrs of Palestine 11.8-12, ... lines 47138-47180".
17. The same period, Porphyry. `text`: old "A young man of Pamphilus's household, educated in the life and teaching of such a man, heard the sentence on his master."; new "Porphyry, a young man of Pamphilus's household, educated in the life and teaching of such a man, heard the sentence on his master." `note`: old "The longer form names him Porphyry. Eusebius gives no age."; new "Eusebius gives no age."
18. The same period, Seleucus, `reference`. Old: "Eusebius, Martyrs of Palestine 11.22, ... lines 47265-47270". New: "Eusebius, Martyrs of Palestine 11.20-22, ... lines 47247-47270".
19. The same period, the twelve, `reference`. Old: "... lines 47275-47302". New: "... lines 47274-47302".
20. "After the persecution, and in later centuries", `witness`. Old: "Jerome, who saw the library in the 380s and after;" New: "Jerome, who wrote of the library from the 380s and found books in it;".
21. `uncertain`, "The two forms of the Martyrs of Palestine". Old: "The shorter form says Procopius quoted a sentence that displeased the emperors' officers; the line of Homer is given only in the Latin Passion." New: "The shorter form says Procopius quoted a sentence that displeased them, and gives it as the line of Homer the Latin Passion also gives."
22. `quotationOriginals[0]` to `[3]`, `secondReading`. Old: not set. New: "same" on each, added after the entry's last field, as the check's table gives them.

Also done with the check:

- The brief, part 1, sentence 1.7.1, now gives the care for the poor to Agapius, who followed Theotecnus. The card already told it of Agapius (Church History VII.32.24); nothing on the card changed for it.
- `Research.md`, R59: the ellipsis after "he was immediately beheaded." hid the shorter form's line of Homer. The row now carries the sentence in full from npnf201 45965-45967: "The quotation was from the poet: 'The rule of many is not good; let there be one ruler and one king.'" The brief's sentence was already right and is unchanged.

For Mark, kept as noted: the short description has three sentences, where the layout in `steps/card.md` asks for one or two. The third is the name sentence the census rule asks for, and the layout is not a census rule, so it stands.
