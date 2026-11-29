# Card edits: Methodius of Olympus

The new card is `methodius-of-olympus.card.json`. Short names for files, all under `cic/texts/`: **A** = `anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml`; **EP** = `epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt`; **SO** = `npnf202_socrates-sozomen-ecclesiastical-histories.xml`; **JR** = `npnf203_theodoret-jerome-gennadius-rufinus.xml`; **JL** = `npnf206_jerome-principal-works.xml`; **PH** = `photius_library-v1_freese1920.txt`; **JD** = `john-damascus_on-holy-images-with-three-sermons-on-the-assumption_allies1898.txt`; **ZR** = `zachariah-rhetor_chronicle_hamiltonbrooks1899.txt`; **AS** = `acta-sanctorum_junii-tomus-5-lat_palme1867.txt`.

Checked on a scratch copy of the census with the card and the brief in place: `tools/validate-census.mjs --skip-quotes` gives 0 errors with a placeholder `secondReading`. The full run gives only the errors release settles (below).

## 1. New

| Field | Old | New | Evidence |
|---|---|---|---|
| `otherNames` | none | Eubulius, noted as Epiphanius's name for him | EP 39233-39234 ("τοῦ μαχαρίτου Μεϑοδίου. τοῦ χαὶ Εὐβουλίου") |
| `shortDescription` | none | Two sentences: bishop of Olympus in Lycia; the Banquet; against Origen to defend the same body rising; Jerome says he died a martyr | The brief, paragraphs 1, 2 and the last; SO 18141; JR 41095-41105 |
| `datesNote` | none | No birth or writing year; Jerome's two times for the death, counted by the date rule | JR 41102-41105; JR 38780-38785 (Lives dated to the fourteenth year of Theodosius); the end of the persecution about 311 to 313 is Widely Accepted |
| `placeNote` | none | Olympus, Tyre, Patara, Chalcis in Greece, each with its witness | SO 18141; JR 41095-41097, 41102-41105; JD 4769-4770; AS 3711-3716 |
| `legacy.traces` | 4 items | Item 1 rewritten (below); new items on Jerome (his list, Porphyry, Eusebius's complaint), Photius's summaries, the Syriac Chronicle and John of Damascus | JR 41097-41102, 51485-51491; JL 16535-16544; A 35863-35868, 36727-36731; ZR 899-924; JD 4769-4783 |
| `legacy.remembered` | 2 items | Third item: the 20 June feast of Methodius of Patara, with the Bollandists' question | AS 3711-3727, 3718 |
| `uncertain` | 2 items | 4 items: death, sees, which way his mind changed, Origen's view from one side | see section 2 and below |
| `sources.about` | 4 items | 11 items: adds Apology against Rufinus, Letter 70, Panarion 64 (Greek), Eranistes, Photius cod. 118, John of Damascus, the Syriac Chronicle, the Acta Sanctorum; titles of the Jerome and Photius items widened to the chapters and codices used | each file is cited in the timeline or the briefReferences |
| `briefReferences` | 11 items | 14 items, each one a claim the brief tells, with file and lines | see the file |
| `quotationOriginals` | 1 (Clark's English, no longer quoted in the brief) | 3, one per quoted span in the brief | below |
| `briefSources` | none | 5 items: the Banquet, On the Resurrection in Epiphanius, Photius's summary, Socrates, Jerome | the briefReferences |
| `timeline` | none | 13 periods, 35 lines, every line with its reference; dated only where the date rule allows | each line's `reference` |

### Quotations (modern wording exactly as the brief has it)

1. "I keep myself pure for you, Bridegroom. Holding a lit torch, I go to meet you." Printed: Clark's English, A 34179-34180 ("I keep myself pure for Thee, O Bridegroom, and holding a lighted torch I go to meet Thee."). Verified verbatim by the validator at those lines. The Greek of the Banquet is not held, so no Greek is given.
2. "the flesh, like a temple made new, may rise again from the same parts, once sin has withered and died. It will be immortal and unharmed, and sin will be wholly destroyed, from its foundations." Printed: Holl's Greek, EP 35490-35495 (OCR letters kept: chi for kappa in several words, ἀποΙλομένης); Clark's English beside it, A 35399-35402. Greek read by hand: πάλιν ἀπὸ τῶν αὐτῶν ἣ σὰρξ μερῶν μετὰ τὸ ξηρανθῆναι καὶ ἀποθανεῖν τὸ ἁμάρτημα = again from the same parts the flesh, after the sin has dried up and died; δίκην ἀνακαινοποιηθέντος ναοῦ = like a temple made new; ἀθάνατος καὶ ἀπήμων ἐγερθῇ = may be raised immortal and unharmed; τελέως ἐκ βάθρων ἀπολομένης τῆς ἁμαρτίας = sin perishing wholly, from the foundations. The rendering holds every clause.
3. "a learned man, who fought hard for the truth." Printed: EP 39240-39241 (ἀνδρὶ λογίῳ ὄντι καὶ σφόδρα περὶ τῆς ἀληθείας ἀγωνισαμένῳ = a man learned and one who fought hard for the truth).

All three are six words or more, so `secondReading` is left out for release to set.

## 2. Clearly wrong, or a modern view stated as the card's own

| Field | Old words | New words | Evidence |
|---|---|---|---|
| `legacy.traces[0]` | Epiphanius of Cyprus made great use of him in his own refutations of Origen. | Epiphanius of Salamis made great use of him in his own refutation of Origen: about 375 he set out Methodius's words on the resurrection word for word, and closed them by calling him a learned man who fought hard for the truth. | The brief and the tree spell the name Epiphanius of Salamis; EP 32501-32506, 39233-39241. The old sentence stays as its frame. |
| `legacy.traces[1]` | His books against Porphyry of Tyre survive only in slight fragments | His books against Porphyry survive only in slight fragments (the rest of the sentence kept) | "of Tyre" is not in A 29783-29787 or JL 16535-16544; it is a modern identification stated as the card's own. The glossing words, a philosopher who wrote against the Christians, are in the Jerome item beside it (JL 16535-16539). |
| `legacy.remembered[0]` | Remembered chiefly as Origen's opponent. The church historian Socrates of Constantinople names him first among the four who reviled Origen. | The church historian Socrates of Constantinople, who defended Origen, names him first among the four who reviled Origen. | "Remembered chiefly as" is a judgment no held source makes. Socrates as Origen's defender: SO 18122-18124, 18135-18144. |
| `uncertain[0]` | Jerome knew two dates for his death. The later one, around 312, fits his writing against Origen after Origen's death, and the earlier one, under Decius, does not. Some place Chalcis in Syria rather than Greece, because Syria lay nearer his diocese. Jerome makes him bishop of Olympus and later of Tyre, while an editor's note to Theodoret's Eranistes says Olympus and then Patara. Epiphanius also calls him Eubulius, which may only be the pen name he used in his Banquet. | Split into two items. Death: Jerome's two times, the place he gives, no reason, and the Menologion's tenth-century account. Sees: Olympus (Socrates, Jerome), Tyre (Jerome), Patara (John of Damascus, the service books); Epiphanius also calls him Eubulius. | The reasoning that one date fits and the other does not, the Chalcis in Syria view and the pen-name guess all come from Clark's introduction and notes (A 29754-29757, 29764-29770), modern views stated as the card's own, so they come out. Jerome says Decius and Valerian (JR 41103-41104), not Decius alone. Patara from JD 4769-4770 and AS 3811-3816 in place of the Eranistes editor's note (JR 20518). |
| `uncertain[1]` | Socrates ... tells of his change of heart, and Socrates admired Origen. He names the dialogue ... Xenon. Eusebius ... asks how Methodius dared to write against Origen now. Jerome reads this as the same charge, but Eusebius's words do not themselves say that Methodius praised Origen. | Same two witnesses, each credited, with the Xenon not held, Eusebius's book held only through Jerome, Jerome's "same complaint" given in his own terms, and Eusebius's own words not saying what Methodius had said. | SO 18135-18154; JR 51485-51490; PH 11437-11442. "Admired" is Socrates's own word for the praise; SO 18122-18124 shows he defends Origen. |
| `legacy` (whole) | "Most of what he wrote has been lost" and the Theodoret and 1656 items | kept word for word | A 29774-29787, 29788-29794; JR 20517-20526 |

## 3. The standard

- Fields put in the layout's order, with `shortDescription`, `briefSources` and `timeline` added.
- A modern view stated as the card's own content removed (section 2). The work moves to `modernWorks`, below.
- `keyWorks` kept as it was (three works, the most the validator allows); the historical work listing goes under **Entry fields**.
- Card prose has no quotation marks, so the validator's check of quoted spans finds none. The brief's three quoted spans are covered by `quotationOriginals`.

## Sent to the card by the outline, the check and the review

| Item | Where it went |
|---|---|
| Tyre and Patara (S4) | `placeNote`, `uncertain[1]` |
| Eubulius (S4) | `otherNames`, `uncertain[1]` |
| Photius's summaries (I3) | `legacy.traces`, timeline |
| Theodoret (I4) | kept in `legacy.traces`; timeline |
| John of Damascus and the Syriac Chronicle (I5) | `legacy.traces`, timeline |
| The June feast, the sword legend and the Bollandists' doubt (I6, E13) | `legacy.remembered`, `uncertain[0]`, timeline |
| The 1656 printing (I8) | kept in `legacy.traces`; timeline |
| Porphyry (E14, I2) | `legacy.traces`, timeline |
| Theophila's moon and stars (E4b); the step-by-step list (E4a); Cain (E8); Thekla's crown (E4d); Virtue's call for chastity of the whole person (E4c); the closing argument (E6) | timeline |
| The statue recast (E10) | timeline |
| Origen's view from one side (D1) | `uncertain[3]` |
| Later uses by Ligarides and Liguori (I8) | not in the card: the outline's Leave out sends them to the card, but no old source held for this entry dates or quotes them, and the entry's own `legacy` already carries Nikon and Liguori. Left for the entry's `legacy`. |

## Claims not found (left in place)

- `legacy.traces`, Theodoret item: "Methodius of Olympus says martyrdom is so precious ...". Theodoret's text calls him Methodius, bishop and martyr, and does not say of Olympus (JR 20517-20526). Left as it was.
- `keyWorks`, On Free Will: "also against Origen" rests on Jerome (JR 41099-41100), found. The editor's doubt about the authorship (A 29779-29782) is on the entry's `sourcing`, not on the card.

## Entry fields

For release to apply once the final check passes.

- **`longDescription`**: the brief (`methodius-of-olympus.brief.txt`) with the final newline removed.
- **`dates`**: old "c. 290-312". New "died c. 312". Evidence: JR 41102-41105 gives the end of the recent persecution; no held source gives 290. (`start` 290, `end` 312 and `activeYear` 312 only place the entry on the map and are not edited.)
- **`teaser`**: old "Olympus in Lycia, c. 290 to 312 CE: a bishop who had ten women speak on chastity, and who wrote against Origen." New "Olympus in Lycia, early 300s CE: a bishop who wrote a book in which women given to Christ unmarried praise that life, and who wrote against Origen to defend the rising of the same body." Evidence: the card's `knownFor` and the brief; the old text repeats the date 290 no source holds and names chastity and Origen without a plain word on them.
- **`why`**: old "Methodius of Olympus was a bishop in Lycia. He wrote the Banquet of the Ten Virgins, a dialogue that praises virginity. Its frame comes from Plato's Symposium. He also wrote against Origen. He died a martyr about 312." New "Methodius of Olympus was a bishop in Lycia, in the south-west of what is now Turkey. He wrote the Banquet of the Ten Virgins, a dialogue in which ten women who have given their lives to Christ unmarried praise that life. He also wrote against Origen, a Christian teacher of the century before, to defend the rising of the same body. Jerome says he died a martyr at Chalcis, about 312." Evidence: the brief; JR 41095-41105. The Plato claim rests on the editors' notes only (A 29826-29833) and the brief does not make it. "Virginity" was named with no plain word on it.
- **`relationsSummary`**: no change needed. "Told within The Anatolian Church in the Third Century ... his books against Origen, and Jerome's list of his works" makes no claim the brief drops.
- **`modernWorks`**: add the list in `modernWorks.json` form below (the Clark introduction moves out of `card.sources.about` word for word: title "Introduction to Methodius (Ante-Nicene Fathers, vol. 6)", author "William R. Clark"; year 1886 added, the reprint the Library holds, A 29795-29802 and the file's own header).

```json
[
 {"title":"Introduction to Methodius (Ante-Nicene Fathers, vol. 6)","author":"William R. Clark","year":"1886","note":"The translator's introduction and notes to Methodius's works, on which of them survive and how the Banquet and On the Resurrection were first printed and kept."},
 {"title":"Epiphanius, zweiter Band: Panarion haer. 34-64 (Die griechischen christlichen Schriftsteller 31)","author":"Karl Holl (ed.)","year":"1922","publisher":"J. C. Hinrichs, Leipzig","note":"The Greek text of Panarion 64, which sets out Methodius's words on the resurrection, used to read the fig-tree passage and Epiphanius's praise in Greek."},
 {"title":"Socrates and Sozomenus: Ecclesiastical Histories (Nicene and Post-Nicene Fathers, Second Series, volume 2)","author":"A. C. Zenos and Chester D. Hartranft (tr.)","year":"1890","note":"English translations of the church histories of Socrates and Sozomen, with notes; Socrates's account of Origen's critics is in book 6."},
 {"title":"Theodoret, Jerome, Gennadius, & Rufinus: Historical Writings (Nicene and Post-Nicene Fathers, Second Series, volume 3)","author":"Blomfield Jackson (Theodoret), Ernest Cushing Richardson and W. H. Fremantle (Jerome) (tr.)","year":"1892","note":"English translations of Jerome's Lives of Illustrious Men and Apology against Rufinus and of Theodoret's Eranistes, with notes."},
 {"title":"The Principal Works of St. Jerome (Nicene and Post-Nicene Fathers, Second Series, volume 6)","author":"W. H. Fremantle (tr.)","year":"1893","note":"English translation of Jerome's letters, Letter 70 among them."},
 {"title":"The Library of Photius, vol. 1","author":"J. H. Freese (tr.)","year":"1920","publisher":"Society for Promoting Christian Knowledge, London","note":"English translation of Photius's book notices, among them his notice of the Defense of Origen."},
 {"title":"St John Damascene on Holy Images, followed by Three Sermons on the Assumption","author":"Mary H. Allies (tr.)","year":"1898","publisher":"Thomas Baker, London","note":"English of John of Damascus's defense of images, which quotes Methodius on the resurrection."},
 {"title":"The Syriac Chronicle Known as That of Zachariah of Mitylene","author":"F. J. Hamilton and E. W. Brooks (tr.)","year":"1899","publisher":"Methuen & Co., London","note":"English of the Syriac Chronicle, which tells the story of Phidias's statue from Methodius's book to Aglaophon."},
 {"title":"Acta Sanctorum, Junii tomus V","author":"The Bollandists","year":"1867","publisher":"Victor Palmé, Paris","note":"The entry for 20 June on Methodius, bishop of Patara, with the Menologion of Basil II in Latin and the editors' note on whether he is the writer of Olympus."}
]
```

- **Release settles three validator errors on the full run**, none from the card's structure: (a) `secondReading` for the three quotations, from the final check's blind renderings; (b) the three brief quotations, which are our modern English and so need listing in `tools/quote_renderings.json` with their originals (EP 35490-35495, EP 39240-39241, A 34179-34180).

## Conflicts with other entry fields and with the brief (listed, not edited)

- Entry `sourcing`: "Its introduction calls the Banquet the only complete work of his that survives." That is the editor's statement (A 29774-29777), which the outline's Do not say list leaves out of the story. It does not contradict the card.
- Entry `voices` and `legacy`: no conflict with the card.
- The brief says Eusebius asked how Methodius dared to write against Origen now, "after what he had once said in favor of his teaching". Eusebius's words, as Jerome gives them, are "after having said this thing and that of his doctrines" (JR 51488-51489); the favor is Jerome's reading, through the complaint he sets beside it. The card's `uncertain[2]` says exactly that, so it holds the source and does not match the brief's word "favor" outright. Raised for the final check; the card was not bent to the brief's wording.
- The brief says "about sixty years after Methodius wrote" for Epiphanius. The card gives the date as about 375 and the death as about 312, so the card's own figures give nearer sixty-three; Eusebius's "now" is after Pamphilus's death, about 310 by Eusebius's reckoning, which would give sixty-five. Neither contradicts "about sixty", and the card gives no count of years.
