# Card edits: The Roman Church in the Third Century

Starting card: `Card.existing.json` (one field, `legacy`). New card: `roman-church-third-century.card.json`. For a tradition the layout fields sit on the census entry (`tools/validate-census.mjs`, `ENTRY_LAYOUT_KEYS`: shortDescription, briefSources, timeline, uncertain, quotationOriginals), so the card file holds those keys and `legacy`, in the layout's order. Checked by running `tools/validate-census.mjs` on a copy of the census outside the repository with the card merged in: no error except the three `secondReading` fields, which are left out for release as the card role says. Each timeline line's reference was machine-checked against its file and line range for the words the line rests on.

## Edits to the existing card

| Field | Old words | New words | Evidence |
|---|---|---|---|
| legacy | "The quarrel split the city in the Novatian schism of 251." | "The quarrel split the city in 251, when a stricter party set up Novatian as a second bishop." | Standard (Part 1, explain it): the schism named without its sense. Brief, last two paragraphs; E 38265-38270 (Novatian, elder of Rome, no hope for the fallen); E 38272-38299 |
| legacy | "Hippolytus wrote his Refutation to discredit Callistus." | "Hippolytus wrote his Refutation, a book against heresies, to discredit Callistus." | Standard (explain it): "a book against heresies" is the work's own title, The Refutation of All Heresies, H 974 (heading). The words "to discredit Callistus" are unchanged (see Not found) |
| legacy | every other sentence | unchanged, word for word | Dionysius, Athanasius, Arians, Eusebius's gifts and Basil's ransom each stand on a held line: Ath 28469-28473, 28529-28534, 28566-28573, 29870-29888; E 25094-25106; Bas 28629-28634. "In the 260s" rests on the list of Rome's bishops, LibCat 67081-67083 (Dionysius from the consuls Aemilianus and Bassus, about 259, in Gallienus's time) |

Nothing in the existing card is clearly wrong against a held source or against the brief.

## New fields (the layout and the brief)

| Field | New | Evidence |
|---|---|---|
| shortDescription | Two sentences, written fresh | The brief's second paragraph: large, mixed church; the three quarrels in the brief's order; the stricter party's break in 251 |
| briefSources | Six items, files all existing under `cic/texts/` | The files the brief's claims and quotations stand on: Hippolytus Refutation IX and Against Noetus (H 13276-13967, 23728-23733); Cyprian's letters in English (H, for Q2, Q3) and Latin (CyL, Letters 8 and 49); Eusebius in English (Natalius V.28; Fabian VI.29; Philip VI.34; Decius VI.39; Novatian, the synod and Cornelius's count VI.43) and in Greek (E-Gk 6919-6923, the count's 52); the list of Rome's bishops (the years 250 and 251) |
| timeline | Eight periods, 77 lines, every line with its reference and, where its source differs from the period's witness or the line holds a wonder, a charge, a later source or a worked-out year, a note | See Timeline below |
| uncertain | Twelve open questions | Outline: one witness, Callistus's formula (X3), Zephyrinus (X7), Tertullian's bishop (X2, Tert 7174-7190), the year of Callistus (X8), the marriage text (C12), Fabian's dove and regions (X4, X5), the leader of the split (X1), the order in 251 (Outline, Do not say), Dionysius (X6), Basil. The second baptism (H 13954-13956) is listed here because it is unclear and so is not a timeline line |
| quotationOriginals | Three entries, one for each quoted span in the brief; no `secondReading` (each is six words or more; release sets it) | Q1: brief paragraph 3; H 13855-13857, English only (the Greek is not held). Q2: brief paragraph 6; CyL 1129-1133 and H 28856-28860. Q3: brief last paragraph; CyL 6825-6828 and H 33011-33015. The `modern` of each is the brief's wording, character for character; each `printed` and `englishPrinted` is cut from its lines; the validator found each in its lines |

## Timeline

Order and dating follow the Brief Kit's date rule: a year is given only where the sources fix it or it is worked out from the list of Rome's bishops, which names the consuls for each term (the bracketed years in Duchesne's edition are his), or from Eusebius's own reckoning (about the ninth year of Severus, counted from 193, is about 201). Everything else is "date unknown" or the record's own phrase. No quotation marks stand in the timeline.

| Period | Lines | Sources |
|---|---|---|
| Before about 201 | Theodotus cut off by Victor; Callistus's life as Hippolytus tells it: Carpophorus, the bank, the flight and the treadmill, the synagogue and the mines, Marcia's list, Antium | E 32190-32204 (Little Labyrinth); H 13672-13802 |
| About 201 to about 217 | Zephyrinus appointed; Caius; the Theodotians' claim; Natalius in three lines; Noetus's teaching at Rome; Hippolytus's charge against Zephyrinus; Callistus over the cemetery; Zephyrinus's public words; Hippolytus's side withstands him | E 32209-32274, 32090-32128, 14010-14071; H 13276-13296, 13549-13554, 13619-13641, 13802-13806 |
| About 217 to about 222 | Callistus becomes bishop; Sabellius cut off; Hippolytus's reason; Callistus's formula and the charge; Hippolytus's own view; the rule on forgiveness, who came, the bishop not deposed, twice-married clergy, the tares, the crowds; the marriage rule and the charge; Callistus's people and "Catholic"; Hippolytus presided over another church | H 13816-13963, 23728-23733; E 35480-35482, 35532-35533, 35443-35449; LibCat 66792-66799; Ath 28529-28533 |
| About 222 to 250 | Urbanus; Pontianus; deportation of Pontianus and Hippolytus; Anteros; Fabian chosen (dove as a report); Fabian's regions and buildings | LibCat 66797-66821; E 36476-36526 |
| 250 | Decius and Fabian's death; Rome's clergy to Carthage (fallen, repentance, the dying, widows, prisoners, martyrs' burial); the confessors in prison; no bishop yet; certificates and sacrifices | E 37413-37416, 36995-36996; H 28850-28916, 31009-31013, 31633-31713; CyL 1126-1172; LibCat 66818-66824 |
| 251 | Cornelius made bishop; Cyprian's praise; Novatian and the fallen; Cornelius on Novatian; the list's account; Cornelius's count and the fifteen hundred widows; the bishop who came back; one bishop in a catholic church; the synod of sixty; the confessors return in seven lines (deceived, asked to be forgotten, the people told, the crowd, their words, Maximus, the list); Cornelius's later end | E 38245-38299, 38383-38387, 38447-38458, 38527-38621; EG 6919-6923; CyL 6731-6869, 7673-7679, 7715-7719; H 32989-33015, 33559-33580; LibCat 66825-66827, 67058-67063 |
| About 252 to the 260s | Lucius; Stephen; Valerian's rescript and Xystus's death (6 August, about 258) and the elders' interval; Dionysius from about 259; the Alexandrian brothers; his letter against both errors; Basil's ransom; Antioch's letter; Aurelian's ruling; Dionysius's death | LibCat 67065-67083; H 41160-41203; CyL 17314-17336; Ath 28469-29884; Bas 28629-28634; E 39386-39388, 41993-42004, 42323-42327, 42397-42401 |
| Date unknown | Rome's giving to other churches | E 25090-25106 |

Lines read at their line ranges beyond the cut in `Excerpts.md` (each is in a held file, and the sheet or the entry names the subject): the list's entries from Urbanus to Dionysius and its second print (LibCat 66797-66803, 67058-67090); Caius's place under Zephyrinus (E 14010-14018); the bank and the flight (H 13674-13713); the marriage rule's neighbors; Cyprian's letter to Successus for the entry's documented story of Xystus (H 41160-41203, CyL 17314-17336); Aurelian's ruling and Dionysius's death (E 42323-42327, 42397-42401); Stephen's help to Syria and Arabia (E 39386-39388, in the cut).

Not written as timeline lines:

- The psalms and hymns of the Little Labyrinth (E 32164, 32183-32185): about the church at large, not Rome.
- Tertullian's edict (Tert 7174-7190): no bishop or city is named; it is an open question, not a Roman event.
- The second baptism (H 13954-13956): unclear who is meant; an open question.
- The quarrel between Stephen and Cyprian over rebaptism: not in the sheet, the outline or the cut; it belongs to the Latin Pastoral story. Not found in the held cut.
- The brief's "More than fifteen hundred widows" is in the card (E 38613-38615); the brief itself no longer carries the figure (Revision.md, the flag on cut 32).

## Not found

- legacy, "That is the answer the Western church kept": no held source says it. Left in place.
- legacy, "to discredit Callistus": no held source gives Hippolytus's purpose in writing. Left in place.
- legacy, Basil's Dionysius as Dionysius of Rome: Basil's letter is printed without an address; "of Rome" rests on the edition's editors, who take it as written to Damasus (Bas 28595). The card now says so under `uncertain`, and the timeline line carries the same note. The legacy sentence is unchanged.
- The gloss of "sackcloth and ashes" (the review's noted item): no held source explains the custom. Not added.
- Brent 1995 and Moss 2013 (the sheet's modern list): their titles are not held. Brent's work stands on the entry's documented story "Callistus, as His Enemy Told It" as it is.

## Entry fields

Release applies each of these on the census entry `roman-church-third-century`.

| Entry field | Change | Evidence |
|---|---|---|
| shortDescription | add the card's `shortDescription` | Card file |
| briefSources | add the card's `briefSources` | Card file |
| timeline | add the card's `timeline` | Card file |
| uncertain | add the card's `uncertain` | Card file |
| quotationOriginals | add the card's three entries; release sets `secondReading` | Card file; `Second_Reading_Requests.md` |
| legacy | replace with the card's `legacy` | Card file |
| why | Old: "Callistus, a former slave, became bishop of Rome. He led his congregation through open arguments over two questions. One was grave sin after baptism. The other was how to speak of Father and Son without naming two Gods. Hippolytus was a presbyter who thought him wrong on every count. He also wrote a Refutation. Callistus himself left not one word in his own voice." New: "In the early 200s the Christians of Rome were a large, mixed church. They argued in public over how to speak of Father and Son, whether the church could take back grave sinners, and whom a woman of rank might marry. Almost everything we know of those years comes from Hippolytus, a writer who withstood two of Rome's bishops, and the church sided with them. In 251 a stricter party broke away." | Brief paragraphs 2 and 3: the three quarrels, the one witness, the split. The old text names two quarrels where the brief has three; "baptism", "wrong on every count" and the unexplained "Refutation" are not in the brief or the sources; Callistus's lack of a voice is carried by `uncertain`. Part 1 |
| relationsSummary | Old: "The church of Rome after its house-church years, from about 200. The Novatian schism of 251 began inside it." New: "The church of Rome after its house-church years, from about 200. In 251 a stricter party left it and set up a second bishop." | The schism named without its sense (Part 1); E 38265-38270, 38272-38299 |
| teaser | Old: "Rome between 200 and 260 - a former slave leading the city's church, a rival who withstood him, and the arguments about forgiveness and marriage that neither of them could avoid." New: "A large, mixed church at Rome in the early 200s, arguing in public over forgiveness, marriage and how to speak of Father and Son, until a stricter party broke away in 251." | The old one runs to 260 where the brief ends in 251, calls Hippolytus a rival (the outline's Do not say bars "rival"), and carries a dash and a flourish (bar 17); the new one says no more than the brief |
| dates | Not changed here. Flag: "c. 200-268" rests on a modern editor's year for the end (E 41758-41775, the editor's note); the list of bishops ends Dionysius's term in the consulship of Claudius and Paterna, about 269. The shown dates follow the date rule: suggest "c. 200 to the late 260s" | LibCat 67081-67083 |
| modernWorks | none to add | No modern work was used to clarify an old text beyond the editions' own notes |
| sources | none held on the entry | The entry has no `sources` list |

Conflicts with other entry fields, for release to rule on:

- `voices` calls Caius a Roman presbyter; the held text says "a member of the Church" (E 14010), and the card follows the text.
- `voices` says Zephyrinus was one "whom Hippolytus judged out of his depth"; the held words are "an uninformed and shamefully corrupt man" (H 13285-13296). The card gives the charge in the held words.
- `voices` calls Callistus a "convict": Hippolytus's account of the mines is the only source (the card says so in its notes).

Final check, C5 (entry `dates`, for release to apply; `start` and `end` stay):

- Old: "c. 200-268"
- New: "c. 200 to the late 260s"

## Timeline check applied

- Line 20: `text` now opens "Hippolytus says that Callistus, supposing he had obtained the position he had so eagerly pursued, ..."
- Line 44: `text` rewritten (confessors write to Cyprian from prison; list of bishops says seized after Fabian's death); `reference` adds 31022.
- Line 49: `text` now credits Eusebius for the whole Novatian sentence.
- Line 65: `text` rewritten (churches of the East united, rejoicing); `reference` now VII.4-5 with lines 39323, 39358-39360, 39386-39388, 39401-39403.
- Line 74: `reference` range now 41993-41997, 42003-42004.
- Period "About 201 to about 217": `witness` rewritten to credit Hippolytus and Eusebius.
- Period "About 252 to the 260s": `when` now "About 252 to the reign of Aurelian".
- Rome's giving period: moved intact to first in `timeline`; `when`, `headline` and `witness` replaced as listed.
- `legacy`: Refutation sentence now ends "in which he writes against Callistus."

### Held for Mark

- Remove "That is the answer the Western church kept." from `legacy` (unchanged live legacy text; Mark rules by change order).

### Not applied

- Entry `dates` "c. 200-268" to "c. 200 to the late 260s": the card JSON has no `dates` field, and the entry file may not be edited here. The change is left for the entry.

## Final check applied

- C1: `legacy`, Novatian sentence reworded to "when Novatian, with a stricter party at his side, was made a second bishop."
- C2: `legacy`, "In the 260s, after believers" changed to "Later, after believers".
- C3: `legacy`, Basil sentence changed to name "a bishop named Dionysius, of the see he was writing to".
- C4: `uncertain` item 9 reworded (Cornelius tells how Novatian himself forced three bishops; Eusebius's text names the elder Novatus).
- C5: not a card change; copied under Entry fields for release.

### Not applied

- None. Every old text was found exactly once. Optional notes were not applied.
