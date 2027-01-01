# Entry check: Syriac Christianity (Edessa/Nisibis)

Fresh check of the mend of the census entry's `entry` block (commit 01a4bd588), run as `Engine/steps/card-check.md` runs, against `Engine/Bar.md` bars 1 to 9 and 30 and the pages in `Engine/standard/`. Read: `Entry_Edits.md`; `Final_Check.md`, "The Representative `entry` block: for Mark"; the brief; `Research.md`; `Plan.md`; `Evidence.md`; `Card-Handover.md`; the card; the diff of `records/worlds/syr.yaml`, `cic-website/data/world-census.json` and `cft-website/index.html`; and the sources at the lines cited.

## Verdict: FIX

Six changes, listed at the end. Four are new findings in the mended block. Two are lines the mend left alone (the summary's covenant sentence and the registry's `thinness_statement`).

## 1. Each change against its evidence

| Field | New text | Evidence tested | Result |
|---|---|---|---|
| `tile`, `summary`, `intro`: dates | "about 201 … about 410" | Dates table (`Research.md` 424, 451); `Card-Handover.md` 93, 102; R28, R134 | Holds (bar 4) |
| `tile`: council | "In about 410, the bishops of the church in Persia met in council, the bishop of Nisibis among them." | R134, R135; `chabot1902.txt` 16155, 17724-17746 (Hosea, bishop of Nisibis, named second metropolitan in the list of sitting bishops); brief 65 | Holds. Note 3 |
| `tile`: drops (Ephrem's move, the covenant from Aphrahat, Sozomen's charge) | — | Do not say; Not for the brief; no row for the Persian persecution | Hold. The first drop leaves the next sentence's "he" pointing back across a sentence whose subject is Rome: FIX 1 |
| `summary`: drops (lived in town; Shapur II) | — | R218 (`npnf213…xml` 25839-25840); no row for the 340s | Hold |
| "Monks and nuns" | "Men and women took covenant vows of celibacy." | R217, R218 (`aphrahat…parisot1894.txt` "voto") | Holds. It rests on Aphrahat in Persia: see Mark's item on Aphrahat in `shaped` |
| Covenant alias | "Bnay and bnat qyama: the vowed order. Not monks or nuns." | R217, R218, R220; Do not say, "The covenant were monks" | "Not monks or nuns" breaks the bar: section 4, FIX 4 |
| "The emperor and the state" | "In 363 the emperor Jovian, forced by need, handed Nisibis to Persia." | R162 (`jerome…fotheringham1923.txt` 45977-45981, "rerum necessitate compulsus"); R129, R214, R166 agree; 363 fixed (Dates table); brief 63 | Holds |
| "Persecution" | "Under the emperor Licinius, Edessa's deacon Habib refused to worship what people make and was burned." | R41, R44, R46; `anf08…xml` 64845-64851, 64859, 65009, 65243-65281 | Licinius, the refusal and the burning hold. "Edessa's deacon" does not. The Acts make him "a deacon in the village of Telzeha" (64859, 65009), and the brief says he served "the village churches round Edessa" (29). Bar 7: FIX 3 |
| "Martyrs" | "Edessa's church laws said to remember those who died suffering for Christ on the day they died." | R60; `anf08…xml` 62838-62840: "make ye a commemoration of them on the day on which they were put to death" | Holds. The source's own close ("put to death") bears out "died suffering for Christ" |
| "Heresy and false teaching" | "Ephrem fought Bardaisan, Marcion and Mani." | R94; brief 13 | Holds |
| "Church leaders" | "Ephrem sang of Nisibis's first three bishops as lights set in the three sieges; they died owning nothing." | R75 (`npnf213…xml` 14701-14703), R83 (15388-15393); brief 45 | The first clause holds. After the semicolon, "they died owning nothing" stands in the narrator's voice. It is Ephrem's praise ("They who possessed nothing the blessed ones"), and the Do not say row's own right wording keeps it his: "Ephrem says Nisibis's three bishops died owning nothing" (R18, R83). Bar 6: FIX 2 |
| `recordHolds` | "Rich in hymns and teaching. Thin on ordinary believers." | R36, R196-R200, R100-R106 | Holds |

Bars 1 to 9 on the new lines otherwise: no modern work or judgment, no later writer, no quote, no "the Jews", and no Do not say wording. "What people make" is the narrator's own words, not a quote, so the R44 row on keeping every clause of the quote does not reach it.

## 2. The first list

Each of its twelve items is acted on. The diff changes only the fields `Entry_Edits.md` lists. `cft-website/index.html` changes the same fields to the same text, as the `atlas-sync` mirror. Every change either acts on a first-list finding or removes an unheld claim. The new content in the topics replaces notes the list found unheld, and is tested above.

## 3. The four judgment items

Unchanged, as they should be: the topics "The Bible and how to read it" and "Hymns and music"; the Ihidaye alias; Aphrahat in `shaped`; the tile's "each with a refrain that came back after every verse".

## 4. "Not monks or nuns" on the covenant alias

It breaks the bar (bars 1 and 3, and bar 9's row on the covenant). The held English prints "monks" for these people: Gwynn's "monks" stands where Parisot's Latin has "sons of the covenant" (R217), and his "monastic vow" where the Latin has "voto" (R218). The Do not say row bars calling them monks. Its right wording does not say they were not monks. It says the held text does not settle how they lived: "women living with women, men with men", and whether inside the congregations is unsettled (R217, R218, R220). The synod of 410 counts the son of the covenant among the church's ministers (R224). "Not monks or nuns" settles the open question the other way. It stood on "inside the congregation", which the mend removed as unheld, and it now stands on nothing in the research. It is a modern classification, and it also contradicts the block's own topic "Monks and nuns", whose note is about these same vows. FIX 4 drops it.

The Ihidaye alias's "Not hermits or monks" raises the same question. It stays with Mark, as the first check sent it; see below.

## 5. The lines the mend did not recheck

- **Tile, "to save its starving army inside Persia".** Holds. `Entry_Edits.md` expected a bar 1 finding, but the card's timeline line holds it: "The new emperor, his army in danger of starving inside Persia, makes peace and gives up Nisibis". It cites Socrates III.22, `npnf202…xml` 11679-11697: "his army was in danger of perishing for want of necessaries, he agreed to terminate the war … rendered necessary by the exigencies of the crisis". Ammianus, who was there, says the same: "the starving soldiers" (`ammianus…yonge1862.txt` 20739-20742; also 20759-20762). Jerome's "forced by need" (R162) agrees. The old sources do not differ, so it may stand in the narrator's voice. Note 1.
- **Tile, the Persian siege and Noah's flood.** Holds. In Nisibene Hymn I (`npnf213…xml` 13725-13734), Noah stays the flood, God sets his bow against it, and the refrain asks God to stretch out his bow "against the flood, for lo! it has lifted up its waves against our walls". The hymn belongs to "The Siege of Nisibis (I.–III.)" (13712). R68, R118 and the card's timeline line (13710-13715, 13725-13734) carry it.
- **Tile, the "three rival teachers … fasted" sentence.** Holds. In `ephraim_prose-refutations_mitchell1912-1921.txt` 1205, Ephrem writes "their works are like our works as their fast is like our fast, but their faith is not like our Faith". He names Manichaeans, Marcionites and the followers of Bardaisan in the same passage, and the card's timeline line carries it (1205, with 431-1609). Note 2.
- **Registry `thinness_statement`.** "and the years after Ephrem's death" is the claim the mend removed from `recordHolds`. R36, R196-R200 and R100-R106 hold those years (Ephrem died about 373; the chronicle, Egeria and the synod carry on to 410). It is participant-facing: the app reads it (`engine/api/wiring.py`, `cic-poc/frontend/src/hooks/useWorlds.ts`). FIX 6.

## 6. A line the first check missed

- **`summary`, "Men and women of the covenant promised to stay unmarried for life."** The summary opens on Edessa and Nisibis, and this sentence then tells the covenant there from Aphrahat, who wrote in Persia and names no city. That is the Do not say row (R217-R224, bar 9) on which the mend dropped the tile's two covenant sentences. "For life" stands on no row (R218, R220, R221). The card's `why` already dropped this same claim (`Card_Edits.md`, `why`), so the summary repeats a claim the brief no longer makes (census rule, `steps/card.md`). FIX 5 drops it. If a held line is wanted in its place, the card's checked `why` gives one: "at Nisibis he asked its bishop to teach purity to the young men and women who kept virginity" (R222).

## FIX

1. `cic-website/data/world-census.json`, `syriac-edessa-nisibis` `tile` (then `atlas-sync` for `cft-website/index.html`).
   Old: `In prose, he answered three rival teachers by name,`
   New: `In prose, Ephrem answered three rival teachers by name,`
   Why: the mend's drop of "and Ephrem moved to Edessa" leaves "he" after a sentence whose subject is Rome. A listener can lose who answered (bar 20).

2. `records/worlds/syr.yaml`, `card.topics`, "Church leaders" (then `engine.m6.cli sync`).
   Old: `Ephrem sang of Nisibis's first three bishops as lights set in the three sieges; they died owning nothing.`
   New: `Ephrem sang of Nisibis's first three bishops as lights set in the three sieges, who died owning nothing.`
   Why: bar 6. Ephrem's praise is in the narrator's voice; the Do not say row's right wording keeps it his (R83).

3. `records/worlds/syr.yaml`, `card.topics`, "Persecution" (then sync).
   Old: `Under the emperor Licinius, Edessa's deacon Habib refused to worship what people make and was burned.`
   New: `Under the emperor Licinius, Habib, a village deacon near Edessa, refused to worship what people make and was burned.`
   Why: bar 7. The Acts make him a deacon of the village of Telzeha (`anf08…xml` 64859, 65009); the brief says "the village churches round Edessa" (29).

4. `records/worlds/syr.yaml`, `card.aliases`, Sons and Daughters of the Covenant (then sync).
   Old: `'Bnay and bnat qyama: the vowed order. Not monks or nuns.'`
   New: `'Bnay and bnat qyama: the vowed order.'`
   Why: section 4 (bars 1, 3 and 9; R217, R218, R220, R224).

5. `records/worlds/syr.yaml`, `card.summary` (then sync).
   Old: ` Men and women of the covenant promised to stay unmarried for life. Ephrem, a deacon,`
   New: ` Ephrem, a deacon,`
   Why: section 6 (bars 1 and 9; census rule).

6. `records/worlds/syr.yaml`, `thinness_statement` (then the site compile and package rebuild that carry it).
   Old: `thinner on ordinary believers, women's own words, and the years after Ephrem's death.`
   New: `thinner on ordinary believers and women's own words.`
   Why: section 5. R36, R196-R200 and R100-R106 hold the years after Ephrem.

## Notes (not blocking)

1. No row in `Research.md` cites Socrates 11679-11697 or Ammianus 20739-20762 for the starving army. R214 cites Socrates from 11697 only. The tile stands on the card's timeline line. A row would close the gap in the research.
2. Tile, "but did not share their faith": "their" can be heard as the followers' own faith. The card's "but their faith is not" is plainer.
3. Tile, council: "the bishop of Nisibis among them" is held by the synod's list of sitting bishops (R135). The brief's "named Hosea, bishop of Nisibis, second of their chief bishops" is more exact.

## For Mark, beyond the sources

- The Ihidaye alias's "Not hermits or monks" is the same question as FIX 4. It is already on Mark's list. If he rules on it, the same ruling should govern the covenant alias.
- The topic "Monks and nuns" now rests on Aphrahat alone (R217, R218), in Persia. That ties it to his item on Aphrahat in `shaped`.
- Outside the `card:` block and this check, the registry's `doorway_description` in `records/worlds/syr.yaml` still says the covenant "stayed inside the ordinary congregation instead of leaving for a monastery". That is the claim the mend removed from the topic and the alias. It also says the church "took on a formal structure" in 410, and that its "own way of life gave way to something more official", which is a judgment no row holds. It also gives "the year 201" and "in 410" without "about". It is participant-facing text that no check has tested yet.
