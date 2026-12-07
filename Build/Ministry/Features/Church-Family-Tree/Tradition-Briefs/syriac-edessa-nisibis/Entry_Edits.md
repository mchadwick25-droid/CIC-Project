# Entry edits: Syriac Christianity (Edessa/Nisibis)

Mend of the Representative `entry` block, from Final_Check.md, "The Representative `entry` block: for Mark", first list only. Files: `records/worlds/syr.yaml` (`card:`), synced to the census entry by `engine.m6.cli sync`. The `tile` is not a synced field; it was edited in `cic-website/data/world-census.json` directly. The map page `cft-website/index.html` was refreshed by `atlas-sync`. File lines below are in `Research.md` (row lines) unless named.

## 1. Dates (bar 4)

- `tile`. Old: "from the flood of 201 to the year 410". New: "from the flood of about 201 to about 410". Evidence: the card's Dates table (`syriac-edessa-nisibis.card.json` 313, 318, 1078; `Card-Handover.md` 93, 102); R28, R134.
- `summary`. Old: "Between about 200 and 410,". New: "Between about 201 and about 410,". Same evidence.
- `intro`. Old: "(200–410 CE)". New: "(about 201 to about 410 CE)". Same evidence. (`time_window` in the registry is untouched.)

## 2. Tile, "In 410, forty bishops"

- `tile`. Old: "In 410, forty bishops of the Persian church met to set its rules, the bishop of Nisibis among them." New: "In about 410, the bishops of the church in Persia met in council, the bishop of Nisibis among them." Evidence: R134 (line 266), R135 (line 267); wording is the brief's (`syriac-edessa-nisibis.brief.txt` 65). The date follows item 1. "Forty" is dropped: no row gives a number of bishops (grep of `Research.md` finds none). "To set its rules" is dropped: R134 and R135 hold the meeting and Hosea's place only.

## 3. Tile, Ephrem's move (bars 3, 9)

- `tile`. Old: "...Rome handed Nisibis to Persia, and Ephrem moved to Edessa." New: "...Rome handed Nisibis to Persia." Evidence: Do not say, "Ephrem moved to Edessa with the refugees in 363" (line 525 region, rows R113, R125, R35); Not for the brief, "That Ephrem moved to Edessa in 363".

## 4. Tile, the covenant told from Aphrahat (bar 9)

- `tile`. Old: "Some men and women vowed, before baptism, to live unmarried and holy for God: the sons and daughters of the covenant. In Persia, the teacher Aphrahat wrote letters, one of them to these vowed men and women." New: both sentences dropped. Evidence: Do not say, "The sons and daughters of the covenant at Edessa and Nisibis, told from Aphrahat" (R217-R224); R220 (line 349) leaves open whom "the covenant of God" before baptism means. Only a drop is possible: any rewording would be new.

## 5. Tile, Sozomen's charge (census rule; bar 7)

- `tile`. Old: "There, a later Greek church historian says, the king believed a charge that their bishop was a friend of the Roman emperor, taxed the Christians heavily and had their priests killed." New: dropped. Evidence: no row in `Research.md` holds the Persian persecution; `Plan.md` and the brief do not tell it. Drop only.

## 6. Summary, "They lived in town with their families."

- `summary`. Old: "They lived in town with their families." New: dropped. Evidence: R218 (line 347), "Woman then ought to dwell with woman, and man to dwell with man"; Do not say, "The covenant were monks" (R217, R218, R220): whether they lived inside the congregations is not settled.

## 7. Summary, Shapur II

- `summary`. Old: "In the 340s, King Shapur II turned on the Christians of Persia. Bishop after bishop was killed." New: both sentences dropped. Evidence: no row holds the Persian persecution or "the 340s".

## 8. Topics, "Monks and nuns" and the alias, "inside the congregation" (bars 3, 9)

- `topics` "Monks and nuns". Old: "Men and women took covenant vows of celibacy but stayed inside the ordinary congregation." New: "Men and women took covenant vows of celibacy." Evidence: R217, R218 (lines 346-347); Do not say, "The covenant were monks".
- `aliases` Sons and Daughters of the Covenant. Old: "Bnay and bnat qyama: the vowed order inside the congregation. Not monks or nuns." New: "Bnay and bnat qyama: the vowed order. Not monks or nuns." Same evidence.

## 9. Topics "The emperor and the state", "Persecution", "Martyrs"

The Persian persecution is dropped; each topic keeps one line a row holds.

- "The emperor and the state". Old: "Once Rome turned Christian, Persia suspected its Christians as friends of Rome." New: "In 363 the emperor Jovian, forced by need, handed Nisibis to Persia." Evidence: R162 (line 291), R129 (line 261); `brief.txt` 63.
- "Persecution". Old: "Christians in Persia endured state violence, and endurance became a shared ideal." New: "Under the emperor Licinius, Edessa's deacon Habib refused to worship what people make and was burned." Evidence: R41 (line 173), R44 (line 176), R46 (line 178, "the road to his burning"); `brief.txt` 29.
- "Martyrs". Old: "Martyred bishops and clergy became the Persian church's models of holding fast." New: "Edessa's church laws said to remember those who died suffering for Christ on the day they died." Evidence: R60 (line 192), whose gloss is "When someone dies having suffered for Christ, remember them on the day they died."

## 10. Topic, "Heresy and false teaching"

- Old: "Ephrem fought Bardaisan, Marcion and Mani, and his writing shapes how we see them." New: "Ephrem fought Bardaisan, Marcion and Mani." Evidence: the dropped clause is a modern judgment (bar 3); the kept clause is the brief's own (`brief.txt` 13; R94, line 226).

## 11. Topic, "Church leaders"

- Old: "Bishops and vowed celibates both held authority; the record never settles who ranked higher." New: "Ephrem sang of Nisibis's first three bishops as lights set in the three sieges; they died owning nothing." Evidence: R75 (line 207), R83 (line 215); `brief.txt` 45. No row holds the old line. A topic needs a note, so it is reworded to the brief's own sentence on the bishops, not dropped.

## 12. recordHolds

- Old: "Rich in hymns and teaching. Thin on ordinary believers and the years after Ephrem." New: "Rich in hymns and teaching. Thin on ordinary believers." Evidence: R36 (line 168), R196-R200 (lines 325-329), R100-R106 (lines 232-238) hold the later years.

## Not touched, for the checker

- The four items under "These need a judgment beyond the sources" (Bible, Hymns and music, Ihidaye, Aphrahat in `shaped`, the refrain line in the tile).
- Tile: "to save its starving army inside Persia". Not on the first list. R162 (line 291) and `brief.txt` 63 give "forced by need" only; no row holds "starving army". Left unchanged; likely a bar 1 finding.
- Tile: "In his hymn for a Persian siege, he sets the river that threatens the city beside Noah's flood" and "three rival teachers ... fasted as his people did": not on the list, not rechecked.
- Registry `thinness_statement` still says "the years after Ephrem's death". It is not in the `card:` block and not on the list.
- Registry `time_window: {start: 200, end: 410}` and `doorway_description` ("the year 201", "in 410 ... took on a formal structure") are not in the card block and were not touched.
- Topic "Free will and predestination" ("even their rival Bardaisan agreed"), "Jesus", and the other topics were not on the list.

## The check's fixes, applied

`Entry_Check.md` gave FIX with six changes, each applied word for word: the tile's "In prose, Ephrem answered"; "Church leaders" ending "in the three sieges, who died owning nothing."; "Persecution" naming "Habib, a village deacon near Edessa,"; the covenant alias without "Not monks or nuns."; the summary without "Men and women of the covenant promised to stay unmarried for life."; and `thinness_statement` reading "thinner on ordinary believers and women's own words." Synced with `engine.m6.cli sync` and `atlas-sync`.

## The doorway text and the judgment lines: the checks' fixes, applied

`Entry_Check_Judgments.md` gave FIX on two of Mark's chosen lines (Harmonius, Bardaisan's son, for the songs; "In hymns printed under Ephrem's name" for the hidden and the seen), applied word for word. `Doorway_Check.md` gave FIX on three sentences of `doorway_description` that the mend had left: the doorway now reads "Its people spoke Syriac and lived in the border cities between the Roman and Persian empires. Two of their teachers, Ephrem and Aphrahat, taught the faith in hymns and in prose. The story opens with a church in Edessa, struck by a flood in about 201.", applied word for word.

## Held back

`summary` is released as it was live, since Mar Yausep's card-back recording was made from it; the mended summary waits on Mark (`Open-Gaps.md`, "Syriac Christianity of Edessa and Nisibis: the mended card-back summary waits on Mark", 2026-12-07).
