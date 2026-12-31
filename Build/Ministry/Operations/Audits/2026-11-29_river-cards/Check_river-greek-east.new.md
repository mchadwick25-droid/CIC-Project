# Check: river Greek East (lane 3), whole-river draft (2026-11-29)

**Counts.** Lines checked: 47. Held: 18. Not held: 29. Headlines checked: 10. Headlines held: 8 (period `when`s checked 10, held 8; witness checked 1, held 1). Influential entries checked: 26. Held: 19. Card findings: 48 (blocking 45, craft 3), of which 29 are timeline lines, 2 headlines, 2 period `when`s, 7 influential entries and 5 groups of other card fields. Validator (scratch census): 0 errors. Flags for Mark: 22.

Checker: independent card checker (Opus); wrote none of this card. Read: `CLAUDE.md` (Trust and source fidelity; Accessible and rigorous), Brief Kit Part 1 and Part 3 (the bar), `River_Card_Spec_v2.md`, `2026-11-26_era1-cards/Header.md`, `Check_river-africa.new.md`, `Check_river-early-church.new.md`, `library/river-greek-east.new.layout.json`, `library/River_GreekEast_Draft_Notes.md`, the candidates page's saved HTML (river 5 section, the Pelikan cross-river row, the flags), the census (`cic-website/data/world-census.json`: the 92 entries on laneOrder 3, all eras, and every edge the influential entries cite), and `RIVER_ORIGINS` lane 3 and `FAM` k 3 in `cft-website/index.html`. Every cited range in `cic/texts/` was opened at its lines with tags stripped. Stanley and Fortescue: the archive.org djvu texts were downloaded fresh into the scratchpad (`lectureseasternc00stanuoft`, `orthodoxeasternc00fortuoft`); the drafter's line numbers match. No machine "verified" mark was relied on.

Short forms: E = `npnf201_eusebius-church-history-life-of-constantine.xml`; S2 = `npnf202_socrates-sozomen-ecclesiastical-histories.xml`; N14 = `npnf214_seven-ecumenical-councils.xml`; H4, H5 = Hefele vols. 4 and 5 (`hefele_history-of-the-councils-v4-451-680_clark1895.txt`, `...-v5-626-787_clark1896.txt`); MOU = Mouravieff; FORT, STAN = the two downloads. `timeline[n]` counts from 0, so P1 is `timeline[0]` and P1.1 is `timeline[0].lines[0]`. A card is judged on bar 27 and 1 to 9; the spec's rules are "spec 2" and so on.

The drafter's notes count 10 modern lines (Hefele 2, Mouravieff 5, Stanley 1, Fortescue 2), not 11: those sum to 10, and exactly 10 lines carry Dominant Modern Reconstruction (P4.3, P5.1, P6.1, P7.2, P8.1, P8.2, P8.3, P9.1, P9.2, P9.4). P9.3 (Platon) is a primary text, marked Widely Accepted.

---

## 0. The drafter's named doubts, tested first

- **Period `when`s and headlines** (not re-verified by the drafter): two `when`s and two headlines fail (section 2). The worst is P1: the river is dated "From the Jews' last siege under Hadrian", but Eusebius's list runs from James *until* the siege ("until the siege of the Jews, which took place under Adrian, there were fifteen bishops", E 21180-21183), so the card's first line is before its own start date. The same error is in `dates`, `datesNote`, `uncertain[0]` and `influential.traditions[0].years`.
- **553 from NPNF, not Hefele vol. 4.** Hefele's vol. 4 *is* held: `cic/texts/hefele_history-of-the-councils-v4-451-680_clark1895.txt`, sec. 267, p. 289, lines 14319-14327, word for word as NPNF prints it. Its footnote (14336-14345) adds that the manuscripts differ, 5 May against 4 May. But Hefele is not on the approved candidates page for this river (finding 12).
- **Translators' and editors' years.** 482 (Walford's running head), 397/398 (consulates counted by the translator), 1347 (Bonn margin): each is a year the old source fixes by its own clue or that is so settled it is Widely Accepted, and each line says whose it is; they may stand, with the consuls named for 398 (finding 5). 1765 is Pinkerton's statement that the book was "first pubhshed in 1765" (Platon file 146-149); it may stand credited to him, but the line's confidence is Widely Accepted on a year only he prints, and the `when` says "written" where he says "published" (finding 22). 431 is listed in `uncertain[3]` but is on no line (finding 33).
- **Emhardt.** Removed as an authority; the change keeps the two documents, read in print, and stops crediting him for any date or frame (findings 25, 26). He is not the only printer: Fedotoff, *The Russian Church since the Revolution* (1928, held; on the candidates page as "Held for this river ... tradition not checked"), gives the decree's date and article 12 (`fedotoff_russian-church-since-the-revolution_1928.txt` 611-613, 631-636), and dates Tikhon's message 19 January, before the decree, where Emhardt calls it a response to it (Fedotoff 571-572; Emhardt 1624-1625). The two disagree.
- **The Greek side of 1054** is absent; `uncertain[5]` says so plainly and holds. No English Greek answer was found among held texts.
- **The missing lines** (Photius, 843, Fourth Crusade, Athos, Philokalia, Optina, Alaska, American Orthodoxy): a card is not failed for what it leaves out. But held readable sources exist that the notes say do not: see Flags 15-18.

---

## 1. Timeline lines

| Line | Verdict | Held by, or the fault |
|---|---|---|
| P1.1 fifteen bishops of Jerusalem | **NOT HELD** (4, 7) | E 21227-21263 holds the text. `when` "after the last siege of the Jews, under Hadrian": they are the bishops "until the siege" (E 21180-21183); "last" is not Eusebius's word. Finding 1 |
| P1.2 Narcissus fifteenth since the siege | **NOT HELD** (21) | E 28831-28836, 28887-28888 hold it; "the siege of the Jews" in our own paraphrase (Part 1: "the Jewish people", not "the Jews"). Finding 2 |
| P1.3 three bishops, tenth year of Commodus | **NOT HELD** (1) | E 31003, 31060-31076 hold the names and year; "three great churches" adds a judgment no line gives. Finding 3 |
| P1.4 Palestinian synod on Easter | HELD | E 31262-31271, 31286-31298 |
| P1.5 Origen's pupils | HELD | E 36568-36571, 36676-36678 |
| P1.6 Paul of Samosata, synods at Antioch | HELD | E 41838-41861, 41870-41892, 41901-41906 (gloss: finding 38) |
| P1.7 final synod, Malchion | HELD | E 41936-41984. The editor (41936-41951) says Eusebius is "entirely mistaken" about Aurelian; the `when` gives Eusebius's own placing, which is allowed |
| P2.1 Nicene creed, 325 | HELD | N14 2285, 2408-2429 (gloss: finding 38) |
| P2.2 canon 7, Aelia | HELD | N14 3600-3604 (gloss: finding 38) |
| P2.3 Macrina and Basil | **NOT HELD** (22) | Line 136 holds the words, but "toward philosophy" read alone means academic philosophy; Gregory's "philosophy" is the life he goes on to describe, "this busy life where one toils with one's hands". Finding 4 |
| P2.4 canon 3, New Rome, 381 | HELD | N14 13208, 14396-14400 |
| P3.1 John ordained, about 398 | **NOT HELD** (4) | S2 17045-17050, 17109-17115 hold it; the working is half shown: Socrates dates by named consuls, which the note does not name. Finding 5 |
| P3.2 synod at the Oak | **NOT HELD** (2, 15) | S2 18275-18307: "without assigning any other cause" becomes "for no cause but", and the line drops why John refused (the judges were "his enemies"; he "demanded a general council"). Finding 6 |
| P3.3 Anastasius's sermon | **NOT HELD** (15) | S2 20701-20716, 20733-20741: the card drops what the sermon said ("for Mary was but a woman; and it is impossible that God should be born of a woman"), and Nestorius is not said to be bishop of Constantinople (S2 20526, 20551). Finding 7 |
| P3.4 Socrates's judgment | HELD | S2 20748-20756, in his voice (gloss: finding 38) |
| P3.5 Cyril's and Nestorius's anathemas | **NOT HELD** (8, 22) | N14 16311-16318: Nestorius *curses anyone who says* "the Emmanuel is true God, and not rather God with us". The card says Nestorius says it. Reversed. Finding 8 |
| P3.6 Chalcedon's definition, 451 | HELD | N14 18942, 20278-20298 (gloss: finding 38) |
| P3.7 canon 28 | **NOT HELD** (1, 7) | N14 22217-22232: "the One Hundred and Fifty ... Bishops ... gave equal privileges"; Chalcedon "also do[es] enact and decree the same things". The card gives the 381 act to Chalcedon. Finding 9 |
| P4.1 Henoticon, 482 | **NOT HELD** (2) | Evagrius 5990-5996: Zeno anathematizes "Nestorius ... together with Eutyches"; the card drops Eutyches, so the formula reads one-sided. "Henoticon" unglossed. Finding 10 |
| P4.2 Hagia Sophia burned and rebuilt | **NOT HELD** (2) | Procopius 398-424: "The lowest dregs of the people", not "the people". Finding 11 |
| P4.3 553 opened, Hefele | **NOT HELD** (spec 2, 27) | Words hold (N14 22874-22883 = H4 14319-14327, p. 289), but Hefele is not an approved historian for this river, and the reference cites a reprint where the held volume exists. Finding 12 |
| P4.4 capitula XII and XIV, 553 | **NOT HELD** (15) | N14 23902-23979: the card gives the council's reason against Ibas's letter but not against Theodore (that "the Word of God is one person, but that another person is Christ", 23903-23905). Finding 13 |
| P5.1 Maximus tried, Hefele | **NOT HELD** (spec 2) | H5 5004, 5045-5047, 6683-6685, 6712-6718 hold the words (pp. 95-96, 130-131). Hefele is not approved. Finding 12 |
| P5.2 two wills, 680 to 681 | HELD | N14 24540, 25764-25768, 25862-25868 |
| P5.3 John of Damascus on images | **NOT HELD** (2) | npnf209 36231-36242: "find fault with us for worshipping and honouring": the card drops "worshipping", the word the quarrel was about, and the step of his argument (we revere one another because made in God's image). Finding 14 |
| P5.4 iconoclast definition, 754 | **NOT HELD** (8) | N14 39206-39211: "In this epitome of the verbose definition of the council, I have followed for the most part Hefele." The quoted words are the translator's shortened English, not the council's. Finding 15 |
| P5.5 Nicaea II's definition, 787 | **NOT HELD** (2) | N14 39743-39748: "due salutation and honourable reverence ... not indeed that true worship of faith (λατρείαν) which pertains alone to the divine nature". The card cuts the distinction the definition turns on. Finding 16 |
| P6.1 Mouravieff: Slavonic translation | HELD | MOU 892-904, p. 8. Mouravieff is approved (Inside) |
| P6.2 Vladimir at Kherson, 6496 (988) | HELD | Cross 10353-10389 |
| P6.3 Vladimir baptized, the seven councils | HELD | Cross 10412-10431, 10441-10443, 10496-10514; the cure in the Chronicle's voice |
| P6.4 the legates' bull, 1054 | **NOT HELD** (6, 21) | Mirbt 9953-9961: the charge is laid on "Michaelem ... et eius stultitiae fautores", not on "the Greeks"; "abusive dictum" and "sint anathema Maranatha" are given in Latin with no plain sense. Finding 17 |
| P7.1 the tome of 1347 | HELD | Cantacuzenus 1413-1419 (Greek 1383-1391); margin "A. C. 1347" at 1326, 1438 (gloss: finding 38) |
| P7.2 Fortescue: Gennadios and the berat | **NOT HELD** (15, 27) | FORT 11681-11716 holds the rest; the card drops Fortescue's reason, "because he was a bitter enemy of the union" (11702-11703), and cites pp. 241-242 where all of it is on p. 241 (the "242" head is at 11722). Finding 18 |
| P8.1 Mouravieff: Moscow synod, 1589 | HELD | MOU 6001-6006, 13506-13519 (see Flag 10) |
| P8.2 Mouravieff: Nikon's council, 1655 | HELD | MOU 9257-9299; margin "1655." at 9270 |
| P8.3 Mouravieff: three fingers | **NOT HELD** (spec 7) | MOU 9360-9380 holds it; "Mouravieff adds" leans on P8.2 and does not stand alone. Finding 19 |
| P8.4 Avvakum on Nikon's letter | HELD | Avvakum 2102-2132 |
| P8.5 Synod of Jerusalem, decree III | **NOT HELD** (2, 27) | Robertson 4406-4419: God predestined some "unto glory" and "consigned unto condemnation" others, foreseeing right and wrong use of free will; the card keeps only the first half. The note's claim about Robertson's introduction has no cited line; the title page (146-150) holds it. Finding 20 |
| P9.1 Mouravieff: the Holy Synod, 1721 | HELD | MOU 12646-12706, pp. 283-284 |
| P9.2 Stanley on Peter's reform | **NOT HELD** (2, 27) | STAN 22663-22666: "the abolition of the office of Patriarch, and the substitution of a Synod". The card drops the abolition, Stanley's main point, and cites p. 380 for lines that run onto p. 381 (head at 22698). Finding 21 |
| P9.3 Platon on the procession | **NOT HELD** (1, 2, 4) | Platon 5758-5782 hold the words; "later metropolitan" is an inference no line holds (Pinkerton: "late Metropolitan", 148); Platon's own restraint ("an unsearchable mystery ... we ought not to engage much in disputation upon it", 5765-5767) is cut; Pinkerton says "first published in 1765", not written. Finding 22 |
| P9.4 Fortescue: Greek autocephaly | **NOT HELD** (2, 15) | FORT 14796-14861: the card drops why the Greeks broke from the patriarch (the Phanar "had so long identified its policy with that of the Porte", 14799-14802) and that the Tomos also "prescribed the way in which it must be constituted" (14858-14860). Finding 23 |
| P9.5 the Longer Catechism, 1839 | **NOT HELD** (27) | The catechism's own title page (Schaff 38371-38377) says "Examined and Approved by the Most Holy Governing Synod ... (Moscow, at the Synodical Press, 1839.)"; "prepared by Philaret" is Schaff's heading in his contents (23894-23896) and his note (38379). Finding 24 |
| P10.1 decree of 1918 | **NOT HELD** (spec 2) | Emhardt 1530-1532, 1557, 1609-1610 hold the words; the date and frame are credited to an unapproved author. Finding 25 |
| P10.2 Tikhon's message | **NOT HELD** (6, 7; spec 2) | Emhardt 1624-1665 hold the words. "Tikhon's reply" and "during the Christmas recess" are Emhardt's frame (1624-1625); Fedotoff, held, dates the message 19 January and sets it before the decree (571-572, 611-612). Finding 26 |
| P10.3 Stockholm, Orthodox section | **NOT HELD** (27; spec 7) | Bell 2838-2852 hold it; the dates are cited to line 1, the Library's own header, and the note names "the Library file". The report's title page has them (line 131). Finding 27 |
| P10.4 the encyclical of 1920 | **NOT HELD** (27; spec 7) | Bell 28617-28630 hold it; the year rests on the drafter's reading of the OCR "Ig20", and the note says so in visitor text. The encyclical itself is held, dated "January in the year of Grace one thousand nine hundred and twenty" (`bell_documents-on-christian-unity-1920-24_1924.txt` 3112-3121, 3315-3320). Finding 28 |

**Historian lines (spec 2).** Ten lines: Hefele 2, Mouravieff 5, Stanley 1, Fortescue 2. Mouravieff (Inside), Stanley (Expert) and Fortescue (Expert, Catholic outsider) are on the approved page for this river; each line says whose account, carries Dominant Modern Reconstruction, and cites work, page and lines, from a text actually opened. Hefele is not (finding 12). The Stanley and Fortescue paraphrases are faithful in words but each drops the point or the reason on the same page (findings 18, 21, 23). No historian is called neutral. Mouravieff and Stanley on Peter's synod (P9.1, P9.2) are two speakers, two claims: Mouravieff the act, Stanley its meaning (the drafter's question 6: they may both stand).

---

## 2. Period headlines, `when` and `witness`

| Period | `when` | Headline | Witness |
|---|---|---|---|
| P1 | **NOT HELD** (7): P1.1 runs from James, before the siege. Finding 1 | HELD | HELD (Eusebius carries all seven lines) |
| P2 | HELD | HELD | none |
| P3 | HELD | HELD | none |
| P4 | HELD (482 credited on the line; Widely Accepted) | HELD | none |
| P5 | **NOT HELD** (4): "From 655" is Hefele's year, bare. Finding 29 | HELD as the lines stand; changes with finding 12 (finding 29) | none |
| P6 | HELD | HELD | none |
| P7 | HELD | HELD | none |
| P8 | HELD | **NOT HELD** (1): "Avvakum's answer": P8.4 gives his account of receiving Nikon's letter and no answer. Finding 30 | none |
| P9 | HELD | **NOT HELD** (1; Header, people named by what they were then): "a Russian bishop's teaching": no line makes Platon a bishop in 1765. Finding 30 | none |
| P10 | HELD | HELD | none |

---

## 3. Influential entries

Every cited census edge was re-read: all exist with the type and confidence the card gives. Order: traditions, then people, each in time order (holds). The validator does not test that a person is on the lane; spec 3 and this check do.

| Entry | Verdict | Note |
|---|---|---|
| T `palestinian-church-pre-constantinian` | **NOT HELD** (7, 21) | `years` "from the Jews' last siege under Hadrian": the bishops are before it. Finding 1 |
| T `antiochene-church-third-century` | HELD | E 41838-41984; two edges |
| T `cappadocian-nicene-pastoral-monastic-tradition` | **NOT HELD** (22) | "toward philosophy", as P2.3. Finding 4 |
| T `antiochene-exegetical-christianity-chrysostom-ce` | HELD | S2; four edges |
| T `byzantine-imperial-church-justinianic` | HELD | five edges |
| T `byzantine-imperial-church-heraclian-iconoclast` | **NOT HELD** (spec 2, 4) | rests on Hefele, and `years` "655" is his bare. Finding 12 |
| T `iconophile-byzantine-monasticism` | HELD | npnf209 36238-36240; N14 39751-39753; three edges with their confidences |
| T `byzantine-imperial-church-macedonian` | HELD | Mirbt; three edges |
| T `cyrillo-methodian-slavic-christianity` | HELD | MOU 902-904; edge Inferential-Thin, said |
| T `kievan-rus-christianity` | HELD | Cross; edge Inferential-Thin, said |
| T `byzantine-church-after-1054` | HELD | Mirbt 9977-9990; three edges |
| T `hesychasm-and-the-palamite-synthesis` | HELD | Cantacuzenus 1413-1419; four edges |
| T `russian-church-stoglav-to-nikon` | HELD | MOU 13506-13519; two edges |
| T `russian-church-nikon-to-holy-synod` | HELD | MOU; four edges |
| T `the-old-believers` | HELD | Avvakum 2122-2132; two edges |
| T `russian-church-synodal-century` | **NOT HELD** (27) | "Philaret's Longer Catechism": Schaff's attribution, as P9.5. Finding 24 |
| T `orthodoxy-after-1821-balkan-autocephalies` | HELD | FORT 14805-14858; two edges |
| T `the-greek-church-and-the-ecumenical-patriarchate` | HELD | Bell; two edges |
| P `macrina-the-younger` | **NOT HELD** (22) | "toward philosophy", as P2.3. Finding 4 |
| P `john-chrysostom` | HELD | S2 17052-17053, 17109-17110, 18293-18304 |
| P `nestorius` | HELD | S2 20733-20756 (gloss: finding 38) |
| P `justinian-i` | HELD | Procopius 398-424 |
| P `maximus-the-confessor` | **NOT HELD** (spec 2) | Hefele only. Finding 12 |
| P `cyril-and-methodius` | HELD | MOU 902-904 |
| P `humbert-of-silva-candida` | **NOT HELD** (spec 3) | A person on laneOrder 5 (Latin West), with no census edge to any lane 3 entry; his place is the Latin West card. Finding 31 |
| P `gregory-palamas` | HELD | Cantacuzenus 1413-1419 |

---

## 4. Findings, each with its exact change

All paths are in `river-greek-east.new.layout.json`.

**1. The river's start (bar 4, 7, 21).** One fix, five fields. Eusebius's list runs from James until the siege under Hadrian (E 21180-21183, 21222-21225, 21227-21263).
- `dates`. Old: "From the Jews' last siege under Hadrian to today". New: "From James, first bishop of Jerusalem in Eusebius's list, to today".
- `datesNote`, the sentence. Old: "The card's first line is Eusebius's list of the bishops of Jerusalem, which he gives after the Jews' last siege under Hadrian." New: "The card's first line is Eusebius's list of the bishops of Jerusalem, from James to the siege under Hadrian that ended the Jewish revolt. He gives no years for them."
- `timeline[0].when`. Old: "From the Jews' last siege under Hadrian to the reign of Aurelian". New: "From James, first in Eusebius's list of Jerusalem's bishops, to the reign of Aurelian".
- `timeline[0].lines[0].when`. Old: "after the last siege of the Jews, under Hadrian". New: "from James to the siege under Hadrian". `reference`: "lines 21227-21263" becomes "lines 21180-21183, 21222-21263".
- `uncertain[0]`. Old: "How the river begins. No old source on this card fixes the start of the Greek-speaking churches. The map places the first tradition at 185 only to place it. The card's first line is Eusebius's list of the bishops of Jerusalem, given after the Jews' last siege under Hadrian. It has no line for the apostolic age." New: "How the river begins. No old source on this card fixes the start of the Greek-speaking churches. The map places the first tradition at 185 only to place it. The card's first line is Eusebius's list of the bishops of Jerusalem, from James to the siege under Hadrian, with no years given."
- `influential.traditions[0].years`. Old: "from the Jews' last siege under Hadrian; its dated point is the tenth year of Commodus, about 189". New: "from James to the siege under Hadrian, as Eusebius lists its bishops; its first dated point is the tenth year of Commodus, about 189".

**2. P1.2 (bar 21).** `timeline[0].lines[1].text`. Old: "Eusebius writes that Narcissus was the fifteenth bishop of Jerusalem since the siege of the Jews under Hadrian." New: "Eusebius writes that Narcissus was the fifteenth bishop of Jerusalem since the siege under Hadrian that ended the Jewish revolt." (rest unchanged). `reference`: prepend "Eusebius, Church History IV.5.2, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 21222-21225; ".

**3. P1.3 (bar 1).** `timeline[0].lines[2].text`. Old: "Eusebius names the heads of three great churches in that year." New: "Eusebius names the bishops of three churches in that year."

**4. "Philosophy" (bar 22).** Gregory's word means the life he names next (line 136: "despised fame gained by speaking, and deserted it for this busy life where one toils with one's hands").
- `timeline[1].lines[2].text`. Old: "She drew him from the pride of oratory toward philosophy, and Basil's renunciation of property was complete." New: "She drew him from the pride of oratory toward what Gregory calls philosophy: Basil gave up the fame of speaking for a life of work with his own hands, and his renunciation of property was complete."
- `influential.traditions[2].why`, first sentence. Old: "Gregory of Nyssa writes that Macrina drew her brother Basil from oratory toward philosophy and the giving up of property." New: "Gregory of Nyssa writes that Macrina drew her brother Basil from oratory to a life of work with his own hands, and to giving up his property."
- `influential.people[0].why`. Old: "Gregory of Nyssa writes that she took her brother Basil in hand and drew him from the pride of oratory toward philosophy. His renunciation of property, he says, was complete." New: "Gregory of Nyssa writes that she took her brother Basil in hand and drew him from the pride of oratory to a life of work with his own hands. His renunciation of property, he says, was complete."

**5. P3.1, the working (bar 4).** `timeline[2].lines[0].note`. Old: "Socrates names consulates, not years. The translator's notes give 397 for the one in which Nectarius died and 398 for the next, in which John was ordained." New: "Socrates dates by consuls: Nectarius died in the consulate of Caesarius and Atticus, and John was ordained in the next, of Honorius and Eutychian. The translator's notes give these as 397 and 398." (S2 17045-17047, 17109-17115.)

**6. P3.2 (bar 2, 15).** `timeline[2].lines[1].text`. Old: "Socrates writes that the bishops met at the Oak, near Chalcedon, and cited John four times. He refused to meet them as his judges. They deposed him, Socrates says, for no cause but that he refused to obey the summons. An imperial decree then sent him into exile." New: "Socrates writes that the bishops met at the Oak, near Chalcedon, and cited John four times. He refused to come, saying they were his enemies, and asked for a general council. They deposed him, Socrates says, without giving any other cause than his refusal to obey the summons. An imperial decree then sent him into exile."

**7. P3.3 (bar 15).** `timeline[2].lines[2].text`. Old: "Socrates writes that Anastasius, a presbyter Nestorius brought from Antioch, preached, \"Let no one call Mary Theotocos\". Nestorius defended him in several sermons, and the dispute divided the church." New: "Socrates writes that Anastasius, a presbyter whom Nestorius, the new bishop of Constantinople, had brought from Antioch, preached, \"Let no one call Mary Theotocos: for Mary was but a woman; and it is impossible that God should be born of a woman.\" Nestorius defended him in several sermons, and the dispute divided the church." `reference`: "lines 20697-20747" becomes "lines 20526, 20551, 20697-20747".

**8. P3.5 reversed (bar 8, 22).** `timeline[2].lines[4].text`. Old: "Cyril of Alexandria's first anathematism says that anyone who will not confess the Emmanuel to be very God, and the Holy Virgin therefore Mother of God, is anathema. Nestorius's counter-anathematism says the Emmanuel is \"true God, and not rather God with us\"." New: "Cyril of Alexandria's first anathematism curses anyone who will not confess that the Emmanuel is very God, and the Holy Virgin therefore Mother of God. Nestorius's answer curses anyone who says the Emmanuel is \"true God, and not rather God with us\", or who calls Mary \"the mother of God the Word\"." `note`, append: " An anathematism is a ruling that curses, and cuts off from the church, whoever holds a teaching."

**9. P3.7 (bar 1, 7).** `timeline[2].lines[6].text`. Old: "Canon 28 says the Fathers gave privileges to the throne of old Rome \"because it was the royal city\". The council gave \"equal privileges\" to the throne of New Rome, ranked next after Rome. The archbishop of Constantinople is to ordain the metropolitans of the Pontic, Asian and Thracian dioceses." New: "Canon 28 says the Fathers gave privileges to the throne of old Rome \"because it was the royal city\". It says the hundred and fifty bishops at Constantinople gave \"equal privileges\" to the throne of New Rome, ranked next after Rome, and it decrees the same. The archbishop of Constantinople is to ordain the metropolitans of the Pontic, Asian and Thracian dioceses." `note`, append: " Here a diocese is a large region of the empire, and a metropolitan is the bishop of a province's chief city."

**10. P4.1 (bar 2; Part 1 Explain it).** `timeline[3].lines[0].text`. Old: "Evagrius copies the Henoticon of the emperor Zeno, written to Alexandria, Egypt, Libya and Pentapolis." New: "Evagrius copies the Henoticon, or Instrument of Union, of the emperor Zeno, written to Alexandria, Egypt, Libya and Pentapolis." And old: "anathematizes Nestorius, and anathematizes anyone" New: "anathematizes Nestorius and Eutyches, and anathematizes anyone".

**11. P4.2 (bar 2).** `timeline[3].lines[1].text`. Old: "Procopius writes that in the rebellion called Nika the people burned the church" New: "Procopius writes that in the rebellion called Nika \"the lowest dregs of the people\" burned the church".

**12. Hefele not approved (spec 2; bar 27).** The candidates page lists Hefele for no river as a labelled voice; he appears only in the Latin West section's "Held for this river: Duchesne (French), Hefele's Councils (English and German)". The notes' "all on the approved list" does not hold for him. As in the Africa check (Audollent), the change is to delete; if Mark labels Hefele for this river, keep instead with the sub-changes in brackets.
- Delete `timeline[3].lines[2]` (P4.3). [If kept: `reference` becomes "Hefele, History of the Councils, vol. 4, sec. 267, p. 289, cic/texts/hefele_history-of-the-councils-v4-451-680_clark1895.txt lines 14319-14327, 14336-14345"; `note` becomes "Hefele was a Catholic bishop. He notes that the manuscripts of the acts differ by a day, and gives 5 May." `text`: add "three bishops for the patriarch of Jerusalem," after "Antioch" (H4 14324-14325).]
- Delete `timeline[4].lines[0]` (P5.1) and `influential.people[4]` (maximus-the-confessor).
- `influential.traditions[5].years`. Old: "from Maximus's trial in 655 to the council of 787". New: "from the Sixth Council of 680 to 681 to the council of 787". `why`, first sentence. Old: "Hefele tells of Maximus's trial, and the acts of 787 preserve the iconoclast definition of 754." New: "The Sixth Council defines two wills in Christ, and the acts of 787 preserve the iconoclast definition of 754." `reference`: "See the timeline, period 5." stays.
- `uncertain[1]`: delete the sentence "Hefele was a Catholic bishop."
- `briefSources[7]` (Hefele vol. 5): delete.
- `modernWorks[2].note`. Old: "The councils from 451 to 787, from the original documents, in the Clark translation. Volume 5 is held in the Library." New: "The councils from 451 to 787, from the original documents, in the Clark translation."
- P5 `when` and headline: finding 29.

**13. P4.4 (bar 15).** `timeline[3].lines[3].text`. Old: "The council's twelfth capitulum anathematizes anyone who defends Theodore of Mopsuestia. Its fourteenth does the same for the letter of Ibas to Maris the Persian, which, the council says, calls Cyril a heretic." New: "The council's twelfth capitulum, or chapter, anathematizes anyone who defends Theodore of Mopsuestia, who, it says, taught that the Word of God is one person and Christ another. Its fourteenth does the same for anyone who defends the letter of Ibas to Maris the Persian, which, the council says, calls Cyril a heretic."

**14. P5.3 (bar 2).** `timeline[4].lines[2].text`. Old: "John of Damascus writes that some find fault with Christians for honoring the image of the Savior and of the saints. He answers that God created man after his own image. As Basil says, he writes, \"the honour given to the image passes over to the prototype\"." New: "John of Damascus writes that some find fault with Christians \"for worshipping and honouring the image of our Saviour\", of Mary and of the saints. He answers that God made man in his own image, which is why people show reverence to one another. As Basil says, he writes, \"the honour given to the image passes over to the prototype\", the one the image shows." `reference`: "lines 36226-36240" becomes "lines 36226-36242".

**15. P5.4, an epitome given as the council's words (bar 8).** `timeline[4].lines[3].text`. Old: "The acts of 787 preserve the definition of an iconoclast council of 754. It says \"the unlawful art of painting living creatures blasphemed the fundamental doctrine of our salvation\", the Incarnation. It says a painter who makes an image and calls it Christ has \"depicted the Godhead which cannot be represented\"." New: "The acts of 787 preserve the definition of an iconoclast council of 754. In the translator's shortened English, it says that the art of painting living creatures blasphemed the Incarnation, and that a painter who makes an image and calls it Christ depicts the Godhead, which cannot be depicted." `note`. Old: "The year 754 is the translator's heading. We have this text because the acts of 787 read it aloud, and then read the answer to it." New: "The year 754 is the translator's heading. He says his shortened text follows Hefele for the most part. We have this text because the acts of 787 read it aloud, and then read the answer to it." `reference`: "lines 39196-39208" becomes "lines 39196-39211".

**16. P5.5 (bar 2).** `timeline[4].lines[4].text`, after "\"due salutation and honourable reverence\"," insert "\"not indeed that true worship of faith\" which belongs to God alone," so it reads: "It says they are to be given \"due salutation and honourable reverence\", \"not indeed that true worship of faith\" which belongs to God alone, and that \"the honour which is paid to the image passes on to that which the image represents\"."

**17. P6.4 (bar 6, 21; Part 1 Accessibility, a quote unclear in English with its plain sense).** `timeline[5].lines[3].text`. Old: "The legates of the pope, Cardinal Humbert, Archbishop Peter of Amalfi and the chancellor Frederick, sign a bull against Michael, patriarch of Constantinople. It calls him a patriarch \"abusive dictum\", charges that the Greeks cut the procession of the Spirit from the Son out of the creed, and says \"sint anathema Maranatha\" of him and his followers unless they repent." New: "The legates of the pope, Cardinal Humbert, Archbishop Peter of Amalfi and the chancellor Frederick, sign a bull against Michael, patriarch of Constantinople. It calls him \"abusive dictum patriarcham\", wrongly called patriarch. Among many errors, it charges that he and his supporters cut out of the creed that the Spirit proceeds from the Son. It says of him and his followers \"sint anathema Maranatha\", let them be accursed, unless they repent."

**18. P7.2 (bar 15, 27).** `timeline[6].lines[1].text`. Old: "...Mehmed II had the metropolitans choose George Scholarios as patriarch, Gennadios II." New: "...Mehmed II had the metropolitans choose George Scholarios as patriarch, Gennadios II, because he was \"a bitter enemy of the union\" with Rome made at the Council of Florence." `reference`. Old: "Fortescue, The Orthodox Eastern Church (1908), ch. 8, pp. 241-242, archive.org item orthodoxeasternc00fortuoft, scan text lines 11680-11716". New: "Fortescue, The Orthodox Eastern Church (1908), p. 218 and ch. 8, p. 241, archive.org item orthodoxeasternc00fortuoft, scan text lines 10632-10642, 11680-11716".

**19. P8.3 (spec 7).** `timeline[7].lines[2].text`: "Mouravieff adds that Nikon" becomes "Mouravieff writes that Nikon".

**20. P8.5 (bar 2, 27).** `timeline[7].lines[4].text`. Old: "In its third decree it says God foreknew who would make a right use of free will, and predestined those he had chosen to glory." New: "In its third decree it says God predestined to glory those he had chosen and condemned those he rejected, because he foreknew who would use free will rightly and who wrongly." `note`. Old: "The year is on the title of Robertson's 1899 English edition. Robertson writes in his introduction that the synod met to condemn a confession published under Cyril Lucar's name." New: "The year is on the title of Robertson's 1899 English edition. The title page says the synod condemned a confession published under the name of Cyril Lucar." `reference`: "lines 140, 4404-4419" becomes "lines 140-150, 4404-4419".

**21. P9.2 (bar 2, 27).** `timeline[8].lines[1].text`. Old: "Stanley, in Lectures on the History of the Eastern Church, lecture 12, says the main constitutional change of Peter's reform was the substitution of a Synod of prelates, presided over by the Emperor or his secretary." New: "Stanley, in Lectures on the History of the Eastern Church, lecture 12, says the main constitutional change of Peter's reform was the abolition of the office of patriarch and \"the substitution of a Synod consisting of prelates, presided over by the Emperor or his secretary\"." (second sentence unchanged). `reference`: "lecture 12, p. 380" becomes "lecture 12, pp. 380-381".

**22. P9.3 (bar 1, 2, 4).** `timeline[8].lines[2].when`. Old: "1765, in the translator's memoir". New: "first published in 1765, as his translator Pinkerton gives it". `text`. Old: "Platon, later metropolitan of Moscow, wrote a Summary of Christian Divinity. He says the Holy Spirit proceeds \"from the Father alone\", and that the Roman church \"daringly added\" the words \"and from the Son\"." New: "Platon, metropolitan of Moscow, wrote a Summary of Christian Divinity. He says the Holy Spirit proceeds \"from the Father alone\", and that the Roman church \"daringly added\" the words \"and from the Son\". He also calls the question an unsearchable mystery, not to be much disputed." `confidence`: "Widely Accepted" becomes "Documented" (no line but Pinkerton's gives the year, and the `when` credits him). `reference`: "lines 146-149, 5758-5782" stays.

**23. P9.4 (bar 2, 15).** `timeline[8].lines[3].text`. Old: "Fortescue writes that in July 1833 the Greek Parliament at Nauplion declared the national church autocephalous, with a Holy Directing Synod. In 1850, he says, the patriarch Anthimos held a synod whose Tomos recognized the Greek church as autocephalous." New: "Fortescue writes that the Greeks fighting the sultan would not depend on the patriarch, because his see had long tied its policy to the sultan's government. In July 1833, he says, the Greek Parliament at Nauplion declared the national church autocephalous, with a Holy Directing Synod. In 1850 the patriarch Anthimos held a synod whose Tomos, or decree, recognized the Greek church as autocephalous but laid down how it must be governed." `reference`: "scan text lines 14801-14860" becomes "scan text lines 14796-14861".

**24. P9.5 and the synodal-century entry (bar 27).** `timeline[8].lines[4].when`. Old: "1839, the year in the catechism's title". New: "1839, the year on the catechism's title page". `text`. Old: "The Longer Catechism of the Russian church, prepared by Philaret and approved by the Most Holy Synod in 1839, answers that there have been seven ecumenical councils." New: "The Longer Catechism of the Orthodox, Catholic, Eastern Church, approved by the Most Holy Governing Synod and printed at Moscow in 1839, answers that there have been seven ecumenical councils." `reference`: "lines 23894-23896, 39043-39047, 39308-39310" becomes "lines 38371-38379, 39043-39047, 39308-39310". `note`. Old: "The English is the translation of R. W. Blackmore, printed by Schaff." New: "The English is the translation of R. W. Blackmore, printed by Schaff, who calls it Philaret's catechism." `influential.traditions[15].why`, first sentence. Old: "Philaret's Longer Catechism, approved by the Synod in 1839, names seven ecumenical councils." New: "The Longer Catechism, approved by the Synod and printed in 1839, names seven ecumenical councils."

**25. P10.1, Emhardt removed as authority (spec 2).** The decree is a document read in print, as the councils are read in the translator's English. Two held books print its date and article 12.
- `timeline[9].lines[0].when`. Old: "23 January 1918, in Emhardt's account". New: "January 1918".
- `text`. Old: "Emhardt, in Religion in Soviet Russia, prints a decree of the Soviet government that he dates 23 January 1918. Its first article reads, \"The Church is separated from the State.\" Its article 12 says no church or religious association has the right to own property." New: "A decree of the Soviet government opens, \"The Church is separated from the State.\" Its article 12 says no church or religious association has the right to own property."
- `reference`. New: "Decree on the separation of church and state, articles 1 and 12, in the English printed in Emhardt, Religion in Soviet Russia: Anarchy (1929), cic/texts/emhardt_religion-in-soviet-russia-anarchy_1929.txt lines 1530-1557, 1609-1610; date and article 12 also in Fedotoff, The Russian Church since the Revolution (1928), cic/texts/fedotoff_russian-church-since-the-revolution_1928.txt lines 611-613, 631-636".
- `note`. Old: "Emhardt, an American author of 1929, is not one of the card's approved historians. The card takes only the decree's text and its date from him." New: "Both books that print the decree give its date as 23 January 1918."
- `confidence`: "Widely Accepted" stays.

**26. P10.2 (bar 6, 7; spec 2).**
- `timeline[9].lines[1].when`. Old: "during the Christmas recess of the church council". New: "date unknown; the two printings differ".
- `text`. Old: "Emhardt prints Tikhon's reply, issued in the patriarch's own name during the Christmas recess of the Sobor, the church council. Tikhon calls the bloodshed \"a satanic act\" and writes, \"we forbid you to present yourselves for the sacraments of Christ, and anathematize you\"." New: "Tikhon, patriarch of Moscow, sends a message to the bishops, clergy and faithful of the Russian Orthodox Church. He tells those who kill innocent people that what they do is \"a satanic act\", and writes, \"we forbid you to present yourselves for the sacraments of Christ, and anathematize you\"."
- `reference`. New: "Tikhon's message, in the English printed in Emhardt, Religion in Soviet Russia: Anarchy (1929), cic/texts/emhardt_religion-in-soviet-russia-anarchy_1929.txt lines 1624-1665; Fedotoff, The Russian Church since the Revolution (1928), cic/texts/fedotoff_russian-church-since-the-revolution_1928.txt lines 553-577".
- `note`. Old: "Tikhon's words are in the English of Emhardt's book. Emhardt gives no date on these lines. The words are Tikhon's own, in a document issued in his name." New: "Emhardt sets the message in the church council's Christmas recess and calls it an answer to the decree. Fedotoff dates it 19 January and ties it to the council's own proclamation, before the decree was published."
- `uncertain[7]`. Old: "Emhardt is not one of this card's approved historians. The card takes only the text and date of the decree of 1918 and the words of Tikhon from his book." New: "The decree of 1918 and Tikhon's message are read in two English books, Emhardt's of 1929 and Fedotoff's of 1928. They differ on when Tikhon's message was sent, and on whether it answered the decree."
- `briefSources`: add after [16]: `{ "title": "The Russian Church since the Revolution, in English", "author": "G. P. Fedotoff", "file": "cic/texts/fedotoff_russian-church-since-the-revolution_1928.txt" }`.
- `timeline[9].headline` stays. If Mark rules a book by an author off the approved list may not carry a document, delete both lines and `briefSources[16]`, and the period runs from 1920 to 1925 (`when` "From 1920 to 1925"; headline "The Ecumenical Patriarchate's letter, and the Orthodox at Stockholm").

**27. P10.3 (bar 27; spec 7).** `timeline[9].lines[2].reference`: "lines 1, 2838-2850" becomes "lines 131, 2838-2852". `note`. Old: "The dates are in the title the Library file gives for the report." New: "The dates are on the report's title page."

**28. P10.4 (bar 27; spec 7).** `timeline[9].lines[3].when`. Old: "January 1920, as Germanos gives it". New: "January 1920". `reference`: append "; the encyclical itself, in Bell, Documents on Christian Unity 1920-4, cic/texts/bell_documents-on-christian-unity-1920-24_1924.txt lines 3112-3121, 3315-3320". `note`. Old: "Germanos says January of the year of the Geneva meeting. The scan prints that year as Ig20, which is read as 1920." New: "The letter itself is dated January 1920 and signed by Dorotheus of Brussa, who held the patriarch's place, with eleven metropolitans." `confidence`: "Widely Accepted" becomes "Documented". `briefSources`: add `{ "title": "Documents on Christian Unity 1920-4, in English", "author": "G. K. A. Bell, editor", "file": "cic/texts/bell_documents-on-christian-unity-1920-24_1924.txt" }`.

**29. P5 `when` and headline (bar 4; with finding 12).** `timeline[4].when`. Old: "From 655 to 787". New: "From the Sixth Council, 680 to 681, to 787". `timeline[4].headline`. Old: "Maximus tried, two wills defined, and images attacked and defended". New: "Two wills defined, and images attacked and defended". [If Hefele is kept: `when` "From Maximus's trial, in Hefele's account, to 787"; headline unchanged.]

**30. Headlines (bar 1).** `timeline[7].headline`: "Avvakum's answer" becomes "Avvakum's account". `timeline[8].headline`: "a Russian bishop's teaching" becomes "Platon's teaching on the Spirit".

**31. Humbert (spec 3).** Delete `influential.people[6]` (`humbert-of-silva-candida`, laneOrder 5, no edge to lane 3). The bull stays on the timeline (P6.4) and in `influential.traditions[7]` and `[10]`.

**32. Process words in visitor text (spec 7).**
- `timeline[3].lines[2].note` (P4.3, if kept): see finding 12.
- `uncertain[2]`. Old: "The inside voices for the Greek East are in copyright and not yet read. They include Meyendorff, Ware, Schmemann, McGuckin and Louth. The modern works listed below are further reading only. No line on this card quotes them or cites their pages." New: "The main Orthodox histories of the whole river are in copyright. They include Meyendorff, Ware, Schmemann, McGuckin and Louth. They are listed below as further reading."
- `uncertain[8]`. Old: "The Henoticon is read in the English of Walford, who numbers its chapters in Book III. The scan reads the book number poorly in its running heads." New: "The Henoticon is read in the English of Walford, who places its chapters in Book III."
- `uncertain[9]`: delete the last sentence, "No held old source or approved historian was read for them."
- `modernWorks[0].note` and `[1].note`: delete " Read on archive.org for this card."; `modernWorks[3]` to `[14]`: delete " Not read for this card." from each note.

**33. `uncertain[3]` and `uncertain[4]` (bar 4, 27; spec 4).**
- `uncertain[3]`. Old: "Years that rest on a translator, an editor or a modern writer. The council years 325, 381, 431, 451, 553, 680 to 681, 754 and 787 are the Nicene and Post-Nicene translator's headings. The year 482 is Walford's running head. The years 397 and 398 are the translator's notes in Socrates. The year 1347 is the Bonn editor's margin. The years 655, 1589, 1655 and 1721 are in Hefele and Mouravieff. The years 1453, 1833 and 1850 are in Fortescue. The year 1765 is Pinkerton's. The date 23 January 1918 is Emhardt's. The year 988 in brackets is Cross's." New: "Years that rest on a translator, an editor or a modern writer. The council years 325, 381, 451, 553, 680 to 681, 754 and 787 are the Nicene and Post-Nicene translator's headings. The year 482 is Walford's running head. The years 397 and 398 are the translator's notes in Socrates. The year 1054 is in Mirbt's heading. The year 1347 is the Bonn editor's margin. The years 1589, 1655 and 1721 are in Mouravieff. The years 1453, 1833 and 1850 are in Fortescue. The year 1765 is Pinkerton's. The day 23 January 1918 is in Emhardt and Fedotoff. The year 988 in brackets is Cross's." (431 is on no line; 655 and 648 go with finding 12; if Hefele is kept, restore "The years 648 and 655 are in Hefele.")
- `uncertain[4]`. Old: "The end of the image quarrel in 843. The card has no line for it. Fortescue dates the first Feast of Orthodoxy to 842, while the tree ends the iconoclast period in 843. No readable old source for that day was found." New: "The end of the image quarrel. The card has no line for the final restoring of the images after 787, because it holds no old source that tells it." (843 is a census placing year, spec 4; Fortescue's 842 is a modern year with no line or confidence, bar 3.)

**34. `legacy[5]` (spec 4).** Old: "The tree marks Old Belief as still practiced. Its latest entry for the Old Believers is the one for the years 1815 to 1906." New: "The tree marks Old Belief as still practiced. Its latest entry for them is the one on the Old Believers after 1815."

**35. `modernWorks` not on the approved page, and fields from memory (bar 27; Trust).** The notes (section 8) say the in-copyright years come "from my own knowledge, not from a page I read".
- `modernWorks[3]` (Meyendorff, *Byzantine Theology*, 1974, Fordham): not on the page. Replace with the page's work: `{ "title": "Imperial Unity and Christian Divisions", "author": "John Meyendorff", "year": "1989", "note": "The church from 450 to 680, by an Orthodox priest and historian. In copyright." }`.
- `modernWorks[12]` (Runciman, *The Great Church in Captivity*): not on the page. Replace with the page's work: `{ "title": "The Eastern Schism", "author": "Steven Runciman", "year": "1955", "note": "The break between the Greek and Latin churches in the eleventh and twelfth centuries. In copyright." }`.
- `modernWorks[4]`: delete `"year": "1963"` (the page gives none). `modernWorks[13]`: `"year": "1974"` becomes `"year": "1971 to 1989"` and the title's volume note stays (the page gives the set's years). Delete `publisher` from `[6]`, `[7]`, `[8]`, `[10]`, `[11]`, `[14]` (none is on the page).

**36. (Craft, optional for the reviser) `shortDescription`.** Old: "The river of the Greek-speaking churches of Palestine, Syria, Asia Minor and Constantinople, known today as Orthodoxy. It also carries the churches of Russia and the Balkans, and today the Greek Church, the Russian Orthodox Church and the Orthodox churches of the Balkans." New: "The river of the Greek-speaking churches of Palestine, Syria, Asia Minor and Constantinople, and later of Russia and the Balkans, known today as Orthodoxy. Its living churches include the Greek Church, the Russian Orthodox Church and the Orthodox churches of the Balkans." (The Balkans twice, read once, is a stumble. Grade 12.6, names out 8.6, ease 72.7: passes as a warning under Mark's 10.1 ruling.)

**37. (Craft, optional) `uncertain[1]`.** "but he writes of Russia only" becomes "and writes mainly of Russia" (P6.1 is his account of the Bulgarians and Moravians).

**38. Church words glossed where first met (spec 7; Part 1 Plain words).** Each line stands alone, so each gloss goes where the word is.
- `timeline[0].lines[5].text`: "hurried to a synod there" becomes "hurried to a synod, a meeting of bishops, there".
- `timeline[0].lines[6].text`: "Malchion, a presbyter and head" becomes "Malchion, a presbyter, or elder, and head".
- `timeline[1].lines[0].text`: "The council anathematizes those who say" becomes "The council anathematizes, or curses and cuts off, those who say".
- `timeline[1].lines[1].text`: "Canon 7 says" becomes "Canon 7, one of the council's rulings, says"; "the metropolis keeps its due dignity" becomes "the metropolis, the chief church of the province, keeps its due dignity".
- `timeline[2].lines[3].text`: "seemed scared at the word Theotocos" becomes "seemed scared at the word Theotocos, Mother of God".
- `timeline[2].lines[5].text`: "\"consubstantial with the Father\"" becomes "\"consubstantial\", of one being, \"with the Father\"".
- `timeline[6].lines[0].text`: "drew up a tome on the faith" becomes "drew up a tome, a written ruling, on the faith".
- `influential.people[2].why`: "rejected the word Theotocos" becomes "rejected the word Theotocos, Mother of God,".

**Checked and holding.** `id` "river-greek-east" (slug valid); `lane` 3 (church-body lane); `title` "Greek East" matches the page's `FAM` k 3 name (line 150294; `common:"Orthodox"`, so "known today as Orthodoxy" is backed, with the census `laneLabel` "Greek East & Orthodoxy"). Keys are the spec's only at card, period, line and entry level. `legacy[0]`-[4] and [6] match the carrier entries' `livingEvidence.basis` in substance. `uncertain[5]` and [6] hold. All 18 `briefSources` files exist. No "world" in visitor text; no British spelling outside printed quotations ("honour", "Saviour" are verbatim). No "census" or audit named in visitor text; "the Library" and "this card" are taken out by findings 12, 27, 32. Readability of all running text (4,550 words): grade 8.9, names out 6.9, ease 70.6, pass; longest sentence 44 words (`uncertain[3]`, a list).

**Validator.** The card was added to `riverCards` in a scratch copy of the census (scratchpad `census.json`) and run from the repo root: `node tools/validate-census.mjs <scratch>/census.json --atlas cft-website/index.html --skip-quotes`. Result: **0 errors**, the same 4 warnings as the unmodified census (shortName lengths). The validator checks that a person id is a person entry, not that it is on the lane, so Humbert passes it (finding 31).

---

## 5. Agreement with the census and the page

- **Census laneOrder 3 (92 entries, eras 1 to 10).** 42 traditions, 44 persons, 6 councils. All 18 traditions and 7 of the 8 people on the card are among them; Humbert is on lane 5 (finding 31). The card's years agree with or sit inside the census `dates` (hesychasm 1347 in "c. 1300-1400"; Palamas 1347 in "1341-1351"; Chrysostom 398 in "386-407"), except the Palestinian church, whose card years begin before its census placing (185), which is allowed (a placing is not a date).
- **Census edges.** Every edge the card cites exists with the type and confidence it gives.
- **`RIVER_ORIGINS` lane 3** (`cft-website/index.html`, after line 150500): `parent: 0`, `basis: "declared"`, Widely Accepted, reason "The Greek-speaking churches of Palestine, Syria and Asia Minor continue the first church itself. Eusebius lists the bishops of Jerusalem in an unbroken line from James", source E 21229-21230. The card's P1.1 uses the same passage; its `dates` ("from the Jews' last siege") contradicted the origin record's start at James until finding 1. See Flag 9.
- **Stored `riverCards`** holds only `river-africa`; this card would be new.

---

## Verdict

**FIX.** Twenty-nine lines, two headlines, two period `when`s and seven influential entries fail, chiefly: the river dated from a siege its own first line precedes; Nestorius's anathema turned into its opposite; a 381 act given to Chalcedon; a translator's epitome of 754 quoted as the council's words; Hefele, not on the approved page, carrying two lines and an entry; Emhardt's frame and date for 1918, which a held book contradicts; and, in seven lines, the point or the reason cut from the same passage (Eutyches, "worshipping", the latria distinction, Theodore's teaching, Scholarios's enmity to the union, Stanley's abolition, the Phanar and the Porte). Every finding has its exact change; none needs a source the repo lacks.

---

## Flags for Mark

Not fixed. Each quotes the words, says where, and gives the held line.

**(a) Unnamed figures a held source names**

1. **P2.2**, "the metropolis keeps its due dignity": the canon names no city; the NPNF editor names it, "a suffragan see to the great Church of Cæsarea" (N14 3613). The gloss in finding 38 stays general.
2. **P4.3** (if kept): Hefele names the patriarchs "Apollinaris of Alexandria, Domninus of Antioch" and "the Patriarch Eustochius of Jerusalem" (H4 14323-14325).
3. **P6.2**: the Chronicle names the man who shot the arrow, "Anastasius by name" (Cross 10366), and the emperors' sister, "Anna" (10394), who said, "It is as if I were setting out into captivity" (10400). The card has neither.
4. **P6.4**: the bull names, with Michael, "Leo Achridanus episcopus dictus" and "Constantinus" (Mirbt 9981-9982).
5. **P8.1**: "the tsar" is "the Tsar Theodore" (MOU 6006); the synod's head was "the Most Reverend Job metropolitan of All Russia" (13508-13509).
6. **P8.4**: Nikon's letter went "to St. Basil's Minster, to John Neronov", Avvakum's "ghostly father" (Avvakum 2107-2109).
7. **P10.2**: Tikhon's targets are "such outcasts of the human race" (Emhardt 1652), unnamed; Fedotoff says "the 'Bolsheviks' are not definitely mentioned" (Fedotoff 574-575).

**(b) Inferences no held line supports**

8. **The drafter's notes** say "Hefele, Mouravieff, Stanley, Fortescue, Platon (all on the approved list)" (notes, section 2). Hefele is not (finding 12). The notes also say Hefele's vol. 4 was not opened; it is held.
9. **`RIVER_ORIGINS` lane 3**, "The Greek-speaking churches of Palestine, Syria and Asia Minor continue the first church itself. Eusebius lists the bishops of Jerusalem in an unbroken line from James." The cited line gives James only; Eusebius says the bishops "of the circumcision ceased at this time" (E 21227-21228), and "The chronology of the bishops of Jerusalem I have nowhere found preserved in writing" (21158-21160). "Greek-speaking" and "unbroken" are on no held line; the editor's note calls the list a later tradition (21191-21194).
10. **P8.1 and MOU 12875-12891**: the "appendix p. 303" is headed "APPENDIX BY THE AUTHOR. AN ACCOUNT OF THE COMING OF THE PATRIARCH JEREMIAH INTO RUSSIA" and reckons "In the year 7095 from the creation of the world". It may be an older Russian account Mouravieff prints; if so, the date 19 January 1589 is that account's own and the line could be Documented. Not settled here.
11. **P4.2 note**, "Procopius wrote the Buildings in praise of Justinian's works": the tone of 420-424 supports it; no line says so.
12. **P8.4 note**, "Avvakum opposed Nikon's changes": inferred from his "belched forth his venom" (2104-2105) and "our hearts froze"; holds as a reading.
13. **The historians' labels** on visitor text: "Fortescue was a Catholic priest, and he writes sharply" (P7.2, P9.4 notes; `uncertain[1]`); "Hefele was a Catholic bishop". The candidates page gives Fortescue only as "Catholic" for this book ("Both Catholic. Experts"), and for his *Lesser Eastern Churches* says "priesthood is from my knowledge, not a page"; Hefele has no label. "Sharply" is the drafter's judgment, borne out by FORT 11665 ("servile grandeur") and 11711 ("degrading ceremony").
14. **Fedotoff dates Tikhon's message "January 19, 1919"** (Fedotoff 571-572), a year that disagrees with his own chapter ("In 1918, however ...", 591) and with Emhardt's placing; perhaps a misprint. Finding 26 gives no day.

**(c) Held sources the notes call missing, and modern views as fact**

15. **Athos**: Georgirenes, archbishop of Samos, *A Description of the Present State of Samos, Nicaria, Patmos, and Mount Athos* (1678, English), is held (`georgirenes_present-state-samos-nicaria-patmos-athos_denton1678.txt`); also Covel (1722), on the candidates page as held for this river. The notes say no held readable source was found for Athos.
16. **Alaska**: Hale, *Innocent of Moscow, the Apostle of Kamchatka and Alaska* (1888, English), is held (`hale_innocent-of-moscow-apostle-of-kamchatka-and-alaska_1888.txt`). The notes say the Alaska files are Greek or Slavonic. Hale is not on the approved page, so he could carry only what he quotes.
17. **An Orthodox voice in English**: Zankov, *The Eastern Orthodox Church* (1929, tr. Lowrie), is held (`zankov_eastern-orthodox-church_lowrie1929.txt`) and is not on the candidates page. `uncertain[2]` says every inside voice is in copyright. Yours to weigh for the approved list.
18. **Others held and unused**: Mogila's *Orthodox Confession* in English (1762; `mogila_orthodox-confession_anon1762.txt`), against the notes' "only Schaff's introduction"; Conybeare, *Russian Dissenters* (1921), for the Old Believers; the *Christian East* journal (1920-1930) for Orthodoxy abroad.
19. **Census person and movement `dates`** the page shows beside this card, modern years with no old reckoning: "cyril-and-methodius" "Cyril died 869 or 868; Methodius died 885"; "cyrillo-methodian-slavic-christianity" "c. 863-916"; "photius-of-constantinople" "patriarch 858-867 and 878-886; died 891"; "byzantine-imperial-church-macedonian" "843-1054"; "iconophile-byzantine-monasticism" "726-843"; "nestorius" "428-c. 451".
20. **Census `orthodoxy-in-the-communist-balkans` `livingEvidence`**: "search listing only [S] ... none verified". The card's `legacy[2]` says "That entry is marked living" without that qualifier.
21. **Widely Accepted years from editors and historians**, each credited on its line: 325, 381, 451, 553, 680-681, 754, 787 (NPNF headings); 482 (Walford); 397/398 (consulates, translator); 988 (Cross); 1054 (Mirbt); 1347 (Bonn margin); 1453, 1833, 1850 (Fortescue); 1589, 1655, 1721 (Mouravieff). Listed so you see them.
22. **Emhardt and Fedotoff as printers** of the 1918 documents: neither is a labelled voice on the approved page (Fedotoff is "held for this river; tradition not checked"). Finding 25 reads the documents in their print as NPNF's councils are read; whether that is allowed for an unlabelled modern book is your ruling.

Nothing in a live file was edited. Nothing was committed.
