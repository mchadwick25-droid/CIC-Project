# Card edits: Montanism (the New Prophecy)

The card is `montanism-the-new-prophecy.card.json`. A tradition keeps its card fields on the census entry, so the file holds the fields the entry takes: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals` and `modernWorks`. Row numbers are those of `Research.md`. The census was not edited.

## Short description

- Old: "In Phrygia, in what is now western Turkey, Christians followed the prophets Montanus, Priscilla and Maximilla. They held that the Holy Spirit spoke through them, and called their words the New Prophecy."
- New: the same, ending "...called their words the New Prophecy; Montanism is the name outsiders gave it."
- Evidence: their own name, the new prophecy (R33, R41, R131); the name Montanists in the laws and in opponents (R99, R114, R119).

## Sources for the brief (`briefSources`)

- Old: 7 works. New: 18, adding the works the brief's quotations and timeline stand on that the list lacked: Tertullian in Latin (On Modesty and On the Soul in the Reifferscheid and Wissowa text; On Flight in Oehler); the Greek Hippolytus and the English Hippolytus with Firmilian; Clement; Augustine; Jerome's letters and Lives; Didymus; the Theodosian laws; Michael the Syrian; Theophanes.
- Evidence: the sources table of the handover; each file exists under `cic/texts/` and each quotation's file is among them.

## Open questions (`uncertain`)

- When it began: added Jerome's Chronicle, the eleventh year of Marcus Aurelius, about 171, beside Epiphanius's about 156 (R82, R106).
- Added "A governor's claim": the Acts of Achatius, one governor's words, no other held source (R118).
- Added "Why Tertullian joined them": Tertullian's own cause for the break, Jerome's cause, Augustine's report (R75, R101, R111).
- After the councils of Asia: added that Jerome's patriarchs, Michael's bishop at Pepuza and Sozomen's Easter are each told of a later day and none of the first followers (R99, R109, R108, R123).
- The end in Phrygia: added Theophanes, who tells a last forced baptism and burning under an emperor of the 700s (R125).
- Every other item kept as it stood.

## Quotations (`quotationOriginals`)

- Old: 3 entries. New: 13, one for each quotation the brief gives: Michael on the ruin of the world; Montanus on the lyre; Montanus as Lord God Almighty; Maximilla's wolf; Maximilla on listening to Christ; Tertullian's sister; Galatians 3:28 as the Quintillians used it; the vision at Pepuza; the Paraclete on forgiving; the Spirit on dying as a martyr; John 16:13; 1 Corinthians 13 as Augustine reports it; Psychics.
- Kept: the wolf entry, with its modern wording as the brief has it (commas after "word" and "spirit"); the words are the same, so its verdict "same" carries.
- Removed: the On Fasting quotation, which the brief tells without quotation marks; the earlier wording of the vision at Pepuza, which the brief now words differently.
- "in part" and "Psychics" are under six words and carry "checked at card": each was checked against its original (Latin ex parte; Latin psychicorum) and its print.
- Ten entries, those of six words or more except the wolf, have no verdict yet. They await the blind second readings (`tools/list_second_readings.py` lists them). The validator names exactly these.
- Printed wording that cannot be given whole, noted on the entry: the lyre saying breaks at a page of Holl's edition, and only its first part is printed; the sister's Latin has a line number of the edition inside its first words, so it is given from "charismata" on. The On Flight Latin is given as Oehler's scan reads.

## Timeline

- Old: 8 periods, 45 lines. New: 14 periods, 124 lines, in time order.
- Added periods: the prophets' own sayings (R84 to R88, R149); Rome and Alexandria in the early third century (R37, R38, R39, R105, R131, R132); the laws of 383 to 428 (R114 to R116, R158 to R162); Isidore (R168); Theophanes (R125); and one undated line, the Muratorian list (R95).
- Added to the plan's card list, each at its cited line: the dates that differ (R27, R82, R106); the first steward, Themiso, Alexander and Apollonius's questions (R16, R30, R31, R141); the elder's frame at Ancyra, Zoticus of Otrous, the few deceived and the war that did not come (R6, R9, R12, R14, R20, R25); the charges (R15, R28, R29, R97, R100, R142, R151, R154); Jerome, Hilary, Gregory and Cyril's labels (R146, R147, R157, R166, R167); the books (R92, R130, R144, R143); the Tascodrugites (R150); the seat of the leaders and Easter (R99, R108); Thyatira (R152); baptism (R94, R112, R113, R127, R162, R164).
- Added from Tertullian: the Psychics' charge of novelty and Apicius, fasting for prison and Pristinus, the councils of Greece, the veil and the angel, the widower, Prisca on the carnal, one marriage argued, the bishop's edict and the church of the Spirit, flight, refusing the prophecies and martyrdom, the bishop of Rome and the break, the Three, the Paraclete opening Scripture (R43, R46, R49 to R51, R53 to R59, R61 to R63, R67 to R69, R73 to R77, R133 to R140, R171).
- Changed in place: the line on Tertullian's books now names Jerome as the one who reports them (R101, R103); the Michael line's note adds the weeping and the burned books (R124); the Zoticus lines now tell the two Zoticuses apart.
- Dates: each follows `standard/rigor.md`. About 156, about 171, about 207 and about 375 are counted from reigns and say so in the note; the rest are the sources' own phrases or "date unknown".

## Modern works

- Added two, already named on the entry's documented stories: Trevett, on the movement, its women prophets and the sources for both; Heine, on the surviving oracles and reports, translated. Neither is used for a claim.

## Not found

Statements on the entry the held sources neither support nor contradict, left as they stand:

- Phrygian inscriptions (`legacy`, `statusDescription`, `sourcing`): no inscription corpus is held.
- Charles Chauncy's comparison of 1743 (`legacy`): not held.
- "Its own writings were destroyed" (`legacy`): Hippolytus says they had countless books (R92) and Michael says their books were found and burned at Pepuza (R124); no held source says all were destroyed.
- "No line of descent links any later movement to it" (`legacy`): no held source speaks to it.

## Told elsewhere, for Connections

The handover's list, to go under Connections. The entry has no field for it: the page builds Connections from `relationsSummary` and the map's links. Where the list goes is for Mark.

- Tertullian's life, books, turn and the Tertullianists: Tertullian person brief, not checked.
- Tertullian on veils, widows, marriage, pardon and flight: Tertullian person brief, not checked.
- The Three, the root and the tree, the Paraclete opening Scripture: teaching segment, not checked.
- Basil and Athanasius on baptism and "first revealed to us": teaching segment, not checked.
- The governor's claim in the Acts of Achatius: waiting list, a story entry for Achatius, none yet.
- Every other piece the handover lists is on the card, in the timeline above.

## Entry fields

Changes the entry needs. None is made here.

- `longDescription`: replace the live text with the brief's three parts, joined by a blank line, as `montanism-the-new-prophecy.brief.txt` has them.
- `briefParts`: three parts, "From Ardabau to Pepuza" (14 paragraphs), "The prophets speak" (13) and "Fasting into the evening" (10).
- `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`: as the card holds them.
- `modernWorks`: the two above, new on the entry.
- `dates` and `end`: "2nd-6th c." and 400 do not agree with each other, and the reports run to the 700s (R125). Change `dates` to "2nd-8th c." and `end` to 799. The end year moves the entry on the map, so it is Mark's call.
- `regions`: "Asia Minor" only. The record also reaches Rome, Carthage and Alexandria. Change to "Asia Minor", "Mediterranean" and "Africa".
- Unchanged: `name`, `why`, `teaser`, `floorNote`, `relationsSummary`, `voices`, `documentedStories` and `people`. They hold against the sources.
