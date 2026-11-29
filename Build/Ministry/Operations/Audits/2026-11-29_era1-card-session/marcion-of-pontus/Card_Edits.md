# Card edits: Marcion of Pontus

Card written to `marcion-of-pontus.card.json`. Checked with `tools/validate-census.mjs --skip-quotes` on a scratch census copy (0 errors). The full quotation check was killed for lack of memory and was not completed; the printed wordings and line ranges of `quotationOriginals` are unchanged from the existing card. Every cited line of the timeline was re-read in its file.

## New (the brief and the layout bring them)

- `shortDescription` (new, fresh): "Marcion taught at Rome, in the middle of the second century, that the God who made the world was not the Father of Jesus. He kept a Scripture of his own, one Gospel and Paul's letters, and founded churches that spread far; everything we know of him comes from the writers who answered him." Evidence: brief paragraphs 2 and 1; Outline essence.
- `briefSources` (new): six old editions the brief draws on: Justin, First Apology (ANF vol. 1); Irenaeus, Against Heresies (ANF vol. 1); Tertullian (ANF vol. 3); Justin, Greek (Rauschen); Tertullian, Latin (Oehler); Epiphanius, Greek (Holl). All files exist under cic/texts/. Evidence: brief; `briefReferences`.
- `legacy.traces`, added: "Epiphanius of Salamis, about two centuries later, says the Marcionites were still found from Rome and Italy through Egypt, Syria and Cyprus, and even in Persia." Evidence: brief paragraph 5; EPI 7464-7473.
- `legacy.remembered`, added: "Irenaeus of Lyon argued that the Gospel is fourfold, and named Marcion among those who make it fewer." Evidence: brief paragraph 6; ANF 41142-41150.
- `sources.about`, added: Eusebius, Church History, passages on Marcion and the Marcionites (npnf201), for the timeline's lines from Rhodo, Theophilus, Philip, the martyrs and Polycarp.
- `uncertain`, added four lines: no year held (Source_Sheet N1); Irenaeus gives no place for the Polycarp meeting (M8); the 115 years is the Marcionites' own reckoning (D2, T 23723-23725); no held source counts the letters of Paul he kept (M5, B4).
- `quotationOriginals[0]` ("Do you know me?"), `uncertain` added: Eusebius's version, Knowest thou us, and the translator's note on other manuscripts (D5; EUS 22977-22982).

## Clearly wrong (a held source contradicts)

- `uncertain` line 3. Old: "Several life details rest on Tertullian alone: the shipmaster, the money cast out with him, and the late offer to repent." New: "Several life details rest on Tertullian alone: the money cast out with him and the late offer to repent." Evidence: Rhodo, quoted by Eusebius, also calls him the mariner (EUS 29074-29086; S5), so the shipmaster does not rest on Tertullian alone.

## The standard

- `timeline` (new): 7 periods, every line with its reference and file lines. Dates: no year is held for any event, so lines say "Date unknown" or give the record's own phrase (In the time of Hyginus; In Anicetus's time; In Eleutherus's time; While Marcion lived; Tertullian's time, some sixty years after Marcion; Two centuries after Marcion). The sixty years follows the editor's date for Against Marcion I (T 22488-22489) as the brief does; no year is given. The Black Sea gloss and Upper Egypt (for the Thebaid) follow the brief and Outline.
- `quotationOriginals`, `secondReading`: "same" changed to "checked at card" for the three quotations under six words: "Do you know me?", "the defenders of Judaism", "in every race of people" (not for "I do know you: the firstborn of Satan.", which has eight words and keeps "same"). Evidence: card.md; validator BLIND_MIN_WORDS 6.
- `uncertain` line 5. Old: "...and at more length by Epiphanius. Karl Holl, who edited Epiphanius's Greek, thought Tertullian's silence spoke against the story." New: "...and at more length by Epiphanius. Justin, Irenaeus and Tertullian do not tell it in the passages the brief draws on." Evidence: a modern editor's view comes out (Brief Kit Part 1); the new sentence is true of the held lines (Source_Sheet D3, M-entries).
- `uncertain` line 6. Old: "...names the city of Sinope; Holl notes that the one other early writer to name it copied him." New: "...names the city of Sinope." Evidence: Holl's view comes out; the clause on a copying writer is also not found in any held line (EPI 7499-7510 do not say it).
- Field order follows the layout: shortDescription, knownFor, otherNames, datesNote, placeNote, role, timeline, keyWorks, legacy, uncertain, sources, briefSources, briefReferences, quotationOriginals.

## Kept as they were

otherNames, knownFor, datesNote, placeNote, role, keyWorks, the existing legacy lines, uncertain lines 1, 2 and 4, `sources` (existing seven entries), `briefReferences` (each re-read), and the quotation entries' printed wording, work, file and lines.

## Not found

- uncertain line 2: "Tertullian, who read Marcion's own books". No held line says Tertullian read his books; he reports the Antitheses and a letter (T 22580-22581, 29245-29248). Left in place.
- The old claim that Tertullian's silence tells against the bishop's-son story was Holl's reading (EPI 7503-7505), not a held old source; removed above, not replaced by a claim of the same kind.
- The Rhodo date ("later in the second century", Source_Sheet) and an Apelles "one principle" line: not in the lines checked; left out of the timeline.
- Any year for Marcion's arrival at Rome, expulsion or death: none held (N1).

## Entry fields

- `teaser`: "A teacher at Rome who held that the God of the law was not the Father of Jesus, and whose own churches spread widely." Repeats no claim the brief drops; no change.
- `dates`, `start`, `end`: "taught at Rome, mid-2nd c.", 150, 150. Map placing only; the datesNote follows the date rule; no change.
- `why`, `relationsSummary`: not in `Entry.existing.json`; none to check.
- `modernWorks` (new, for release to confirm): Karl Holl (ed.), Epiphanius, Panarion haer. 34-64, Epiphanius Werke vol. 2, Die griechischen christlichen Schriftsteller, 1922. One line: Greek text of Epiphanius, with the editor's notes on his account of Marcion's origin and on the Roman bishops. The outline used its notes to clarify the late bishop's-son story (D3) and Epiphanius's dating (D4). No modern work is now listed under the card's `sources`, so none moves.

## Timeline check applied

- 1. Reworded the Marcionites note on "Says his first faith was the church's own..." to "Elsewhere Tertullian asks what if the Marcionites deny it, and do not acknowledge the letter (lines 29243-29246)."
- 2. Luke line now reads "Tertullian says he seems to have singled out Luke for his mutilating."
- 3. Five-books line now reads "the text we have is his third version of the work, superseding the second."
- 4. Moved the period "One church with Rome, then cast out" to follow "Justin names him to the emperor"; changed the Anicetus note to "see the period One church with Rome, then cast out."
- 5a. Moved the period "His churches spread and lasted" to be the last period.
- 5b. Moved the Polycarp line (In Anicetus's time) from "The church answers him" to straight after "Marcion flourishes at Rome, under Anicetus, the tenth bishop."
- 5c. Renamed the headline to "Cerdo at Rome, Marcion after him, and Polycarp's visit".
- 6. `uncertain` line 2: "Tertullian, who argued from Marcion's own Antitheses,".
- 7. `quotationOriginals[0].uncertain`: "recognise us" to "recognize us".
- 8. In this file, "8 periods" changed to "7 periods".
- Not applied: the Sinope/Holl `uncertain` line 6 old/new under "Checked and held" (old text with the Holl clause is not in the card; the card already ends at "names the city of Sinope.").

## Final check applied

- `timeline[0].lines[1].text`: "on the sea the Greeks called the Euxine" changed to "on the sea called the Euxine" (blocking, bar 27).

Entry fields: Final_Check.md words no new entry-field change (the Holl `modernWorks` entry stands as already listed above).

## Not applied

- Optional note on `timeline[0].lines[2].note` ("no old source held"): optional, not applied as instructed.
