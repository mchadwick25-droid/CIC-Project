# Doorway check: `records/worlds/syr.yaml`

Checked against `Engine/steps/card-check.md`, `Engine/Bar.md` bars 1 to 9 and 30, and `Engine/standard/`. Evidence: `Research.md` (rows, Dates table, Do not say, Not for the brief), `Plan.md`, the card, the brief, and the sources at the cited lines.

**Verdict: FIX.** Three findings, all in `doorway_description`. The two topic notes hold.

`doorway_description` is a folded scalar (`>-`), so the line breaks in the file do not matter. Old and new text are given as one run of prose. The file to change is `records/worlds/syr.yaml`.

## doorway_description, sentence by sentence

| Sentence | Result | Bar | Evidence |
|---|---|---|---|
| This is the church that sang its teaching. | held | | R225 and R114 (Sozomen: Ephrem set the church's teaching to Harmonius's metres, and the Syrians sang his odes); R125 (Theodoret); S3-S6, Ephrem's own hymns. |
| Its people spoke Syriac, a sister language of the Aramaic Jesus spoke. | **not held** | 1, 3 | R128 (Jerome: Ephrem wrote "in the Syriac language") holds "Syriac". No row says what language Jesus spoke, or how Syriac relates to it. That claim comes only from modern language study. Ephrem himself calls his language "the Aramaic language" (`ephraim_prose-refutations_mitchell1912-1921.txt` 1491), so "a sister language of the Aramaic" also sets his own name for it aside. |
| They lived in the border cities between the Roman and Persian empires. | held | | Edessa and Nisibis throughout (R28, R130, R131, R135; S24, S27). |
| Their great teachers, Ephrem and Aphrahat, taught the faith through hymns and plain teaching pieces, not learned treatises. | **not held** | 1, 6 | "Not learned treatises" is false. Ephrem's Prose Refutations (S8, on the card's own source list) argue in prose against Bardaisan, Marcion and Mani, and the brief tells it (brief line 13). Aphrahat's Demonstrations (S28) are prose teaching. "Plain" does not fit Ephrem's prose. "Great" is praise in the narrator's voice. The sentence is also a "not X but Y" turn (bar 17). |
| The story opens with the first trace of a church in Edessa, a building struck by a flood in about 201. | **not held** in part | 1, 3, 6 | "Struck by a flood in about 201" holds: R28, R228, R229; Dates table "about 201, worked out". "Struck" keeps the Do not say entry on the flood (R28, R228). "The first trace" does not hold. No old source ranks this entry first. Edessa's own founding book has Abgar tell Addai to build a church (card timeline, Teaching of Addai line 57), and the Book of the Laws (S9) is early 3rd century. Calling the flood entry the first trace sets their own story aside and makes a judgment only a modern work makes; its wider form is on Not for the brief ("That the flood of 201 marks the oldest church building known anywhere"). |
| It closes in about 410, when the bishops of the church in Persia met in council, the bishop of Nisibis among them. | held | | R134 (the eleventh year of Yazdgard); Dates table "about 410, worked out" (R134, R135); "nous tous, évêques rassemblés de divers lieux, au nombre de quarante" (S27 16521); R135 (Hosea, bishop of Nisibis, second metropolitan, 17724-17746); his signature, third of the list, "Moi, Osée, év. de Nisibe, j'adhère à tout ce qui est écrit ci-dessus" (17861). It keeps the Do not say entry on the covenant (R217-R224): the synod is Persia's, with Nisibis's bishop among its metropolitans. |

Mark's three ruled faults are mended. The covenant sentence is gone, so the Do not say entries on the covenant (R217-R224; R217, R218, R220) are kept. The "more official" clause is gone. Both years now say "about", as the Dates table works them out.

Do not say, whole list: no other entry is touched. Reading level of the mended text is within the hard limits.

## Fixes

### Fix 1 (bars 1, 3)

- Old: `Its people spoke Syriac, a sister language of the Aramaic Jesus spoke. They lived in the border cities between the Roman and Persian empires.`
- New: `Its people spoke Syriac and lived in the border cities between the Roman and Persian empires.`

The two sentences join, so that dropping the clause does not leave a run of short one-fact sentences (bar 23).

### Fix 2 (bars 1, 6)

- Old: `Their great teachers, Ephrem and Aphrahat, taught the faith through hymns and plain teaching pieces, not learned treatises.`
- New: `Two of their teachers, Ephrem and Aphrahat, taught the faith in hymns and in prose.`

Held by S3-S8 (Ephrem's hymns and Prose Refutations) and S28 (Aphrahat's Demonstrations). "Two of their teachers" names two without ranking them.

### Fix 3 (bars 1, 3, 6)

- Old: `The story opens with the first trace of a church in Edessa, a building struck by a flood in about 201.`
- New: `The story opens with a church in Edessa, struck by a flood in about 201.`

### The mended text, whole

> This is the church that sang its teaching. Its people spoke Syriac and lived in the border cities between the Roman and Persian empires. Two of their teachers, Ephrem and Aphrahat, taught the faith in hymns and in prose. The story opens with a church in Edessa, struck by a flood in about 201. It closes in about 410, when the bishops of the church in Persia met in council, the bishop of Nisibis among them.

## Topic: Hymns and music

`Sozomen says Ephrem wrote hymns of the church's teaching to answer the songs of Bardaisan's son Harmonius.`

**Holds.** `npnf202_socrates-sozomen-ecclesiastical-histories.xml` 32080-32101 (R114, R225): Harmonius, Bardaisan's "son", put Greek opinions into "the lyrical songs which he composed". Ephrem, "apprehensive, lest they should imbibe the same opinions", "composed similar poems in accordance with the doctrines of the Church". The songs are Harmonius's, as the earlier check's FIX set (bar 7 met). "To answer" is Sozomen's stated purpose. It matches the brief, line 13.

## Topic: The Bible and how to read it

`In hymns printed under Ephrem's name, the hidden and the seen go together, as Christ and the holy oil do.`

**Holds.** `npnf213_gregory-great-ephraim-syrus-aphrahat.xml` 20319-20321 (R88), in the Hymns for the Feast of the Epiphany (div at 20028): "Christ and chrism are conjoined; the secret with the visible is mingled". "Printed under Ephrem's name" keeps the S5 attribution and the Not for the brief line on the Epiphany hymns (bar 3 met). It matches the brief, line 33. "Holy oil" is the plain word for chrism.

## Note, not blocking

R135 cites 17724-17746, which name Hosea among the bishops confirmed. The line that shows him at the synod, his signature, is 17861. It could be added to the row. Chabot's note (16456-16470) says some bishops signed after the synod. Hosea signs third, after the catholicos and Maruta, and no old line puts him elsewhere.
