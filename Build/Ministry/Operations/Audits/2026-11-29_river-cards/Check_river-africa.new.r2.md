# Check, round 2: river Africa (lane 4), whole-river card (2026-11-29)

**Counts.** Round-1 changes checked: 33. Applied word for word: 33 (finding 33 by its stated rule; decided right below). Not applied: 0. Cited ranges re-opened: 12 (E 28488, 28537-28539, 28561-28563; Athanasius 31243-31258, 35995-36005; Theodoret 7698-7703, 7714-7759; John of Ephesus 12755-12830, 12917-12926; Victor 18886, 19029-19072). Touched lines and fields: held 46, not held 2. Card counts confirmed: 15 periods (none empty; P9 has 2 lines), 49 lines, 20 influential (9 traditions, 11 people), 25 `briefSources`, 13 `modernWorks`. Validator: 0 errors. Remaining findings: 3 (all blocking).

Checker: the same independent checker (Opus) as round 1; wrote none of the card or the Applied changes. Read: `Check_river-africa.new.md` (round 1), `library/river-africa.new.layout.json`, `library/Applied_river-africa.md`, `River_Card_Spec_v2.md`, `tools/validate-census.mjs` (river-card and card-layout rules). Targeted recheck only, per CLAUDE.md (round 2 onward). Short forms as in round 1 (E = the Eusebius file).

---

## 1. The 33 changes

Each field was compared with round 1's new text. All 33 stand in the card as written: findings 1-5 (references, P7.6 text, reference and note, P8.3 text, note and reference, P9.2 `when`, text, note and reference), 6 (Audollent line and `briefSources` entry gone; no "Audollent" or "698" left anywhere in the card), 7-8 (DACB voice), 9-16 (headlines and period `when`s), 17-24 (influential `years`, `why`, `reference`; the Coptic revival entry gone), 25-30 (`legacy[4]`, `uncertain[3]`-[7]), 31 (`briefSources[5]` now Theodoret, file unchanged), 32 ("L'Afrique chrétienne"). Findings 18, 19 and 25 show "The tree" where round 1's new text said "The census"; that is finding 33 applied on top, as intended.

## 2. Finding 33 ("the census" to "the tree")

**Right as applied.** No visitor-facing field (`datesNote`, `shortDescription`, timeline `text`/`note`, `legacy`, `uncertain`, influential `why`/`years`) now names the census; a search of the card finds "census" only inside `reference` fields. Those may keep "Census edge(s) ..." and "Census entry ...": spec 3 makes a census link, with its confidence, one of the three grounds for an influential entry and says the `reference` gives "the source or the edge id", so there the census is the source cited, not a process note. The validator's internal-text rule (`INTERNAL_NOTE`, which bars "the census" and "edges") applies to edge notes and outcomes, not to river-card references, and passes the card. No change.

## 3. The Theodora ninth-year claim (round-1 finding 5)

The P9.2 note now says Victor "puts Theodora's death, which fell in 548, in his ninth year". Re-opened: line 19036 "549 POST CONSVLATVM BASILI V. C. ANNO VfflL" (the ninth year; "VfflL" is the scan's VIIII) and 19042-19043 "Theodora Augusta Calchedonensis synodi inimica ... vitam prodigiose finivit". The note's other count ("Counted in his own run, his twelfth year falls about 552") rests on the edition setting "ANNO SECVNDO" at 542, line 18886. Under bar 27 every claim in a line cites its lines, so **both must be added** (finding R2-1).

## 4. Touched lines, re-opened

| Field | Verdict | Held by, or the fault |
|---|---|---|
| P2.2 reference | HELD | 28488 "About that time, Pantænus"; 28537-28539; 28561-28563 |
| P7.4 reference | HELD | 31243-31258: the Gospel read, "gave the possessions of his forefathers to the villagers", "all the rest that was movable he sold ... gave it to the poor" |
| P7.6 text | **NOT HELD** (1) | "sends him back to his people": Theodoret has Frumentius a lad whose uncle sailed from Tyre and who later heads home there (7713-7724, 7750-7751) whom Athanasius "sent ... to the spiritual culture of that nation" (7758-7759), the people who had held him, not his own. Round 1 missed this. Finding R2-2 |
| P7.6 reference and note | HELD | 7698 chapter heading (Theodoret I.22); 7716-7759; "Theodoret calls the land India" holds (7717 "the interior of India") |
| P8.3 text, note, reference | HELD | 12776-12777 "opposed to the council of Chalcedon"; 12798-12799 "plant among them the name of the synod"; 12917-12926 "his faith we will not accept ... we shall walk after the example of pope Theodosius, who ... was driven away by him and expelled from his church" |
| P9 `when`, headline | HELD | P9.1 and P9.2 both under Justinian; the Three Chapters in P9.2 |
| P9.2 `when`, text | HELD | 19031-19032 "antistites cunctos praefata tria capitula damnare compellit"; 19066-19072 |
| P9.2 note | HELD in words; reference short | Finding R2-1 |
| P15.3, P15.4 text | HELD | DACB wording as quoted in round 1 (Shorter; Hayes) |
| P1, P6, P8, P10, P11, P12, P14 `when`/headline | HELD | as round 1 worded them; each rests on its period's lines |
| `influential.traditions[1].years` | HELD | |
| `influential.traditions[2]`, [3] `why`, `reference` | HELD | Theodoret 7758-7759; Athanasius 35995-36005 "Frumentius ..., Bishop of Auxumis" |
| `influential.traditions[4].why`, [5] `years`, `reference` | HELD | |
| `influential.traditions[6].years` | **NOT HELD** (4) | "before 1543 to 1626 and after": 1626 is Budge's year (Dominant Modern Reconstruction) shown bare, the fault round-1 finding 16 fixed in P12's `when` but missed here. Finding R2-3 |
| `influential.people[3]` `why`, `reference` | HELD | |
| `influential.people[6].why` | **NOT HELD** (1) | "sent him back to the people he came from": the same fault as P7.6, in round 1's own finding-24 wording. Finding R2-2 |
| `legacy[3]`-[5], `uncertain[3]`-[7], `briefSources[5]`, `modernWorks[10]` | HELD | |

**What the changes could have broken: nothing.** No period is empty. No field still cites Audollent, 698 or the deleted Coptic revival entry (`legacy[2]` names the Coptic Monastic & Sunday-School Revival as the line's carrier, as round 1 meant). Every "(see the timeline)" reference points at a line still on the card. `uncertain[5]`'s year list matches the Dominant Modern Reconstruction lines left.

## 5. Validator

The card was put in place of the stored `riverCards` → `river-africa` in a scratch copy of the census working copy (`cic-website/data/world-census.json`) and run from the repository root: `node tools/validate-census.mjs <scratch>/census.json --atlas cft-website/index.html --skip-quotes`. Result: **0 errors**, the same 4 warnings as the unmodified census (none on river cards). That covers the v2 keys, the id slug, the lane and the page's river name ("Africa"), every period and line key, the confidences, every `briefSources` file existing under `cic/texts/`, the `modernWorks` rules, and each influential id (traditions on lane 4 or linked to it; people are person entries). The quotation check (`--skip-quotes`) does not touch river cards.

---

## 6. Remaining findings, each with its exact change

All paths are in `river-africa.new.layout.json`.

**R2-1. P9.2 reference (bar 27).** `timeline[8].lines[1].reference`. Old: "Victor of Tunnuna, Chronicle, year 12 after the consulship of Basilius, cic/texts/chronica-minora-2_marcellinus-victor-tunnunensis-biclaro-isidore-mgh-aa-11-lat_mommsen1894.txt lines 19031-19032, 19066-19072". New: "Victor of Tunnuna, Chronicle, years 2 to 12 after the consulship of Basilius, cic/texts/chronica-minora-2_marcellinus-victor-tunnunensis-biclaro-isidore-mgh-aa-11-lat_mommsen1894.txt lines 18886, 19031-19032, 19036, 19042-19043, 19066-19072".

**R2-2. Frumentius sent "back to his people" (bar 1).** Theodoret makes him a Tyrian sent to the people who had held him.
- `timeline[6].lines[5].text`. Old: "Theodoret, writing later, tells how Frumentius, a young man taken captive, reaches Alexandria. Athanasius makes him a bishop and sends him back to his people." New: "Theodoret, writing later, tells how Frumentius, a young man taken captive, reaches Alexandria. Athanasius makes him a bishop and sends him back to the land where he was held."
- `influential.people[6].why`. Old: "Theodoret writes that Athanasius made him a bishop and sent him back to the people he came from. Athanasius names him bishop of Auxumis." New: "Theodoret writes that Athanasius made him a bishop and sent him back to the land where he had been held captive. Athanasius names him bishop of Auxumis."

**R2-3. `influential.traditions[6].years` (bar 4; spec 4).** Old: "before 1543 to 1626 and after". New: "from before 1543 to the reign of Fasiladas".

Not findings: `dates` "From the eighth year of Nero to today" stays held as in round 1 (its `datesNote` gives Mark's founding as undated report); `traditions[8].years` "1921 and the 1930s" stands with Flag 21 (round 1). The `reference` of `people[3]` and `people[4]` keeps Athanasius 31241-31258, a range that contains P7.4's 31243-31258; it holds.

## Verdict

**FIX.** The 33 round-1 changes are all in, the card passes the validator and nothing the changes touched was left broken. Three small blocking findings remain: the P9.2 reference lacks the lines for the note's Theodora and year counts, the Frumentius line and entry send him "back to his people", and one influential `years` shows Budge's 1626 bare. Each has its exact change above. Applying them needs no further review round beyond confirming the three texts went in as written.

Nothing in a live file was edited. Nothing was committed.
