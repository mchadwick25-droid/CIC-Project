# Card edits: Polycrates of Ephesus

Card: `polycrates-of-ephesus.card.json` (from `Card.existing.json`). Checked with `tools/validate-census.mjs` on a scratch census copy outside the repository (card in place, `longDescription` the brief, `teaser` as proposed below): 0 errors. Files are under `cic/texts/`; EUS = `npnf201_eusebius-church-history-life-of-constantine.xml`.

## New

| Field | Old | New | Evidence |
|---|---|---|---|
| `sources.about` | Eusebius, Hefele, Jerome, Socrates | Added Eusebius, Life of Constantine III.18-19 (EUS); Hippolytus, Refutation VIII.11 (`anf05_...xml`); Nicene letter and canons of Antioch and Laodicea (`npnf214_...xml`); Jerome's Chronicle; Abelard (PL 178); Thomas Smith (1680); Nikodemos, Synaxaristes (1900 edition) | The brief's last paragraph (Hippolytus, Nicaea, later councils); the timeline lines that cite them (EUS 64606-64609, 64678-64681; HIP 13066-13094; COU 6400-6406, 9438-9449, 10713-10717; JCH 43388-43397; ABE 130335-130344; SMI 1936-1940; SYN 12048-12056) |
| `legacy.remembered` | 3 lines | Added Hippolytus's listing, Nicaea and the later councils, and the later writers' use of the letter | Brief paragraph 6; Source_Sheet I1, I2 |

`quotationOriginals`: unchanged. The brief quotes two spans (EUS 31324-31326, 31396-31400); each has one entry, each rendering as the brief has it, each printed wording re-read in its lines. Both keep `secondReading` "same" from the earlier check; release resets it.

## Clearly wrong

None. Nothing in the old card is contradicted by a held source or by the brief.

## The standard

| Field | Old | New | Evidence |
|---|---|---|---|
| `shortDescription` | none | One fresh two-sentence description: bishop of Ephesus in the Roman province of Asia, led Asia's bishops in keeping Easter on the day of the Jewish Passover; answered Victor's pressure for one custom in a letter naming the apostles and martyrs buried in Asia, and refused | Brief paragraphs 1-4 |
| `timeline` | none | Eleven periods, 45 lines, each with its file and lines in `reference`; undated lines read "Date unknown" or the record's own phrase ("In Victor's time"); dated only "About 189" (Eusebius's tenth year of Commodus, counted by McGiffert, EUS 31003-31005), 325 and 341 (Widely Accepted, notes say so), and centuries where the outline or a file heading gives them | Excerpts.md, Source_Sheet S2, S4, E1-E8, L1-L6, I1-I4, D1-D2, Outline |
| `briefSources` | none | Polycrates's letter, Eusebius (Church History III.31, V.22-24), Eusebius (Life of Constantine III.18-19), Hippolytus VIII.11, Antioch canon 1; each with file | Brief paragraphs 1-6; Outline Quotes, What came of him |
| `knownFor` | "...keeping Easter on the fourteenth day of the moon..." | "...keeping Easter on the day of the Jewish Passover, whatever day of the week it fell..." and "Roman province of Asia" | Part 1, Explain it; brief paragraph 2 (the phrase is unexplained in the old words) |
| `keyWorks[0].about` | "the Asian custom of Easter, the great lights buried in Asia..." | "Asia's custom of keeping Easter on the day of the Jewish Passover, the apostles and martyrs buried in Asia..." | Part 1, Explain it; brief paragraphs 1, 4 |
| `legacy.traces` | McGiffert: leader of the bishops of Asia and "the leading opponent of Bishop Victor of Rome." | The letter survives only in the two passages Eusebius quotes, Book 3 chapter 31 and Book 5 chapter 24 | Modern view stated as the card's content comes out; EUS 31104-31106 (McGiffert's note), 19072-19079, 31310-31316 |
| `legacy.remembered[2]` | McGiffert says the praise of Eusebius and Jerome shows how far the Easter question had been buried before their time. | Moved to `uncertain` unchanged in sense | Part 1: a modern work is not a witness; EUS 31120-31123 |
| `sources.about[0].title` | "...chapters 22 to 25, with McGiffert's notes" | "...chapters 22 to 25" | A modern work is not listed among the old sources |
| `sources.about` Hefele | listed | Removed; moves to the entry's `modernWorks` (below) | card.md, modern works |
| `uncertain` | 6 items, kept word for word | Added 6: Duchesne on Victor drawing back (DUC 10638-10639); "sixty-five years in the Lord" as age or years as believer (EUS 31396-31398; Source_Sheet L5; Jerome JER 40410, Hefele HEF 20361); which sees his relatives held, and Hefele's "of Ephesus" (EUS 31387; Source_Sheet D4); the label Quartodeciman as a later label (EUS-ed 31190-31194); Socrates on the apostles and Victor's zeal (SOC 16219-16228; Source_Sheet I4); McGiffert's praise reading | As cited |

## Not found

- None of the card's old claims is unsupported.
- No timeline line was dropped for want of a source. Not written, because no held source fixes them: any year for the synods or the letter (Outline D5; McGiffert says 198 has "no particular authority", EUS 31241-31247); the date of Polycrates's death or grave (EUS 31099-31101, 31185-31187; held as a "date unknown" line).
- Duchesne's line is in an OCR scan (`duchesne_...tome1...1907.txt` 10638-10639, "Tevint" for "revint"); the card gives only its sense, as a modern view under `uncertain`, and prints no wording from it.

## Entry fields (release applies those the final check passes)

- `teaser`: old "Bishop of Ephesus who led the bishops of Asia in keeping Easter on the fourteenth day of the moon, and defended the custom in a letter to Victor of Rome." New: the card's `knownFor` ("Bishop of Ephesus who led the bishops of the Roman province of Asia in keeping Easter on the day of the Jewish Passover, whatever day of the week it fell, and defended the custom in a letter to Victor of Rome."). Reason: Part 1, Explain it; saying no more than `knownFor` and the brief.
- `dates` ("bishop under Victor of Rome"), `start`, `end`, `activeYear`: no change; they follow the date rule (Source_Sheet S2).
- `longDescription`: release sets it from the revised brief (final newline removed). The scratch run used it.
- `modernWorks` (new; title and author word for word as the old card gave them, no year held beyond the file name, no url):
  - "A History of the Councils of the Church, volume 1", Charles Joseph Hefele (moved from the card's `sources.about`; used for whether Victor's break took hold and the councils).
  - The Church History in English with notes: "Nicene and Post-Nicene Fathers, second series, volume 1", Arthur Cushman McGiffert (translator and editor), 1890 (Source_Sheet, EUS description). Used to clarify the old text (the leaven, Osrhoene, the date of Victor, the two Philips). Title and 1890 are as the sheet gives them; the publisher is not held, so none is listed.
  - Duchesne's *Histoire ancienne de l'Eglise*, volume 1, third edition 1907, is cited only as a view under `uncertain`; the outline did not use it to clarify or find an old text, so it is not proposed for `modernWorks`.
- `why`, `relationsSummary`: the entry holds neither; nothing to change.
- Connections left out, as asked.

## Timeline check applied

1. Bar 27: leaven line reference lines changed from 31392-31394 to 31387-31394.
2. Bar 3: removed the McGiffert note (31407-31409) on the bishops of Asia at Victor's desire.
3. Bar 9: Philip line now reads "whom he calls one of the twelve apostles".
4. Bar 3: removed the McGiffert "gradually healed" note on the unknown end of the break.
5. Bar 3: removed the McGiffert note on Eusebius's diligence (19086-19090).
6. Bar 1: removed the sentence "The chapter title, The Quartodecimans, is a later label." from the Hippolytus note.
7. Bar 27: period "What later writers made of the letter" `when` changed from "Date unknown" to "Late fourth century onward".
8. Bar 27: moved the period "At Rome, the fourteenth day is set among the heresies" before "Eusebius keeps the letter".
9. Bar 27: moved the Jerome Chronicle (fourth year of Severus) line to the end of "Bishops meet in many places; Asia holds to its custom".
10. Added Jerome's Latin Lives 45 (PL23, 55121-55122) to `sources.about`; new `sources.about` entry: Jerome's Latin *Lives* 45 (PL23), cited by the timeline note at PL23 55121-55122.

Not applied: none.

## Final check applied

1. C1: timeline "Polycrates writes to Victor and the church of Rome": "the least of them" changed to "the least of those he writes to".
2. C2: `legacy.remembered[4]` reworded to the graves of the apostles in Asia (Abelard for Philip and his daughters; Smith and the Synaxaristes for John's death).

Entry fields from the final check: none (the entry-field changes in this file were passed as listed; release applies them).

## Not applied

None. Optional notes N1-N3 left unapplied by instruction.
