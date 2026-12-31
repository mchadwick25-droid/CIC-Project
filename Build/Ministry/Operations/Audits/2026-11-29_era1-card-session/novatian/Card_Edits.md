# Card edits: Novatian

Card: `novatian.card.json`, from `Card.existing.json`. Field order follows Stage Two Kit section 1 (short description, then the old sources under the text, then the menu). The scratch census copy (the card, the brief as `longDescription`, and the entry changes below) passes `tools/validate-census.mjs --skip-quotes` except the three `secondReading` entries left out on purpose (below). The full quote check could not run (the process was killed for memory); I checked the card's three quoted spans in prose against the cited files by hand, and all stand.

## New

- `shortDescription`: written fresh; two sentences. Evidence: brief, lines 1-5 (elder, On the Trinity, rival election in 251, would not take back to communion, pardon left to God).
- `briefSources` (8): old texts the brief draws on, each with an existing file under `cic/texts/`: On the Trinity (ANF), Epistle 30 (EP, Latin), Cyprian Epistles 51 and 72 (ANF), Eusebius VI.43 and 45, Dionysius to Novatus (ANF6, Salmond), Socrates (I.10, I.13, IV.28, VII.11), Sozomen I.22, Nicaea canon 8. Evidence: brief paragraphs and `briefReferences`.
- `timeline`: 9 periods, 47 lines; each line has its reference (file and line) and is drawn from Excerpts.md, Source_Sheet.md or the outline, with the cited lines re-read in `cic/texts/`. Dated only as the date rule allows: 250, 251, 325 (Widely Accepted years), "About 384" (editor's introduction to Ambrose, AMB 1183-1185), "About 422" (Socrates: Boniface three years, then Celestine; editor's note dates Boniface 418, SOC 19285-19289), "In the reign of Valerian" and "In Socrates's own day" (Socrates's own phrases); the rest "Date unknown" or the record's own phrase ("Thereupon", "When he was disturbing the Roman brotherhood", "Soon after, Cornelius says", "After his ordination"). Period witnesses named once at the head for Cornelius's letter, Socrates on Nicaea and Rome; notes only where a line differs. Lines hold only what the sources say; contested charges are given as the witness's.
- `keyWorks`: third work added, the Letter of the Roman clergy (Epistle 30), which the brief quotes. Evidence: EP 7570-7574; ANF 31709-31722, 31820-31827.
- `briefReferences`: five added for what the brief now draws on: certificates and Decius (ANF 33691-33708; SOC 14069-14072); Cornelius's election (ANF 33573-33574, 33981-33984); the confessors and Cornelius's gibe (EUS 38383-38397, 38514-38515); On the Trinity (ANF 60470-60472, 62903-62911, 63261-63265); Lardner's remark, behind "almost all we know comes from the men who fought him" (ANF 60305-60308).
- `sources.about`: title of the Cyprian entry widened to Epistles 40, 45, 66 and 72, since the timeline cites Epistles 45 and 66 (ANF 32969-32984, 37258-37264).

## Clearly wrong

- `uncertain`, three simple bishops: old "had three simple Italian bishops shut in with him"; new "shut in with certain chosen men like himself". Evidence: Cornelius says the three "were shut up with certain selected men like himself" (EUS 38528-38531); the outline lists this under the card.

## The standard

- `knownFor`: old "A Roman presbyter, author of On the Trinity, who was made a rival bishop in 251 and refused to readmit those who had denied the faith." New: elder glossed, the book explained, "rival bishop" explained (against Cornelius, already chosen), and "refused to readmit" becomes "would not take back to communion", as the brief has it. Evidence: Part 1 (Explain it); Outline Words to explain; Do not say (D4).
- `role`: old "Presbyter, theologian and rival bishop"; new "Presbyter (an elder of the church), writer and rival bishop of Rome". Evidence: Outline Words to explain (presbyter); "theologian" is a modern label, the sources call him presbyter and writer.
- `datesNote`: added "The sources used here give neither his birth nor his death year; Socrates places his death in the reign of Valerian" (SOC 14132-14133; HARN 22550-22551 says his death date is not known for certain). 251 kept.
- `keyWorks`, On the Trinity: old "the rule of faith on Father, Son and Spirit, which McGiffert calls 'both able and orthodox'"; new gives what the book argues, with the modern verdict out (the verdict stays under Open questions). Evidence: ANF 60470-60472, 62903-62911.
- `keyWorks`, On the Jewish Meats: old "...which Cleveland Coxe thinks was written during the persecution of Decius"; new "a letter on the Jewish food laws, written to a congregation from which he was absent". The editor's date is out (it stays under Open questions). Evidence: ANF 63741-63745.
- `legacy.traces[0]`: old "...lasted, McGiffert says, into the sixth century"; new "lasted for centuries; the editors differ on how long (see Open questions)". Evidence: Do not say (D9); the last `uncertain` item already holds both views.
- `sources.about`: Harnack's Chronologie removed; it moves to the entry's `modernWorks` (below). `briefReferences` still cite its lines.
- `quotationOriginals`: the four entries kept, matching the brief's four quoted spans word for word; no entry for a span the brief no longer quotes (the second sentence of Quote 1 is gone). `secondReading` left out of the three of six words or more (Quote 1, Quote 2, Quote 3), for release to set; "the pure" (two words) is "checked at card". These three are the only validator errors on the scratch copy.

## Entry fields

- `teaser`: old "A Roman presbyter, author of On the Trinity, who was made a rival bishop in 251 and refused to readmit those who had denied the faith." Proposed: "A Roman elder and writer of On the Trinity, a book on what the church believed of Father, Son and Spirit, who in 251 was made bishop of Rome against Cornelius and led a church that would not take back to communion those who had denied the faith." Evidence: Part 1 (Explain it), brief, new `knownFor`.
- `modernWorks`, new: [{"title": "Chronologie der altchristlichen Litteratur, vol. 2", "author": "Adolf von Harnack", "year": "1904", "note": "Dates and sorts the early Christian writings, among them Novatian's books and the question of when he died."}]. Moved from the card's `sources.about` word for word (title, author, year). Harnack's 1904 text is public domain.
- `dates` ("rival bishop 251"), `start`/`end` 251: unchanged. The entry holds no `why` or `relationsSummary`.

## Not found

- A held old source for "about 257" as the year of Dionysius's letter to Dionysius of Rome (existing `uncertain` item "Dionysius of Alexandria, writing about 257"): left in place; the timeline line is "Date unknown".
- An old source fixing the year of the letter to Novatian (McGiffert's note gives 251, EUS 38903-38909) and of the Roman council of sixty bishops (McGiffert's note, EUS 38273-38284): both timeline lines carry Eusebius's own phrase, with the editor's reckoning in the note.
- Dates for Cyprian's Epistles 40, 45, 51, 66 and 72, and for On the Trinity and On the Jewish Meats: none held; "Date unknown".
- A year in an old source for Decius's persecution or the letter of 250: given as Widely Accepted, as the brief does.
- Existing `uncertain` claim that Valesius, followed by most later writers, held Socrates only impartial: held at SOC 1034-1037 (Zenos's introduction: Valesius, followed by most of the more recent writers, puts it down to Socrates's extreme impartiality). Left in place.
- Existing `uncertain` opening that Robert Wallis said much of what is known comes from enemies: held: Wallis, ANF 60360-60363 ('much of our information in regard to Novatian are to be got only from his enemies, the Roman bishop and his adherents'); Lardner's remark, quoted by Coxe, ANF 60300-60308. Left in place.
- Whether the old man of Socrates I.10 is Auxanon: Socrates names Auxanon as his informant (SOC 3855-3857) but I.10 does not name him; the timeline keeps the two statements apart.

## Timeline check applied

- 1: Moved the "dogmatist" line to the 251 period after the oaths line, with new text.
- 2: Jewish Meats note now "No Latin of this book is held; the English is Wallis's."
- 3: 251 bishop line note changed to the Cornelius, Cyprian and Socrates wording.
- 4: Synod line text changed to "declared outside the church ... cared for and called to repentance".
- 5: Moved the Cathari line to the 251 period before the synod line, when "Date unknown", with "Eusebius says that".
- 6: After 251 line 1 now reads "not be given the sacraments ... leave their pardon to God."
- 7: Valerian note "Coxe says" changed to "Wallis, his translator, says".
- 8: Ambrose period and line when "Date unknown"; note reworded.
- 9: Celestine period and line when "In Celestine's time"; note reworded.
- 10: Cyprian entry title now "45, from Cornelius to Cyprian".
- 11: Last briefReferences entry replaced with the Coxe and Wallis wording.
- 12: Uncertain item "Coxe says" changed to "Wallis, his translator, says".
- 13: Not found Valesius entry replaced with the held SOC 1034-1037 wording.
- 14: Not found Wallis entry replaced with the held ANF 60360-60363 wording.

## Final check applied

- Change 1: `uncertain[14]` now reads "Dionysius of Alexandria, writing to Dionysius of Rome, then a presbyter, charges Novatian with impious teaching concerning God."
- Change 2: `quotationOriginals[3]` lost `original`, `originalFile` and `originalLines`; its `uncertain` reworded as given.
- Change 3: Schwartz-Mommsen Eusebius Greek file added at end of `sources.about`.
- Entry fields: the check proposes no new entry-field wording (those in this file pass); nothing added.

## Not applied

- None; every old text was found. Optional notes (headline, datesNote period) not applied.
