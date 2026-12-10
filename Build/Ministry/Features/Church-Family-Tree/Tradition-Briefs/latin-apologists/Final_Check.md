# Final check: The Latin Apologists (card)

Run by a fresh Opus hand under `Engine/steps/card-check.md`. Read: the step page, `Bar.md`, `standard/` (five pages), `steps/card.md`, `tools/validate-census.mjs` (read, not run), the three parts, the brief, `Source-Check.md`, `latin-apologists.card.json`, `Card_Edits.md`, `Card-Handover.md`, `Plan.md`, `Research.md` (Dates, Quotes, Do not say, Not for the brief), the `latin-apologists` entry in `cic-website/data/world-census.json`, and every cited source range of all 131 timeline lines.

Paths below: the card is `latin-apologists.card.json`. Timeline places are given as `timeline[period].lines[n]`, counted from 0.

```
verdict: FIX
fix_items: 6 of 8 (items 1, 2, 3, 5, 6, 8; item 7 passes once item 5's fix is made)
changes: 17 (4 of them for Mark)
```

## Parts and brief

The three part files, joined by one blank line, are byte-identical to `latin-apologists.brief.txt` (checked with `diff`). Paragraphs: 8 + 10 + 8 = 26, matching E9's `briefParts`. Titles match `latin-apologists.titles.txt`. No non-ASCII characters, dashes or curly quotes in any part.

## Item 1. Each edit and field held; the card's own text meets bar 1 to 9: FIX

**1a. Bar 9 (Do not say: no span after Tertullian with Rome inside it).** The short description puts Rome inside "from around 200 into the persecution". Research.md, Do not say, last row but one: "name Rome without a time" (R40, R99, R113).

- File: `latin-apologists.card.json`, `shortDescription`
- Old: `defended their faith in Latin at Carthage, Rome, Sicca and Nicomedia, from around 200 into the persecution that began in 303.`
- New: `defended their faith in Latin: at Carthage from around 200, at Rome and at Sicca, and at Nicomedia in the persecution that began in 303.`
- Source: Jerome, Lives 53, `npnf203_theodoret-jerome-gennadius-rufinus.xml` 40494-40499 (Severus and Caracalla); On the Deaths of the Persecutors 12, `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10152-10161 (Nicomedia, 303).

**1b. Bar 9 (Do not say: "Lactantius wrote On the Deaths of the Persecutors" told plainly).** A `briefSources` item gives the author Lactantius to a title that includes On the Deaths. The title is unchanged from the old card, which E2 lists as kept.

- File: `latin-apologists.card.json`, `briefSources[9]`
- Old: `"title": "The Divine Institutes and On the Deaths of the Persecutors, in English",` then `"author": "Lactantius",`
- New: `"title": "Lactantius's Divine Institutes, and On the Deaths of the Persecutors, a book that names no author, in English",` with the `author` key removed (the validator allows it to be absent).
- Source: `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 9960-9975: the book's heading and address ("Addressed to Donatus") name no author. Research R110, R111.

**1c. Bar 1 and 22 (not held).** The Gelasian list note says "Not to be received is not a condemnation." The held list says otherwise. Its closing sentence, "Hæc & omnia his similia ... non solum repudiata, verum etiam ab omni Romana catholica & apostolica ecclesia eliminata, atque cum suis auctoribus auctorumque sequacibus sub anathematis indissolubili vinculo in æternum confitemur esse damnata", follows directly on the list of apocrypha that names Tertullian, Lactantius, Commodian and Arnobius. **For Mark**, because it overturns the Research.md Do not say row on R129, which gives "not to be received is not condemnation" as the right wording.

- File: `latin-apologists.card.json`, `timeline[10].lines[7].note`
- Old: `Not to be received is not a condemnation. Who made the list, and when, is disputed:`
- New: `The list ends by declaring these books, and all like them, rejected and condemned under anathema with their authors. Who made the list, and when, is disputed:` (the rest of the note stays as it is)
- Source: `mansi_sacrorum-conciliorum-collectio-tomus-8-492-536-lat_welter-facsimile1901.txt` 17328-17376 (17328 "Hzc & omnia his fimilia", 17370 "repudiata", 17371 "eliminata", 17376 "confitemur effe damnata"). The same words need changing in E9's `legacy` field (item 8).

All other fields are held. Spot findings that are not bars: `timeline[1].lines[11]` drops one item from Tertullian's list ("for protection to the imperial house", `anf03_tertullian.xml` 3527), and the brief drops it too. Nothing is misread, so this is a note only.

## Item 2. Nothing changed that Card_Edits.md does not list: FIX

The old timeline, open questions and quotations were compared with the new ones line by line. These changes are on the card but not in `Card_Edits.md`:

1. `timeline[6].lines[4].reference` (Arnobius I.13): `lines 39891-39895` became `lines 39891-39896`. The change is harmless, since 39896 holds "began to exist".
2. `timeline[10].lines[7].reference` (Gelasian list): `lines 17220-17233` became `lines 17218-17233`. Line 17218 holds "Hiftoria Eufebii Pamphili", which supports the listed "beside Eusebius's History".
3. `timeline[6]` (Arnobius period): `when` changed from `In Diocletian's reign` to `In Diocletian's reign, by Jerome's Lives; in Constantine's twenty-first year, by Jerome's Chronicle`, and a `witness` was added: `Arnobius in his own books; the story of his life rests on Jerome`.
4. `quotationOriginals[0].englishPrinted` (Arnobius): the final full stop after "stock" was dropped.
5. E5 describes the old Lactantius line on the earlier defenders as "split". The old line is kept word for word, and the Cyprian line is wholly new.

- File: `Card_Edits.md`, E5, end of "Changed old lines:"
- New text to add: `- References moved: Arnobius I.13 now ends at line 39896, not 39895; the Gelasian list now starts at line 17218, the line that names Eusebius's History. - The Arnobius period's date now gives both of Jerome's books, and the period names its witness. - The old line on Minucius and Tertullian is kept word for word; the Cyprian line (R101) is new, not split from it.` Under E4, add: `The Arnobius printed English drops its final full stop.`
- The changes made from this check also go in `Card_Edits.md` when they are applied.

## Item 3. Each item the plan sent to the card is on it: FIX

Each row in Plan.md's "To the card" list was checked against the card. All are present except two:

**3a. R75 (Commodian, Song of Defense, the careless rich).** The plan sends it to the card ("Commodian's other rebukes (R67, R69-R72, R75, R145, R146)"). The handover's sent list leaves it out and gives it only a Told elsewhere home (a person entry for Commodian, waiting list), and E5 leaves it out too. Mark's ruling on which handover row governs (below) should cover R75 as well.

- File: `latin-apologists.card.json`, `timeline[9].lines`, insert after `lines[4]` (the Christian woman and her wealth)
- New: `{"when": "date unknown", "text": "In his Song of Defense he says he does not blame the riches the Most High gives; the one to blame is the man who lifts himself up on them, and such a man should share his goodness with all.", "reference": "Commodian, Song of Defense, cic/texts/commodian_carmen-apologeticum-lat_dombart1887-csel-tei.txt lines 190-193", "note": "The lines are read from the Latin."}`
- And `timeline[9].witness`, old `Commodian, in his own Instructions`, new `Commodian, in his own Instructions and Song of Defense`.
- Source: Dombart lines 190-193: "Communicet immo talis bonitatem in omnes ... Nec enim uitupero diuitias datas a Summo, Sed culpandus erit, qui superextollitur illis."

**3b. R157 (Eusebius quotes Tertullian on Domitian).** Sent to the card by both the plan and the handover's "Further lines". Not on the card.

- File: `latin-apologists.card.json`, `timeline[0].lines[4]` (Domitian), add a note
- New: `"note": "Eusebius quotes this line of Tertullian's in Greek (Church History III.20, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16942-16949)."`
- Source: npnf201 16942-16949: "Tertullian also has mentioned Domitian in the following words: ... he very soon ceased, and even recalled those whom he had banished."

Not sent by the plan, so not findings: R149 and R36 are in the handover's "Further lines" but have Told elsewhere homes, and the card follows those homes (E8).

## Item 4. Renderings equal the brief's; printed wording as printed: PASS

| Quote | `modern` equals the brief | Printed original at its lines | Printed English at its lines |
|---|---|---|---|
| Arnobius I.39 | Yes (Part 1, para 5) | Reifferscheid 1132-1135, word for word | anf06 40667-40670, word for word (full stop dropped, see item 2) |
| Tertullian, Apology 39 | Yes: the brief's two spans "Look," and "how they love one another," fold to the `modern` | Oehler 26763 "Vide, inquiunt, ut invicem se diligant", which reads cleanly | anf03 3909-3912; the translator's note between "one" and "another" is set aside, as the validator's note-stripping variant does |
| Cyprian, To Demetrianus 13 | Yes (Part 2, para 10) | Hartel 541-543, word for word ("P" for "?" falls outside the span) | anf05 45970-45972, word for word |
| Minucius Felix, Octavius 31 | Yes (Part 3, para 6) | Halm 3560-3561, word for word (tags aside) | anf04 19040-19042 (the page break tag aside) |

Every quotation in the brief has exactly one entry, and each `file` and `englishFile` is among the entry's `briefSources`, as `checkQuotationOriginals` requires.

## Item 5. secondReading: FIX (the field is missing on all four; the validator fails without it)

The `modern` of each quote was compared with the source checker's own rendering in `Source-Check.md`, "Renderings of the quotes".

| Quote | Source checker | Brief | Verdict |
|---|---|---|---|
| Arnobius I.39 | "...I fawned on it as if a power were present in it. I spoke to it and begged favors from a stump that felt nothing." | "...I flattered it as if a power lived in it. I spoke to it, and begged favors from a block that felt nothing." | minor |
| Tertullian, Apology 39 | "See," they say, "how they love one another," | "Look," they say, "how they love one another," | same |
| Cyprian 13 | "...If it is a crime, why do you not kill the one who confesses it?" | "...If it is a crime, why not kill the one who confesses it?" | same |
| Minucius 31 | "So we love one another with a shared love, which pains you, because we do not know how to hate." | "So we love one another, which galls you, because we do not know how to hate." | minor |

None changes meaning, so there is no bar 8 finding. The damaged-scan rule does not apply to Tertullian: Oehler's scan is poor nearby ("enira" in the next clause), but the printed words at 26763 read cleanly, so the printed wording stays.

- File: `latin-apologists.card.json`, `quotationOriginals[0]`, after `"englishLines": "40667-40670"` add `, "secondReading": "minor"`
- `quotationOriginals[1]`, after `"englishLines": "3909-3912"` add `, "secondReading": "same"`
- `quotationOriginals[2]`, after `"englishLines": "45970-45972"` add `, "secondReading": "same"`
- `quotationOriginals[3]`, after `"englishLines": "19040-19042"` add `, "secondReading": "minor"`

## Item 6. Each timeline line and headline against its source: FIX

All 131 lines were read against their cited ranges, and all 11 period dates and headlines against their sources. Every cited line number lies inside its file. Dates hold: around 200 (Jerome, Lives 53); about 208 (Chronicle XVI of Severus, with XII at year of Abraham 2220, Fotheringham 43460-43483, so XVI is 2224, which is 208); after the fire of 64 (Research Dates table, Widely Accepted); 12 March, about 295 ("Tusco et Anulino consulibus IV. Id. Martii", Knopf 6456); 303 (consuls, anf07 10152-10161). The findings:

**6a. Wrong section number.**
- `timeline[5].lines[0].reference`: old `Acts of Maximilian 1, cic/texts/`, new `Acts of Maximilian 1-2, cic/texts/`. Source: Knopf 6460, "2. Dion proconsul dixit ... mihi non licet militare".
- `timeline[5].lines[1].reference`: old `Acts of Maximilian 2, cic/texts/`, new `Acts of Maximilian 9, cic/texts/`. Source: Knopf 6486, "9. Dixit Dion proconsul: In sacro comitatu".

**6b. Arithmetic in a note.** Counting from 306 the way the card counts Severus from 193 gives 326, not 327. The 327 comes from the Chronicle's own year.
- `timeline[6].lines[1].note`: old `About 327: counted from the start of Constantine's reign in 306; the Chronicle's own count of years gives the same.`, new `About 327: the Chronicle sets Constantine's twenty-first year in the year of Abraham 2343, which is 327.`
- Source: Fotheringham 45050 ("TTCCCXL XVIII", that is 2340 at year 18), 45066 ("XXI", year 21, so 2343); Monceaux 21718 ("Chron. ad. ann. 2343").

**6c. Softened, and text past its range (bar 2).** The line drops "treacherous" and makes the peace a coming good. Its last words, "without slaughter", stand on line 21009, outside the range.
- `timeline[9].lines[8].text`: old `He says a time of peace is coming for the church, yet ruin weighs on those who have split into factions: persecution is everywhere, but the wounds do not show, and so they are destroyed without slaughter.`, new `He says the appointed time has come for his people and there is peace in the world, yet the world's lures weigh them down; to those who split the people into factions he says a treacherous peace is coming: persecution is rife, the wounds do not show, and so they are destroyed without slaughter.`
- `timeline[9].lines[8].reference`: old `lines 21002-21008`, new `lines 21002-21009`.
- Source: anf04 21002-21009: "The arranged time comes to our people; there is peace in the world; and, at the same time, ruin is weighing us down from the enticement of the world ... whom ye have rent into schism ... A treacherous peace is coming to you; persecution is rife; the wounds do not appear; and thus, without slaughter, ye are destroyed."

**6d. The acrostic runs upward.** The initials spell the name read from the last line up (5310 "Curiositas", 5309 "Omnia", 5308 "Merces", 5307 "Memoria" ...). The cited English holds the claim only in the editor's note.
- `timeline[9].lines[11].text`: old `its first letters give the name.`, new `its first letters, read from the last line up, give the name.`
- `timeline[9].lines[11].reference`: append `; Latin, cic/texts/commodian_instructiones-lat_dombart1887-csel-tei.txt lines 5233-5310`.

**6e. Headline narrower than the work.** The Instructions address pagans and Jews before the church (anf04 19647-20433: against the gods, then XXIV-XLI to Jews and Judaizers; Research S6).
- `timeline[9].headline`: old `Commodian, a convert, writes acrostic poems to his own church`, new `Commodian, a convert, writes acrostic poems to pagans, Jews and his own church`.

**6f.** The Gelasian note: see 1c (for Mark).

Notes, not findings: `timeline[0].lines[0]` says "until" where the print has "as lately as" (anf03 2078). That is fair, since the next words tell how Tiberius ended it. The periods for Minucius and Commodian are "Date unknown" and sit where E5 explains.

## Item 7. Census rules of steps/card.md: FIX (one spelling); otherwise PASS once item 5 is done

- Keys: entry keys `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` are all in `ENTRY_LAYOUT_KEYS`. Period keys and line keys are all allowed, and every `confidence` is on the five-level scale. No `modernWorks` or `connections` key on the card. Every `briefSources` file exists under `cic/texts/`.
- Validator: as written it fails only on `secondReading` (item 5). After 1b, the anf07 item still carries its file, so the quotations' files stay cited.
- Short description names the tree's own name: yes. Quotation marks: none in card text. No audit file, review or ruling named. No dashes, curly quotes or other non-ASCII characters.
- American spelling:
  - File: `latin-apologists.card.json`, `timeline[9].lines[7].text`, old `twenty-four per cent`, new `twenty-four percent`. (`worshippers` at `timeline[8].lines[3]` and `[8].lines[10]` is an accepted American variant, so it is a note only.)
- Timeline: every line has its reference, and each period has a date and a one-line headline. A witness is named once where one witness carries a period.
- Story tier: the entry is a tradition, and the card adds no story. The entry's existing documented story is flagged under item 8.

## Item 8. Entry fields under E9: FIX

- `longDescription`, `briefParts`, `why`, `teaser`, Tertullian, Minucius and Lactantius `voices`, `sourcing`: held. `relationsSummary`: held. Its "so one writer in Latin knew the work of one who wrote in Greek" rests on Tertullian naming Justin's written refutations (anf03 43158-43163), so it is a note only.
- `voices`, Arnobius. E9's "adding 'by Jerome's Chronicle' before the bishop" gives no exact words.
  - Old: `Arnobius of Sicca - a teacher of rhetoric who wrote seven books against the gods, by one account to convince his bishop that he meant it`
  - New: `Arnobius of Sicca - a teacher of rhetoric who wrote seven books against the gods, by the account of Jerome's Chronicle to convince his bishop that he meant it`
  - Source: Fotheringham 45066-45076.
- `voices`, Commodianus (bar 3 and bar 7). The new wording ties Gennadius's "barely tolerable" to the Instructions. Gennadius names a work Against the Pagans (npnf203 42424-42437). Taking that to be the Instructions is an identification no old source makes.
  - E9 new: `Commodianus - who wrote instructions in acrostic verse, in language Gennadius calls barely tolerable, and whose home and date are not known`
  - Replace with: `Commodianus - who wrote instructions in acrostic verse, and whose home and date are not known`
- `legacy`, the added Gelasius words (see 1c, **for Mark**):
  - E9 new: `which was not a condemnation; who made it, and when, is disputed`
  - Replace with: `which ends by declaring such books condemned with their authors; who made it, and when, is disputed`
  - Source: Mansi 17328-17376.
- `dates`, `start`, `end`, `people` years (**for Mark**; moving these moves the entry on the map). Research.md, Not for the brief, marks "any date for the Octavius, for Commodian" and "the map's dating of Arnobius to 295-310" as modern. 197 is the conventional modern year of the Apology, which no old source gives. My recommendation:
  - `start`: 200 (Jerome's reigns, said "around 200"; Severus 193-211 is Widely Accepted).
  - `end`: 317. Jerome's Chronicle sets Lactantius's tutoring of Crispus at Crispus's naming as Caesar (Research, Dates, R155), and that naming in 317 is Widely Accepted. If Mark prefers to end on the defenders' own writing, use 311 instead, the close of the persecution the Divine Institutes speaks of as present. Arnobius's 327 rests on the Chronicle alone (Contested).
  - `dates`: keep `c. 200 to early 4th c.`
  - `people` years: Arnobius 300 (Diocletian's reign, 284-305, by Jerome's Lives; told roughly). Minucius and Commodian: no year is held. Since the validator demands a whole year in date order, keep them as sort positions only: Minucius at Tertullian's year (Jerome lists him after Tertullian, Letter 70), and Commodian after Lactantius (Gennadius says he followed Lactantius). Commodian's 250 would then move after `lactantius`.
- `people`, Cyprian (**for Mark**). `cyprian-of-carthage` is a person entry told within `latin-pastoral-congregational-christianity`. The validator rejects a `{"person"}` item whose `toldWithin` is another movement ("is told within ..., not here"), and a named voice would duplicate his entry. My recommendation: leave the people list as it is, and link the entries with a census edge, `latin-apologists` to `cyprian-of-carthage`, "in contact with". The evidence is that Lactantius names and judges Cyprian among the earlier defenders (anf07 4472-4474, 4571-4573), and Cyprian's To Demetrianus is Part 2's source.
- `documentedStories` (flag; the claims E7 lists as not found are still on the entry). "The Morning the Church at Nicomedia Came Down" still says Lactantius "wrote the Divine Institutes over the following years to make the Christian case to exactly the educated class that had watched the church come down", "It is a partisan book", and tells On the Deaths of the Persecutors as Lactantius's own (Do not say, R110, R111). It also carries curly quotes, an en dash ("23–24 February 303"), em dashes, and a modern work in its `modernWorks`. E9 leaves it unrewritten. Because it shows on the card, it needs its own rewrite before this entry closes.

## For Mark

1. **The Gelasian list (1c, item 8 `legacy`).** The held list ends by condemning the listed books under anathema with their authors (Mansi 17328-17376), against the Research Do not say row "not to be received is not condemnation". My recommended words are in 1c and item 8.
2. **Map years.** Recommended: start 200, end 317 (or 311). Arnobius 300. Minucius and Commodian are sort positions only, with no year held. Details in item 8.
3. **Cyprian.** A people-list item fails the validator, since his entry is told within latin-pastoral-congregational-christianity. Recommended instead: a census edge "in contact with", on Lactantius's judgment of him and Part 2's use of To Demetrianus.
4. **Which handover row governs R69, R70, R122, R145, R159, R163 (and R75, item 3a).** Recommended: both rows stand, each for its own job. The plan's "To the card" governs the timeline line, a one-line entry on the map. The Told elsewhere row governs where the piece is told in full and what Connections links to. The handover should mark each such row "on the card's timeline; told in full at <home>", as E8 already does in its table.
5. The documented Nicomedia story still holds E7's not-found claims (item 8).

## British spellings in the brief (note)

- Part 1, para 6: `twenty-four per cent` (American: `percent`). The ANF print has "per cent", but this is the narrator's English.
- Part 1, para 5: `worshipped idols`; Part 3, para 4: `worshipped a donkey's head`. Accepted in American use (`worshiped` is the commoner form).
- Part 3, para 7: `flowers round their necks` (American speech prefers `around`).
- `theater` (Part 3, para 7) is American. No `theatre`, `travelled`, `honour`, `favour`, `centre` or `defence` in the brief.
