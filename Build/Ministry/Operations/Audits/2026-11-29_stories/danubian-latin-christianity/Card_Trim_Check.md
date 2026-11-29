# Card trim check: Latin Christianity in the Danubian Provinces (`danubian-latin-christianity`)

Mark's ruling 6 (chat, 2026-11-29): compare the trimmed card with the untrimmed card, find what the trim lost, and restore real losses unless that breaks the 64 KB test.

## Method

- Untrimmed: `danubian-latin-christianity.card.json` on `claude/cft-batch-15-research` (card keys), and the census entry as it stood before the trim commit `63aabb3f9` (entry fields). The two agree on every card key except `quotationOriginals`, where the census copy also carries `secondReading` and is the right one.
- Trimmed: the entry in `cic-website/data/world-census.json` on main at `c7f7825a6`.
- Each field was compared sentence by sentence, then the timeline line by line.

## The 64 KB test

The per-card 64 KB assertion in `tools/tests/slim_map_data.test.mjs` was removed by pull request #1880 (merged to main before this work, "Remove per-card 64 KB assertion", Decision-Log entry in the same change). The test that remains is the page budget (1.6 MB for the slim page and for the link details). Restoring does not meet an assertion in force, so every real loss is restored. Entry size: 66,845 bytes trimmed, 71,760 restored.

## Result by field

| Field | Trim lost something real? | Action |
|---|---|---|
| `why` | Not changed by the trim. | None. |
| `sourcing` | No. Cut "Several kinds of record." (filler) and "the" before "poems". | Left trimmed. |
| `floorNote` | No. "also the voice of" became "for"; same meaning. | Left trimmed. |
| `relationsSummary` | Yes. The sentence that this church's own bishop, Victorinus, wrote on the Apocalypse, and that Jerome later put out the book again without its thousand-year reign, is gone. It was the entry's own link to the commentary. | Restored. |
| `voices[1]` (Jerome) | Yes. "taking out its thousand-year reign" is gone, so the voice no longer says what Jerome's revision did. | Restored. |
| `legacy` | Yes. "Jerome says" became "Jerome" (attribution of a reported claim); "celebrating with joy the day of his death" became "celebrating his day" (the day of death and the joy are lost, and "his day" is unclear); Athanasius's letter "against him" and the replies "to it" lost their objects. | Restored. |
| `briefSources` | Yes, small. "reader of Cibalae" (who Pollio was) and "from Sardica" (which Western letter) are gone. | Restored. |
| `uncertain` | Yes. Of 35 changed sentences, most are fair compressions. Real losses: "the city's name" became "the name" (which name is unclear); "took his rule" became "took their rule" (whose rule changed); the Singidunum "wrong done by Germinius's clergy to Palladius and Gaius" lost its order; "a name Palladius's side said they suffered wrong from" became "said wronged them"; "Neither says how many people he baptized" lost "people"; and "the Latin in Migne's print, where the scan is damaged" lost its place. | Restored. |
| `sources` | Yes. "under Maximian and Diocletian" dropped from the two more accounts of martyrs, so the persecution that dates them is gone; "in Latin in two prints" and "Short notices" were reworded. | Restored. |
| `modernWorks` | Mostly notes only. Lost: the Passion of Irenaeus "of Sirmium" and "with the editor's apparatus"; Jerome's "own words on his birthplace and the year he wrote"; "facing pages" and "with Jerome's prologue"; the Hilary dossier's list of letters; "Circular to the Bishops of Egypt and Libya"; "from the manuscript in Paris, with the editor's German notes". These say what each book is used for. | Restored. |
| `timeline` | Yes, in all six periods (18, 8, 8, 6, 14 and 6 lines became 14, 7, 7, 5, 12 and 4). Real losses, by period: (1) Irenaeus's "God whom he worshiped from his early years", "gained death continually", the "wives/mothers" variant (GEB 8306), the reason he answered none of his family ("hurrying toward the hope of the heavenly calling"), and the closing "under Diocletian with Probus as governor"; Pollio's list of commands (virgins, masters and slaves, rulers, not coveting), "one chastity", Eusebius having died a martyr at Cibalae, and the writers "asking to share in their merits"; the notes that Montanus's identity is not held and that the Pollio account has no date of its own. (2) The full list of Victorinus's works was kept, but "the Latin is in Migne's print, where the scan is damaged", Jerome's "because his friend had begged him by letter" and "He tells his friend" were lost. (3) The riot at Aquileia, "declared themselves penitent", "the letter was written in Valens's own hand and Ursacius signed", Athanasius's note about no notary, and Sulpicius's "outside the town" and the note that 351 is the Widely Accepted date. (4) Socrates's "writing treatises", Hilary's Osius-and-Potamius heading note, "as if a man could be commanded to be ignorant of what he knows", the consuls note for the year of the letter, and Paulinus's "more shameless than the rest". (5) Palladius's "Asked who, he said the eastern bishops", Ambrose's question whether Palladius hesitated to condemn Arius (the question that led to the envoys speaking), Justus's and Felix's lines, "Anemius is among them" as its own sentence, and the note on Anathema. (6) Gennadius's "he gives the name as Niceas and the see as Romatia" and the six books' list; Paulinus's route by Epirus and the Aegean. | Restored. |
| `quotationOriginals`, `briefReferences`, `shortDescription` | Not touched by the trim (the census copy of `quotationOriginals` also holds `secondReading`). | None. |

After the restore, `briefSources`, `legacy`, `uncertain`, `sources`, `modernWorks`, `briefReferences` and `shortDescription` equal the untrimmed card word for word; `timeline` does too, except the period 1 headline (Mark's ruling 7(c), below).

## Headline wording (ruling 7(c))

The ruling names a headline "Two bishops" to become "Two bishops at Pettau". No headline reads "Two bishops"; the headline the final check meant is period 1, "A bishop, a presbyter, a reader and a gardener are put to death in the Pannonian cities" (Final_Check, optional note 3). Its two bishops are Irenaeus of Sirmium and Quirinus of Siscia (RUI 53116-53148), not bishops at Pettau (Pettau is Victorinus's city, in period 2). So the headline now reads "Two bishops, a presbyter, a reader and a gardener are put to death in the Pannonian cities", which names no wrong city. Mark may rule otherwise.

## Brief

The brief and the census `longDescription` were edited together and are word for word equal (the brief file keeps its final newline). Paragraph seven now opens "At Pettau, Victorinus wrote"; "as proof of how" is "as some idea of how" (Jerome's own words, N203 49812-49814). `python -m engine.m1.profile_readability`: 683 words, grade 10.0, pass. No quotation in the brief changed, so each still equals its `modern` span on the card.
