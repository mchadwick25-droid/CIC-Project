# Final check: Novatian

Review 3 of 3. Kind: person, era 1. The brief is settled and approved; it is the reference for the card and is not judged here. This run checks the blind renderings, the quotes, and the card brought into the new layout (with `Card_Edits.md`, `Card.existing.json` and `Entry.existing.json`).

## Blind renderings

Written before reading the key, the brief or the card.

**novatian-01** (`cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt` 4222, Latin, 7 words; scan clean): "pulsent sane fores, sed non utique confringant."
Rendering: "Let them knock at the doors, by all means, but surely not break them down."

**novatian-02** (`cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` 38923-38925, printed English, 32 words, ending "Church of God"; scan clean):
Rendering: "If, as you say, you were led on against your will, you will prove it by withdrawing of your own will. For it would be better to suffer anything at all than to divide the church of God."

**novatian-03** (`cic/texts/socrates_historia-ecclesiastica-tomus1-grc-lat_hussey1853.txt` 9912-9913, Greek, 10 words). The scan has noise in two places: "᾿Ακέσιεΐ" (a stray diaeresis on the vocative) and "ao φοὐρανόν" (a line number and a stray letter before οὐρανόν). The reading is clear: θὲς ὦ Ἀκέσιε κλίμακα, καὶ μόνος ἀνάβηθι εἰς τὸν οὐρανόν.
Rendering: "Set up a ladder, Acesius, and climb up to heaven alone."

## The quotes

Each id's wording in `Second_Reading_Key.md` stands word for word in the brief and equals its card entry's `modern`. Every `printed` wording was re-read at its file and lines and is verbatim.

| id | our wording | verdict | reason |
|---|---|---|---|
| novatian-01 | Let them knock at the doors, by all means, but certainly not break them down. | SAME | "by all means ... certainly not" gives *sane ... non utique* exactly. Printed (ANF 31758-31759) verbatim. |
| novatian-02 | If you were drawn in unwillingly, as you say, you will prove it by withdrawing willingly. One ought to suffer anything at all rather than tear apart the church of God. | MINOR | "drawn in" for "led on" and "One ought" for "it were better" follow the Greek ἤχθης and ἔδει (EUSG 7362-7364, Rufinus *oportuerat*); a listener would not take it differently. Printed (EUS 38923-38925) verbatim. |
| novatian-03 | Set up a ladder, Acesius, and climb to heaven alone. | SAME | Every clause of the Greek, nothing added. Printed (SOC 3720-3721) verbatim. |
| the pure (checked at card) | the pure | SAME | καθαροί, "pure", in McGiffert's note at EUS 38270; original and print both stand there. |

**Counts: SAME 3, MINOR 1, MEANING 0.**

`secondReading` for release: quotationOriginals[0] "same"; quotationOriginals[1] "minor"; quotationOriginals[3] "same"; quotationOriginals[2] stays "checked at card". No `original` needs its wording corrected; one needs removing (card change 2).

The card's other quoted spans in prose were checked at their lines and stand: "Place a ladder, Acesius, and climb alone into heaven." (SOC 3720-3721); "he who is not in the Church of Christ is not a Christian." (ANF 33976-33977); "this dogmatist, this defender of the doctrine of the Church" (EUS 38514-38515); "take a ladder and ascend alone to heaven" (SOC 28087-28088); Salmond's two sentences (ANF6 9917-9921).

## What changed

The brief is unchanged this session, so there are no changed sentences to mark. Heard once as the listener against the card (bar 27): the card agrees with the brief throughout (251, the sixty bishops, the pure, Acesius and the ladder, Rome until the 420s, the uncertain death), and nothing on it would leave a listener of the brief believing something different. No findings. `Final_Check_Findings.json` holds an empty list.

## The card

Checked against `Card_Edits.md` and `Card.existing.json`, every timeline line and headline re-read at its cited lines, and the fields not listed in `Card_Edits.md` compared word for word with the starting card.

- **Edits justified (item 1).** Each listed edit holds on its evidence: `shortDescription`, `knownFor`, `role`, `datesNote` (SOC 14132-14133), the three `keyWorks`, `legacy.traces[0]`, the `uncertain` changes (EUS 38528-38531; ANF 60392-60397, which sits in Wallis's notice, outside Coxe's brackets), `briefReferences` additions, `briefSources`, and the `sources` changes. Every item in the outline's "For the card, not the story" list is on the card.
- **Nothing else moved (item 2).** Every field not listed is word for word as in the starting card. The removed `secondReading` values are listed and are release's to set.
- **briefReferences (item 3).** Each entry names something the brief still tells.
- **Census rules (item 4).** Allowed keys only; one `quotationOriginals` entry per quoted span in the brief, none for a dropped one; American spelling; no audit, review or ruling named. Two rules broken: a cited file missing from `sources` (change 3), and a Greek original printed from a scan the outline rules too noisy to print (change 2).
- **Not found and clearly wrong (item 5).** One not-found claim states a modern date as the card's own content (change 1). The other not-found items stand as listed and are properly kept as attributed or as the record's own phrase.
- **Census entry (item 6).** Not a new entry. The proposed `teaser` holds against the brief and the new `knownFor`. The `modernWorks` entry for Harnack moves title, author and year word for word, and its note says what the book covers. `dates`, `start` and `end` are unchanged. No `atlasId` is involved.
- **Timeline (item 7).** All 47 lines and 9 headlines were re-read at their lines. Each holds. Dates follow the date rule: 250, 251 and 325 as Widely Accepted; "about 421" by plain counting from the editor's 418 for Boniface and Socrates's three years; the Ambrose and month notes are credited to editors.

### Card changes (FIX)

1. **Bar 4 (and 27): a modern date stated as the card's content.** "about 257" for Dionysius's letter rests on no held old line (`Card_Edits.md`, Not found). The timeline already gives the letter as "Date unknown", written to Dionysius of Rome, then a presbyter (EUS 39697-39699).
   File: `novatian.card.json`, `uncertain[14]`.
   Old: `Dionysius of Alexandria, writing about 257, charges Novatian with impious teaching concerning God.`
   New: `Dionysius of Alexandria, writing to Dionysius of Rome, then a presbyter, charges Novatian with impious teaching concerning God.`

2. **Bar 27: a Greek original printed from a noisy scan, against the card role and the outline.** The outline (Quote 3) says no clean print of the Greek is held, "so the card prints the English alone"; the card role says the same of a quote held only in a damaged scan. Valesius's Latin (SOCG 9934-9935) is a translation and confirms only the sense. The `original` given is also a cleaned form, not the scan's wording.
   File: `novatian.card.json`, `quotationOriginals[3]`.
   Old:
   ```
         "original": "θὲς ὦ ᾿Ακέσιε κλίμακα, καὶ μόνος ἀνάβηθι εἰς τὸν οὐρανόν.",
         "originalFile": "cic/texts/socrates_historia-ecclesiastica-tomus1-grc-lat_hussey1853.txt",
         "originalLines": "9912-9913",
         "uncertain": "The modern wording follows Socrates's Greek. Sozomen's retelling in the same English edition reads \"take a ladder and ascend alone to heaven\". Both readings kept."
   ```
   New:
   ```
         "uncertain": "The modern wording follows Socrates's Greek, which the one held print gives in a scan with noise in two places, so it is not printed here; Valesius's Latin on the same page and the English confirm the sense. Sozomen's retelling in the same English edition reads \"take a ladder and ascend alone to heaven\". Both readings kept."
   ```

3. **Bar 27: a cited file not in `sources`.** The timeline's Dionysius line cites "Greek, EUSG 7362-7367", Schwartz's Greek of Eusebius, and `quotationOriginals[1]` relies on it, but the file is in neither `sources` nor `briefSources`.
   File: `novatian.card.json`, end of `sources.about`.
   Old:
   ```
           "file": "cic/texts/socrates_historia-ecclesiastica-tomus1-grc-lat_hussey1853.txt"
         }
       ]
   ```
   New:
   ```
           "file": "cic/texts/socrates_historia-ecclesiastica-tomus1-grc-lat_hussey1853.txt"
         },
         {
           "title": "Church History, Books 6 to 10 (Greek, ed. Eduard Schwartz, with Rufinus's Latin, ed. Theodor Mommsen)",
           "author": "Eusebius of Caesarea",
           "date": null,
           "language": "Greek",
           "file": "cic/texts/eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt"
         }
       ]
   ```

### Notes (optional)

- The last period's headline, "Rome: the churches taken", sits over the Phrygia and Paphlagonia line (SOC 14059-14061), which is not about Rome. The line holds; a headline such as "Rome: the churches taken, and the rule kept in the East" would fit both.
- `datesNote` lacks its closing period.

## The verdict

**FIX.** Three card changes, each exact above (bars 4 and 27). Entry fields as proposed in `Card_Edits.md` pass. No brief findings. Quote table: SAME 3, MINOR 1, MEANING 0.
