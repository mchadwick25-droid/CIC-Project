# Final check (review 3 of 3): Pliny the Younger

Kind: person, era 1. The brief is settled and approved; it is the reference for the card and is not re-judged here. Card brought into the new layout this session.

## Blind renderings

Rendered from `Second_Reading_Requests.md` before the brief or the card was read.

- **pliny-the-younger-01** (Mirbt 2777-2779, Latin). "Those who confessed, I questioned a second and a third time, threatening punishment. Those who persisted, I ordered to be led away. For I had no doubt that, whatever it was they were admitting, their stubbornness and unbending obstinacy certainly ought to be punished." The scan is clear. *Duci* is "to be led off"; the Latin does not add "to punishment" or "to death".
- **pliny-the-younger-02** (Mirbt 2811, 2816, Latin; the sentence runs over a page break and a running head at 2814). "They are not to be sought out. If they are reported and proved guilty, they are to be punished." The scan is clear.
- **pliny-the-younger-03** (Oehler 11728, Latin). "What a ruling, thrown into confusion by necessity!" The scan is clear except for a note mark after *necessitate*.
- **pliny-the-younger-04** (Oehler 11728-11730, Latin). "It says they are not to be searched for, as though innocent, and it orders them to be punished, as though guilty. It spares and it rages; it looks away and it punishes." The subject is the ruling (*sententia*). The scan is clear except for note marks.
- **pliny-the-younger-05** (Eusebius, NPNF 19449, printed English). "troubled by the large number of martyrs". The printed line reads "disturbed by the great number of martyrs," cleanly.

## The quotes

Each wording stands word for word in the brief and equals its card entry's `modern`. Each `printed` wording was read at its file and lines and is verbatim (Q1 at NPNF 19472-19476 inside the cited 19471-19476; Q2 at 19526-19527; "our age" at 19533; Q3 and Q4 at ANF 1583-1587, dash included; Q5 at 19449; Jerome at 42247-42248, the line-end hyphen in "plu-rimos" joined). Each `original` was read at its lines and matches.

| id | verdict | reason | secondReading |
|---|---|---|---|
| pliny-the-younger-01 | SAME | "held firm" for *perseverantes* and "surely deserved punishment" for *certe ... debere puniri* say what the Latin says; it follows the Latin, without McGiffert's added "to punishment". | same |
| pliny-the-younger-02 | SAME | "hunted out" for *conquirendi* is the same sense as "sought out". | same |
| pliny-the-younger-03 | SAME | Matches the Latin; Thelwall's "miserable deliverance" is his own and is rightly not followed. | same |
| pliny-the-younger-04 | SAME | Every clause rendered; "forbids a search" for *negat inquirendos* is the same act. | same |
| pliny-the-younger-05 | SAME | Printed English used as the wording; identical to the print. | same |
| "our age" (checked at card) | SAME | *nostri saeculi*, Mirbt 2819; print "our age", NPNF 19533. | checked at card |
| "had killed very many Christians" (checked at card) | SAME | *plurimos Christianorum interfecisset*, Jerome 42247-42248. | checked at card |

Counts: SAME 7 (5 read blind, 2 checked at card), MINOR 0, MEANING 0. No `original` needs correcting. Release sets `secondReading` to "same" on the five quotations of six words or more.

## What changed

The brief is unchanged in this session, so there are no changed sentences to mark. Heard once as the listener against the card (bar 27): the card's short texts (`shortDescription`, `knownFor`, `legacy`, `uncertain`, `keyWorks`) repeat no claim the brief does not make and give nothing a listener of the brief would take differently. No findings.

## The card

Checked with `Card_Edits.md` and `Card.existing.json`. The timeline lines were read at their files and lines: Mirbt 2768-2819, Oehler 11034, 11653-11658, 11724-11730, 13090, ANF 1566-1587, 1781-1782, 1858-1861, NPNF 19446-19451, 19541-19556, Jerome 42246-42260, Prosper 49065-49079, Sulpicius 4912-4914 and NPNF 211 10761-10764, Bar Hebraeus 3900-3913, WEB 94902.

1. **Edits justified; nothing modern as content.** Each edit in `Card_Edits.md` holds on its evidence. The `knownFor`, `keyWorks` and `uncertain[1]` corrections follow the Latin (*adfirmabant*, *ministrae*, *puniendi sunt*). The modern dates are out of `datesNote`, `uncertain` and the timeline. `briefReferences` keeps McGiffert's dating and reading, credited to him, as the trail of what the brief itself says. Held.
2. **Nothing else moved.** `otherNames`, `label`, `role`, `legacy.remembered` [0] and [1], `uncertain` [0] and [3], `sources.ownWords`, the kept `sources.about` entries, `briefReferences`, and each `quotationOriginals` entry less `secondReading` are word for word against `Card.existing.json`. Held.
3. **briefReferences.** Each item still names what the brief tells. Held.
4. **Census rules.** Keys are in the layout order. There is one `quotationOriginals` entry for each of the brief's seven quoted spans, and none for any other. Every file a timeline line cites is in `sources`. No audit is named, and the spelling is American. The renderings follow the held Latin. A census copy outside the repository, with the card in and `secondReading` filled, was run through `tools/validate-census.mjs`: 0 errors, and the 4 warnings are on other entries. Held for the card. One finding on the entry fields, under 6 below.
5. **Not found / clearly wrong.** The not-found items are fair. One timeline line overstates its source (finding 1).
6. **Census entry (Entry fields).** `teaser`, `dates` and `longDescription` hold. In `modernWorks`, the two works moved from the card's `sources` are not carried word for word (finding 2).
7. **Timeline lines and headlines.** Every line and headline holds except finding 1.

### Findings (bar 27)

1. **BLOCKING, bar 27 (timeline line its source does not hold).** Prosper does not copy Jerome's entry word for word. He adds *homines* ("hoc genus quidem homines inquirendos", Prosper 49077), and he leaves out "Tertullianus refert in Apologetico" (Jerome 42259-42260). The entry also runs to line 49079, not 49076.
   - File: `pliny-the-younger.card.json`, period "The chronicle grows the dead", line 2.
   - Old: `"text": "Prosper copies the entry word for word, under the consuls Hasta and Piso.",`
   - New: `"text": "Prosper copies the entry almost word for word, under the consuls Hasta and Piso, without its naming of Tertullian.",`
   - Old: `"reference": "Prosper, Chronicle, prosper_chronica-minora-1-lat_mommsen1892.txt, lines 49065-49076",`
   - New: `"reference": "Prosper, Chronicle, prosper_chronica-minora-1-lat_mommsen1892.txt, lines 49065-49079",`
2. **BLOCKING, bar 27 (a rule of `roles/card.md` broken).** card.md moves a modern work from the card's `sources` to `modernWorks` "word for word". `Card_Edits.md` retitles both moved works. The entries are also given only as prose, so release needs the fields.
   - File: `Card_Edits.md`, under Entry fields, `modernWorks`.
   - Change: release writes these two entries with the old titles kept:
     - `{"title": "Die Mission und Ausbreitung des Christentums, volume 2", "author": "Adolf Harnack", "year": 1906, "note": "Covers the Christians of Bithynia and the province."}`
     - `{"title": "The Life and Works of Suetonius (introduction)", "author": "John C. Rolfe", "year": 1914, "note": "Covers Suetonius's life and his friend Pliny."}`
   - Release writes the other three in the same field form, with the titles, authors, years and notes as `Card_Edits.md` gives them: McGiffert 1890, Mirbt 1911, and Schanz, Hosius and Krüger 1922.

### Notes (optional)

- **Sulpicius period, line 1 note.** "The census dates him about 363 to 420." is a builder's phrase on a visitor-facing card. Old: `The census dates him about 363 to 420.` New: `He lived about 363 to 420.`
- **`Card_Edits.md` New.** It says the timeline has "9 periods, 39 lines". After the timeline check the card holds 8 periods and 31 lines. This is the edit log only; the card is right.
- **`uncertain[2]` indentation.** The item is indented differently from its neighbors. It is whitespace only and does not affect the JSON.

## Verdict

**FIX.** Two exact changes, both on the card side, neither touching the brief: finding 1 in `pliny-the-younger.card.json` (one timeline line: text and reference), and finding 2 in the `modernWorks` release applies. Each is settled by its exact change. No fault goes to Mark.
