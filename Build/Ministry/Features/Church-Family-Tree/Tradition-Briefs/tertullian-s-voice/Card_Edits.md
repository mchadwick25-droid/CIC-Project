# Card edits: Tertullian's Voice

The card is `tertullian-s-voice.card.json`, made from the entry's existing card. The census entry is a person, so the file keeps the person card's fields (`shortDescription`, `knownFor`, `otherNames`, `datesNote`, `placeNote`, `role`, `keyWorks`, `legacy`, `uncertain`, `sources`, `briefReferences`, `quotationOriginals`, `briefSources`, `timeline`). Two keys sit beside them and are not card fields: `modernWorks`, which belongs on the entry, and `connections`, for which no census field exists (the validator allows none). Both come out of the file when it is set into `card`. Rows are those of `Research.md`. The census, `Research.md` and the brief were not edited.

## Changed

| Field | Old words | New words | Evidence |
|---|---|---|---|
| `knownFor` | "Convert and writer of Carthage" | "Writer of Carthage" | R6: "with us, too" is said of Christians as a whole, and no source tells his conversion (Qualifications). The brief says Christians too once laughed. Rest of the field kept. |
| `role` | "convert, versed in Roman law by Eusebius's account; later a follower of the New Prophecy" | the same without "convert" | R6, R99 |
| `datesNote` | "Only the Apology has a year that is Widely Accepted, about 197; the old sources do not give it." Jerome: "stayed in the church until middle life" | "No old source gives a year for the Apology; the year 197 often given is a modern estimate, and the brief puts the book around the year 200." Adds Against Marcion I, about 207, counted from 193. Jerome: "a presbyter of the church until middle life" | R1, R45, R88; Do not say "written in 197"; Not for the brief |
| `keyWorks[2]` (Against Praxeas) | "God is one substance and three persons, distinct but not divided" | "God is one in substance, with Father, Son and Spirit distinct but not divided" | R55, R58: the English adds Persons at chapters 2 and 12; the Latin of chapter 2 names the three without it |
| `legacy.traces` | 3 items | 6: adds Eusebius quoting the Apology in Greek; his books lent and cited (Jerome, Rufinus, Gennadius); Jerome's Chronicle notice carried on by Cassiodorus and Isidore | R99-R101, R125, R130-R137, R142-R143, R94, R146-R148 |
| `legacy.remembered` | 4 items | 6: Vincent now "about 434" (was "in 434"); adds Jerome warm and cold; adds Augustine on second marriage and the soul, Optatus, and the decree not received | R95, R97, R126, R141; R108, R112, R113, R114, R145 |
| `uncertain`, The witnesses | "No source says when or why he was converted." | "No source tells how or when he came to the faith, and none tells of his birth, his ordination or his death." | R6, R88; Qualifications |
| `uncertain`, Versed in the law | "Trained in the law." | "Versed in the law." Adds that no old source says he taught rhetoric | R99; Do not say "a trained rhetorician" |
| `uncertain`, The governors | The governors | Adds that Eusebius alone says the Senate | R1, R102 |
| `uncertain`, Why he turned | Jerome's reason; Augustine's reason | Adds that no source dates the break or describes how the group was organized | R88, R106; Qualifications |
| `uncertain`, The Latin words | Trinitas, persona, substantia stand in the book | Adds that the English word Persons is partly the translator's | R55, R58 |
| `uncertain`, Praxeas and the bishops | "both are disputed" | Adds that the names often given are modern guesses | R53, R79; Not for the brief |
| `uncertain`, When the books were written | Years for the Prescription, the turn, Against Praxeas and On Modesty are left out | Adds the Apology, the Chaplet and To Scapula; says Against Marcion I is the one book that names its year | R1, R45; Not for the brief |
| `uncertain`, Cyprian's words | Paul of Concordia, the English error, Heurtley | Adds that no held source says the Paul of Jerome's Letter 5 is the same Paul | R87, R130 |
| `uncertain`, Novatian (now Novatian and the Trinity book) | Jerome's judgment | Adds Rufinus's Trinity book and Jerome's answer that it is Novatian's | R92, R111, R138 |
| `uncertain`, The quoted Latin | Latin of the Apology and Prescription; Praxeas | Adds the Latin of On Modesty in the Vienna edition | R81 |
| `uncertain`, new items | none | The year of the Apology; Christians are made, not born; Whom he had refuted; The edict in On Modesty; The soldier; His reports of others; His wife; What he taught of the soul and of God; Jerome and Hilary | R1, R6, R106, R79, R28, R31, R85, R118-R120, R73; R107, R115, R122, R123, R137, R139, R140, R145, R146; R95, R97, R126, R141 |
| `sources.ownWords` | 8 entries | 10: adds the other books of ANF 3 and ANF 4 the brief and the timeline stand on; the Kroymann entry now names Against Marcion as well | Card-Handover sources table; R45 |
| `sources.about` | 10 entries | 21: adds Jerome's Letters and books, Apology against Rufinus, Rufinus, Gennadius, Optatus, Augustine's other books, Cassiodorus and both Isidore works. Dates changed: Vincent "434" to "about 434"; Jerome's Lives "392 or 393" to "about 393"; Lactantius "about 305 to 310" to "the century after Tertullian"; Augustine "about 428" to "when Augustine was bishop of Hippo"; Eusebius and the Chronicle in the research file's own phrases | Sources table; Dates table; Not for the brief |
| `briefReferences` | 8 lines tied to the old text | 8 lines, one for each place the new brief draws on | the brief; `Evidence.md` |
| `quotationOriginals` | 8 entries | 4, one for each quotation in the brief: the blood of Christians, the heir of the apostles, the root and the tree, the church of the Spirit | the brief; R18, R40, R57, R81 |

## Added

- `briefSources`: eleven lines, the works the brief stands on, from the handover's sources table. The Latin of the Prescription, Against Praxeas and Against Marcion, On Modesty and Lives 53 is listed because the quotations and dates use it.
- `quotationOriginals`: the brief's wording for each quotation, with its printed wording as printed at its file and lines. The blood-of-Christians quotation carries no Latin: the only held Latin is in a damaged scan with no second print to confirm it. `secondReading` is a stand-in ("minor" for the two that are rendered, "same" for the other two), to be set by the card check from `Source-Check.md`. Each wording was found at its lines in a read-only check of the files.
- `connections`: the handover's Told elsewhere list, one entry for each live home (below).
- `timeline`: 23 periods, 121 lines, each with its file and lines, in time order. Every row the plan sent to the card is on it, and every row of the three brief parts. Dates follow `standard/rigor.md`: "around 200" and "about 207" are the rough and the counted dates of the Dates table; "about 393" and "about 434" are counted; the rest are the sources' own phrases or "date unknown".

## Changed inside kept timeline lines

- "Tells the readers of the Apology that he too once ridiculed these beliefs" becomes "Tells his readers that Christians too once laughed at these things". R6; the brief.
- "Tells the proconsul of Africa" (To Scapula, Arrius Antoninus) becomes "Tells the governor". R31, R32: the letter says a governor at Carthage; no held source calls him proconsul of Africa.
- The Apology's first line no longer carries "the hidden road of a noiseless book" (R2, sent to latin-apologists); it keeps R1 and R3.
- "About 197" on the Apology lines becomes "Around 200", with a note that 197 is a modern estimate. R1; Not for the brief.
- Prescription 15, "a prescription is a lawyer's plea", is now the note on the line for chapter 19. R37.
- The Augustine line on the turn moved from the turn period to Augustine's own period, and Vincent's account of the turn to Vincent's, so each witness is named once at the head. R106, R124.
- Lactantius's lines (R103, R104) and the line on Novatian (R92) left the timeline for Connections; `legacy` still tells both.
- The Tiber and the lion (R15) left the timeline for Connections; `keyWorks[0]` still tells it.
- The old two-scenes period is split: the soldier now sits with the Chaplet (R26-R28, R117), the Asian crowd with To Scapula (R31).
- The first period: Jerome's "Born at Carthage" line and his "first of the Latin writers" line (from the About 393 period) are joined into one line; "Born" is dropped. Eusebius's "well versed in the laws" line moves to his own period, joined with the Greek translation. The old headline "A convert from Carthage" goes. R6, R86, R99.
- Apology 1: "Argues that to condemn the name of Christian unheard, out of ignorance, is unjust …" becomes "Says the truth asks one thing of earthly rulers: not to be condemned unheard." The hatred of the name goes to Connections. R3.
- Prescription 38: "Says one rival teacher cut the Scriptures with a knife, Marcion, and another kept them whole but bent their meaning, Valentinus." becomes "Says Marcion used the knife, not the pen, on the Scriptures, while Valentinus kept the whole text but bent its meaning by taking the proper sense from every word." R41.
- Prescription 36 adds "He calls the church of Rome happy …". R39.
- On Monogamy 1: "the unspiritual take them again and again" becomes "the Psychics, the merely natural ones, pile them up". R78.
- Against Praxeas 1, the withdrawal: "was separated from the carnally-minded by its acknowledgment" becomes "later withdrew from the carnally-minded, on its acknowledgment"; its note now says the text names no city. R54.
- Against Praxeas 1, the bishop: "and gave his peace to the churches of Asia and Phrygia" goes to Connections; "brought in heresy, put the Paraclete to flight" is added. R53.
- Against Praxeas 2: "three in degree, form and aspect, not in condition, substance or power, yet of one substance" becomes "three in degree, not in condition, yet of one substance, one condition and one power". R55.
- Against Praxeas 12: "in the sense of person, not of substance" is dropped. R58.
- Against Praxeas, the Latin words: the reference becomes Kroymann's lines, and the note adds "No old source says he coined them." R55, R57, R58.
- On Modesty 1: "I remit, to those who have done the repentance" becomes "I forgive, to those who have done penance", and "from one he mocks as the chief priest, the bishop of bishops" is added. R79.
- Jerome's list of the volumes against the church moves from the On Modesty period to Jerome's own period, joined with the old age line; the "Old age" period goes. R89.
- Augustine's period: "About 428" becomes "In Augustine's time as bishop", and the basilica line is reworded. R105; the Dates table.
- Vincent 18, the second line: "changed his belief" is dropped and "too little tenacious of Catholic doctrine" added. R110.
- The decree: "lists Opuscula Tertulliani among the books not received, beside the History of Eusebius and the works of Lactantius" becomes "lists the little works of Tertullian among the books not received, apocryphal". R113.
- Every kept line's reference now gives its file and lines.
- `uncertain`, The governors: "who sat as judges for Rome" becomes "who sat as judges". R1.
- `uncertain`, Why he turned: "whom he had earlier refuted" moves to the new item "Whom he had refuted", and "; he alone gives that reason" is added after Jerome's reason. R88, R106.
- `uncertain`, The witnesses: the label "The witnesses." is added.
- `uncertain`, The quoted Latin: "Kroymann's scan misreads one word of the sentence on the Spirit, which Oehler's print confirms" is dropped, as that quotation is no longer on the card.
- `sources.about`, Jerome's Lives: the title now names chapters 5, 7, 18, 24, 40, 53 and 70.

## Moved out of the timeline, to Connections

The handover's Told elsewhere list is under `connections`, one home each. Where the card's `uncertain` or `legacy` already told a piece (R92, R96, R103, R104), the piece is also told there: those were on the card and hold.

## Not placed

These stay on the timeline until Mark rules, because their home does not exist yet (waiting list):

- Saturninus blinded, the healings, Proculus and Severus (R118-R120): on the To Scapula period.
- The Asian Christians before Arrius Antoninus (R31): on the To Scapula period; the entry's own story of that name is still held on the entry.
- Hermogenes; the soul bodily and its origin; souls turned into demons; Christ's reign on earth (R46, R107, R115, R122, R123, R137, R139, R140, R145): on the periods of their witnesses.

## Not found

Statements on the card the held sources neither support nor contradict, left as they stand:

- Against Praxeas 11, "the Spirit speaks as the third person ... each person in its own nature" (timeline): no research row covers chapter 11; the chapter holds the distinction of Persons and the Latin has not been checked.
- "Foremost early writer of the faith in Latin" (`shortDescription`, `knownFor`): rated Widely Accepted from Vincent and Augustine together (R109, R105); no row says "foremost" in those words.
- `uncertain`, the Greek word for the Trinity is older: Theophilus of Antioch, To Autolycus II.15 (held; not in this research file).
- No Nicaea use of his words is held (`uncertain`).
- Prescription 21, the churches the apostles founded in person: held at lines 20937-20940, found by search; no research row carries it.

## Entry fields

Changes the entry needs. None is made here.

| Field | Now | Change |
|---|---|---|
| `longDescription`, `briefParts` | the earlier one-part text | the three part files joined by a blank line, as `tertullian-s-voice.brief.txt` has them: "Martyrs-to-be" (10 paragraphs), "The heir of the apostles" (9) and "The crown in his hand" (9); titles from `tertullian-s-voice.titles.txt` |
| `voices[0]` | "Tertullian of Carthage, the tradition is one man: a convert writing in Latin at Carthage from about 197" | "Tertullian of Carthage, the tradition is one man: a writer in Latin at Carthage, around the year 200". The year 197 is modern (R1) and "convert" is not told (R6) |
| `documentedStories[0]`, "The Soldier Who Would Not Wear the Crown" | "c. 211"; "Tertullian, already leaning toward the New Prophecy" | "date unknown"; the Chaplet shows he held the prophecies when he wrote (R28). The year 211 is modern |
| `documentedStories[1]`, "'You Wretches...'" | "c. 185 (event); 212 (written)"; "the proconsul of Africa"; "the church of Smyrna, a generation earlier, had explicitly said they were not"; "Tertullian, who never faced a tribunal himself"; "real enough to have entered the record independently" | No year; "a governor at Carthage"; the last three claims are in no held source and come out (Research, Census leads). R31, R32 |
| `dates`, `start`, `activeYear` | "From about 197", 197, 197 | The year is modern (R1). The map needs numbers: for Mark |
| `reviewStatus`, `kind` | "AI-checked"; person | The batch order made this a tradition brief; the entry stays a person, told within `latin-apologists`, so the card holds the person fields. Whether the entry's kind changes is for Mark |
| `modernWorks` | seven works | None added or removed; each has a line on what it covers. They hold |
| `why`, `teaser`, `relationsSummary`, `floorNote`, `sourcing`, `statusDescription`, `legacy` | — | No change: none repeats a claim the brief no longer makes |

## For Mark

- The card keeps the old short description and the person fields, since the entry is a person. If the entry becomes a tradition, `knownFor`, `otherNames`, `datesNote`, `placeNote`, `role`, `keyWorks` and `legacy` have no tradition field to sit in.

## Checks run

Only read-only commands were allowed, so `node tools/validate-census.mjs` was not run. By reading it against the file: the card fields are those `CARD_KEYS` allows; every `briefSources` and `sources` file exists under `cic/texts/`; each timeline line has `when`, `text` and `reference`; `confidence` is "Contested" where used; no timeline text carries quotation marks; the four `quotationOriginals` match the four quoted spans of the brief one for one, and each printed wording and original stands at its lines in a read-only search of the files. The run to make is the census with the card set into `card`, `modernWorks` on the entry, `connections` removed, and the brief set into `longDescription`. Errors may come from `tools/quote_renderings.json`, which lists renderings of the old text.
