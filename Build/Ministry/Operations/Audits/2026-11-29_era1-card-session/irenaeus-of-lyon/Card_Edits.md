# Card edits: Irenaeus of Lyon

Card: `irenaeus-of-lyon.card.json`, from `Card.existing.json`, for the settled brief `irenaeus-of-lyon.brief.txt`. The census and the existing card are untouched. Keys follow the order of the other finished person cards. Line numbers are each file's own, re-read for this card.

Validator (`tools/validate-census.mjs`, on a copy of the census outside the repository with this card in place): the only errors are the four missing `secondReading` values, which release sets (quotations of six words or more are read blind). With a placeholder in those four, the card's own checks pass.

## 1. New (the brief's additions)

- **quotationOriginals:** six entries, one for each quoted span the brief now gives: the mosaic, the church in one house, "the twelfth place from the apostles", the memory of Polycarp (two spans, one entry), "the blessed elder", "a very exact inquirer". Each modern rendering is exactly the brief's. Each printed wording was re-read at its file and lines and stands there: ANF 30994-30998 and 31419-31425 (the modern English follows the Greek Epiphanius copied, as `work` says), ANF 39849-39851, EUS 30807-30815, HIPP 10028, TERT 43167. No entry for a span the brief no longer quotes (the old card had none such).
- **briefSources:** new field, five old sources the brief draws on: Against Heresies (anf01), Panarion 31 (Holl), Church History V with the two letters and the letter of Vienne and Lyon (npnf201), Hippolytus (anf05), Tertullian (anf03). Each file exists under `cic/texts/`.
- **briefReferences:** unchanged. Each line was checked against the brief and still holds.

## 2. Clearly wrong, or contradicting the brief

- **datesNote, 177.** Old: "which Arthur McGiffert reckons as 177, under Marcus Aurelius". New: "which is 177, under Marcus Aurelius". Evidence: the brief's "In the year 177"; 177 is Widely Accepted (Eusebius's seventeenth year, EUS 26706-26707). The modern reckoning is no longer given as the source of the year.
- **datesNote, succession.** Old: "He became bishop after Pothinus, and McGiffert thinks not at once but not long after." New: "He became bishop after Pothinus; no source gives the year." Evidence: EUS 27953-27955; the brief says only "after Pothinus". The editor's inference is a modern view.
- **datesNote, Eleutherius.** Old: "...while Eleutherius was bishop of Rome, between 174 and 189 in McGiffert's dates; about 180 is the usual date." New: "...while Eleutherius was bishop of Rome; about 180 is the usual date." Evidence: the brief's "about 180"; Eleutherius's years are only an editor's (EUS-ed 24537-24539), and no old source gives them.
- **legacy.traces.** Removed: "A. Cleveland Coxe, the American editor of his English, says Tertullian takes over the first book against the Gnostics in his own Against the Valentinians." Evidence: a judgment only a modern editor makes (TERT note, 43167-43169); the brief says only that Tertullian named him "a very exact inquirer". The rest of `legacy` stands: Epiphanius, Eusebius, 1945, Hippolytus, Tertullian's phrase, Epiphanius's athlete, Eusebius on his name, Theodoret each check at the lines in the timeline below.
- **quotationOriginals, secondReading.** Left out for the four quotations of six words or more (mosaic, house, "the twelfth place from the apostles", Polycarp), since release sets it from the final check's blind renderings. The old values "minor", "same", "same", "same" are not carried. "the blessed elder" (3 words) and "a very exact inquirer" (4) now read "checked at card".
- **sources.about.** Removed "Notes to Eusebius, Church History" (McGiffert) and "Introductory Note and notes to Against Heresies" (Coxe, with the translators): modern works, moved to **Entry fields** below. The editions of the old texts stay.

## 3. The standard

- **shortDescription:** new, two sentences, fresh: bishop of Lyon, today's France, heard Polycarp as a boy; about 180 five books against the followers of Valentinus, who claimed a secret teaching deeper than the apostles', answered with the faith received at baptism, the apostles' churches and four Gospels. Evidence: the brief's third paragraph and opening; Valentinus's followers explained in a clause as in the brief.
- **uncertain:** the "Rome's bishops" item gains "and Peter Lampe argues that it had none until near the end of the second century" (the outline sends Lampe to the card; the census `legacy` states it; his years, a date only a modern work makes, are left out under the date rule). All other items kept as they were.
- **timeline:** new, 8 periods, 56 lines, each with its reference (work and place, then file and lines) directly after the point. Sources are those the sheet, outline and brief hold. Dating: 177 and about 180 as Widely Accepted; "After Pothinus", "In Victor's time" and each witness's own century or phrase otherwise; "Date unknown" where no held source fixes it (boyhood, the letter to Florinus, his death). Where one witness carries a period it is named once at the head. Wonders and legend are marked (Gregory of Tours, a late account).
- **Order of fields:** shortDescription, knownFor, otherNames, datesNote, placeNote, role, timeline, keyWorks, legacy, uncertain, sources, briefSources, briefReferences, quotationOriginals. `knownFor`, `otherNames`, `placeNote`, `role`, `keyWorks` unchanged: they meet the brief and Part 1.

## Not found (left in place or left out)

- **datesNote, "toward the close of the second century"** for the quarrel over Easter: the held sources give no year for Victor's time as bishop. Jerome says only that Irenaeus "flourished chiefly in the reign of the Emperor Commodus" (NPNF3 40199). Left in place.
- **Entry `dates` "c. 177-190":** nothing held gives 190 (see Entry fields).
- **Greek original of the mosaic and the one house** (HOLL 31907-31913, 32715-32719): held only as OCR with faults (kappa printed as chi), so the English print stays alone, as it was.
- **A line for his death date or birth, his coming to Gaul, and the Nag Hammadi books:** no held source; not written. The 1945 line follows the tree's entry for the tradition, which is not a Library file (no line number; cited by entry).
- **The Easter letter's outcome:** not told (no held source; Do not say).

## Entry fields (for release; the census is not edited here)

- **dates:** "c. 177-190" has no held support for 190. Proposed: "c. 177 to the late second century" (outline Setting, "near the century's end"; Jerome, Commodus).
- **why:** old: "As a boy Irenaeus saw Polycarp of Smyrna. Later he led the church at Lyon in Gaul. His five books Against Heresies are the fullest answer to the Valentinians that we still have. He wrote them while Eleutherius was bishop of Rome." Proposed: "As a boy Irenaeus heard Polycarp of Smyrna. Later he led the church at Lyon in Gaul. About 180 he wrote five books against the followers of Valentinus, who claimed a secret teaching deeper than the apostles'. They are the fullest answer to them that we still have." Reason: Part 1, Explain it (the book and the Valentinians were named with no plain sense); Eleutherius is a name that neither acts in the brief nor links; "heard" as the brief and Eusebius.
- **teaser:** old: "Lyon, c. 177 to 190 CE: a bishop who had seen Polycarp as a boy, answering the Valentinians by asking which churches the apostles had taught." Proposed: "Lyon, c. 177 to the late second century: a bishop who had heard Polycarp as a boy, answering the followers of Valentinus with the faith received at baptism, the apostles' churches and four Gospels." Reason: 190 unsupported; "the Valentinians" unexplained; the brief gives three answers, not one.
- **relationsSummary:** connection text, left for the connections pass. No claim in it contradicts the brief; "the Valentinians" would need the same gloss, and "Household Churches" should be checked against the tradition's name.
- **modernWorks** (new), moved from the card's `sources.about`, word for word:
  1. title "Notes to Eusebius, Church History", author "Arthur Cushman McGiffert", year "1890", note "Explains Eusebius's names, places, dates and Greek words." (Used for the year 177 and the Greek of the title: EUS 26707, 28053-28056.)
  2. title "Introductory Note and notes to Against Heresies", author "A. Cleveland Coxe, with the translators", note "Explains the translation and says which parts survive in Greek." (Used for the word for rule and the Greek that Epiphanius kept: ANF 29789-29793, 31353-31356.)
  Year and publisher for the second are not held; check CORPUS-USE rights before release.

## Timeline check applied

- Finding 1: period "177" line 1 note changed to "sets the persecution beside the seventh year of Marcus Aurelius".
- Finding 1: same line's reference range changed from 26706-26707 to 26706-26716.
- Finding 2: period "177" witness changed to "The letter of the survivors, and Eusebius, who keeps it".
- Finding 3: boyhood line 1 note now "No early source gives his birth year or birthplace."
- Finding 3: "After 177" line 1 note now "No early source gives the year."
- Finding 3: `datesNote` now "no early source gives the year."
- Finding 4: removed the three editors' birth-year sentence from the `uncertain` "His life" item.
- Finding 4: shortened the "His death" item to end "to be conclusive that he was not a martyr."
- Not applied: none.

## Entry fields

Copied from `Final_Check.md` for the release step to apply.

- E1. `why`: old `who claimed a secret teaching deeper than the apostles'.` new `who claimed, he says, a secret teaching deeper than the apostles'.`
- E2. `modernWorks`: add a third entry: title `From Paul to Valentinus: Christians at Rome in the First Two Centuries`, author `Peter Lampe`, note `Covers the Christians of Rome in the first two centuries and how their church was led.` Release confirms the year and publisher, since neither is held.

## Final check applied

- C1. `shortDescription`: now "who claimed, he says, a secret teaching deeper than the apostles'."
- C2. `uncertain[4]`: Lampe clause now "Peter Lampe among them."
- C3. `timeline` "177" line 1 `note`: "sets ... beside" now "associates ... with" the seventh year.
- C4. `timeline` "How he died is not known" line 2: `text`, `reference` and `note` replaced as worded.

## Not applied

- None. Every old text was found once. The `secondReading` settings are stated "at release", so they were not applied here.
