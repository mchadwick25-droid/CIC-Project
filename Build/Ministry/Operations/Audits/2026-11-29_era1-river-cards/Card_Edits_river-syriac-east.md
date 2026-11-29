# Card edits: river Syriac East (lane 1)

Writer: river card writer, lane 1, 2026-11-29. Layout: `River_Card_Spec.md` (keys exactly id, lane, era, title, dates, datesNote, shortDescription, timeline, legacy, uncertain, briefSources, modernWorks). File: `river-syriac-east.layout.json`. The page derives the rest: the direct line, the traditions and people, "How it began" (the `RIVER_ORIGINS` record, `cft-website/index.html` lines 150459-150476 in the working tree), and the links. A copy of the census with this card added as `riverCards` passed `node tools/validate-census.mjs --atlas cft-website/index.html --skip-quotes` with 0 errors. Readability of the running text (`python -m engine.m1.profile_readability`): grade 7.1, names out 5.3, reading ease names out 81.8, longest sentence 30 words.

Line numbers are the file's own lines. Quotes are copied from the file with XML tags, footnote marks and editor's notes removed and line breaks joined. "-" in the line column means the census JSON itself. Paths: EUS = `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`; ADD = `cic/texts/addai_doctrine-of-addai.txt`; CHR = `cic/texts/chronicle-of-edessa_cowper.txt`.

## What the river holds in era 1

From the census (`laneOrder` 1, `era` 1): one tradition, `syriac-edessa-nisibis` (Syriac Christianity, Edessa and Nisibis; census start 200, a placing year), and one person, `tatian` (told within it; `activeYear` 172). No council. Page name for the lane: "Syriac East" (`FAM`, `cft-website/index.html` line 150244). Origin record (lane 1): parent 0, declared, Contested, one primary source (Eusebius I.13.4, lines "9483-9485"). Child river: lane 1.5, lineage, from an era 7 entry; it is not an era 1 matter. Edges that cross the river in era 1: `syriac-edessa-nisibis` argued against `bardaisanite-current`, `marcion-marcionism` and `manichaeism` (lane 80; the sources are Ephrem's prose, which is era 2 writing); `bardaisanite-current` influenced `syriac-edessa-nisibis`. Era 2 and 3 edges (to the Persian church, Syriac Orthodox, Armenian) are the page's to show.

Unbuilt traditions: the Danubian Latin, modalist Monarchian and Bardaisanite cards were not yet in. No content of theirs is used. Bardesanes is named in two timeline lines from the Chronicle of Edessa (line 49) and Eusebius (IV.30), each opened for this card; he is on lane 80 (`bardaisan-of-edessa`, `bardaisanite-current`) and is named only through those held lines.

## Fields and their evidence

### title, dates, datesNote

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Title is the page's name | `FAM` list | `cft-website/index.html` | 150244 | `{k:1,  name:"Syriac East"` |
| First dated line: Tatian named a heretic in the twelfth year | Eusebius's Chronicle, Jerome's Latin | `cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` | 43059-43060 | "XII Tatianus hereticus agnoscitur, a quo encratitae" |
| The year column is Marcus Antoninus's | same | same | 42910-42912 | "regnauit Marcus Antoninus qui et Verus et Lucius Aurelius" |
| Twelfth year of Marcus Aurelius, about 172 | counting from his accession in 161 (Widely Accepted) | - | - | the released Tatian card gives the same "about 172" |
| First dated line at Edessa: flood in 513 of the Greeks, reign of Severus | Chronicle of Edessa 8 | CHR | 53 | "In the year 513, in the reign of Severus, and in the reign of Abgar the king" |
| Era of the Greeks starts in 312 BC | Widely Accepted year; the Aphrahat line on the released Edessa card counts the same way | - | - | year 513 counted: November of year 513 falls in 201 |
| 200 and 312 are placing years | census | - | - | `"start": 200`; era end 312 |

### shortDescription

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Edessa is ruled by kings | Chronicle of Edessa 1 | CHR | 39 | "In the year 180 kings began to rule in Edessa." |
| A flood destroyed the Christians' church, about 201 | Chronicle of Edessa 8 | CHR | 53 | "And they destroyed the temple of the church of the Christians." |
| Tatian wove the four Gospels into one book | Eusebius IV.29.6 | EUS | 26424-26433 | "Tatian, formed a certain combination and collection of the Gospels, I know not how, to which he gave the title Diatessaron" |

### timeline, period 1: "What the founding stories say"

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Abgar, ruler beyond the Euphrates, ill, sent to Jesus | Eusebius I.13.1-2 | EUS | 9467-9472 | "who ruled with great glory the nations beyond the Euphrates, being afflicted with a terrible disease which it was beyond the power of human skill to cure ... sent a message to him by a courier and begged him to heal his disease." |
| Jesus answered by letter, promised a disciple and salvation | Eusebius I.13.3 | EUS | 9474-9478 | "he deemed him worthy of a personal letter in which he said that he would send one of his disciples to cure his disease, and at the same time promised salvation to himself and all his house." |
| Thomas sent Thaddeus to Edessa | Eusebius I.13.4 | EUS | 9480-9496 | "Thomas, one of the twelve apostles, under divine impulse sent Thaddeus, who was also numbered among the seventy disciples of Christ, to Edessa as a preacher and evangelist of the teaching of Christ." |
| In the copied account, Judas called Thomas sends Thaddeus | Eusebius I.13.10 | EUS | 9594-9601 | "After the ascension of Jesus, Judas, who was also called Thomas, sent to him Thaddeus, an apostle, one of the Seventy" |
| Letters taken from the archives, translated from Syriac | Eusebius I.13.5 | EUS | 9498-9500, 9519-9524 | "taken from the archives of Edessa"; "the acts of Abgarus"; "which we have taken from the archives and have literally translated from the Syriac language" |
| The letters are given in full | Eusebius I.13.6-9 | EUS | 9551-9593 | "Abgarus, ruler of Edessa, to Jesus the excellent Saviour"; "The answer of Jesus to the ruler Abgarus" (line 9575) |
| Thaddeus lodges with Tobias | Eusebius I.13.11 | EUS | 9631 | "lodged with Tobias" |
| Abgar cured by Thaddeus's hand | Eusebius I.13.16 | EUS | 9679-9681 | "Therefore I place my hand upon thee in his name. And when he had done it, immediately Abgarus was cured" |
| Abgar orders the citizens to hear Thaddeus; the year | Eusebius I.13.20 | EUS | 9767-9772 | "commanded the citizens to assemble early in the morning to hear the preaching of Thaddeus"; "These things were done in the three hundred and fortieth year." |
| Doctrine of Addai: Abgar, son of Ma'nu, sent to Jesus at Jerusalem | Doctrine of Addai, title | ADD | 23 | "THE letter of king Abgar, the son of king Ma'nu, and at what time he sent it to our Lord at Jerusalem" |
| The 343rd year, reign of Tiberius | Doctrine of Addai | ADD | 25 | "In the three hundred and forty and third year of the kingdom of the Greeks, and in the reign of our lord Tiberius, the Roman Emperor" |
| Judas Thomas sent Addai, one of the seventy-two | Doctrine of Addai | ADD | 29 | "Judas Thomas sent to Abgar, Addai the Apostle, who was one of the seventy-two Apostles." |
| Addai built churches, appointed deacons and elders | Doctrine of Addai | ADD | 75 | "he built churches, and completed and ornamented them, and appointed in them deacons and elders" |
| Aggai put in his place; Palut elder; Abshelama deacon | same | ADD | 75 | "he called Aggai ... and made him governor and ruler in his place. And concerning Palut, who was a deacon, he made him an elder, and of Abshelama, who was a scribe, he made him a deacon." |
| Abgar's son, the headbands, the broken legs | Doctrine of Addai | ADD | 87 | "Make me headbands of gold" ... "he sent, and broke his legs, as he was sitting in the church and expounding." |
| Aggai dies before laying his hand on Palut | same | ADD | 89 | "he was not able to place the hand upon Palut" |
| Palut to Antioch, Serapion, Zephyrinus | same | ADD | 89 | "Palut himself went to Antioch, and received the hand of the priesthood from Serapion, Bishop of Antioch. Serapion ... himself also received the hand from Zephyrinus, Bishop of the city of Rome" |

The gloss "the laying on of hands that makes a priest" explains the church phrase "the hand of the priesthood" (line 89); the Doctrine itself says "place the hand upon Palut" (line 89) and "the hand of the priesthood" (line 23, title). Lines 87-89 are the work's own telling; the card gives no year for them, the work gives none.

### timeline, period 2: "Bardesanes is born, and later writes in Syriac"

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Born in the year 465, month Tammuz | Chronicle of Edessa 6 | CHR | 49 | "The year 465, in the month Tammuz, on the eleventh day ... Bardesanes was born." |
| About 154 | counting from the start of the era of the Greeks (October 312 BC): Tammuz of year 465 falls in 154 | - | - | the editor's parenthetical in the same line reads 154 too |
| A most able man, a skillful disputant in Syriac, dialogues against Marcion's followers, in his own language | Eusebius IV.30.1 | EUS | 26525-26527, 26633-26636 | "a most able man and a most skillful disputant in the Syriac tongue, having composed dialogues against Marcion's followers and against certain others who were authors of various opinions, committed them to writing in his own language" |
| His pupils translated them into Greek | same | EUS | 26637-26639 | "His pupils, very many (for he was a powerful defender of the faith), translated these productions from the Syriac into Greek." |
| First a follower of Valentinus (note) | Eusebius IV.30.3 | EUS | 26652-26656 | "He indeed was at first a follower of Valentinus, but afterward, having rejected his teaching and having refuted most of his fictions" |

### timeline, period 3: "Tatian leaves the church and weaves the four Gospels into one"

Lines are the released Tatian card's own (census `tatian.card.timeline`), copied word for word where marked "copied". Each reference was re-read at its lines.

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Born in the land of the Assyrians; taught first in Greek doctrines (new wording) | Tatian, Address 42 | `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` | 7457-7464 | "I was born in the land of the Assyrians, having been first instructed in your doctrines, and afterwards in those which I now undertake to proclaim." |
| Leaves the church after Justin's death; pride; own school (copied) | Irenaeus I.28.1 | `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml` | 33664-33668 | "after his martyrdom he separated from the Church, and, excited and puffed up by the thought of being a teacher, as if he were superior to others, he composed his own peculiar type of doctrine." |
| Named a heretic in the twelfth year of Marcus Aurelius (copied, Encratites left out) | Eusebius's Chronicle, Jerome's Latin | `cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` | 42910-42912, 43059-43060 | "XII Tatianus hereticus agnoscitur, a quo encratitae" |
| Crosses to the East, school first in Mesopotamia (copied) | Epiphanius, Panarion 46.1 | `cic/texts/epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt` | 15997-16002 | "ἐν τῇ Μέσῃ τῶν ποταμῶν"; "ἀπὸ Ῥώμης γὰρ μετὰ τὴν τοῦ ἁγίου Ἰουστίνου τελείωσιν διελθὼν ἐπὶ τὰ τῆς ἀνατολῆς μέρη" |
| The Diatessaron, still in some hands (copied, Greek apparatus line left out) | Eusebius IV.29.6 | EUS | 26424-26433, 26479 | "formed a certain combination and collection of the Gospels, I know not how, to which he gave the title Diatessaron, and which is still in the hands of some" |
| Edessa's founding story pictures the Diatessaron read (copied) | Doctrine of Addai | ADD | 65, 219 | "a multitude of people assembled day by day and came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron"; editor: "The reading of the St. Petersburgh MS., as we see, confirms Dr. Cureton's supposition." |

"Greek for through four" is the released card's gloss (the Greek, EUS line 26433 note, "τὸ διὰ τεσσάρων"). The Holl apparatus lines (16075-16077) quote Eusebius and are an editor's page, so they are not cited here.

### timeline, period 4: "A flood at Edessa destroys the Christians' church"

Copied word for word from the released Edessa card (census `syriac-edessa-nisibis.timeline`, period 1), each re-read.

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Rain, river breaks the western wall; Abgar on the tower by torchlight | Chronicle of Edessa 8 | CHR | 53 | "there was a great and violent rain in the night"; "Abgar the king stood on the great tower ... and saw the water by the light of torches"; "the waters broke down the western wall of the city" |
| Palace overthrown, the Christians' church destroyed, over two thousand dead | same | CHR | 53 | "they destroyed the temple of the church of the Christians. And there were killed by that occurrence more than two thousand men, upon many of whom as they slept in the night the waters came suddenly" |
| The scribes and archivists recorded it | Chronicle of Edessa 8 | CHR | 59 | "Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event ... and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it" |
| About 201 | counting November of year 513 from October 312 BC (Oct-Dec of year N falls in N minus 312) | - | - | "in the reign of Severus" fits (Severus's years run 193 to 211) |

### legacy

| Claim | Work | File | Line | Quote |
|---|---|---|---|---|
| Theodoret found over two hundred copies in his churches, put them away, brought in the four Gospels | Theodoret, Compendium I.20 | `cic/texts/theodoret_opera-omnia-t4-haereticarum-fabularum-compendium-pg83-grc-lat_migne1864.txt` | 29735-29741 | "Εὗρον δὲ κἀγὼ πλείους ἢ διακοσίας βίβλους τοιαύτας ἐν ταῖς παρ᾽ ἡμῖν ἐκκλησίαις τετιμημένας, καὶ πάσας συναγαγὼν ἀπεθέμην, καὶ τὰ τῶν τεττάρων εὐαγγελιστῶν ἀντεισήγαγον Εὐαγγέλια" (the scan reads πλείους f| διακοσίας; the released Tatian card reads it the same way) |
| An Arabic copy names itself the Gospel Tatianus compiled | The Arabic Diatessaron, subscription | `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml` | 10422-10429 | "Here endeth the Gospel which Tatianus compiled and named Diatessaron ... translated ... from Syriac into Arabic" |
| The tree names the Sayfo & the Syriac Diaspora as the carrier today | census `syriac-edessa-nisibis.livingEvidence`; entry dates | - | - | "carrier": ["the-sayfo-and-the-syriac-diaspora"]; `"dates": "1915-c. 2010"` (the entry's years gloss "Sayfo") |

### uncertain

| Item | Evidence |
|---|---|
| How it began | Eusebius I.13.4-5, lines 9480-9500; Doctrine of Addai lines 23-29. "No source held here tells it from outside" is a statement about the held set, searched by "Abgar", "Addai" and "Thaddeus" in `cic/texts/` file names and in the Eusebius file. |
| The year of the founding story | EUS 9771-9772 ("the three hundred and fortieth year"; no era named in the line); ADD 25 ("three hundred and forty and third year of the kingdom of the Greeks ... Tiberius"). |
| The year of the flood | CHR 53 (year 513, month Tishrin, "in the reign of Severus"); CHR line 272: "8. Dionysius places this flood in A.D. 216." The released Edessa card also says "the translator's notes give 202"; see Flags, F2. |
| When Bardesanes lived | CHR 49 (year 465); CHR line 268: "6. Other dates have been given for Bardesanes. Thus in Syriac Miscellanies, p. 87, we read that Bardesanes ... was famous or flourished in the year 479." |
| Where Tatian taught | Epiphanius lines 15997-16002; "Rome" item of the Tatian card's `uncertain`. |
| Where the Diatessaron was read | ADD 65 and 219 (as in the released Edessa card's `uncertain`, item 5). |
| The thin record | No held line on the Edessa or Nisibis churches between the flood (201) and 312 was found in the Chronicle of Edessa (sections 8 to 11 run from 513 to 614 with no church entry; section 12, year 624, falls after 312), Eusebius, or the Doctrine of Addai. |

### briefSources and modernWorks

| Entry | Evidence |
|---|---|
| Each `briefSources` file exists under `cic/texts/` and is cited at lines above | validator check of `briefSources[].file` passed |
| Phillips, Doctrine of Addai, 1876 | ADD header: "Print Basis: Translation from the Syriac published London: Trubner & Co., 1876 (George Phillips, ed./trans.)"; the header adds that the attribution is on external grounds. EUS lines 9507-9510 name the same edition: "The Doct. of Addai the Apostle, with an English Translation and Notes, by G. Phillips, London, 1876". |
| Cowper, Chronicle of Edessa | CHR header: "Cowper, B. H. (Translator - the piece is signed "B.H.C.")"; "Selections from the Syriac, No. 1", in the Journal of Sacred Literature. No year is given, because the header states only mid-19th century. |
| McGiffert 1890; Roberts and Donaldson 1885 (Ryland); Hogg 1896; Fotheringham 1923; Holl 1922 | copied from census `tatian.modernWorks` (released); each note says what the work covers, not what it argues. |

## Flags for Mark

Nothing here is changed in a live file or carried into the card. Quotes are the live words.

**F1. `RIVER_ORIGINS`, lane 1, `reason` and `sources` (`cft-website/index.html` lines 150459-150476).**
- (c) "historians treat that story as legend": a modern view stated as fact. No held line says it. Eusebius gives the letters as copied from the archives (EUS 9498-9500, 9519-9524). The only lines in the held file that call the letters forged are the NPNF editor's endnotes (EUS 9507-9511), a modern work.
- (b) "it is first seen around 200": no held line says Christians at Edessa are first seen then. The held lines show dated Edessa matter earlier, Bardesanes born about 154 (CHR 49) and Tatian's break about 172 (Jerome's Chronicle 43059), and the flood about 201 (CHR 53). The census start, 200, is a placing year only.
- (b) "grew from the first churches, not from the Greek-speaking family": no held line speaks of a Greek-speaking family or of Edessa's church growing "not from" it. The sentence also uses the "not X but Y" form.
- (b) The record's quote is lines 9483-9485, which begin at "one of the twelve apostles". The name the reason gives, Thomas, is on line 9482 ("Thomas,"), so the quoted lines do not hold it. The reason says "Edessa's own story says the apostle Thomas sent Thaddeus, one of the Seventy": that is Eusebius's report of letters from Edessa's archives (EUS 9480-9496), and the Doctrine of Addai's own story has Judas Thomas send Addai, one of the seventy-two (ADD 29). The two differ in the preacher's name and the number.

**F2. `syriac-edessa-nisibis.uncertain`, item 3.** "The translator's notes give 202, and say that Dionysius places the flood in 216." Held: CHR line 272 gives 216 only. No line of the file states 202. A reckoning to 202 can be made from Assemani's introduction (CHR line 34), which says the Chronicle's years "are called 309, but are really 311", but that is an editor's reckoning, not a note on this flood. The card here says "which is 201" and 216 only.

**F3. `syriac-edessa-nisibis.sources`, the Chronicle of Edessa item.** "its year-201 flood entry is the earliest hard evidence of a Christian community at Edessa": (c) a modern judgment stated as fact. CHR line 53 gives "the year 513" and the temple of the church of the Christians; no held line calls it the earliest evidence.

**F4. `syriac-edessa-nisibis.voices`, Jacob of Nisibis.** "bishop of Nisibis from about 309 and a signatory at the Council of Nicaea in 325": (b) no held line gives 309. The Chronicle gives only his death, "In the year 649, died Mar Jacob, bishop of Nisibis" (CHR 77); Jerome's Chronicle has "Iacobus Nisibenus episcopus agnoscitur" at the year of Constantine's death (`cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` line 45324). The only held lines placing him at Nicaea are a translator's note, "He was at the council of Nicea" (CHR 280), and an NPNF editor's note (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` lines 11112-11115). "Signatory" is in none.

**F5. `syriac-edessa-nisibis.legacy`, second paragraph.** "the Gospel harmony Edessa's later founding story pictures these communities reading gave way to a new translation, the Peshitta ... Tradition credits Bishop Rabbula of Edessa (411-435) with the change": (c) told as fact. The Tatian card's own `uncertain` (last item) says Rabbula's rule "is held only in English, as a modern editor quotes it, and it does not name the Diatessaron." The same legacy text has "founded around 490", "by the seventh century as far as Tang-dynasty China", and `experienceToday` "founded in 397": (b)/(c), no held line opened for this card.

**F6. `syriac-edessa-nisibis.entry.tile`.** (a) "the king believed a charge that their bishop was a friend of the Roman emperor": Sozomen names him, "Symeon, who was then archbishop of Seleucia and Ctesiphon" (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 28887-28889; the Edessa card's own timeline names Symeon). (a) "the bishop of Nisibis among them": the synod acts name him, "Osée, év. de Nisibe" (`cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` lines 17746, 17861). Both are era 2 matter, so neither is in this card.

**F7. `tatian` entry, `placeLabel` "Rome · Edessa" and `region` "Rome, Edessa".** (b) The held lines place Tatian at Rome (Address 29, ANF2 lines 6962-6969) and, by Epiphanius alone, in Mesopotamia (lines 15997-16002). No line opened for this card puts Tatian at Edessa. His place on this river rests on the Diatessaron's reading at Edessa (ADD 65), which the Tatian card's `uncertain` already limits.

**F8. `tatian.card.timeline`, Epiphanius line.** The same sentence in the Greek scan, `cic/texts/epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt` lines 15997-16000, also reads "ὡς περὶ τὸ δωδέκατον ἔτος Ἀντωνίνου τοῦ εὐσεβοῦς Καίσαρος ἐπικληθέντος" ("about the twelfth year of Antoninus, the Caesar called Pius"), beside "after the end of Saint Justin" (lines 16000-16002). The card gives only the second clue and the "only Epiphanius names the place" note. The scan is garbled at this spot ("εὔσει ϑοῦς"), so the Greek should be checked by hand before the card says anything of it. The river card here uses "after Justin's death" and leaves the other clue out.

Not flagged, but noted: lane 1.5's origin record names a lineage child from era 7; no era 1 record lists a child of lane 1, so the card says nothing of children.

## Not found

- A held line for how Christians at Edessa or Nisibis fared between 201 and 312: none found in the Chronicle of Edessa, Eusebius, the Doctrine of Addai or the Tatian lines. The card says the record is thin.
- A held line for Jacob of Nisibis's start year (F4) or any Nisibis line in era 1.
- A modern work of historical scholarship for the founding stories beyond the editions above; none added, since the census names only the Catholic Encyclopedia article, Possekel and Brock, which concern Bardaisan and Ephrem.

## Re-read for the four faults

The founding story is given in Eusebius's voice and the Doctrine's voice, each marked a report or a later work, with the healing in the account's own voice. Eusebius's two years (340) and the Doctrine's (343) are both given and neither is turned into our counting. Tatian's motive is Irenaeus's judgment, marked as his opponent's; Epiphanius's place is marked as his alone. The flood is told with its record's force (more than two thousand dead). No year is moved: 154 and 201 are counted from the Chronicle's own year numbers, 172 from Eusebius's own regnal year, and every other line is "date unknown" or the source's own phrase. No modern work is named in a text line. No quotation marks appear in the card prose.
