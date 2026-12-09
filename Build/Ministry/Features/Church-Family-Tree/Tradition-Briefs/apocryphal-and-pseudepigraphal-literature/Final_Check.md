# Final check: Apocryphal and Pseudepigraphal Literature in Christian Transmission

**Result: FIX, 12 items.** Items 1 to 11 are exact changes. Item 12 is for Mark: a start and end year that move the entry on the map.

The card is `apocryphal-and-pseudepigraphal-literature.card.json`, in this folder. Each change to a card line or field that was already on the census card also gets a row in `Card_Edits.md`, with the evidence named in its item (item 10 lists the rows that are missing now).

## What was checked

1. **Edits and fields held (bar 30), and bars 1 to 9 on the card's own text.** The timeline lines were tested against the cited lines. The Serapion, Thecla, Book of James, Gospel of Peter, Nicodemus, Acts of Peter and Paul, Andrew, Thomas, Philip and John lines were tested, and so were the Justin, Irenaeus, Clement, Tertullian, Hippolytus, Origen, Eusebius, Cyril, Athanasius, Jerome, Rufinus, Leo, the Muratorian, the canons and Apostolic Constitutions lines. Lines resting on Research rows R112 to R147 (Augustine, Sozomen, Ambrose, Trullo) were checked against the rows' quoted wording. Findings: items 1 to 7.
2. **Nothing changed that `Card_Edits.md` does not list.** Several changes are not listed: item 10.
3. **Every item the plan sent to the card is on it.** All thirteen are there: Thecla's two endings; who convicted the presbyter; which Gospel of Thomas; Origen's Book of James; Akhmim, 1886; Serapion's years; Marcianus and the Docetae; the Revelation of Paul's finding; John's end; Eusebius's two lower classes; Athanasius's books for newcomers; Leucius; no old date for most books. All twenty Told elsewhere pieces are under `connections`.
4. **Quotes.** All six `modern` renderings match the brief's spans word for word. Each `printed` and `original` is as printed at its file and lines: `npnf201` 33711-33712; `eusebius_werke-bd2-2` 2515-2516; `tertullian_opera-pars1` 12262-12264; `anf03` 57782-57789; `anf08` 48026, 48027-48028, 48096-48097; `acta-martyrum-selecta_gebhardt1902` 10410-10413, 10538-10540; `egeria_pilgrimage-of-etheria` 3815-3819; `egeria_pilgrimage-of-silvia` 12639-12642. The scan faults are given in each quote's note. One quote in an entry field differs from the brief: item 8.
5. **`secondReading`, against the source checker's renderings in `Source-Check.md`.** The values on the card stand:
   - Serapion's leave: **minor** ("ill feeling" for "bad feeling", "seems to be causing" for "seems to cause").
   - The presbyter: **minor** ("heaping up Paul's name from his own store … was convicted … gave up his post" for "adding to Paul's fame things of his own making … was found out … left his office"). Both name no judge.
   - "Now is the time for me to wash.": **same**.
   - "In the name of Jesus Christ I am baptized, on the last day.": **same**.
   - "Go, and teach the word of God.": **same**.
   - Egeria: **minor** ("as well" for "too").

   None changes meaning. No printed wording rests on a damaged scan with no held print to confirm it: the scan faults in the Greek and Latin are confirmed by the printed English, or by Rufinus's Latin for Serapion.
6. **Timeline lines and headlines against their sources.** Findings: items 1, 3, 4 and 5.
7. **Census rules of `steps/card.md`.** Each modern work's note says what it covers. The short description says the name is the tree's own. Quotation marks are only around sources' own words. No audit file, review or ruling is named. The card's own texts use American spelling. The brief's British spellings in `longDescription` are the brief's, as `Card_Edits.md` notes. The validator was not run in this check (read-only); `Card_Edits.md` reports 0 errors.
8. **Entry fields.** `longDescription` equals the three part files joined, line for line. `briefParts` counts are 9, 7 and 7, with the titles file's titles. `teaser`, `sourcing`, `relationsSummary`, `voices[1]` to `voices[4]`, `legacy` sentence 4 and `documentedStories[1]` are held. Findings: items 8, 9 and 11, and item 12 for Mark.

## FIX

### 1. Serapion's borrowing line says he got the gospel from its first users (bars 1, 7)

Serapion got it "from others who had studied it diligently, namely, from the successors of those who first used it, whom we call Docetæ" (`npnf201` 33741-33743; Greek, `eusebius_werke-bd2-2` 2622-2624, where the scan prints: παρὰ τῶν διαδόχων τῶν καταρξαμένων αὐτοῦ). R83. The Greek does not settle whether "whom we call Docetae" means the successors or the first users, so the note should not choose.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, timeline, period "Serapion of Antioch lets a gospel under Peter's name be read, then reads it and judges it", fifth line.

- Old: `He borrows the gospel from those who had used it from the first, and reads it through.`
- New: `He borrows the gospel from the successors of those who first used it, and reads it through.`

Same line, `note`:

- Old: `He calls those who first used it Docetae and says no more of what they held.`
- New: `He gives these people the name Docetae and says no more of what they held.`

### 2. The Rhossus open question makes the same people both the first users and their successors (bars 1, 7)

Same evidence as item 1.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `uncertain`, item "What the teaching at Rhossus was."

- Old: `He calls those who had used the book from the first, the successors of those who began it, Docetae.`
- New: `He got the book from the successors of those who began it, and gives these people the name Docetae.`

### 3. Book of James line: Joachim's offering "turned back" sharpens the book (bar 2)

The book has Rubim tell Joachim, "It is not meet for thee first to bring thine offerings, because thou hast not made seed in Israel" (`anf08` 36627-36628; R1). He is barred from offering first. His offering is not refused. The brief says the same ("may not bring his offering first").

File: `apocryphal-and-pseudepigraphal-literature.card.json`, timeline, period "Books about Mary and the childhood of Jesus", first line.

- Old: `A book under James's name tells of Joachim, a rich man whose offering is turned back because he has made no seed in Israel.`
- New: `A book under James's name tells of Joachim, a rich man who is told he may not bring his offering first because he has made no seed in Israel.`

### 4. Abgar line: "Eusebius keeps in a Syriac copy" is not held (bar 1)

The held text is a Syriac copy of Eusebius, headed "From the History of the Church. By Eusebius of Cæsarea", from a Syriac manuscript (`anf08` 60986-60990). Eusebius himself says the letters were taken from the archives and "translated from Aramaic into Greek" (`anf08` 61073). The line makes a listener believe that Eusebius kept the letter in Syriac.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, timeline, period "Eusebius sorts the books in his Church History", sixth line.

- Old: `Eusebius keeps in a Syriac copy a letter under Jesus' name to Abgar, ruler of Edessa:`
- New: `A Syriac copy of Eusebius's Church History keeps a letter under Jesus' name to Abgar, ruler of Edessa:`

### 5. Nicodemus prologue: Ananias is called the book's writer (bars 1, 7)

The prologue's Ananias says he "found these memorials written in Hebrew, and by the favour of God have translated them into Greek" (`anf08` 41528-41537; R44). He claims to be the finder and translator, not the writer. The brief has it right ("who says he found it in Hebrew and put it into Greek").

File: `apocryphal-and-pseudepigraphal-literature.card.json`, timeline, period "Books about the Lord's trial, death and rising", eighth line.

- Old: `A prologue to the Gospel of Nicodemus says its writer is Ananias of the governor's guard, who found these memorials in Hebrew and, by God's favor, translated them into Greek.`
- New: `A prologue to the Gospel of Nicodemus is in the voice of Ananias of the governor's guard, who says he found these memorials in Hebrew and, by God's favor, translated them into Greek.`

### 6. "Who wrote the books" counts Ananias among the books' named writers (bars 1, 7)

Same evidence as item 5.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `uncertain`, item "Who wrote the books."

- Old: `They name their own writers: James, Thomas, Peter, Ananias, Clement and others.`
- New: `They name their own writers: James, Thomas, Peter, Clement and others.`

### 7. "How widely the books were read" leaves out readers the card itself shows, then says there were no others (bars 1, 28)

The card's own lines show more readers: the Marcosians (Irenaeus, R104); the Naassenes (Hippolytus, R105); the Manichaeans (Cyril, R102, R106; Augustine, R114, R117); the Priscillianists (Leo, R113); "other heretics of several sects" (Augustine, R119); and the church of the Muratorian list, which received the Apocalypse of Peter (R29). "They show no wider reading than that" is false as the item stands.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `uncertain`, item "How widely the books were read."

- Old: `read on the day of preparation in churches of Palestine, and prized by most monks in Sozomen's day. They show no wider reading than that.`
- New: `read on the day of preparation in churches of Palestine, received by the church of the Muratorian list, and prized by most monks in Sozomen's day. Groups the bishops opposed used them too: the Marcosians, as Irenaeus tells it, the Naassenes, as Hippolytus tells it, the Manichaeans, as Cyril and Augustine tell it, and the Priscillianists, as Leo tells it. They show no wider reading than that.`

### 8. The Serapion story quotes the leave in a rendering other than the brief's (bar 8; step 4)

The brief and the card's `quotationOriginals` give: "If this is the only thing that seems to cause bad feeling among you, let it be read."

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `entryFields`, `documentedStories[0].text`.

- Old: `‘If this is the only thing that seems to be causing bad feeling among you, let it be read.’`
- New: `‘If this is the only thing that seems to cause bad feeling among you, let it be read.’`

### 9. The Serapion story calls his writing "measured": the narrator's praise (bar 6)

No old source calls the writing measured. What Serapion found can be told plainly without the judgment.

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `entryFields`, `documentedStories[0].text`.

- Old: `His writing, which Eusebius quotes, is measured: he found`
- New: `In his writing, which Eusebius quotes, he says he found`

### 10. Changes on the card that `Card_Edits.md` does not list (bar 30; step 2)

File: `Card_Edits.md`, in the `uncertain` row of "Changes to the existing card". The Apocalypse of Peter item was already on the census card, so it is not one of the fifteen added items.

- Old: `Serapion's years; the Apocalypse of Peter; which Gospel of Thomas;`
- New: `Serapion's years; which Gospel of Thomas;`

File: `Card_Edits.md`, in the same table. Insert these rows after the `connections` row. The old text is the `connections` row itself:

- Old: `| `connections` | none | twenty: seventeen to entries on the tree, three for pieces with no home yet | Card-Handover, Told elsewhere |`
- New: the same row, followed by:

```
| `briefSources`, titles of the nine kept | "Church History, in English: Serapion on the Gospel of Peter, and the books sorted"; "The Acts of Paul and Thecla and the Book of James, in English"; "Lives of Illustrious Men"; "Pilgrimage, in a second English translation" | "Church History, in English: Serapion on the so-called Gospel of Peter, and the books sorted"; the ANF 8 title naming the books the timeline cites from it; "Lives of Illustrious Men, with Rufinus, Gennadius and the Apology against Rufinus, in English"; "Pilgrimage, in Latin and a second English translation" | Card-Handover, Sources this brief stands on; what each file holds |
| `timeline`, old Book of James first line, text | "A book under James's name tells of Joachim and Anna, a couple with no child, of an angel's promise to Anna that she will conceive, and of the birth of their daughter, Mary." (lines 36612-36628 and others) | "A book under James's name tells of Joachim, a rich man who is told he may not bring his offering first because he has made no seed in Israel. It tells of an angel's promise to his wife, Anna, that she will conceive, and of the birth of their daughter, Mary." (lines 36611-36628 and others) | R1; `anf08` 36611-36628 |
| `timeline`, old line "The book's writer names himself James" | no note | note: "That James wrote it is the book's claim. No old source held shows it." | Research, Do not say, "James, Thomas, Peter or Nicodemus wrote these books" |
| `timeline`, old Thecla lines | "In the Acts of Paul and Thecla, Thecla, a girl of Iconium ..."; "The governor condemns her to be burned ..." | "Thecla, a girl of Iconium ..."; "The governor condemns Thecla to be burned ..." | The period's headline now names the book |
| `timeline`, old Thecla's-end line, Greek reference | lines 10558-10559 | lines 10557-10559, with the note "The Greek held here gives the book's later chapters only." | R19 |
| `timeline`, old Athanasius line | "... says that apocryphal writings are an invention of heretics, who write them when they choose." (lines 68714, 68824-68826) | "He says that apocryphal writings are an invention of heretics, who write them when they choose, and give them a date, so as to lead the simple astray." (lines 68714, 68824-68829) | R94; `npnf204` 68825-68829 |
| `timeline`, old Egeria line "Prayer is made at the memorial", second reference | `egeria_pilgrimage-of-silvia` lines 9579-9581 (Bernard's English) | lines 12639-12641 (the Latin) | R101 |
| `timeline`, Tertullian period's witness | "Tertullian of Carthage, in his own On Baptism" | "Tertullian of Carthage, in his own On Baptism and other works" | The period adds On the Apparel of Women and the Apology (R136, R146) |
| `timeline`, old period "Late 4th century", headline | "The books are judged again, and Thecla's book is read at her shrine" | "Jerome, Rufinus, Ambrose and Egeria on the books" | The period's lines after Athanasius moved out |
| `timeline`, old Serapion borrowing line | "He borrows the gospel from those who had used it from the first, and reads it through." | "He borrows the gospel from the successors of those who first used it, and reads it through." | R83; `eusebius_werke-bd2-2` 2622-2624 |
| `uncertain`, Rhossus item | "He calls those who had used the book from the first, the successors of those who began it, Docetae." | "He got the book from the successors of those who began it, and gives these people the name Docetae." | R83 |
| `uncertain`, Gospel of Peter item | "The Gospel of Peter found. ..." | "The gospel found at Akhmim. ..." | R25 |
| `uncertain`, Apocalypse of Peter item | ends "... says that some would not have it read in the church." | adds "The book is told here from the fragment found at Akhmim." | Card-Handover, Qualifications and disputes |
| `uncertain`, Thecla's shrine item | ends "... the cells of the renouncers and virgins." | adds "She does not say whether the renouncers were men or women." | R100 |
```

### 11. `dates` is false: the brief and the card run past the late fourth century (step 8)

The brief's last dated witnesses are Leo in 447 (R113, "in the consulship of the illustrious Calipius and Ardaburis") and Sozomen in the fifth century (R111, R112). Its first are Irenaeus and Serapion in the late second century (R104, R85). The field is not one of the card's `entryFields` yet, and is listed only under "Not carried".

File: `apocryphal-and-pseudepigraphal-literature.card.json`, `entryFields`. Add a field before `"teaser"`:

- Old: `  "teaser": "Books written under the names`
- New: `  "dates": "late 2nd to mid 5th c.",` on its own line, followed by the old line unchanged.

File: `Card_Edits.md`, Entry fields table. Add a row after the `teaser` row:

- Old: the `teaser` row, unchanged.
- New: the `teaser` row, followed by `| `dates` | "late 2nd to late 4th c." | "late 2nd to mid 5th c." | R104, R85 (first witnesses, late second century); R113 (Leo, 447), R111, R112 (Sozomen, fifth century) |`

In the paragraph under the Entry fields table, change:

- Old: `Not carried to the entry, for Mark: `dates` ("late 2nd to late 4th c."), `start` (100) and `end` (367).`
- New: `Not carried to the entry, for Mark: `start` (100) and `end` (367).`

### 12. For Mark: `start` and `end`, which move the entry on the map

`start` 100 is not held. No old source held fixes a beginning there (Research, Census leads the sources do not hold). The earliest dated witnesses are late second century: Irenaeus (R104) and Serapion, bishop of Antioch in the tenth year of Commodus, about 189 (R85). `end` 367 is Athanasius's letter, but the brief tells Leo in 447 and Sozomen in the fifth century. The card's timeline runs on to the Council in Trullo, late in the seventh century, as a later judgment on the church-order books.

Words for Mark, if the entry is to follow the sources the brief tells:

- `start`: 100 → **180** (late second century: Irenaeus, and Serapion's bishopric from about 189).
- `end`: 367 → **447** (Leo's letter, the brief's last fixed date).

These are his call. Neither is changed by this check.

## Notes (not blocking)

1. Two timeline references do not cover a detail their line gives, though the book does hold it. Sparrows line: "At five" is at `anf08` 39687, before the cited 39690-39700. Salome line: "near Bethlehem" comes from the journey at `anf08` 36994-37000, not the cited 37055-37075. Widening each range would let the reference carry the whole line.
2. `documentedStories[0].text` still quotes Serapion's rule. Its `quotationOriginals` entry was dropped because the brief no longer quotes the rule, so the card now carries the quote with no original beside it.
