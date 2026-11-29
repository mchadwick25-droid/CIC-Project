lines checked 57; held 52; not held 5; headlines checked 9; headlines held 9; card findings 2

# Timeline check: Hermas

Card checked: `hermas.card.json`, against `Card_Edits.md`, `Card.existing.json`, the settled brief, `Outline.md`, `Source_Sheet.md` and each cited file at its cited lines (tags stripped, line numbers unchanged). Every period's witness and note was checked with its lines. Eight changes follow: six on the timeline and two elsewhere on the card.

## Timeline findings

### 1. Bar 7 (Moved): Vision 1, third line

Card: `"when": "Some time after"`, on "Says the sight of her beauty made him think that he would be a happy man...".

Source: `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 652-658. "Some time after" is when he saw her bathing ("Some time after, I saw her bathe in the river Tiber"), and that is told in the line before. The thought comes at the sight of her ("The sight of her beauty made me think with myself"), so it gets no time phrase of its own. The label puts a gap where the source has none.

Change:
- Old: `"when": "Some time after",` (Vision 1, third line)
- New: `"when": "Date unknown",`

### 2. Bar 27 / bar 1 (not found at its lines): Commandment 1 line

Card: "Is given as the first commandment belief in one God, the first words of the commandments." Reference: "Commandment 1 (cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 1746-1747)".

Source: lines 1746-1747 hold only "First of all, believe" and the start of Coxe's note. The words "that there is one God who created and finished all things" stand at line 1764, after the note, and run on to 1765.

Change:
- Old: `"reference": "Commandment 1 (cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 1746-1747)",` (the Commandment 1 line in the period "The angel of repentance, and one repentance")
- New: `"reference": "Commandment 1 (cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 1746-1747, 1764-1765)",`

### 3. Bar 6 (Witness) and Stage Two Kit 2.4: the Muratorian line in "Written in Rome while his brother Pius was bishop"

Card: "An old list of the church's books says Hermas wrote the Shepherd very recently in the writer's own times, in the city of Rome, while his brother Pius sat as bishop of the church of Rome." Note: "The list has no known author, and its one manuscript is of the seventh or eighth century."

Sources:
- The line itself holds: Routh, lines 22077-22081, and ANF 5, lines 60178-60180.
- The note's facts are not at the line's references. They stand at `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`, lines 60060-60062 ("This manuscript belongs to the seventh or eighth century ... there is no clue whatever to the authorship").
- The old sources differ on who he was, and so on when he wrote. Eusebius links him to the Hermas whom Paul greets in Romans (`cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 14735-14754), and so does Jerome (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 39619-39626). The card's `uncertain` says so, but the period gives the list's account with no note of the other one.

Change:
- Old: `"note": "The list has no known author, and its one manuscript is of the seventh or eighth century."`
- New: `"note": "The list has no known author, and its one manuscript is of the seventh or eighth century (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 60060-60062). Eusebius and Jerome instead link him to the Hermas whom Paul greets in Romans (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 14735-14754; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 39619-39626)."`

### 4. Bar 27 (late source note, Stage Two Kit 2.5; Part 1, "where the source wrote long after"): the Liberian Catalogue line

Card: "A catalogue of Rome's bishops says that in Pius's time as bishop his brother Ermes wrote a book..." Note: "The Latin is given in Duchesne's edition of the catalogue."

Source: `cic/texts/liber-pontificalis_texte-introduction-commentaire-t1-lat-fra_duchesne1886.txt`, lines 66660-66662 hold the words. The Source_Sheet (witness kinds; L1) lists the catalogue among the sources written a century or more later, in the fourth century (354). The line's note does not say it is late, and the period's head names it only as "a catalogue of Rome's bishops".

Change:
- Old: `"note": "The Latin is given in Duchesne's edition of the catalogue."`
- New: `"note": "The catalogue is a much later source, drawn up in the fourth century. The Latin is given in Duchesne's edition of the catalogue."`

### 5. Bar 7 (Moved): the Muratorian verdict line

Card: `"when": "In Pius's time as bishop"`, on "The list says that for this reason the book ought to be read, but cannot be made public in the church to the people...".

Source: Routh, lines 22081-22084; ANF 5, lines 60180-60185. "In Pius's time" is when the list says Hermas wrote the book. The list gives its verdict "in our times", afterward, and gives no year. The phrase has been moved onto the verdict.

Change:
- Old: `"when": "In Pius's time as bishop",` (the third line of the period, beginning "The list says that for this reason")
- New: `"when": "Date unknown",`

### 6. Bar 27 (period and line order is time order, Stage Two Kit 2.1): "Quoted as Scripture, and its habits copied"

Card: in this period, the order is Irenaeus, Clement (twice), Origen, Athanasius (*On the Incarnation*), then Tertullian (*On Prayer*). The next period is Tertullian's *On Modesty*.

Sources: Athanasius is a fourth-century writer (Source_Sheet, witness kinds, "LATER, a century or more"; Outline, Who tells it). His quotation (`cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 16154-16161) is placed before Tertullian's two works, which belong to the early third century (Source_Sheet, witness kinds; Outline, What came 3). The Source_Sheet also puts *On Prayer* among the readers of about 30 to 50 years later, ahead of Origen, who comes "a century or more" later.

Change:
- Move the line beginning "Athanasius quotes the same first words" out of this period. Put it in the period "Disputed, then set aside", directly before the line whose `when` is "367". Its text, reference and `when` ("Date unknown") stay as they are.
- In this period, move the line beginning "Tertullian writes of the custom some have of sitting" up so that it comes directly after the line beginning "Clement, in a chapter headed On First and Second Repentance", before the Origen line. Its text is unchanged.

## Card findings (final check, section 4)

### 7. Bar 3 (Modern) and bar 27, item 5 (a "not found" claim left in): legacy.remembered, first item

Card: "Irenaeus of Lyon quoted it as Scripture. Clement of Alexandria and Origen used it as inspired."

Sources: `Card_Edits.md` ("Not found") is right. The words "Clement of Alexandria and Origen often quote it as an inspired book" are McGiffert's note (`cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 14759-14761). Origen's own words that are held quote it for its teaching (`cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml`, lines 23580-23584) and call it "despised by some" (lines 32405-32408). They never call it inspired. The Outline's Leave out sets aside Origen's lost *Commentary on Romans* and its "divinely inspired" as not held. For Clement the claim holds: "Divinely, therefore, the power which spoke to Hermas by revelation" (`cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 31436-31440). A claim about Origen that only a modern work makes cannot stay as the card's content. Add the change to `Card_Edits.md`.

Change:
- Old: "Irenaeus of Lyon quoted it as Scripture. Clement of Alexandria and Origen used it as inspired."
- New: "Irenaeus of Lyon quoted it as Scripture. Clement of Alexandria used it as inspired, and Origen quoted it for its teaching."

### 8. Bar 27, item 4 (each cited file in `sources`)

Card: the timeline cites two files that are not in `sources`:
- `cic/texts/anf03_tertullian.xml` (Tertullian, *On Prayer* 16)
- `cic/texts/liber-pontificalis_texte-introduction-commentaire-t1-lat-fra_duchesne1886.txt` (the Liberian Catalogue)

Every other cited file is listed.

Change: add these two entries to `sources.about` and list them in `Card_Edits.md`.
- `{"title": "On Prayer, chapter 16", "author": "Tertullian of Carthage", "date": null, "language": "English translation", "file": "cic/texts/anf03_tertullian.xml"}`
- `{"title": "The Liberian Catalogue of the bishops of Rome (ed. Louis Duchesne, Le Liber Pontificalis I)", "author": "Unknown", "date": "1886", "language": "Latin", "file": "cic/texts/liber-pontificalis_texte-introduction-commentaire-t1-lat-fra_duchesne1886.txt"}`

## Checked and held (no finding)

- **Each edit against its evidence.** shortDescription, knownFor, datesNote, briefSources, legacy.traces (both), the Athanasius and Eusebius additions to legacy.remembered, the Muratorian gloss, the new and changed `uncertain` items, and the removal and setting of `secondReading` were each checked against their evidence.
- **Nothing else moved.** Every field not listed in `Card_Edits.md` is word for word the same as in `Card.existing.json`: otherNames, placeNote, role, keyWorks, sources, briefReferences, the first and Rhoda `uncertain` items, the Tertullian remembered line, and the quotationOriginals wordings.
- **briefReferences.** Every item is still told by the brief.
- **No modern view stated as content,** apart from finding 7.
- **The other "not found" claims hold:** Strido (line 41787 only), Carthage in *On Prayer*, Vision 4 and the other side visions, Grapte and Clement, no birth or death year or burial, and the *Liber Pontificalis* legend.
- **Spelling.** American spelling, outside printed wording quoted verbatim.
- **Audit files.** None is named on the card.
- **Dates.** Only "367", "Early fourth century" and "Fourth century" are given, each marked Widely Accepted. Every other `when` is "Date unknown" or the record's own phrase, apart from findings 1 and 5.
- **Witnesses.** Each period names its witness once at its head.
