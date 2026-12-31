# Final check: Syriac Christianity (Edessa/Nisibis)

**FIX.** 20 changes, below. Each card text is a JSON string value, quoted here without its JSON escapes.

## secondReading

| Quote | Set | Against |
|---|---|---|
| Neither King Abgar nor the apostle Addai forced anyone… | same | the source checker's rendering |
| Wherever we are, we all bear Christ's one name… | same | the source checker's rendering |
| Explore the sea, but do not try to probe the Lord of the sea. | minor | the source checker's: one repeated verb becomes two |
| We are Christians. We do not worship what people make… | same | the source checker's rendering, word for word |
| He saved us without a wall… | same | the source checker's rendering |
| Those blessed men owned nothing. They made us their wealth… | minor (was same) | the source checker's: the play on "possessed" and "possessions" is lost |
| My virgins with their fasting, my chaste ones in sackcloth! | same (was minor) | the printed English at 14367-14368 |
| And some of us are overcome, | same | the printed English at Hallock 62 |

Same 6, minor 2, changes meaning 0. Every printed wording stands at its file and lines. Philip's quote and Aphrahat's have their Syriac only in unreadable scans, but a held print confirms each: Nau's Latin (53780-53786) for Philip's, and Parisot's Latin for Aphrahat's ("Aliqui autem e nobis superantur", 22332-22333). So both printed wordings stay.

## Fixes

### A. Philip's book has no date in the old sources (bars 3, 4, 7, 30)

The line in R148 that calls Bardaisan "an aged man" is in `anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml` 69036-69037. It comes after "Here endeth the Book of the Laws of Countries" (69032-69033) and a rule line. It is another writer's passage about a work of Bardaisan's, so it is not Philip's. No held old source dates Philip's book. The brief's "In those years" (about 201), the card's "Early 200s" and the notes page's date row all rest on R148.

1. `syriac-edessa-nisibis.part1.txt`, paragraph 5. Old: `In those years Philip, a disciple of Bardaisan,` New: `Philip, a disciple of Bardaisan,`
2. `syriac-edessa-nisibis.card.json`, the period with headline "Philip, a disciple of Bardaisan, writes at Edessa what Christians there believe and do", its `when`. Old: `Early 200s` New: `Date unknown`
3. The same period. Change each of its six lines' `when` (six occurrences). Old: `Early in the 200s` New: `date unknown`
4. The same period, its first line, `text`. Old: `He calls Bardaisan an old man, famous for his learning.` New: `A passage printed after the book's end, by a writer it does not name, calls Bardaisan an old man, famous for his learning.`
5. The same line, `reference`. Old: `; Book of the Laws of Countries, cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml lines 69036-69037` New: `; passage after the Book of the Laws of Countries, cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml lines 69036-69037`
6. The same line, `note`. Old: `Worked out from Bardaisan's old age.` New: `The book gives no year. Bardaisan is alive and speaking in it.`
7. `Card-Handover.md`, Dates the brief told roughly: delete this row: `| in those years (Philip, after the flood of about 201) | none given | Bardaisan's old age | R148 |`
8. `Card_Edits.md`, section 9, the `sources`, Bardaisan's book row, new column. Old: `a dialogue on free will written at Edessa by Philip, a disciple of Bardaisan, in his old age` New: `"A dialogue on free will written at Edessa by Philip, a disciple of Bardaisan."`

### B. The card's text against its sources (bars 1, 2, 30)

9. `syriac-edessa-nisibis.card.json`, timeline line "Jerome adds that Jacob, bishop of Nisibis, is well known…", `note`. Old: `Jerome, Theodoret, Philostorgius and later chronicles give the rescue to Jacob's prayers.` New: `Jerome, Theodoret and later chronicles give the rescue to Jacob's prayers. Philostorgius says Jacob showed the citizens what to do and fought with a firm hope in God.` (Philostorgius, line 194, names no prayers. R165 says the same.)
10. `syriac-edessa-nisibis.card.json`, `uncertain`, "Whether Jacob lived through the sieges". Old: `Jerome, Philostorgius and later chronicles credit Jacob's prayers, and the later chronicles add Ephrem's.` New: `Jerome and later chronicles credit Jacob's prayers, and the later chronicles add Ephrem's. Philostorgius says Jacob showed the citizens what to do.`
11. `syriac-edessa-nisibis.card.json`, timeline line "Under the second bishop, Babu…", `note`. Old: `The printed English spells his name "Babes." Its translator gives Babu.` New: `The printed English spells his name "Babes" in this hymn and "Babu" in another.` (Babu stands in the hymn text at 15194, not in a translator's note.)
12. `syriac-edessa-nisibis.card.json`, `uncertain`. Old: `Babu or Babes. The printed English spells the name of Nisibis's second bishop Babes. Its translator gives Babu.` New: `Babu or Babes. The printed English spells the name of Nisibis's second bishop Babu in one hymn and Babes in another.`
13. `syriac-edessa-nisibis.card.json`, timeline line "Eulogius becomes bishop…", `text`. Old: `Theodoret says Meletius ordained him to the pastorate of Edessa.` New: `Theodoret says Meletius is reported to have ordained him to the pastorate of Edessa.` (Theodoret: "is also reported to have ordained", 15589.)
14. `syriac-edessa-nisibis.card.json`, `relationsSummary`. Old: `Tatian, whose gospel the church read, and` New: `Tatian, whose gospel Edessa's founding book has the church reading, and` (Only that book says so. The card's own open question "The one-book gospel" says the same.)

### C. Entry fields: claims the brief no longer makes, and dates (census rules; bars 3, 4, 30)

15. `Card_Edits.md`, section 9. Replace this row:
```
| `voices[1]` (Aphrahat) | "...between 336 and 345..." | "...the first ten in about 337..." | R136; `Research.md`, S28 |
```
with these four rows:
```
| `voices[1]` (Aphrahat) | " between 336 and 345, the last of them composed deep inside Shapur's persecution." | ", the first ten in about 337." | R136; `Research.md`, S28; the brief no longer tells the persecution |
| `voices[2]` (Tatian) | "and Edessa's later founding story pictures its people hearing his harmony read" | "and Edessa's founding book pictures its people hearing his harmony read" | no old source gives the book's date (R27) |
| `voices[4]` (Jacob) | "the Chronicle of Edessa places it in 337 or 338" | "the Chronicle of Edessa places it in "the year 649" of the Greeks" | R32; the Dates table leaves Jacob's year out |
| `voices[6]` (Simeon bar Sabbae) | the whole voice | removed | the brief no longer tells the Persian persecution |
```
16. `Card_Edits.md`, section 9. Replace this row:
```
| `sources`, Aphrahat | "...336-345..." | "Twenty-three letters written from inside the Persian empire. The first ten date to about 337; ..." | R136 |
```
with these two rows:
```
| `sources`, Aphrahat, note | the whole note | "Twenty-three letters written from inside the Persian empire. The first ten date to about 337. Demonstration 6 writes to the men and women under a vow." | R136, R217, R218; the brief no longer tells the persecution |
| `sources`, Sozomen | "Sozomen, Ecclesiastical History II.9–14, III.16"; "The fullest surviving narrative of Shapur II's persecution of the Persian church, and an independent notice of Ephrem's famine relief in his last year." | "Sozomen, Ecclesiastical History III.16"; "An independent notice of Ephrem's famine relief in his last year." | the brief no longer tells the persecution |
```
17. `Card_Edits.md`, section 9: delete the row that begins `| `legacy`, added | none | three paragraphs:`. It gives no words, so the release cannot apply it word for word and this check cannot test it. If the paragraphs are wanted, the card hand words them for a later check.
18. `Card_Edits.md`, section 10. Replace:
```
- `voices`: Ephrem's "hundreds of hymns" and that he died within the month the crisis ended; the Aphrahat letters' count and his drafting a circular letter in a synod's name; Tatian's break with Rome; Bardaisan at Abgar the Great's court; Jacob's start as bishop about 309; Simeon bar Sabbae's refusal to collect a tax and his death.
```
with:
```
- `voices`: Ephrem's "hundreds of hymns"; the Aphrahat letters' count and his drafting a circular letter in a synod's name; Tatian's break with Rome; Bardaisan at Abgar the Great's court, and his later tradition rejecting him over whether the body is raised; Jacob's start as bishop about 309.
```
(Palladius, line 471, holds Ephrem's death "after a month".)
19. `Card_Edits.md`, section 10. Replace:
```
- `sources`: the notes on Aphrahat (Demonstration 21 and the persecution), Tatian's Diatessaron as "the standard gospel text," Sozomen on Shapur's persecution, and Palladius "gathered about fifty years after the fact."
```
with:
```
- `sources`: Tatian's Diatessaron as "the standard gospel text," and Palladius "gathered about fifty years after the fact."
```

### D. American spelling (census rule; the brief becomes `longDescription`)

20. `syriac-edessa-nisibis.part2.txt`: `shared their honour with` → `shared their honor with`; `the newly baptised glisten` → `the newly baptized glisten`. `syriac-edessa-nisibis.part3.txt`: `should be armour for the country` → `should be armor for the country`. (`tools/check_spelling.py` flags all three once they are in the census.)

## The Representative `entry` block: for Mark

The block is unchanged. Each item below breaks the bar or a census rule, and the evidence settles it:

- `tile`: "from the flood of 201 to the year 410"; `summary`: "Between about 200 and 410"; `intro`: "(200–410 CE)". Bar 4: both years are worked out, so the Dates table words them "about 201" and "about 410".
- `tile`: "In 410, forty bishops…". Bar 4, as above.
- `tile`: "and Ephrem moved to Edessa" (in 363). Bars 3 and 9: the Do not say list and Not for the brief both bar it.
- `tile`: "Some men and women vowed, before baptism, … the sons and daughters of the covenant", followed by "In Persia, the teacher Aphrahat wrote letters, one of them to these vowed men and women." Bar 9: this tells the covenant at Edessa and Nisibis from Aphrahat. R220 also leaves open whom his "covenant of God" before baptism means.
- `tile`: "There, a later Greek church historian says, the king believed a charge that their bishop was a friend of the Roman emperor, taxed the Christians heavily and had their priests killed." It breaks the census rule, since the brief no longer tells the persecution and the research holds no row for it. It names Sozomen by role alone (`standard/witness-aloud.md`). "Their bishop" reads as the vowed people's bishop, but Sozomen's Symeon was bishop of Seleucia-Ctesiphon (bar 7).
- `summary`: "They lived in town with their families." Bars 1 and 3. Aphrahat has "Woman then ought to dwell with woman, and man to dwell with man" (`npnf213…xml` 25839-25840), and the Do not say list says the held text does not settle whether they lived inside the congregations.
- `summary`: "In the 340s, King Shapur II turned on the Christians of Persia. Bishop after bishop was killed." This breaks the census rule, and no held date gives "the 340s".
- `topics`, "Monks and nuns": "but stayed inside the ordinary congregation". `aliases`, Sons and Daughters of the Covenant: "the vowed order inside the congregation". Bars 3 and 9, on the same Do not say row.
- `topics`, "The emperor and the state", "Persecution" and "Martyrs". These break the census rule (the Persian persecution). "Endurance became a shared ideal" and "became the Persian church's models of holding fast" are judgments that no old source gives (bar 3).
- `topics`, "Heresy and false teaching": "and his writing shapes how we see them". Bar 3: this is a modern judgment.
- `topics`, "Church leaders": "Bishops and vowed celibates both held authority; the record never settles who ranked higher." Bar 1: no row holds it.
- `recordHolds`: "Thin on … the years after Ephrem." The new `sourcing` drops this, because R36, R196 to R200 and R100 to R106 hold those years.

These need a judgment beyond the sources, so they go to Mark:

- `topics`, "The Bible and how to read it", and "Hymns and music" ("the congregation learned the faith by its tune").
- `aliases`, Ihidaye, "Not hermits or monks". The Syriac word is not in the research, and the held English prints "monks" and "solitaries".
- `shaped`, Aphrahat. He wrote in Persia and names no city.
- `tile`, "each with a refrain that came back after every verse".

## Notes (not blocking)

1. The `modern` of the last quote ends in a comma because it is the brief's quoted span ("And some of us are overcome," he wrote). The validator matches on that span.
2. Timeline, Sharbil: "The whole city rejoices at the quiet that follows" joins his death to the emperor's later decree (64692-64694). "At the emperor's decree of quiet" would be closer.
3. `syriac-edessa-nisibis.brief.txt`, the joined copy, has the same "In those years" sentence as part 1. `Evidence.md` 1.5.2 cites R148 for it.
