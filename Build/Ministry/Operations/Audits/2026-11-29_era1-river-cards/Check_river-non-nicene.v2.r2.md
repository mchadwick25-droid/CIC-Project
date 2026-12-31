# Check, round 2: Non-Nicene, whole-river card (`river-non-nicene.v2`, lane 80), 2026-11-29

**Counts.** Findings rechecked: 35 (34 with changes, 1 pointer, finding 19). Edits checked against the round-1 text: 73 text edits, 25 year conversions, 6 `briefSources` changes, 3 reorders. Applied word for word: all. Timeline lines the changes touched, re-opened at their cited lines: 21. Held: 20. Not held: 1. Period `when`s: 9 changed, 9 held. Headlines: 4 (3 changed, P0 through its line), 4 held. Witnesses: 10 changed, 10 held. Influential entries touched: 8 changed and 2 lists reordered. Texts held; 16 entries now carry dangling period labels (R2). Open questions touched: 6, 6 held. Unvendored scans touched: 3 (Gwatkin p. 3, Wilbur p. 159, Eddy pp. 105-106), 3 held. Remaining findings: 5 (blocking 3, minor 2).

Checker: independent card checker (Opus), targeted recheck. Read: `Check_river-non-nicene.v2.md`, `Applied_river-non-nicene.v2.md`, the layout as it stands, and a JSON diff against the committed layout (HEAD). Script checks: a census copy outside the repository with this layout in `riverCards` passes `node tools/validate-census.mjs` (0 errors; the 4 standing shortName warnings). All 28 influential ids exist on `laneOrder` 80. `python -m engine.m1.profile_readability` on a plain file of the `shortDescription`: 52 words, grade 13.2, **names out 9.6**, reading ease names out 72.6, longest sentence 36 words, **pass** (inside 8 to 10 with names out).

## 1. Word-for-word application

Every old text named in findings 1 to 35 is gone from the layout, and every new text is present once at its path (script check over all string fields, then read by eye). Finding 34: 25 `modernWorks` years are now strings ([16] has none, as before). Finding 33: 49 `briefSources`, the five removed, Gregory of Nyssa added. Findings 23 and 28: P11 and P12 lines and the traditions are in the order given.

The two judgment calls:
- **Finding 33, Gregory of Nyssa placed last in `briefSources`: right.** The list follows the order in which the card first uses each source. Gregory is used only in the influential entries, which come after the timeline, so last is the right place.
- **Finding 28, `ulfila` placed after `eunomius-of-cyzicus`: wrong (R5).** The finding meant immediately after `aetius-of-antioch`. Eunomius's split came after Aetius was deposed in 360 (SS 13031-13048, Eudoxius refusing Aetius communion), so the person dated 360 goes before him.

## 2. Touched lines, re-opened

| Path | Verdict | Held by |
|---|---|---|
| [0].lines[0] text, ref, note | HELD | AF1 39977-39983 "one time teaching in secret, and then again making public confession; but at last, having been denounced for corrupt teaching, he was excommunicated ... Marcion, then, succeeding him, flourished under Anicetus". P0 headline "and Marcion follows" now stands on this line. |
| [2].lines[0] note | HELD | AF3 21331 "Where was Marcion then, that shipmaster of Pontus" |
| [2].lines[2] note | HELD | HE 26654-26657 "having rejected his teaching ... he fancied that he had come over to the more correct opinion. Nevertheless he did not entirely wash off the filth of the old heresy" |
| [2].lines[6] text | HELD | Kroymann 15391-15394 (the year; "five books" gone) |
| [2].lines[8] text, note | HELD | AF3 51054-51057; AF5 13808-13819 |
| [3].lines[0] when | HELD | BIR 29094-29098 |
| [3].lines[4] text | HELD | BIR 29130-29138 "a relative of the king who believed that he was possessed by the devil; Mani had promised to cure him, but when he could not effect it, he was chained hand and foot, and died in prison" |
| [4].lines[2] text | HELD | HE 47043-47058 |
| [5].lines[1] text | HELD | TH 6005-6030 "unjustly persecuted by Alexander the Pope ... He has driven us out of the city as atheists, because we do not concur in what he publicly preaches" |
| [5].lines[7] text | HELD | npnf208 10554-10558 |
| [6].lines[1] text | HELD | AUX 15269-15277 "post multorum seruorum et ancillarum Cristi gloriosum martyrium ... conpletis septem annis tantummodo in episkopatu ... cum grandi populo confessorum de uarbarico pulsus in solo Romanie ... Constantio principe, honorifice est susceptus" |
| [6].lines[2] text | HELD | AUX 15171-15176 |
| [7].lines[2] when, ref, text | **NOT HELD** | Le Coq 15395-15401 holds the find and Stein. The prayer at 15623-15641: "my God! if, because the Šimnu intending evil deeds, has led our understandings and our thoughts astray ... and if, because thereby we have become unwise and void of understanding, we should have sinned and erred against the foundation and the root of all bright spirits". The new text keeps the first "if" ("may have led") but gives the becoming unwise and the sin as fact ("so that they became ... and sinned"), and "of a time when" presumes the time. The cited range 15626-15640 misses both the first "if" (15623) and "the root of all bright spirits" (15641). R1. |
| [8].lines[0] when, note | HELD | PL 42, 54419-54422, Possidius, "Maximino cum Gothis ad Africam veniente, apud Hipponem"; no year |
| [8].lines[1] ref, note | HELD | Procopius 1366 "In the seventh year of Justinian's reign"; 4268-4273 "unable to baptize their own children" |
| [8].lines[3] note | HELD | Gwatkin 1882, p. 2 (scan, unvendored): "as a system, Arianism was utterly illogical and unspiritual, a clear step back to heathenism". The OCR puts the sentence at the foot of p. 2, not on p. 3 as the note says; p. 3's running head comes five lines later. The words hold; the page is R4. |
| [9].lines[2] text, ref | HELD | Gieseler 2581-2584 "quum modo fingeret, se resipiscere, modo tanquam canis"; 2605-2612 "ad vomitum suum rediret ... omnibusque magistratibus tam civilibus, quam ecclesiasticis convocatis, sententiam tulit" (the emperor's sentence) |
| [10].lines[2] text | HELD | Wilbur 1925, p. 159 (scan, unvendored): Socinus "left behind him unfinished ... a Catechism"; "their unfinished work was continued and completed after their death by Schmalz, Moskorzowski, and Volkel" |
| [11].lines[1] text | HELD | Youngs 1110-1115 (finding 35: the census spelling, Ann) |
| [11].lines[2] text | HELD | Eddy 1886, pp. 105-106 (scan, unvendored): ch. II heading "Becomes a Universalist ... Comes to America"; p. 106 "In a few years he became an earnest preacher", Whitefield's Tabernacle "in London", Relly "a Universalist preacher of London" |
| [12].lines[4] ref | HELD | Meadows 13702 "Tae ping teen kwoh, Heavenly Kingdom of Universal Peace" |

Also held at their lines: `uncertain[2]` (AF3 43109-43113 "Valentinus had expected to become a bishop ... another obtained the dignity by reason of a claim which confessorship had given him"; 21334-21342 "more than once expelled"; AF1 39976-39983); influential `marcion-marcionism` (Holl 7462-7475), `bardaisanite-current` (TH 15058-15065 "the son of Bardesanes ... Ephraim adopted the music of the songs, but set them to piety"), `anomoean-eunomian-christianity` (npnf205 2772-2774 "my reply to Eunomius"), `pneumatomachian-current` (npnf205 27920, the title "Against the Followers of Macedonius").

## 3. What the changes broke

- **Dangling period labels (R2).** Influential `reference`s name periods as "(timeline: ...)". Finding 20 changed nine period `when`s, and 16 entries still name the old ones, which no period now carries.
- **A tradition's years left bare (R3).** `traditions[4]` (Manichaeism) still says "from 216", while finding 6 made the birth year "about 216" (bar 4).
- **Empty periods:** none (lines per period 4, 4, 9, 6, 3, 11, 4, 3, 4, 5, 5, 9, 7; total 74).
- **Headlines:** all 13 are still true of their lines after the moves. P11's first line is now Wilbur's four streams, and the headline still covers it. P0 now holds.
- **Period `when`s against their first and last lines:** all hold.
- **Influential ids:** all 28 exist on lane 80, the people are person entries, and the order is right except R5.
- **shortDescription:** passes (above). **datesNote**, `legacy`, `uncertain`: no new conflict.

## 4. Auxentius's years and the prayer's "if"

- **Auxentius: rendered as the source gives them. HELD.** "de lectore triginta annorum episkopus est ordinatus" (15240-15241) gives "ordained bishop ... at thirty, from being a reader". "quadraginta annis in episcopatu ... predicauit" (15211-15213) gives forty years of preaching as bishop. "conpletis septem annis tantummodo in episkopatu" (15270) now gives "when Ulfila had been bishop for only seven years". "absque illis septem annis triginta et tribus annis" (15275-15276) agrees with `uncertain[12]`'s "forty years of preaching, seven of them beyond the Danube".
- **The prayer's "if": NOT HELD.** See R1.

## 5. Remaining findings

**R1. Line 44 ([7].lines[2]): the second "if", and the range. Bars 2, 27. Blocking.**
- `timeline[7].lines[2].text`, old: "The prayer speaks to God of a time when the demon may have led the Hearers' thoughts astray, so that they became unwise and void of understanding and sinned and erred against the root of all bright spirits." New: "The prayer speaks to God of what may have happened: if the demon has led the Hearers' thoughts astray, and if, because of that, they have become unwise and void of understanding, they have then sinned and erred against the foundation and the root of all bright spirits."
- `timeline[7].lines[2].reference`, old: "lines 15395-15401, 15626-15640". New: "lines 15395-15401, 15623-15641".

**R2. Influential references name periods that no longer exist. Bar 27 (dangling reference). Blocking.** In each field below, replace the old label with the new one. Every other part of the field stays as it is.
- `influential.traditions[4].reference`, old: "(timeline: From 216, and From the 300s to about 1000)". New: "(timeline: From about 216, in Babylonia, and From Augustine's time to about 1000)". In the same field, old: "(timeline: From the 310s to 381)". New: "(timeline: From the time of Arius to 388)".
- `influential.traditions[6].reference`, `influential.people[3].reference`, `influential.people[4].reference`, `influential.people[5].reference`, `influential.people[7].reference`, old: "(timeline: From the 310s to 381)". New: "(timeline: From the time of Arius to 388)".
- `influential.people[6].reference`, old: "(timeline: From the 310s to 381; From about 340 to 383)". New: "(timeline: From the time of Arius to 388; In the time of the emperor Constantius and after)".
- `influential.people[8].reference`, old: "(timeline: From about 340 to 383)". New: "(timeline: In the time of the emperor Constantius and after)".
- `influential.traditions[10].reference`, `influential.traditions[11].reference`, old: "(timeline: From the 900s to 1309)". New: "(timeline: From the reign of the emperor Alexios to 1309)".
- `influential.traditions[12].reference`, `influential.traditions[13].reference`, old: "(timeline: From 1546 to 1660)". New: "(timeline: From 1553 to 1660)".
- `influential.traditions[14].reference`, `influential.traditions[15].reference`, `influential.traditions[16].reference`, `influential.traditions[17].reference`, old: "(timeline: From about 1747 to 1819)". New: "(timeline: From the late 1600s to 1819)".

(The people paths are as the layout stands now. Apply R2 before R5.)

**R3. Manichaeism's years. Bar 4. Blocking.** `influential.traditions[4].years`, old: "from 216 to about 1000". New: "from about 216 to about 1000".

**R4. Gwatkin's page. Bar 27. Minor.** In the scan's OCR, "a clear step back to heathenism" falls on p. 2, before the p. 3 running head. `timeline[8].lines[3].note`, old: "which he calls a clear step back to heathenism (p. 3)." New: "which he calls a clear step back to heathenism (p. 2)." The person confirming the edition should check this against the page image. If the image shows p. 3, drop R4.

**R5. Ulfila's place among the people. Spec rule 3. Minor.** Move `influential.people` entry `ulfila` from just before `apollinaris-of-laodicea` to just after `aetius-of-antioch`. The order becomes: valentinus, marcion-of-pontus, bardaisan-of-edessa, arius, aetius-of-antioch, ulfila, eunomius-of-cyzicus, apollinaris-of-laodicea, auxentius-of-durostorum.

Still standing from round 1, not a card fix: the nine historian lines rest on unvendored scans. A person must confirm each edition and page before release.

## 6. Verdict

**FIX.** Three blocking findings: the prayer's conditional and its range (R1), 16 dangling period labels (R2), and Manichaeism's bare year (R3). Two minor findings: R4 and R5. Everything else from round 1 is applied word for word and holds.
