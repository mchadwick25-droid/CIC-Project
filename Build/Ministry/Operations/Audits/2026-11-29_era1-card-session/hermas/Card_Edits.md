# Card edits: Hermas

Card: `hermas.card.json`, from `Card.existing.json`. The brief is untouched. The census was not edited. Checked on a one-entry copy of the census outside the repository (`node tools/validate-census.mjs`): no error on the timeline, `briefSources`, other fields or the printed wordings of the quotations. The only card errors are the three missing `secondReading` values below, which release sets (the validator still asks for one).

Keys in the new order: otherNames, shortDescription, knownFor, datesNote, placeNote, role, briefSources, timeline, keyWorks, legacy, uncertain, sources, briefReferences, quotationOriginals. No `briefLength`.

## 1. New

- **shortDescription (added).** "Hermas was a Christian in Rome in the second century who wrote the Shepherd, a book of visions in which an angel dressed as a shepherd calls the Christians of Rome to turn from sin. It gave a baptized Christian who sinned one more chance, and only one, and it was quoted as Scripture by some and shut out by others." Evidence: the brief, paragraphs 2 and 5; "repent" glossed as Part 1 requires.
- **briefSources (added, 10 entries).** Each is an old source the brief draws on, with its file, all existing: the Shepherd (Crombie, brief paragraphs 1 to 4, last), Irenaeus 4.20 (paragraph 5), Clement Stromata 2.13 (paragraph 5), Muratorian Canon in Latin and in English (paragraph 5, quotation), Tertullian On Modesty in English and Latin (paragraph 6), Eusebius 3.3 and Jerome 10 (paragraph 5, "Some churches read it aloud"; paragraph 6, "almost forgotten"), Athanasius, Festal Letter 39 (paragraph 6, "kept for people preparing to become Christians").
- **timeline (added, 9 periods, 57 lines).** Each line has its reference with file and lines; every quoted span was checked against its cited lines. Periods: Vision 1; Vision 2; Vision 3; Vision 5 and the Commandments; Similitude 10; written in Rome in Pius's time (Muratorian list, Liberian Catalogue); later readers (Irenaeus, Clement, Origen, Athanasius, Tertullian On Prayer); the bishop's edict and Tertullian; the fourth century. Sources: Source_Sheet E1 to E11, I1 to I7, L1, Excerpts.md, the brief. Dates: only "367" (Athanasius), "Early fourth century" (Eusebius) and "Fourth century" (Sinaitic Codex) are dated, each marked Widely Accepted; every other line is "Date unknown" or the record's own phrase ("A year later, by his account", "Fifteen days after", "Very recently in our times", "In Pius's time as bishop"). Neither Pius's years, nor Tertullian's dates, nor a year for the book are given.
- **legacy.traces (added line).** Clement of Alexandria, On First and Second Repentance, "sets out the same argument without naming the Shepherd". Evidence: brief paragraph 5 ("a teacher in Alexandria carried on its second repentance"); `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` lines 33172-33188 against 1994-2012.
- **legacy.remembered (added).** Athanasius placed it among books "not in the Canon but appointed by the Fathers to be read by those who newly join the church" (brief paragraph 6; `npnf204_athanasius-select-works-letters.xml` 68817-68823). Eusebius's other statement, that others thought it indispensable for beginners and that it was publicly read in churches (`npnf201_eusebius-church-history-life-of-constantine.xml` 14854-14860), added so the "spurious" line does not mislead (brief paragraph 5: "Some churches read it aloud").
- **legacy.remembered (gloss).** "The Muratorian Canon" now carries "an old list of the church's books" at first mention (Part 1, Explain it).
- **uncertain (added):** visions or a literary form (disputed); who he was and when (old list: brother of Pius; Eusebius and Jerome: the Hermas of Romans; no source gives a year); the Muratorian list's unknown author and its seventh- or eighth-century manuscript (`anf05_hippolytus-cyprian-caius-novatian.xml` 60056-60062); never said to be freed (`anf02_...xml` 648-649); which bishop issued the edict (`anf04_...xml` 7182-7188); Tertullian's "every council" claim is his alone (8138-8144), and whether his view changed between On Prayer and On Modesty is disputed (`anf03_tertullian.xml` 58560-58573; the editors' dispute, Source_Sheet I6).
- **quotationOriginals.** Six entries, one for each quoted span in the brief, each re-run against its file and lines by the validator (printed, original and English wordings all stand). `modern` is exactly the brief's text. No change to any wording.

## 2. Clearly wrong

- **legacy.traces, Shepherd's teaching.** Old: "The Shepherd taught that a Christian who sins after \"that great and holy calling\" may repent once." New: "The Shepherd taught that a baptized Christian who sins may repent once, turning from sin again, and that one who keeps sinning and repenting gains nothing." Evidence: the quoted phrase stands only in the Palatine Latin copy (`anf02_...xml` 2015-2016, Crombie's note), and the Outline's Do not say forbids giving it as the book's own words; the rest follows the brief's paragraph 4 and HE 2012-2022.
- **uncertain, Coxe item (old).** Old: Coxe asks whether the words on one repentance can be genuine, "since they sound like the strictness the book opposes", and part of the sentence before them is in one manuscript. New: the words "after that great and holy calling..." occur only in the Palatine Latin copy, and the rule of one repentance stands without them in Commandment 4, chapter 1 (HE 1929-1934). Reason: Coxe's doubt is an editor's opinion (Part 1, a modern work is never a witness); the textual fact is kept.

## 3. The standard

- **datesNote.** Old: "Writing between about 100 and 160". New: no source gives the year; the old list says he wrote very recently in its writer's own times, in Rome, while his brother Pius sat as bishop, and gives no year; proposed years are modern reconstructions and not given. Reason: 100 to 160 rests on modern reconstruction (Outline Do not say: "Not 'written in 140' or 'about 150' as fact"; Part 1 date rule).
- **knownFor.** Old: "...and allowed one repentance after baptism." New: "...and allowed a baptized Christian who sinned one more chance to repent." Reason: Part 1 (Explain it): "repentance" named without its sense. The entry teaser follows (see Entry fields).
- **uncertain, Pius and date item (old).** Old: the Muratorian Canon "puts the book in the middle of the second century"; McGiffert says most scholars accepted this; Zahn dated it 97 to 100. New: the item states only what the old list and Eusebius and Jerome say, and that no source gives a year and modern scholars differ. Reason: a modern date or view is not stated as the card's content (Brief Kit Part 1; card checker line "No modern opinion, date or identification is stated as content anywhere on the card"). The McGiffert and Zahn dates are not given; the work is listed under modernWorks below.
- **uncertain, Origen item (old).** Old: "...goes back to Origen. McGiffert calls it 'a mere guess.'" New: the Romans identification is given as the report of Eusebius and Jerome that goes back to Origen; McGiffert's judgment is removed (a modern opinion).
- **quotationOriginals.secondReading.** Removed on the three of six words or more (When you were rich...; Sir, I have heard...; So it ought indeed to be read...): release sets it from the blind renderings. The three under six words (with difficulty will he live; the Scripture declared; the Shepherd of adulterers) now carry "checked at card". Old: all six "same".
- **Kept as they were:** otherNames, placeNote, role, keyWorks, sources, briefReferences, the first uncertain item, the Rhoda item, the Tertullian "only one which favours adulterers" line (verbatim from `anf04_...xml` 8141).

## Entry fields (for release to apply once the final check passes)

- **dates:** "c. 100-160" becomes "Second century". Reason: the same date rule as datesNote; the Outline says to give "the second century", no year. `start`, `end` and `activeYear` only place the entry on the map and stay.
- **teaser:** "A Christian of Rome whose book of visions, the Shepherd, was read for centuries and allowed one repentance after baptism." becomes "A Christian of Rome whose book of visions, the Shepherd, was read for centuries and allowed a baptized Christian who sinned one more chance to repent." Reason: Part 1 (Explain it); it says no more than the new knownFor and the brief.
- **why, relationsSummary:** not in the entry given (`Entry.existing.json`), so nothing to change; check them against Part 1 when they are written.
- **modernWorks (add; none held now).** All four are in the Library under `cic/texts/`; the notes say what each covers.
  1. F. Crombie (translator), A. Cleveland Coxe (American editor), "The Pastor of Hermas", Ante-Nicene Fathers vol. 2: "An English translation with an introductory notice and notes on the variant readings of the Greek, Latin and Ethiopic copies."
  2. A. C. McGiffert (translator), "Eusebius: Church History, Life of Constantine", Nicene and Post-Nicene Fathers, second series, vol. 1: "An English translation whose notes on Church History 3.3 and 3.25 cover how early writers used the Shepherd and what is known of its text, date and author."
  3. Louis Duchesne, "Histoire ancienne de l'Église, tome 1", 3rd edition, 1907: "A French history of the early church; its chapter on Hermas covers how the Shepherd was put together, its teaching on repentance and its copying in a Bible manuscript."
  4. Louis Duchesne, "Le Liber Pontificalis", 1886: "A Latin edition of the Liberian Catalogue of Rome's bishops and of the Liber Pontificalis, with a French introduction and commentary."
  Year and publisher are given for 3 and 4 only, where the file names state them; no work now listed under the card's `sources` is a modern work, so none moves.

## Not found (left out or left in place)

- **Origen "used it as inspired" (legacy.remembered, kept):** held only in an editor's note (`npnf201_...xml` 14759-14761); Origen's own words held show him quoting it for its teaching (`anf04_...xml` 23580-23584) and calling it "despised by some" (32405-32408), not calling it inspired. Origen's commentary on Romans is not held.
- **"Jerome of Strido" (kept):** Jerome's Lives chapter 10 does not name Strido; the name stands in `npnf203_...xml` at line 41787 only. Not contradicted.
- **Outline beat "In Carthage some Christians sat down after prayer because Hermas did":** Tertullian's lines say only "the custom which some have of sitting when prayer is ended" (`anf03_tertullian.xml` 58560-58573) and do not name Carthage or give the cause; the timeline gives only what he says.
- **Vision 4 (the beast), the seven women, Similitudes 8 and 9, Maximus and Eldad and Modat:** named only in the Outline's Leave out; no held excerpt carries their text, so no timeline line is written.
- **Grapte and Clement, who they were:** the book's lines name them only (HE 1010-1026); the Clement-of-Rome reading is a modern note, not written.
- **A birth year, death year or burial for Hermas, and Pius's years from an old source:** none held.
- **Liber Pontificalis story of the angel and Easter:** late legend (Outline Leave out), not written.

## Timeline check applied

1. Vision 1, third line ("Says the sight of her beauty..."): `when` changed from "Some time after" to "Date unknown".
2. Commandment 1 reference: lines now "1746-1747, 1764-1765".
3. Muratorian line note: added the manuscript-date reference and the Eusebius and Jerome link to the Hermas of Romans, with references.
4. Liberian Catalogue line note: now begins "The catalogue is a much later source, drawn up in the fourth century."
5. Muratorian verdict line ("The list says that for this reason..."): `when` changed from "In Pius's time as bishop" to "Date unknown".
6. Moved the Athanasius (On the Incarnation) line into "Disputed, then set aside", directly before the "367" line; moved the Tertullian (On Prayer) line to directly after the Clement "On First and Second Repentance" line.
7. legacy.remembered first item now reads "Irenaeus of Lyon quoted it as Scripture. Clement of Alexandria used it as inspired, and Origen quoted it for its teaching."
8. Added two entries to `sources.about`: Tertullian, On Prayer, chapter 16 (`anf03_tertullian.xml`), and the Liberian Catalogue, ed. Duchesne 1886.

Not applied: none.

## Final check applied

1. Finding A: `uncertain[2]` now ends "Eusebius and Jerome say he was the Hermas whom Paul greets in Romans." (the clause "a report that goes back to Origen" removed).
2. Finding B: new `uncertain` item "How the text came down. ..." inserted directly after the Rhoda item, word for word.
3. Entry fields: the Final Check's `modernWorks` list is the same, word for word, as the modernWorks item already under Entry fields above; nothing further added.

## Not applied

None. Both old texts were found. Optional notes were not applied.
