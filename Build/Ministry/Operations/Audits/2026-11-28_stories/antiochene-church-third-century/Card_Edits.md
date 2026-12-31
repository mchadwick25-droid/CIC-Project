# Card edits: The Church of Antioch in the Third Century

Kind: tradition. The census entry has no `card` object, and a tradition keeps its card layout on the entry (`shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`; `tools/validate-census.mjs`, `ENTRY_LAYOUT_KEYS`). So `antiochene-church-third-century.card.json` holds those five keys and the card's `legacy`; release lays them onto the entry. The entry's existing fields were the starting card: each was kept unless listed below. Checked on a scratch copy of the census with the new brief as `longDescription`: 0 errors, once `secondReading` is filled in for the six-word-or-longer quotations (the card leaves it out for release to set).

File short names: EE = `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` (McGiffert); EG = `cic/texts/eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt` (Schwartz); M = `cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml` (Salmond); JR = `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; AS = `cic/texts/npnf204_athanasius-select-works-letters.xml`; HS = `cic/texts/npnf209_hilary-poitiers-john-damascus.xml`; HF = `cic/texts/hefele_history-of-the-councils-v1-to-nicaea_clark1872.txt`.

## 1. New (what the brief and the layout bring)

| Field | New words | Evidence |
|---|---|---|
| `shortDescription` | "In the 260s the Christians of Antioch, in Roman Syria, saw their bishop, Paul of Samosata, charged with false teaching. Bishops from many cities met there again and again, put him out, and wrote to every church to say why." | The brief's essence (paragraph 2, first two sentences and the end of the second) and its date: "In the 260s". |
| `briefSources` | Eusebius, Church History Book 7 in English (EE); in Greek with Rufinus's Latin (EG); the Epistle of Malchion in the name of the synod, in English (M). | The brief rests on the synod's letter and Eusebius (Outline, Who tells it). M is the second English of the letter used for the renderings (Outline, Q1 to Q3). Every `quotationOriginals` file is among them. |
| `timeline` | 7 periods, 39 lines, each with its file and lines. | See the table in section 4. |
| `uncertain` | 10 items. | See section 5. |
| `legacy` | New text, see section 2. | I1 to I4 (Source Sheet, Impact). |
| `quotationOriginals` | 6 entries, one for each quoted span of the brief. | See section 6. |
| entry `modernWorks` | 7 works, each with one line on what it covers. | Section 3. |

## 2. The standard (Part 1; the Stage Two Kit) and clearly wrong

Each change gives the old words, the new words and the evidence.

1. **`legacy` (entry string, replaced whole).**
   - Old: "Three things went out of this council into the fourth century. The word homoousios - one substance - seems to have been rejected here as something Paul of Samosata had misused. A generation after Nicaea adopted it in 325, Eastern bishops who were not Arians still cited this council when they balked at it. And Lucian's school gave the Arian party its leadership and its self-description: Arius wrote to Eusebius of Nicomedia as one Lucianist to another. Paul's own followers kept a church of their own: the council of Nicaea ruled that the "Paulianists" who came over to the Catholic Church must be rebaptized, and that their clergy found blameless be rebaptized and ordained again."
   - New: the four paragraphs of `legacy` in the card file: the quarrel over Nicaea's word (credited to Athanasius and Hilary, the two reasons set side by side); Nicaea's canon 19; Alexander's charge about Lucian, credited to him; the record kept.
   - Why, by sentence:
     - "went out of this council into the fourth century": a causal judgment the old sources do not make; out.
     - "seems to have been rejected here": Contested (Outline, I1; Athanasius says he does not have the letter, AS 58972-58974; the extracts in Eusebius do not mention the word, read EE 42003-42314). Part 1 bars a disputed claim told as settled; now told as what the bishops said, with the reasons Athanasius (AS 59053-59058) and Hilary (HS 9607-9611, 9769-9773) give, each credited.
     - "Eastern bishops who were not Arians": not found in any held line; out. The bishops are called "wary" as the Source Sheet words I1 (AS 58980-58983).
     - "Lucian's school gave the Arian party its leadership and its self-description": a modern reading, and the brief no longer tells Lucian or Arius. Out as the card's own content. Alexander's own charge, which the Outline sends to the card (I3), is kept, credited to him (JR 5752-5770).
     - The Paulianists sentence: kept in substance, now as the canon gives it (HF 27300-27320): "re-baptized", and clergy "blameless" "re-ordained". "Kept a church of their own" is not a phrase of the canon and is out; the canon does not name Paul of Samosata, so that is also an open question (section 5).
     - "homoousios - one substance": the new text glosses it as the Son "of one being with the Father" (the brief and the entry's `why` use that gloss).
2. **`why` (entry).** Two changes.
   - "including a raised throne in church and hymns sung to himself" becomes "including a raised throne in church and psalms women sang to himself". Evidence: Q1 and the brief's opening, "trained women to sing psalms to himself" (EE 42165-42168; EG 11896-11900). The letter says psalms, not hymns.
   - "and Athanasius of Alexandria had to explain why" becomes "and Athanasius of Alexandria, who said he did not have their letter, gave a reason." Evidence: AS 58972-58974 ("for I have not the Epistle in question"). "Had to explain why" took the council's rejection as settled; it is Contested (Outline, I1).
   - Every other sentence is word for word. "In the 350s" is left: the quarrel Athanasius and Hilary write on belongs to the late 350s (the councils of Ariminum and Seleucia, 359).
3. **`relationsSummary` (entry, replaced).**
   - Old: "Third-century Antioch was the seedbed of the fourth-century quarrel over the Son. Lucian's pupils led the Arian party. Three of them later taught Aetius, the first Anomoean teacher, whose opponents said he called the Son unlike the Father in substance."
   - New: "Later bishops pointed back to this church's quarrel in their own quarrel over the Son. Some said the bishops who put Paul out had turned down Nicaea's word for the Son, and Athanasius and Hilary answered them. Alexander of Alexandria, writing against Arius, said Arius's teaching rivaled Paul's, and that Lucian, a presbyter of Antioch, kept out of communion with the bishops for many years."
   - Why: "seedbed" is a modern judgment (Part 1; bar 3). "Lucian's pupils led the Arian party" and "Aetius, the first Anomoean teacher" name things the short text does not explain, and the brief no longer tells Lucian, Arius or Aetius (Part 1: nothing repeated that the brief no longer makes, nothing named without its explanation). The new text holds only what the card holds: AS 58970-58983, 59053-59058; HS 9607-9611; JR 5370, 5752-5770; EE 48018-48023 for Lucian as a presbyter of Antioch.
4. **`teaser` (entry).** Old: "A council removed the bishop of Antioch for what he taught, and could not make it stick until an emperor decided who owned the building." New: "A council removed the bishop of Antioch for what he taught, and could not make it stick until an emperor ordered the church building given to the side the bishops of Rome and Italy wrote to." Evidence: the brief's last paragraph and EE 42324-42330, EG 12116-12122. "Decided who owned the building" is not what Eusebius says; he gives the order (X7, E10).

## 3. Entry fields (for release to apply once the final check passes)

- `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`: as in the card file.
- `legacy`: replace with the card file's `legacy`.
- `why`, `relationsSummary`, `teaser`: as in section 2. (The proposed wording is also in the scratch census used for the check; the card file does not carry these three.)
- `modernWorks` (new), each a tool for reading an old text, none named in the story, each note saying what it covers:
  1. McGiffert, Eusebius: Church History (NPNF 2nd series vol. 1), 1890: the English of EE, with the translator's notes (the gloss on *secretum*, the reckoning of Gallienus's reign, Valesius on letters of communion).
  2. Schwartz and Mommsen, Eusebius Werke II (the Greek of EG, with Rufinus), 1908, J. C. Hinrichs, Leipzig: the same entry as `origen` carries.
  3. Salmond, with Coxe's notes, Ante-Nicene Fathers vol. 6, 1886: the second English of the letter and the fragments of Malchion's discussion (M).
  4. Jackson and Richardson, NPNF 2nd series vol. 3, 1892: the English of Theodoret (Alexander's and Arius's letters) and of Jerome's Lives of Illustrious Men (JR).
  5. Newman and Robertson, NPNF 2nd series vol. 4, 1892: Athanasius, On the Councils (AS).
  6. Watson, NPNF 2nd series vol. 9, 1898: Hilary, On the Councils (HS).
  7. Hefele, History of the Councils vol. 1, tr. Clark, 1872, T. & T. Clark, Edinburgh: the Greek and an English of the canons of Nicaea (HF). All seven are pre-1923 and held in `cic/texts/` (public domain, `CORPUS-USE.md`). No modern work was listed under the old `sources`, so none moves.
- Left unchanged and listed under section 7 (conflicts and not found): `voices`, `sourcing`, `floorNote`, `dates`, `start`, `end`, `people`, `documentedStories`, `livingEvidence`.
- `longDescription`: release puts the finished brief here (final newline removed); the old text's quotations from Chrysostom and from Arius's letter no longer appear, so they have no `quotationOriginals` entry, and the old Q1 wording is replaced by the brief's.

## 4. Timeline: period and line sources

All lines were re-read in their files. "Date unknown" lines sit where they fall in the old sources' own order; no date was worked out except the two named.

| Period | Lines and where they come from |
|---|---|
| Before the 250s (3 lines) | Serapion succeeds Maximinus (EE 30535-30538); Serapion to Rhossus (EE 33696-33715); Asclepiades after Serapion, Alexander's letter (EE 33558-33559, 33594-33606). From the census `people` and `voices` (Serapion) and the Source Sheet's Set aside list (Alexander's letter). |
| About 250 and after (2) | Babylas, Fabius (EE 37383, 37413-37415, 37460-37462); Dionysius's letter on the synod at Antioch and on Demetrianus (EE 39000-39053). The Source Sheet's Set aside list; the Novatian cause of that synod is left out because the held lines the card cites give no gloss for it. |
| The 260s (8) | E1 to E4, S1, S2 (EE 41758-42072; EG 11431-11462, 11544-11547, 11848-11850). The one worked-out date: "twelfth year of the reign of Gallienus, about 264 or 265", Eusebius's reckoning from 253 (EE 41915-41918, McGiffert's note on his reckoning, a tool). Cut first items 2, 3 and 7 (Dionysius's letter, the bishops' places, Paul's side hiding his teaching) and item 6 (Eusebius's "ordinary man") all land here. |
| While Paul was bishop (10) | The conduct charges and the psalms, E5, E6, B1 to B5, B7 (EE 42083-42245; EG 11800-11919, 12001-12004). Cut first item 4 (the *secretum*, glossed from McGiffert's note, EE 42147-42150) and the B7 charges (wealth, *ducenarius*, the women) land here. Credited to the bishops once at the head and in two notes. The two Do-not-say items (the singers and the Easter women kept apart; the "angel") are kept as the Outline words them. |
| Last synod and Aurelian (7) | E7 to E11 (EE 41936-41984, 41993-42005, 42263-42330, 42332-42374; EG 11549-11567, 12018-12026, 12114-12122, 12193-12194; JR 40904-40912). Cut first item 5 ("made a priest for his faith") lands in line 1. "Adjudge" against the Greek "write" is noted, as the Source Sheet notes it (E10). |
| After Paul (4) | E12, E13 (EE 42557-42623, 44595-44664, 44730-44735, 48018-48023). Serves the Outline's "Dorotheus, the Great Persecution at Antioch, Lucian: card (E12, E13)". |
| Later (5) | I3, I2, I1, I4 (JR 5370, 5752-5775, 6045-6046; HF 27285-27320; AS 58970-58984, 59048-59058, 58994-58995; HS 9594-9611, 9769-9773; M 17502-17631). |

## 5. `uncertain`: the items sent to the card

| Item | Source |
|---|---|
| When the last synod met | D1: EE 41936 (Eusebius, "During his reign"); no old source gives a year. The 264-268 and 268/269 dates are McGiffert's and the usual modern date; they are not stated on the card. |
| How many bishops | D2: EE 41951 ("a great many"); AS 58994-58995 (seventy); HS 9772 (eighty). |
| Who wrote the letter | D3: EE 41993-41997; JR 40908-40911. |
| What Paul taught | D4 and X2: EE 41838-41840, 42173-42178. The fragments printed by Bardy and Loofs (D4) are not stated, since which are his is a modern question. |
| The other charges | B7, E6: EE 42083-42126, 42190-42226, 42231-42233. |
| Why the emperor ruled as he did | X7, D6: EE 42324-42330. Cut first item 6 also sent Eusebius's "ordinary man" to the card, and it is in the item on Paul's teaching. |
| What the synod meant for Nicaea's word | I1: AS 58970-58984, 59053-59058; HS 9594-9611, 9769-9773. |
| Lucian and Paul | I3: JR 5752-5770; EE 48018-48023. |
| Who the Paulianists were | I2: HF 27286-27320; the canon does not name Paul of Samosata. |
| Malchion's discussion and the letter's other parts | I4, Source Sheet Set aside (M 17581-17631): EE 41981-41984; JR 40908; M 17502-17631. |

Not carried to the card: Zenobia (D5; late and modern, Dominant Modern Reconstruction); Epiphanius, Panarion 65 (not used); Artemas's own story (V.28), for which the card gives only what the letter says (EE 42263-42268). Review notes: note 1 (Eusebius's "ordinary man" line, E1) is taken to the card (timeline, "The 260s", line 2, and the `uncertain` item on Paul's teaching); note 2 (the Oehler line number) is a Source Sheet matter and not for the card; the outline check's note on "had reached Tarsus when he died" is met on the card (the line says "has come as far as Tarsus when he dies"). The brief says "died there", which the letter's "meanwhile" allows and the card does not repeat.

## 6. `quotationOriginals` (one for each quoted span of the brief)

The "modern" words equal the brief's span, word for word. Greek checked by hand against the scan at the lines cited; its faults are listed in each entry's `uncertain`.

| Span of the brief | printed (McGiffert, EE) | original (Schwartz, EG) | secondReading |
|---|---|---|---|
| "He stopped the psalms ... would shudder." (48 words) | 42165-42168 | 11896-11900; faults uir, veo-, xai, a stray 10, 77 for τῇ; Rufinus's Latin 11951-11955 and Salmond's English (M 17400-17404) confirm | left out (six words or more) |
| "He will not confess with us ... from heaven." | 42173-42176 | 11903-11904; εἷὸν for υἱὸν; συνομολογεῖν gives "with us"; Salmond (M 17408-17410) confirms | left out |
| "Jesus Christ is from below." (5 words) | 42177-42178 | 11907 (Ἰησοῦν Χριστὸν κάτωϑεν) | "checked at card": the English and the Greek agree word for word |
| "as in the house of God." (6 words) | 42160 | 11892-11893 (ὡς ἐν οἴχῳ ϑεοῦ) | left out |
| "We know, beloved, ... every good work." | 42228-42230 (McGiffert: "should", "of all good works"; the Greek δεῖ and πάντων καλῶν ἔργων give the brief's "must", "in every good work") | 11917-11919 | left out |
| "since he sets himself against God, and refuses to obey." | 42275-42276 (the brief is McGiffert's own wording) | 12018-12019 (the Greek has "does not yield", μὴ εἴκοντα) | left out |

The English `printed` lines are McGiffert's; each stands at its lines (the validator reads them). The two Greek lines that carry a margin number (Q1) keep it, since the validator tests the original as the scan prints it.

## 7. Conflicts with the entry's other fields, and claims not found

Conflicts (the card does not change these):

- `sourcing`: "Serapion's fragments fall just before this window", while `dates` starts c. 190 and the timeline holds Serapion (EE 30535-30538, 33696-33715). The old sources give no year for him.
- `dates` "c. 190-312": the old sources held give neither year. EE 30495-30498 (McGiffert's note, from the Chronicle) puts Serapion's accession in 190; JR 6064-6065 (an editor's note) puts Lucian's death in 311 or 312, and Eusebius does not date it (EE 44730-44735, 48018-48023). Not found as an old-source date. `start` and `end` only place it on the map; the shown `dates` follow the date rule, so the entry's `dates` need Mark's ruling.
- `voices`, Serapion: "bishop about 191 to 211, who let the Gospel of Peter be read at Rhossus, read it properly, and withdrew the permission": the years are not found; Serapion's own words say he said it could be read, then learned of error and wrote that he would come again (EE 33704-33715). "Withdrew the permission" is not found.
- `voices`, Lucian: "martyr in 312": the year is not found in Eusebius. "Whose pupils, Arius among them, called themselves Lucianists": Arius calls Eusebius of Nicomedia "fellow-Lucianist" (JR 6063-6064), which holds for the two of them.
- `voices`, Aurelian: "took the city back from Palmyra in 272": not found in the lines read (only McGiffert's note, EE 41936-41938, gives a 272 siege from the Chronicle). The ruling on the house holds (EG 12116-12122).
- `voices`, Paul: "surviving only in his enemies' minutes": the minutes the bishops say they sent (EE 42175-42177) are not held; "enemies" is the bishops' and Eusebius's side. Close enough to hold.
- `documentedStories`, Lucian (not edited): says Eusebius has Lucian "brought before the emperor Maximinus at Nicomedia". The lines read (EE 44730-44735, 48018-48023) say "the emperor" and "the ruler" and do not name him. Flagged for a hand that owns that story.

Not found (left in place, listed):

- `sourcing`: "about three thousand words" for the letter; "what the fourth century said about Lucian once his pupils had become notorious" (a fourth-century claim not in the Source Sheet).
- `floorNote`: consistent with the card ("What Paul taught"), nothing to change.
- `livingEvidence`, `status` fields, `c2`: outside the card.

Two bar-27 reminders for the final check: (1) the card names no audit file, review or ruling; (2) `secondReading` is left off the five quotations of six words or more, so the census check will name them until release sets it.
