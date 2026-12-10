# Card edits: The Second-Century Greek Apologists

The card is `greek-apologists-second-century.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`. The census was not edited. Nine edits are listed, E1 to E9.

## E1. Short description

- Old: "From Athens and Rome to Sardis and Antioch, Christians who wrote in Greek defended their faith to emperors, and one to a pagan friend. Accused of being godless, of incest and of eating human flesh, they asked to be judged by how they lived."
- New: the same words, joined to a first clause that says the name is the tree's own: "The Apologists is the tree's own name for the second-century Christians who wrote in Greek, from Athens and Rome to Sardis and Antioch, defending their faith to emperors, and one to a pagan friend. Accused of ..., they asked to be judged by how they lived." Two sentences.
- Evidence: no old source calls these writers a group by this name; Eusebius and Jerome name each work (R1, R5, R105, R142, R172). The group is the tree's.

## E2. Sources for the brief (`briefSources`)

- Old: 7 works. New: 8, the Library files the brief stands on: Eusebius, Church History IV-V (R1, R3, R106-R112, R142, R172); Aristides in anf09 (R4-R16, R173, R174); Justin's two Apologies, the Dialogue, the Martyrdom, the Letter to Diognetus and Irenaeus in anf01; Justin's First and Second Apology in Greek (Rauschen); Tatian, Athenagoras and Theophilus in anf02; Athenagoras in Greek (Otto); the fragments under Melito's name in anf08.
- Dropped: Tertullian, Against the Valentinians (anf03), and the Letter to Diognetus in Greek. The brief no longer quotes or draws on either; the timeline still cites both where a line rests on them.
- Evidence: the handover's sources table; each file exists under `cic/texts/`, and each quotation's file is among them.

## E3. Open questions (`uncertain`)

- Old: 6 items. New: 15.
- Kept as it stood: which emperor Aristides addressed (R4, R5, R18).
- Rewritten:
  - What Aristides says of Christian life: adds burial, the ransom of a believer held for the Messiah's name, and the rejoicing and grief at a death, all Syriac only (R173, R174), and says the text does not say they freed their slaves.
  - What Quadratus saw: now also asks whether he was a bishop, setting Jerome beside Dionysius of Corinth as Eusebius reports him (R1, R147, R196).
  - Whether a plot killed Justin: adds Tatian's account and says the trial record names no plot (R43, R66, R136-R141).
  - Whether the emperors answered: adds Hadrian's letter as Justin appends it, the letter under Antoninus's name, Eusebius's making Melito a witness to it, and Melito's own words (R39, R110, R111, R180, R181, R199).
  - Theophilus as bishop: now also says his books do not name his city (R105, R150).
- Added (9): where Justin's talk with Trypho took place (R48, R49); how the defenses reached the rulers (R144-R146); Hadrian at Athens (R194, R195); who wrote the Letter to Diognetus and the two Greek discourses (R118, R133-R135); the words under Melito's name (R114, R163, R164, R168); what the writers say of the Jewish people, each in its own voice (R15, R54, R55, R120, R163, R164, R179); how far these writers speak for ordinary believers (R22, R37, R80, R84, R139); years from the Chronicle; and what the card does not hold.

## E4. Quotations (`quotationOriginals`)

- Old: 3. New: 4, one for each quotation the brief now gives.
  - Justin, "We reckon ... You can kill us, but you cannot hurt us": the brief's two spans in one entry; Greek in Rauschen (93-96), with the printed English beside it (anf01 13992-13994). Old: none.
  - Melito, "If this is done at your command ...": Old modern wording: "For a just ruler will never take unjust measures"; new: "A just king would never plan anything unjust", the brief's. The printed English stands alone, as before, because Otto's scan of the Greek is damaged (stray numbers inside the lines); the entry says the Greek word is basileus, a king. The old `secondReading` is dropped, since the rendering changed.
  - Athenagoras, "Among us you would find ordinary people, craftsmen and old women ... ": the brief's two spans in one entry; Greek in Otto (472-475), with the English (anf02 11921-11924). This replaces the old entry for the gladiator shows (the brief no longer quotes it).
  - Justin, Second Apology, "So whatever has been well said by anyone belongs to us Christians": Greek in Rauschen (408), with the English (anf01 17235-17236). The scan leaves out pasi, "among all", which the printed English keeps, and reads tan for ton; the entry says so.
- Dropped: the Athenagoras gladiator entry and the Letter to Diognetus entry. Neither is quoted in the brief now.
- None of the four carries a `secondReading` yet. All are six words or more and await the blind second readings (`tools/list_second_readings.py` lists them). The validator names exactly these four. The one old verdict that might have carried, the Melito one, does not: its wording changed.

## E5. Timeline

- Old: 8 periods, 45 lines. New: 12 periods, 144 lines, in time order, each with its date and a one-line headline, each line with its reference. Lines the research rates Contested carry that mark.
- Changed old lines:
  - Period 1 headline: "Quadratus and Aristides give the emperor Hadrian defenses of the faith" becomes "Quadratus and Aristides write defenses, and Hadrian writes about the Christians of Asia", since the period now holds Hadrian's letter (R138, R199).
  - Aristides to Hadrian: now "Eusebius says" with the Syriac's short heading, marked Contested, and a note that the longer heading names Caesar Titus Hadrianus Antoninus, the names Justin gives Antoninus Pius. Old: "Aristides ... also leaves a defense ... addressed to Hadrian." Evidence: R4, R5, R18.
  - The Chronicle line under Hadrian was one line of three events. It is now four: Hadrian at Eleusis, "about 125, in the ninth year of Hadrian" (R195); the books of Quadratus and Aristides and Serenus Granius's letter, "about 126, in the tenth year" (R144, R197); and Hadrian's letter to Fundanus, "about 127, in the eleventh year" (R138). Old date: "about 125 to 127, in the 226th Olympiad". Evidence: `jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` 42526-42547, where the year numbers IX, X and XI stand against the entries. The Olympiad stays in the first reference.
  - Quadratus's passage: the Greek (Otto 17749-17760) added to the reference (R2).
  - Aristides's fasting and slaves line: marked Contested (R10).
  - The Chronicle line for Justin's book: note adds that the Chronicle says handed and the work's own heading says addressed (R145, R146).
  - Justin's trial was one line; it is now four: the decrees and Rusticus's order (R136), Justin tried at Rome for the second time (R136, R140 as the record gives it), the companions' answer (R139), and the sentence (R137). The old words are kept, split.
  - Melito's Augustus line: the old line said Hadrian and the emperor's father "wrote to stop new measures". Melito says the father wrote to the cities forbidding new measures, and that Hadrian "appears to have written to many others, and also to Fundanus". It is now three lines: Augustus (R109, R170); Nero and Domitian and the father's letter (R110); Hadrian and Fundanus, with the emperor's kinder views (R111, R171).
  - Athenagoras on slaves: adds that Christians have slaves, some more and some fewer (R84).
  - Theophilus: headline "At Antioch" dropped, since his books name no city and no office (R105, R150). The parting line adds that Autolycus had been hard on him at first and later urged him (R96). The gladiator line adds the second sentence on self-control and one marriage (R102). The years line adds 744 and 5,698 (R104). The lines now follow his books in order.
  - Jerome on Quadratus: adds the discipleship and the place of Publius at Athens; marked Contested; the note adds that Eusebius does not say the bishop of Athens is the apologist (R147, R196).
- Added, from the plan's "To the card" list, each at its cited lines: which emperor Aristides addressed (R4, R5); the Syriac-only lines (R10, R173, R174); Quadratus's words, and whether he was bishop of Athens (R2, R147, R196); Hadrian at Athens and Eleusis (R194, R195); the rulers' letters (R38, R39, R138, R180, R181, R197, R198, R199); Melito's other lines, his journey east and the Syriac speech under his name (R109-R112, R114-R116, R169-R171); Miltiades (R156, R192); the Xystus or Ephesus (R48, R49); Theophilus's city and his count of years (R104, R105); "handed" or "addressed" (R144-R146); the Letter to Diognetus (R118, R119, R120, R122, R123, R125, R127); the anonymous Greek discourses (R133, R134, R135).
- Added, from the handover's "the card" rows: Aristides's four kinds, Christ and God, the Greeks' slanders (R6, R7, R13, R14, R12, R16); Justin's other lines (R23, R26, R27, R28, R29, R30, R34, R35, R36, R55, R59, R60, R61, R62, R158); Athenagoras on the Trinity, the kiss, kin by age, the crowd's war and prayer for the rulers (R79, R81, R82, R75, R78, R87); Theophilus on the name, the king, the rumors, gladiators and kindness (R92-R102); Tatian's lines (R68, R70-R72); Aristo's Dispute through Origen and Celsus (R132, R185); the other rows of the research: the Second Apology and Lucius (R41, R42, R45-R47), the Dialogue (R48-R56, R63), the First Apology (R20-R22, R177), the trial record (R136, R139), Melito's and Apollinaris's apologies as Eusebius lists them (R106, R172), Jerome on Aristides (R148).
- Dates follow `standard/rigor.md`: Hadrian, Antoninus and Marcus are by reign; each Chronicle year is the Chronicle's own count, converted from the start of the reign (117, 138, 161), and says so in its reference; "after about 180" is Theophilus's count to the death of the emperor he calls Aurelius Verus; lines with no date say "date unknown" or give the record's own phrase. The Jewish war, "a short time before Justin wrote", is Justin's own phrase.
- Left off the timeline, and listed in E8 instead: the pieces whose one home is elsewhere, and the waiting list.
- Corrected against the sources while the lines were written: Athenagoras's R78 ("almost all" confess one God, in ch. 7) stands as the old line had it; the Dialogue's question "Is there any other matter ..." is Justin's (ch. 10) and Trypho's reply follows (R51, R52); Lucius was led away too, and a third man was condemned (Second Apology 2).

## E6. Modern works (`modernWorks`)

- Old: none. New: J. Rendel Harris, The Apology of Aristides on Behalf of the Christians, from a Syriac MS. preserved on Mount Sinai, second edition (Cambridge University Press, 1893), with the line "The Syriac Aristides in English, with J. Armitage Robinson's Greek text of the Apology as an appendix."
- Evidence: the file header of `aristides_apology-syriac-grc-eng_harris-robinson1893.txt` (S2; R17) gives the title, the year, the publisher and the appendix. The line says what it covers.

## E7. Not found

These claims, on the old entry or in the census leads, have no held source. They stay out of the card.

- Melito's Paschal homily "recovered in the twentieth century": the homily is not held.
- Aristides's apology "lost for seventeen centuries": the held sources say only that the Syriac was found in 1889 (R17).
- "Justin Martyr ran a school at Rome" and "schoolmaster at Rome": the trial says he lodged above Martinus and taught anyone who came to him there; Jerome says he held discussions at Rome. "School" is not held.
- "And so Christian teaching true", of Theophilus's count of years: the census's own summary (R103, R104).
- Clement praising Theophilus's argument: Clement names Tatian and Cassian (R152). The old timeline line does not say it; the entry's `legacy` has "praised", where Clement says Tatian treated the age of Moses "with accuracy".
- "c. 125 to c. 180": the start rests on Jerome's Chronicle (about 126); the held sources give Hadrian's reign and Theophilus's count to the emperor's death.
- "Formal" defenses: the census's own word.
- "Emperors who had them killed anyway" (the teaser): no held source says an emperor ordered a death. Melito asks whether the decree was the emperor's, and Justin's trial was before the prefect Rusticus.
- "An educated public that despised it" (the relations summary): the held outsiders are Celsus, Lucian and the crowd the defenses speak of.
- Quadratus as "the earliest": Eusebius and Jerome's Chronicle set Quadratus and Aristides together under Hadrian.
- "Fights of armed men and of wild beasts", the gloss of the gladiator shows on the old line: Athenagoras says "contests of gladiators and wild beasts, especially those given by you" (R85); the explanation is the census's. It stays as a plain gloss of the word.

## E8. Told elsewhere (Connections)

| A piece of the record | Rows | Its one home |
|---|---|---|
| Justin's turn to the faith, Crescens, his own answers at trial, his death as Eusebius tells it (the plot is on the timeline and under Open questions as the old card had it) | R43, R44, R50, R66, R140, R141 | justin-martyr |
| Justin's book against Marcion, praised by Irenaeus; Tertullian on Justin against the Valentinians (the Tertullian line is on the timeline as the old card had it) | R143, R153 | justin-martyr |
| Tatian's finding of the old writings, his life and his break (the Irenaeus line is on the timeline as the old card had it) | R64, R65, R67, R69, R146, R157 | tatian |
| Marcion; the named schools (the Marcion line is on the timeline as the old card had it) | R32, R57 | marcion-marcionism; valentinian-and-other-gnostic-christianities |
| Sunday, Aristides on giving and slaves, the youth at Alexandria, Justin's chaste elders, Celsus on the wool-workers, Lucian on Peregrine (the Aristides lines are on the timeline as the old card had them) | R9, R10, R40, R176, R178, R186, R200 | post-apostolic-house-church |
| Apollinaris against the Phrygians; Melito mocked as a prophet; Miltiades against the New Prophecy (the Tertullian and Miltiades lines are on the timeline) | R130, R149, R192 | montanism-the-new-prophecy |
| Melito's grave at Sardis | R155 | polycrates-of-ephesus |
| Theophilus in Antioch's line; the writer against Artemon | R150, R193 | antiochene-church-third-century |
| Clement on Tatian and the age of Moses (the line is on the timeline as the old card had it) | R152 | alexandria-catechetical |
| Justin's trial in full; the woman and Ptolemaeus under Urbicus | none | stories on this entry's card (both are on the entry now) |
| The Thundering Legion | R128, R182, R183, R184 | a story or this entry's card: Mark to rule (waiting list: no home yet) |
| Apollonius before the senate | R187, R188, R189, R190, R191 | a story brief (waiting list: no home yet) |
| The Passover quarrel at Laodicea; the fourteenth day | R113, R129 | the Easter quarrel story (waiting list: no home yet) |
| Teaching in depth: resurrection, the thousand years, the Trinity, Christ's two natures, the sweet exchange, the devil | R25, R58, R79, R88, R89, R90, R91, R97, R117, R126, R154, R159, R160, R161, R162, R165, R166, R167 | the teaching segment (waiting list: no home yet) |

- R79 (Athenagoras on the Father, Son and Spirit) and R97 (Theophilus on the three days as types of the Trinity) stand in two rows of the handover: the teaching segment, and the card. R97 was already on the old card, and R79 is the same kind of line, so both are on the timeline; the handover should say which row governs.
- R154 (the summary of Methodius) is also on the timeline as the old card had it.
- Pieces the handover sends to the card are on the timeline: Aristides's four kinds and slanders; Quadratus's one passage, Aristo's dispute and Celsus on it; Justin's other lines; Athenagoras's lines; Theophilus's lines and his count of years; Melito's petition beyond the brief, and the Syriac speech under his name; the Letter to Diognetus; the anonymous Greek discourses.

## E9. Entry fields (the census was not edited)

- `longDescription`: the three brief parts, joined by a blank line (`greek-apologists-second-century.brief.txt`, 24 paragraphs).
- `briefParts`: "A New People" (10 paragraphs), "A Morning in the Colonnade" (8), "For the Name of Christian" (6).
- `why`, old: "In the second century, Christian writers handed Roman emperors formal defenses of their faith, answering charges of atheism and cannibalism ... Justin Martyr ran a school at Rome and was executed under Marcus Aurelius ... Theophilus of Antioch, writing to a pagan friend, counted back the years to show that the books of Moses were older than the Greeks' own." New: "In the second century, Christian writers addressed defenses of their faith to Roman emperors, answering charges of godlessness and of eating human flesh by asking to be judged by how they lived. At his trial before the prefect Rusticus, Justin and his companions were sentenced to be whipped and beheaded for refusing to sacrifice to the gods and obey the emperor's command. Theophilus, writing to a pagan friend, set out to show that the writings of Moses were older than the Trojan war." Evidence: R20, R21, R77, R103, R137, R144-R146; "school", "formal" and "Theophilus of Antioch" in E7 and E3.
- `teaser`, old: "... handing written defenses to emperors who had them killed anyway ..." New: "Second-century Christians writing defenses to emperors, and arguing, as crowds and officials punished them for their name, that most Greek poets and philosophers had spoken of one God too." Evidence: R75, R78, R137; E7.
- `voices`, old lines, changes: Quadratus: drop "the earliest", leaving "who gave Hadrian a defense and survives in a single passage Eusebius copied"; Aristides: "whose apology was found in Syriac in 1889, and whose Greek lies inside a later Christian romance" (R17); Justin: "a teacher of the faith at Rome, author of two Apologies and the Dialogue with Trypho, beheaded with his companions before the prefect Rusticus" (R137); Melito: "bishop of Sardis, who wrote to the emperor for the Christians of Asia in passages Eusebius copied", with the Paschal homily dropped (E7); Theophilus: "who wrote three books to a pagan friend and used the word Trinity of God, his Word and his Wisdom; Eusebius calls him bishop of Antioch" (R97, R105).
- `sourcing`: "Theophilus of Antioch to Autolycus" becomes "Theophilus to Autolycus" (R105, R150). "Roughly a dozen works in hand": the research holds the works of S1 to S17 and S28, more than a dozen, and the sentence is not contradicted.
- `relationsSummary`: "Theophilus was bishop of Antioch" becomes "Theophilus, by Eusebius's word, bishop of Antioch" (R105); "an educated public that despised it" becomes "neighbors who hated the name" (R21, R75).
- `legacy`: "Clement praised Tatian ... for his careful account of the age of Moses, the argument Theophilus also made" becomes "Clement says Tatian treated the age of Moses with accuracy, the argument Theophilus also made" (R152, R103).
- `dates`, `start`, `region`, `people`: "c. 125 to c. 180" holds only by Jerome's Chronicle, counted (E7); the entry's start of 124 and Quadratus's year 124 are not held, where the Chronicle's count gives about 126 (R144); Athenagoras's 177 follows from the heading, Marcus and Commodus ruling together (R73); Theophilus's 180 is "after about 180" (R104). `region` lists Antioch on Eusebius's word only (R105). For Mark to rule; nothing is changed here.
- `documentedStories`: not read for this pass.

## Checks

- `node tools/validate-census.mjs`, run on a copy of the census with this card merged into the entry in the scratchpad (the real census holds the old brief, so the quotation check needs the new `longDescription` and `briefParts` to read the four quotations): see the result in the report.
- Quotations (E4) await blind second readings.
- American spelling: the card and this page use it.
