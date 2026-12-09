# Final check: The Second-Century Greek Apologists

**FIX: 21 changes, plus the four `secondReading` verdicts below. One question goes to Mark: the entry's `start` and Quadratus's `people` year.**

Fresh Opus hand. I read `steps/card-check.md`, `Bar.md`, the pages in `standard/`, `steps/card.md`, the brief, `Plan.md`, `Card-Handover.md`, `Source-Check.md`, `Research.md` (the rows the card cites, the Dates table), `greek-apologists-second-century.card.json`, `Card_Edits.md` and the entry's census card (`movements[1]`). I compared the old and new card field by field, and opened the sources at the lines cited for every quote and for the timeline lines I tested: Aristides (anf09 19051-19675), the First Apology (13992-16620 at each cited range), the Second Apology 1, 2, 10, 13, 15 and the Rauschen Greek, the Dialogue 1, 10, 11, 16, 17, 47, 82, 110, 117, 142, the Martyrdom 1-5 in full, Tatian 29, 32, 33, 42, Athenagoras 3, 10, 11, 32, 33, 35 with Otto, Theophilus I.2, I.14, II.1, III.1, III.4, III.15, To Autolycus 8071-8083 and 10560-10598, Diognetus 1, 2, 5, 6, 7, 10, the Melito pieces in anf08 (70192-71217), Eusebius IV.8, IV.13, IV.18, IV.26, V.17, Jerome's Lives 19, 20, 24, 39, the Chronicle (42515-42560, 42745-42760, 43030-43062), Origen on Celsus, Clement, Irenaeus and Methodius.

What passes. Each quote's rendering equals the brief's word for word. Each printed wording stands at its file and lines. Otto's Greek of Melito (`apologists-fragmentary_reliquiae-corpus-apologetarum-vol9-grc-lat_otto1872.txt` 21034-21044) is damaged ("ποποτε᾽", "οομὲν", "σεροσφέρομεν"), and no other print of it is held, so its English rightly stands alone. Every item the plan's "To the card" list names is on the card: R4, R5 (L1.4 and Open questions); R10, R173, R174 (L1.11-L1.13); R147, R196 (L1.3, L11.10); R194, R195 (L1.18, L1.19); R38, R39, R138, R180, R181, R197-R199 (L1.21-L1.24, L2.24, L2.25, L11.9); R109-R112, R114-R116, R169-R171 (L4.12-L4.18, L9.1-L9.3); R156, R192 (L4.20); R48, R49 (L3.1, L3.2); R104, R105 (L7.12, L7.13); R144-R146 (L1.20, L2.2, L4.19); R118-R125, R127 (period 8; R126 goes to the teaching segment). The timeline lines I tested hold at their lines, apart from those below. The card text has no quotation marks, no dash, no audit file and no British spelling. `modernWorks` gives what Harris's edition covers. The short description says the name is the tree's own. The three part files make the brief's 24 paragraphs (10, 8 and 6). I did not run `node tools/validate-census.mjs`, which this hand's read-only commands do not allow.

## secondReading (step 5)

Each compared with the source checker's own rendering in `Source-Check.md`, "The quotes, rendered from the originals". The release adds each as `"secondReading"` to its `quotationOriginals` entry.

| Quote | Checker's rendering | Verdict |
|---|---|---|
| `quotationOriginals[0]`, Justin, First Apology 2 | "For we reckon that no one can do us any harm, unless we are shown to be workers of evil or found to be wicked. You can kill us, but you cannot harm us." | `minor` ("doers" for "workers", "hurt" for "harm", the "For" dropped; same sense) |
| `quotationOriginals[1]`, Melito's petition | "If this is done at your command, let it be well done. For a just king would never plan anything unjustly, and we gladly carry off the honor of such a death." | `minor` ("well and good", "unjust", "bear"; same sense) |
| `quotationOriginals[2]`, Athenagoras, Plea 11 | "Among us you would find ordinary people, craftsmen and old women. If they cannot show in words the good that comes from our teaching, they show in deeds the good that comes from their choice." | `minor` ("the good our teaching does", "choosing it"; same sense) |
| `quotationOriginals[3]`, Justin, Second Apology 13 | "So whatever has been said well by anyone belongs to us Christians." | `same` (word order only) |

None changes meaning. No bar 8 finding.

## Fixes

All in `greek-apologists-second-century.card.json` unless another file is named.

### 1. `quotationOriginals[3]`: the English stands alone (step 5)

Rauschen's Greek at `justin-martyr_second-apology-grc_rauschen1911.txt` 408 is damaged inside the quote: it leaves out πᾶσι, "among all", and reads τᾶν for τῶν. No other print of this Greek is held (a search of `cic/texts/` finds the line in this file alone). By step 5, the printed wording is left off and the English stands alone, as for Melito. The translators are named at `anf01_apostolic-fathers-justin-irenaeus.xml` 13848.

- Old:
```
   "printed": "Ὅσα οὖν παρὰ καλῶς εἴρηται, ἡμῶν τᾶν Χριστιανῶν ἐστι",
   "work": "Justin, Second Apology 13 (ed. G. Rauschen, 1911)",
   "file": "cic/texts/justin-martyr_second-apology-grc_rauschen1911.txt",
   "lines": "408",
   "uncertain": "Spelled as the scan reads. The scan leaves out the word pasi, among all, which the printed English keeps, and gives tan for ton.",
   "englishPrinted": "Whatever things were rightly said among all men, are the property of us Christians.",
   "englishFile": "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml",
   "englishLines": "17235-17236"
```
- New:
```
   "printed": "Whatever things were rightly said among all men, are the property of us Christians.",
   "work": "Justin, Second Apology 13 (tr. M. Dods and G. Reith, Ante-Nicene Fathers 1)",
   "file": "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml",
   "lines": "17235-17236",
   "uncertain": "Justin's Greek here is held only in a damaged scan (Rauschen's print, cic/texts/justin-martyr_second-apology-grc_rauschen1911.txt line 408, which leaves out pasi, among all), so the English stands alone."
```

### 2. `quotationOriginals[1]` `uncertain` (bar 30: not held)

The Otto file is not among the card's `briefSources`, so "the file named in the sources" names nothing.

- Old: `(Otto's print, lines 21036-21042 of the file named in the sources)`
- New: `(Otto's print, cic/texts/apologists-fragmentary_reliquiae-corpus-apologetarum-vol9-grc-lat_otto1872.txt lines 21036-21042)`

### 3. `uncertain`, "How far these writers speak for ordinary believers" (bar 22)

Lucius's own words to Urbicus are held too (R42; Second Apology 2, anf01 16825-16835; Eusebius IV.17, npnf201 24177-24181), and the brief tells them.

- Old: `The believers in the record of Justin's trial are the only ones whose own words are held, and only a few.`
- New: `Only a few words of ordinary believers are held: Lucius's question to Urbicus, as Justin reports it, and the answers of Justin's companions in the record of his trial.`

### 4. `uncertain`, "Years from the Chronicle" (bar 22)

The sentence sets "written about two centuries after the events" on the card's own counting. It is the Chronicle that was written then.

- Old: `The years on this card are counted from the start of each reign, and are the card's own counting, written about two centuries after the events.`
- New: `The years on this card are the card's own counting from the start of each reign. The Chronicle was written about two centuries after the events.`

### 5. `uncertain`, "What the card does not hold" (bar 30; bar 3)

`Card_Edits.md` E7 lists "recovered in the twentieth century" as not found, with the homily not held, and says it stays out of the card.

- Old: `Melito's homily On the Passover, recovered in the twentieth century, is not in the Library.`
- New: `Melito's homily On the Passover is not in the Library.`

### 6. Timeline, period 1, the line "Eusebius's Chronicle, in Jerome's Latin, says that Quadratus, a disciple of the apostles ..." (line 160 of the file): `when` (bar 4; bar 3)

The research rates R144 "in the Chronicle's ninth and tenth years of his reign", and the old card said the same. In the scan the Quadratus entry begins on the line after the year number ix (42528-42531) and runs past the number x (42534), which stands where the Serenus entry begins; R197 sets Serenus in the tenth year. A single tenth year is the card hand's own reading of the layout. The card's own Open questions still say "ninth to tenth years".

- Old (the first of the two lines that read so, the one followed by the Quadratus text): `"when": "about 126, in the tenth year of Hadrian",`
- New: `"when": "about 125 to 126, in the ninth and tenth years of Hadrian",`

### 7. The same line: `reference`

- Old: `the year is a conversion, worked out from the Chronicle's own date, the tenth year of Hadrian, counting his reign from 117`
- New: `the year is a conversion, worked out from the Chronicle's own date, the ninth and tenth years of Hadrian, counting his reign from 117`

### 8. Timeline, period 2, the letter to the Common Assembly of Asia: `reference` (bar 30)

The note says the copy Eusebius gives opens with Marcus Aurelius's name. That opening is at npnf201 22689 ("Emperor Cæsar Marcus Aurelius Antoninus Augustus"), outside the cited lines.

- Old: `Church History IV.13, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 22795-22812`
- New: `Church History IV.13, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 22689-22812`

### 9. Timeline, period 4, the Urbicus line: `note` (bar 6)

The period's head is "Under Marcus Aurelius", by Eusebius's word on the Second Apology (L4.1 note). In the case itself, Lucius tells Urbicus his judgment "does not become the Emperor Pius, nor the philosopher, the son of Cæsar" (anf01 16832; npnf201 24182), so the witnesses differ on the reign, and the line should say so.

- Old: `"note": "The whole case is told in a story on this entry."`
- New: `"note": "The whole case is told in a story on this entry. Lucius tells Urbicus that his judgment does not become the emperor Pius, nor the philosopher, the son of Caesar (lines 16830-16835)."`

### 10. Timeline, period 4, the decrees line: `reference` (bar 30)

Lines 29267-29272 are all in chapter I of the Martyrdom (chapter II begins at anf01 29297).

- Old: `"reference": "The Martyrdom of Justin 1-2, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29267-29272"`
- New: `"reference": "The Martyrdom of Justin 1, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29267-29272"`

### 11. Timeline, period 4, "Justin, who says he is living at Rome for the second time ...": `reference` (bar 30; a change `Card_Edits.md` does not list)

Lines 29307-29311 are in chapter II (29297-29317). The old card had "2"; the new card's "3" is unlisted and wrong.

- Old: `"reference": "The Martyrdom of Justin 3, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29307-29311",`
- New: `"reference": "The Martyrdom of Justin 2, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29307-29311",`

### 12. Timeline, period 4, the companions' answer: `reference` (bar 30)

Lines 29385-29387 are in chapter IV (29357-29390); chapter V begins at 29391.

- Old: `"reference": "The Martyrdom of Justin 5, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29385-29387"`
- New: `"reference": "The Martyrdom of Justin 4, cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml lines 29385-29387"`

### 13. Timeline, period 11: R131 left off (bar 30: an item sent to the card left off)

The handover sends "Quadratus's one passage; Aristo's dispute; Celsus on it" (R2, R131, R132, R185) to the card, and the plan sends every other row there. R132 and R185 are on the line about Celsus; R131 is not, and `Card_Edits.md` does not say why. Insert this line right after the line that ends `"note": "Celsus's place and year are not given. Origen answers him in the third century."` (after its closing `},`):

```
    {
     "when": "date unknown",
     "text": "Jerome says that in the Dispute between Jason and Papiscus, written in Greek, he found it written that the one who is hanged is cursed by God.",
     "reference": "Jerome, Commentary on Galatians, on chapter 3, as given among the fragments of Aristo, cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml lines 70073-70075"
    },
```

### 14. `Card_Edits.md`, E5: an unlisted change (bar 30)

Period 1's headline changed from "Quadratus and Aristides give the emperor Hadrian defenses of the faith" to "Quadratus and Aristides write defenses, and Hadrian writes about the Christians of Asia". The new headline holds (R138, R199), but the change is not listed.

- Old (in `Card_Edits.md`, E5, Changed old lines, the first item): `  - Aristides to Hadrian: now "Eusebius says"`
- New:
```
  - Period 1 headline: "Quadratus and Aristides give the emperor Hadrian defenses of the faith" becomes "Quadratus and Aristides write defenses, and Hadrian writes about the Christians of Asia", since the period now holds Hadrian's letter (R138, R199).
  - Aristides to Hadrian: now "Eusebius says"
```

## Entry fields (step 8)

Each field under E9 in `Card_Edits.md`, tested against the sources. The release applies those that pass, with the words below where a FIX changes them.

- `longDescription`, `briefParts`: pass. The titles are those of `greek-apologists-second-century.titles.txt`; 10, 8 and 6 paragraphs.
- `why`: passes as E9 words it (R20, R21, R77, R103, R137; Chronicle "dedere" and the headings for "addressed").
- `teaser`: passes (R75, R78 "almost all", R137).
- `voices`: the five changes pass as E9 words them (R17, R105, R137; Eusebius copies Quadratus and Melito).
- `legacy`: passes as E9 words it (R152, R103).
- `dates` "c. 125 to c. 180": passes. The Chronicle's ninth and tenth years of Hadrian count to about 125 to 126 (R144), and Theophilus's count runs to after about 180 (R104).
- `region` "Athens, Rome, Sardis, Antioch": passes. Antioch rests on Eusebius's word, which the research rates Documented as what Eusebius says (R105).

### 15. `sourcing` (bar 22: not held)

E9's change passes ("Theophilus of Antioch to Autolycus" becomes "Theophilus to Autolycus"). But "all survive whole" is false of two of the works. The Library's own edition marks a gap in the Letter to Diognetus ("A considerable gap here occurs in the mss.", anf01 2848) and a place in the Dialogue where "Something is here wanting" (anf01 21777).

- Old (census): `Justin Martyr's two Apologies and the Dialogue, Athenagoras' Plea, Theophilus of Antioch to Autolycus, Tatian's Address and the Epistle to Diognetus all survive whole;`
- New: `Justin Martyr's two Apologies and the Dialogue, Athenagoras' Plea, Theophilus to Autolycus, Tatian's Address and the Epistle to Diognetus all survive, the Dialogue and the Epistle with gaps in their manuscripts;`

### 16. `relationsSummary` (bar 20; bar 22)

E9's second change passes ("an educated public that despised it" becomes "neighbors who hated the name"). Its first, set into the sentence "Justin Martyr taught at Rome, Theophilus was bishop of Antioch and Melito bishop of Sardis", leaves "Theophilus" with no verb, so a listener can hear that Justin taught Theophilus.

- Old (census): `Theophilus was bishop of Antioch`
- New: `Theophilus was, by Eusebius's word, bishop of Antioch`

### 17-21. `documentedStories` (E9: "not read for this pass")

Step 8 tests each field under Entry fields, so I read both stories against the Martyrdom (anf01 29261-29410) and the Second Apology 1-2 (anf01 16733-16843).

**17. `documentedStories[0]` (Justin's trial) `when`** (bar 3; bar 4). "c. 165" rests on Rusticus's term of office, which only a modern work gives; the caveat says so. Eusebius sets the death in Marcus's reign (card L4.10 note).

- Old: `"when": "c. 165",`
- New: `"when": "under Marcus Aurelius, by Eusebius’s word",`

**18. `documentedStories[0]` `text`** (bar 3; census rule: quotation marks only around a source's own words). Five changes, each old text exact:

- Old: `The record of Justin’s trial is short, and its shape is that of a Roman court transcript.`
- New: `The record of Justin’s trial is short, and is set down as the prefect’s questions and the answers given.`
- Old: `The urban prefect Rusticus — a Stoic, and one of Marcus Aurelius’ teachers — asked`
- New: `The urban prefect Rusticus asked`
- Old: `‘the true doctrines of the Christians’`
- New: `‘the true doctrines, those namely of the Christians’`
- Old: `‘above the baths of one Martinus’`
- New: `‘above one Martinus, at the Timiotinian Bath’`
- Old: `‘in accordance with the laws’`
- New: `‘according to the laws’`

No held source makes Rusticus a Stoic or Marcus's teacher; the "court transcript" is a modern judgment. The three quoted spans are not the record's words (anf01 29276-29277, 29308-29309, 29402-29403).

**19. `documentedStories[0]` `caveat`** (bar 3: modern judgments).

- Old: `"caveat": "The Acts survive in three recensions; the shortest is usually judged closest to a court record, though it has been shaped for reading in church. The year is inferred from Rusticus’ term of office.",`
- New: `"caveat": "The record names no writer and no year. Eusebius sets Justin’s death in the reign of Marcus Aurelius and puts it down to a plot by Crescens, which the record does not name.",`

**20. `documentedStories[1]` (the woman and Ptolemaeus) `when`** (bar 3; bar 4). "c. 150–160" rests on a modern dating of Urbicus. Lucius's words to Urbicus give the reign (anf01 16832).

- Old: `"when": "c. 150–160",`
- New: `"when": "under Antoninus Pius, by Lucius’s words to Urbicus",`

**21. `documentedStories[1]` `text`** (bar 22; bar 7). Two changes. The case happened at Rome ("Romans, the things which have recently happened in your city", anf01 16733-16739); Justin came from Flavia Neapolis (R18). And the woman did not divorce against her friends' advice: she stayed on their advice, and sent the divorce only after her husband went to Alexandria and was reported worse than ever (anf01 16775-16795).

- Old: `Justin opens his Second Apology with a case from his own city`
- New: `Justin opens his Second Apology with a case at Rome`
- Old: `she decided she could no longer live with him and — against her friends’ advice to wait — sent him a formal notice of divorce.`
- New: `she wished to leave him, but stayed on her friends’ advice. When he went to Alexandria and was reported to be behaving worse than ever, she sent him a formal notice of divorce.`

## For Mark

1. **`start` 124, and `people` Quadratus `year` 124** (step 8: a year that moves the entry on the map). No held source gives 124. The Chronicle sets the books of Quadratus and Aristides in Hadrian's ninth and tenth years, counted from 117 as about 125 to 126 (R144; FIX 6). If you agree: `"start": 125`, and Quadratus's `"year": 125`, the year Aristides already has. `end` 200 is not flagged in `Card_Edits.md`, and I give no words on it.
2. **The Thundering Legion's home**, still waiting on your ruling (`Card_Edits.md` E8).

## Notes (never blocking)

1. Timeline, period 7, "After about 180": Theophilus's count to the death of Aurelius Verus dates Book III only (III.28). Books I and II carry no date of their own. The period date was on the old card and no source contradicts it.
2. Timeline, period 1, the line "Eusebius says that Hadrian received a letter ... from Serennius Granianus": Eusebius gives this as what Justin relates (npnf201 21916, "relates that Adrian"). "Eusebius, following Justin, says" would show it.
3. `shortDescription`: "defending their faith to emperors, and one to a pagan friend" leaves out Justin's Dialogue with Trypho and the Letter to Diognetus. It stands as the old card had it.
