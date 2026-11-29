# Final check: Marcion of Pontus

Review 3 of 3. Person, era 1. The brief is settled and approved; it was not judged or edited, and serves as the reference for the card. Review.md, Revision.md, Outline_Check.md and Timeline_Check.md were not opened.

## Verdict

**FIX.** One blocking card change (bar 27), one optional note. No quote changes. No change to the brief.

## 1. Blind renderings

`Second_Reading_Requests.md` lists no ids. All three quotations of six words or more already hold a `secondReading` from the earlier approved release (the tool marks them CARRIED), and the brief's quotations are unchanged. So there is nothing to render blind in this run.

## 2. The quotes

The brief has six quoted spans. The card has six `quotationOriginals` entries, one for each, and none for a dropped span. Each `modern` equals the brief's wording word for word (the Tertullian line ends in a comma in the brief, where it continues the sentence, and a period on the card; that is punctuation only). Each `printed` wording was checked verbatim at its file and lines.

| # | Our wording (brief = card `modern`) | Printed, at file and lines | secondReading | Verdict | Reason |
|---|---|---|---|---|---|
| 1 | "There is a certain Marcion, from Pontus. Even now he is still teaching the people he has won over. He teaches them to believe in some other god, greater than the Creator." | Μαρκίωνα δέ τινα Ποντικόν, ὃς καὶ νῦν ἔτι ἐστὶ διδάσκων τοὺς πειθομένους, ἄλλον τινὰ νομίζειν μείζονα τοῦ δημιουργοῦ θεόν (Rauschen 729-731): verbatim | minor (carried) | MINOR | "the people he has won over" for τοὺς πειθομένους and the split into three sentences; the sense is the same. |
| 2 | "Separating the law from the gospel is Marcion's own work, and his chief one" | Separatio legis et evangelii pro-/prium et principale opus est Marcionis (Oehler 4337-4338, line break joined): verbatim | same (carried) | SAME | proprium et principale = his own and chief. |
| 3 | "the defenders of Judaism" | the defenders of Judaism (anf03 29252): verbatim | checked at card | SAME | Identical to the print; the brief gives it as Marcion's claim, as Tertullian reports (29249-29255). |
| 4 | "in every race of people" | κατὰ πᾶν γένος ἀνθρώπων (Rauschen 732): verbatim | checked at card | SAME | "throughout every race of men". |
| 5 | "Do you know me?" | Dost thou know me? (anf01 39883): verbatim | checked at card | SAME | Modern form of the same question. |
| 6 | "I do know you: the firstborn of Satan." | I do know thee, the first-born of Satan. (anf01 39883-39884): verbatim | same (carried) | SAME | Modern pronoun and spelling only. |

**Counts:** SAME 5, MINOR 1, MEANING 0. No `secondReading` or `original` needs correcting.

## 3. What changed

The brief is unchanged, so there are no changed sentences to mark. Heard once as the listener, against the card only (bar 27): the card tells nothing the brief contradicts, and repeats no claim the brief does not make. No finding.

## 4. The card

Checked against `Card_Edits.md`, `Card.existing.json` and `Entry.existing.json`, with every timeline line and every new or changed card line re-read at its cited lines.

1. **Edits and their evidence.** Each listed edit is held by its evidence: the new `shortDescription` (brief paragraphs 1 and 2); the two new `legacy` lines (Holl 7464-7473; anf01 41142-41150); the Eusebius source; the four new `uncertain` lines (anf03 23723-23725 for the 115 years, said as the Marcionites' reckoning; anf01 39882-39884 for no place); the corrected `uncertain` line 3 (Rhodo's "mariner", npnf201 29074); line 5 now states the held silence of Justin, Irenaeus and Tertullian in place of Holl's view; line 6 drops Holl's clause; line 2 now reads "who argued from Marcion's own Antitheses" (anf03 29245-29248). No modern opinion, date or identification is stated as content; the one modern work, Holl's edition, goes to the entry's `modernWorks` with a note on what it covers.
2. **Nothing else moved.** Compared field by field with the starting card: `otherNames`, `knownFor`, `datesNote`, `placeNote`, `role`, `keyWorks`, the existing `legacy` lines, `uncertain` lines 1 and 4, the seven existing `sources`, `briefReferences` and every quotation entry's `modern`, `printed`, `work`, `file` and `lines` are word for word. Every field that differs is listed in `Card_Edits.md`.
3. **briefReferences.** Each of the fourteen names something the brief still tells. None to remove.
4. **Census rules.** Card keys are all in the validator's allowed list (`shortDescription`, `briefSources`, `timeline` included); period keys are `when`, `headline`, `witness`, `lines`; line keys `when`, `text`, `reference`, `note`. One `quotationOriginals` entry per quoted span. Each cited file (anf01, anf03, npnf201, Rauschen, Oehler, Holl) is in `sources`. No audit, review or ruling is named. American spelling throughout ("recognize"); "the Jewish people" rule not touched (no "the Jews"). The quotations under six words carry "checked at card"; those of six words or more carry their earlier verdicts.
5. **Not found and clearly wrong.** The not-found items in `Card_Edits.md` are handled as the role says. Nothing clearly wrong is left in, except the timeline line below.
6. **Census entry.** No new entry; no `atlasId`. `teaser`, `dates`, `start`, `end` unchanged and held by the card and brief. The proposed `modernWorks` entry (Holl, 1922) says what it covers, not what it argues; the edition is vendored in `cic/texts/`.
7. **Timeline lines and headlines.** All seven headlines are held by their periods' lines. Every line was read at its cited lines (anf01 13961-13962, 14943-14946, 16131-16136, 33564-33598, 33617-33623, 39849-39851, 39860, 39871-39884, 39970-39971, 39983-39984, 41120-41150, 44907-44917; anf03 21331-21360, 22298, 22488-22555, 22580-22581, 22613-22639, 23734-23770, 24533-24537, 29088-29330, 39599-39601, 40391-40395, 55772-55773; npnf201 22977-22982, 23680-23681, 25259-25304, 28925-29099, 29928-29930, 40473-40474; Rauschen 729-734; Holl 7464-7473). All hold but one.

### Card findings

**BLOCKING (bar 27): a timeline line its source does not hold.** Tertullian says only "The Euxine Sea, as it is called" (anf03 22516); no held line says the Greeks called it so.

- File: `marcion-of-pontus.card.json`, `timeline[0].lines[1].text`
- Old: `Tertullian says Marcion was born in Pontus, on the sea the Greeks called the Euxine, which is the Black Sea.`
- New: `Tertullian says Marcion was born in Pontus, on the sea called the Euxine, which is the Black Sea.`

**Note (optional).** The shipmaster note says "no held source says he owned ships or was rich", but a held file, the Eusebius translator's note at npnf201 29079-29082, says he "was a rich man". That note is modern, not an old source, so the card's point stands; the exact change makes it say so, in the card's own phrase ("No old source held") used in `uncertain`.

- File: `marcion-of-pontus.card.json`, `timeline[0].lines[2].note`
- Old: `The word is shipmaster; no held source says he owned ships or was rich.`
- New: `The word is shipmaster; no old source held says he owned ships or was rich.`

### Entry fields

No change needed to `teaser`, `dates`, `start` or `end`. The `modernWorks` entry for Holl's edition may be applied as listed.
