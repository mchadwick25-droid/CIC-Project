# Card edits: Pliny the Younger

Card written to `pliny-the-younger.card.json`. Checked against `tools/validate-census.mjs` on a census copy outside the repo: 0 errors once `secondReading` is filled for the five quotations of six words or more (the validator requires a verdict there; release sets it from the final check's blind renderings, so the card leaves it out as card.md directs). Lines were re-read in their files.

## New
- `timeline`: 9 periods, 39 lines, each with file and line (Pliny's letter, Trajan's reply, Tertullian, Eusebius, Jerome and Prosper, Sulpicius, Bar Hebraeus, McGiffert, and 1 Peter 1:1 for Christians in Bithynia). Evidence: Source_Sheet E1-E12, I1-I5, S3, D1-D6; Excerpts.md.
- `shortDescription` added (fresh, two sentences): brief paras 1-2, 7.
- `briefSources` added (6 old sources the brief draws on, all files exist).
- `legacy.remembered` plus: Jerome's Latin Chronicle ("had killed very many Christians", JC 42247-42248, brief para 9); Sulpicius Severus (SS 4912-4914, SE 10761-10764, outline What came 3).
- `uncertain` plus four: no number of dead and "led away" only (ML 2778, D1); fate of the women, citizens and Bithynian Christians not recorded (D6); numbers and temples are his own claims (ML 2797-2805); the contested reading of the reply (D2, brief para 9).
- `sources.about` plus: Prosper (PC 49065-49076), Sulpicius Severus Latin and English, Bar Hebraeus (BH 3900-3913), 1 Peter 1:1 (WEB 94902), each used by a timeline line.

## Clearly wrong
- `knownFor`, old: "what they told him of their worship"; new: "what people who had left the faith told him of their worship". Evidence: ML 2786-2794 (the former Christians "affirmed"); Outline Do not say ("Not 'the Christians told him'").
- `uncertain[1]`, old: "without the deaconesses, the torture or the temples"; new: "without the two slave women, ...". Evidence: Outline Do not say ("Not 'deaconesses' as Pliny's word"); ML 2795-2796 (ministrae); McGiffert's English only.
- `keyWorks[0].about`, same "their worship" fault, and "were not to be sought out" alone left out the punishment; new adds "but were to be punished if reported and proved guilty". Evidence: ML 2811-2816; Outline Do not say ("Trajan forbade persecution").

## The standard
- Layout order: shortDescription, label, knownFor, otherNames, datesNote, placeNote, role, timeline, keyWorks, legacy, uncertain, sources, briefSources, briefReferences, quotationOriginals.
- `datesNote`, old: "Governor of Bithynia from 110 or 111; wrote to Trajan probably within a year"; new: "Around 112. No old source gives the year. McGiffert, an editor, puts ... 110 or 111 ... editors date the two letters 111 to 113." Evidence: Brief Kit Part 1 date rule; EU 19457-19459 (editor's note); ML 2758; brief para 2 ("around the year 112").
- `placeNote`, old: "Bithynia"; new adds the province's meaning: "a Roman province on the Black Sea coast, in what is now Turkey". Evidence: Source_Sheet S2; brief para 2.
- `legacy.remembered[2]` (Rolfe on Suetonius and Pliny's help to him) removed: a modern editor's statement, and the outline leaves Suetonius out (Outline Links, Leave out). It belongs to the `suetonius` story.
- `sources.about`: Rolfe and Harnack removed (modern works), moved to modernWorks below.
- `quotationOriginals`: the 7 spans match the brief's quotation marks. `secondReading` removed from the five of six words or more (Q1, Q2, both Tertullian spans, "disturbed by the great number of martyrs"); "checked at card" given to "our age" (nostri saeculi, ML 2819) and "had killed very many Christians" (plurimos Christianorum interfecisset), both checked against the Latin.
- `briefReferences` unchanged: already covers the brief's paragraphs, including the added citizens and Eusebius sentences.

## Entry fields (for release)
- `teaser`, old: "... what they told him of their worship." New: "A Roman governor whose letter to the emperor Trajan tells how he tried Christians in Bithynia and what people who had left the faith told him of their worship." Evidence: ML 2786-2794; Outline Do not say.
- `dates`, old: "governor from 110 or 111", rests on one editor's guess; new: "around 112" (date rule). `start` 110, `end` 111 and `activeYear` 112 only place the entry and may stay.
- `longDescription`: the settled brief, final newline removed (the census copy used for the check carried it).
- `why`, `relationsSummary`: null in the entry; nothing to change.
- `modernWorks` (null now), one line each, no argument: Arthur McGiffert, translator's notes to Church History 3.33, in Nicene and Post-Nicene Fathers, second series, vol. 1, 1890: "Covers the English of the two letters, the dating of the governorship, and Trajan's reply." Carl Mirbt, Quellen zur Geschichte des Papsttums, 3rd ed., 1911: "Prints the Latin of the two letters, documents 14 and 15." Adolf Harnack, Die Mission und Ausbreitung des Christentums, vol. 2, 2nd ed., 1906: "Covers the Christians of Bithynia and the province." Schanz, Hosius and Krüger, Geschichte der römischen Litteratur, part 3, 3rd ed., 1922: "Covers the two letters among Latin writings." John C. Rolfe, introduction to Suetonius, Lives of the Caesars (Loeb), 1914: "Covers Suetonius's life and his friend Pliny." (Rights: titles and authors only, public domain.)

## Not found
- No held source gives Pliny's birth or death; the card says so already.
- Tertullian's year for the Apology: no held old source gives it; the timeline gives "Under the emperor Severus" with TE 1781-1782.
- The year of Trajan's reply, and of Eusebius, Jerome and Sulpicius: not given in held old sources; given as the record's own time-phrases.
- Mirbt's Latin differs from McGiffert's English at "to punishment" and "deaconesses"; the timeline follows the Latin.

## Timeline check applied

- 1. Period "Christians already in the region": note replaced with the new text citing Pliny's letter (Mirbt 2786-2788).
- 2. Period "A governor's letter from Bithynia", line 1: note cut to "The old sources do not give the year."
- 3. Period "Tertullian answers the ruling", line 1: removed the clause on the translator's note and Kaye; period kept after the citation.
- 4. Period "Eusebius carries it into Greek", line 3: note replaced with "What follows in his chapter is his translation of Tertullian's passage (lines 19556-19560)."
- 5. Period "The chronicle grows the dead", line 2: when, text and note replaced as listed (about 114, consuls Hasta and Piso).
- 6. Period "The story still told in Syriac": "in Pliny's time he condemned ... wrote to Trajan" replaced with "in the time of Pliny, who condemned ... Pliny wrote to Trajan".
- 7. Removed the whole 1890 period (headline, witness, its one line).
- 8. datesNote cut to "Around 112. No old source gives the year."
- 9. uncertain: removed the McGiffert and Harnack dating item.
- 10. uncertain: Trajan's-reply item cut to Tertullian and Eusebius only.
- Not applied: none. JSON parses.

## Entry fields (from the final check)
- `modernWorks`: release writes these two entries with the old titles kept, word for word:
  - `{"title": "Die Mission und Ausbreitung des Christentums, volume 2", "author": "Adolf Harnack", "year": 1906, "note": "Covers the Christians of Bithynia and the province."}`
  - `{"title": "The Life and Works of Suetonius (introduction)", "author": "John C. Rolfe", "year": 1914, "note": "Covers Suetonius's life and his friend Pliny."}`
  - Release writes the other three in the same field form, with titles, authors, years and notes as given above under Entry fields: McGiffert 1890, Mirbt 1911, and Schanz, Hosius and Krüger 1922.

## Final check applied
- Finding 1, period "The chronicle grows the dead", line 2: `text` now "Prosper copies the entry almost word for word, under the consuls Hasta and Piso, without its naming of Tertullian."
- Finding 1, same line: `reference` now ends "lines 49065-49079".
- Finding 2 (`modernWorks`): entered under Entry fields above for release; not applied to the card.
- JSON parses.

## Not applied
- None. Optional notes were not applied.

## Aligned to the brief (Mark's ruling 2026-11-29)

Mark's ruling: keep recording and brief as is; change the card to align, and use "about" if a date is not clear. The brief says (closing paragraph but one): "Historians have argued since whether the reply protected Christians, and Arthur McGiffert, Eusebius's translator, read it as making the faith itself a crime." The card now says that and no more. The brief gives no date from McGiffert and no governorship years, so `datesNote` and the dating `uncertain` item stay as the timeline check left them.

| Field | Old words | New words | Brief sentence it matches |
|---|---|---|---|
| `timeline`, new last period | (removed by timeline check 7) | when "1890"; headline "A translator reads the reply as making the faith a crime"; witness "Arthur McGiffert, Eusebius's translator"; line "Reads Trajan's reply as making the faith itself a crime."; note "Historians have argued since whether the reply protected Christians."; reference "Arthur McGiffert, note to Eusebius, Church History 3.33, npnf201_eusebius-church-history-life-of-constantine.xml, lines 19561-19576" | "Historians have argued since whether the reply protected Christians, and Arthur McGiffert, Eusebius's translator, read it as making the faith itself a crime." |
| `uncertain[6]` | "Whether Trajan's reply protected Christians is argued. Tertullian attacks it yet says it partly blunted the laws, and Eusebius says it checked the persecution to a degree." | "Whether Trajan's reply protected Christians is argued. Tertullian attacks it yet says it partly blunted the laws, Eusebius says it checked the persecution to a degree, and Arthur McGiffert, Eusebius's translator, read it as making the faith itself a crime." | same sentence |

Not restored, because the brief does not say it: the old line's "the early Fathers' reading ... is a mistake", "unlawful religion", "though Trajan advises moderation"; McGiffert's 110 or 111 and the 111 to 113 dates (`datesNote`, old `uncertain[2]`, timeline note on the letter). The 1890 is the year of his edition, kept from the old period. The census card carries the same two changes, with each `secondReading` as it was. `modernWorks` already lists McGiffert with "Covers the English of the two letters, the dating of the governorship, and Trajan's reply." and is unchanged.
