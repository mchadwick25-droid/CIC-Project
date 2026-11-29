# Final check: Hermas (review 3 of 3)

Kind: person, era 1. The brief is settled and unchanged; it is the reference for the card. Not opened: Review.md, Revision.md, Outline_Check.md, Timeline_Check.md.

## Blind renderings

Written from `Second_Reading_Requests.md` before the brief, the key or the card was read.

**hermas-01** (`anf02_...xml` 1298-1299, Crombie's English). "When you were rich, you were useless. But now you are useful, and fit for life."

**hermas-02** (`anf02_...xml` 1990-1994, Crombie's English; the editor's footnote on immersion inside line 1992 is not part of the passage). "Sir, I have heard some teachers claim that there is no repentance other than the one that happened when we went down into the water and received forgiveness of our earlier sins."

**hermas-03** (`routh1846.txt` 22081-22084, Latin). "And so it ought indeed to be read, but it cannot be made public to the people in the church, either among the prophets, whose number is complete, or among the apostles, to the end of time."
Scan: line 22081 begins with the margin number "20" fused to "ejus". The manuscript's "se publicare" is printed with the editor's correction "(for. sed publieari)"; "publieari" is a scan fault for "publicari" (the reading I followed, and the one `tools/quote_scan_readings.json` registers). "completum" carries the editor's correction "(for. completos)", which I followed. Otherwise the lines read clearly.

## The quotes

| id | brief = card `modern` | verdict | reason |
|---|---|---|---|
| hermas-01 | yes, word for word | SAME | Same sense; "of no use" for "useless", and the sentence split, change nothing. |
| hermas-02 | yes, word for word | SAME | "Say this" and the split into two sentences keep the claim; "past sins were forgiven" equals "received remission of our former sins". |
| hermas-03 | yes, word for word | MINOR | The quotation is the head of a longer sentence; it leaves off "to the end of time" and the prophets and apostles, which the brief's lead-in ("too recent to stand with the Scriptures") and the card's `uncertain` carry. "Read out" is a fair plain word for *publicari*. A listener takes the same verdict. |

Counts: SAME 2, MINOR 1, MEANING 0.

Card `secondReading` values for release: quotationOriginals[0] "same"; quotationOriginals[1] "same"; quotationOriginals[4] "minor". No `original` needs correcting.

Printed wordings, each checked at its file and lines:
- [0] `anf02` 1298-1299: verbatim.
- [1] `anf02` 1990-1994: verbatim, the footnote at 1992 left out.
- [2] `anf02` 2022, "for with difficulty will he live.": verbatim. Its `uncertain` (Vatican and Palatine Latin add "to God") matches the note at 2022-2023.
- [3] `anf01` 46864, "Truly, then, the Scripture declared, which says,": verbatim.
- [4] `routh1846` 22081-22084: verbatim, except that the card prints "sed publicari" where the scan reads "sed publieari". That scan fault is registered in `tools/quote_scan_readings.json` (line 22082), so the printed wording follows the project's declared reading; the English print (`anf05` 60180-60185, with its note "Reading 'sed publicari' for 'se publicare'") confirms it. `englishPrinted` is verbatim at 60180-60185.
- [5] `anf04` 9330-9331: verbatim. `original` "illo apocrypho Pastore moechorum" at `oehler1853` 74596-74597 reads "illo apocrypho Pastore / moecbomm^", a scan fault registered as "moechorum" in `tools/quote_scan_readings.json`.

The three marked "checked at card", against original and print:
- "with difficulty will he live." Equals the print; the Greek *dyskolōs zēsetai* says the same. Holds.
- "the Scripture declared" Equals the print; Irenaeus's "pronuntiavit Scriptura" (Greek in Eusebius 5.8, "eipen hē graphē") says the same. Holds.
- "the Shepherd of adulterers" Equals the print and *Pastore moechorum*; "apocryphal" falls outside the span, and the brief's "scorned the book as" keeps the force. Holds.

## What changed (brief)

The brief is unchanged, so no sentence is marked. Heard once as the standard's listener against the card (bar 27): the card's shortDescription, knownFor, legacy and timeline tell nothing the brief contradicts, and nothing the brief tells is missing from `briefReferences`. No finding.

## The card

Checked with `Card_Edits.md` and `Card.existing.json`, against the cited lines.

1. **Edits justified by evidence.** shortDescription, knownFor, datesNote, legacy (both traces lines and the Eusebius and Athanasius additions), and the new uncertain items each stand on their cited lines or on the brief. All 57 timeline lines and nine headlines were read against their cited lines (Vision 1-5, Commandments 1 and 4, Similitude 10, Muratorian list in both prints, Liberian Catalogue 66660-66662, Irenaeus 46864-46869, Eusebius 5.8, 3.3 and 3.25, Clement 31436-31440 and 33172-33188, Tertullian On Prayer 58560-58573 and On Modesty 7182-7189, 8132-8144, 9329-9331, Origen 23580-23584 and 32405-32408, Athanasius 16154-16161 and 68817-68824, Rufinus 58139-58143, Jerome 39619-39629, the Sinaitic Codex notes 576-579, 14826-14829, 67083-67085). Each holds. One claim does not (finding A).
2. **Nothing else moved.** otherNames, placeNote, role, keyWorks and briefReferences are word for word; the two `sources.about` additions and every changed field are listed. quotationOriginals differ from the starting card only in `secondReading`, as listed.
3. **briefReferences.** Every item is still told by the brief.
4. **Census rules.** All keys allowed; no `briefLength`. Six `quotationOriginals`, one per quoted span in the brief, none for a dropped span. Every file cited in the timeline and quotations is in `sources`. No audit, review or ruling named. American spelling in card prose ("favours" stands only inside Crombie-era print quoted verbatim). The Muratorian quotation, rendered from the Latin, carries its original.
5. **Items sent to the card.** The Outline's Leave out sends "the textual history: Simonides, the Athos leaves, the Palatine and Vatican versions, the Ethiopic" to the card. The Palatine and Vatican variants and the Sinaitic copy are on it; the Athos copy, its lost and recovered leaves, the missing Greek of the ending and the Ethiopic version are not (finding B). The stages of composition, also sent, are a modern view and rightly appear only as what Duchesne's `modernWorks` note says the work covers.
6. **Entry fields.** dates "Second century" follows the brief and the Outline's Do not say; teaser says no more than the new knownFor and the brief; the four `modernWorks` are held in `cic/texts/`, each note says what the work covers. No new entry, so no `atlasId`.
7. **Timeline lines and headlines.** Held, as in 1.

### Finding A (BLOCKING, bar 27 and bar 3)

`uncertain[2]` says Eusebius and Jerome give the Romans identification as "a report that goes back to Origen". No held old source says so: Eusebius 3.3 (14735-14754) and Jerome 10 (39619-39626) do not name Origen, and Origen's Commentary on Romans is not held. The tracing rests only on McGiffert (14793-14795) and Crombie.

- File: `Build/Ministry/Operations/Audits/2026-11-29_era1-card-session/hermas/hermas.card.json`, `uncertain[2]`
- Old: `Eusebius and Jerome say he was the Hermas whom Paul greets in Romans, a report that goes back to Origen.`
- New: `Eusebius and Jerome say he was the Hermas whom Paul greets in Romans.`

### Finding B (BLOCKING, bar 27: an item the outline sent to the card left off)

- File: `hermas.card.json`, `uncertain`: insert a new item directly after the Rhoda item ("In the text F. Crombie translated, ...").
- New item: `How the text came down. For a long time the book was known only in Latin. In the nineteenth century a Greek copy from Mount Athos came to light: the last of its ten leaves is lost, three went to the University of Leipzig, and the other six were known only through a faulty transcription until they were found again at Mount Athos in 1880. No Greek copy holds the end of the book. An Ethiopic translation also survives.`
- Evidence: `npnf201_eusebius-church-history-life-of-constantine.xml` 14819-14843 (Latin only "until recent years"; the Athos manuscript; ten leaves, the last lost, three sold to Leipzig, six transcribed faultily; the six found again by Lambros in 1880; "still without any ms. authority for the Greek text of the close of the work"); `anf02_...xml` 568-579 (known long only in Latin; the Athos manuscript; the Ethiopic translation). A modern find is told as an event (Part 1). Both files are already in `sources`.

### Notes (optional)

1. `Card_Edits.md`, Not found, first item still says legacy.remembered keeps "Origen used it as inspired"; the card now reads "Origen quoted it for its teaching", which holds (23580-23584). The card is right; the edit list's line is stale.
2. The P5 headline "Written in Rome while his brother Pius was bishop" is framed by its `when` ("by two old accounts") and `witness`, and `uncertain` gives the Romans identification beside it; no change needed.

## Verdict

**FIX.** Two card changes, A and B above, each exact. Quotes: SAME 2, MINOR 1, MEANING 0. The brief needs nothing.
