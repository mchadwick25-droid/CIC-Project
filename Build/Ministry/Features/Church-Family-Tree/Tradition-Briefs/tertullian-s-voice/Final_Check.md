# Final check: Tertullian's Voice

**FIX: 14 changes, plus the four `secondReading` verdicts below. One question goes to Mark: the entry's `start` and `activeYear` (and `end`).**

Fresh Opus hand. I read `steps/card-check.md`, `Bar.md`, the pages in `standard/`, `steps/card.md`, `kinds/` (there is no tradition page), the brief and its three parts, `Plan.md`, `Card-Handover.md`, `Source-Check.md`, `Research.md` (Dates, Quotes offered, Do not say, Not for the brief, Census leads), `tertullian-s-voice.card.json`, `Card_Edits.md` and the entry's census card. I compared the old and new card field by field and opened the sources at the lines cited for every quote and for the timeline lines I tested (Apology 1, 18, 30, 39, 42, 50; Prescription 13, 20, 21, 36, 37, 38; Against Marcion I.1, I.2, I.6, I.15 with Kroymann; On the Flesh of Christ 5; Against Praxeas 1, 2, 8, 12 with Kroymann; The Chaplet 1, 11; To Scapula 3, 4, 5; On Modesty 1, 21 with CSEL 20; On the Veiling of Virgins 1; On Fasting 1; On Monogamy 1, 2; Jerome, Lives 53 in English and Latin, and the Chronicle; Augustine, On Heresies 86; Rufinus; Jerome, Apology against Rufinus II.19, Letter 5; the Mansi decree).

What passes. The three part files joined by a blank line equal `tertullian-s-voice.brief.txt`, with 10, 9 and 9 paragraphs, as `Card_Edits.md` says. Each quote's rendering equals the brief's word for word. Each printed wording stands at its file and lines. "I am the heir of the apostles" is printed cleanly at Oehler 2289, so its Latin may stay (the batch 6 originals ruling: an original stands as the page prints it). The Apology 50 Latin is damaged at Oehler 30954 ("^Flures ^'effidmur"), with no second print, and the card already gives its English alone. Every item the plan sent to the card is on it (R17, R22, R24, R25, R33, R50, R58, R59, R64, R65, R67-R71, R73-R75, R82, R85, R89, R93, the R1, R53, R79, R86, R94, R87, R130, R106, R102, R111, R138 notes, Jerome warm and cold, the books cited and the later verdicts). Every card and source file exists; the card text has no quotation marks outside quotes, no dash, no audit file and no British spelling. The `modernWorks` list in the file equals the one already on the entry. `voices[0]`, `longDescription` and `briefParts` hold as `Card_Edits.md` words them.

## secondReading (step 5)

Each compared with the source checker's own rendering in `Source-Check.md`, Quotes, rendered from the originals.

| Quote | Checker's rendering | Verdict | Card now |
|---|---|---|---|
| `quotationOriginals[0]`, the blood of Christians | "We become more each time you mow us down; the blood of Christians is seed." | minor ("grow" for "become"; same sense) | minor: keep |
| `quotationOriginals[1]`, the heir of the apostles | "I am the heir of the apostles." | same | same: keep |
| `quotationOriginals[2]`, the root and the tree | "For root and shoot are two things, but joined; spring and river are two forms, but undivided; sun and ray are two forms, but they hold together." | minor ("tree" for frutex; a bare "two" for "two forms") | same: FIX 1 |
| `quotationOriginals[3]`, the church of the Spirit | "The church will indeed forgive sins, but the church of the Spirit, through a spiritual man, not the church that is a number of bishops." | minor ("yes" for "indeed") | same: FIX 2 |

None changes meaning. No bar 8 finding.

## Fixes

All in `tertullian-s-voice.card.json` unless another file is named.

### 1. `quotationOriginals[2]` `secondReading` (step 5)

- Old (the line after `"originalLines": "12221-12224",`): `"secondReading": "same",`
- New: `"secondReading": "minor",`

### 2. `quotationOriginals[3]` `secondReading` (step 5)

- Old (the line after the `originalLines` of FIX 4): `"secondReading": "same",`
- New: `"secondReading": "minor",`

### 3. `quotationOriginals[0]` `uncertain` (bar 30, bar 22: not held)

The sentence is not the last of chapter 50. The chapter goes on at `anf03_tertullian.xml` 4661-4675 ("Many of your writers exhort … we are acquitted by the Highest").

- Old: `"uncertain": "The Latin is held only in a damaged scan, so the English stands alone. The sentence is the last of the Apology's fiftieth chapter."`
- New: `"uncertain": "The Latin is held only in a damaged scan, so the English stands alone."`

### 4. `quotationOriginals[3]` `originalLines` (bar 8: the original's lines)

The Latin begins at line 15312 ("et ideo ecclesia quidem delicta do-"). Line 15311 holds none of it. `Source-Check.md` and `Research.md` both give 15312-15314.

- Old: `"originalLines": "15311-15314",`
- New: `"originalLines": "15312-15314",`

### 5. `quotationOriginals[2]` `uncertain` (bar 30: the note is not held)

The brief keeps "two things" for duae res. It gives a bare "two" only where the Latin has duae species and duae formae (Kroymann 12221-12224).

- Old: `The brief says two where the Latin says two things, two forms and two forms.`
- New: `Where the Latin says two forms, of the spring and the river and of the sun and the ray, the brief says two.`

### 6. Timeline, period 1, last line (bar 30: not held)

The line is not where the Apology ends (see FIX 3).

- Old: `"text": "Ends: the oftener the Christians are mown down, the more they grow; the blood of Christians is seed.",`
- New: `"text": "Says the oftener the Christians are mown down, the more they grow; the blood of Christians is seed.",`

### 7. Timeline, period 4, first line (bar 22)

As it stands, "copied part of it" has no subject of its own and reads as Tertullian's act. In the source the man copied it ("He, as it happened, had transcribed a portion of it", `anf03_tertullian.xml` 22506-22507; Kroymann 14522, "qui forte descripserat").

- Old: `by the fraud of a man who was then a brother, copied part of it full of mistakes and published it.`
- New: `by the fraud of a man who was then a brother, who copied part of it full of mistakes and published it.`

### 8. Timeline, period 0, `headline` (bar 30: a headline its source does not hold)

Jerome places him first of the Latin writers after Victor and Apollonius, a place in his list (Latin "primus post Victorem et Apollonium", Migne 55613; the card's own `uncertain`, Foremost). The headline drops that and says first of all.

- Old: `"headline": "A man of Carthage, set first among the Latin writers",`
- New: `"headline": "A man of Carthage, first of the Latin writers after Victor and Apollonius",`

### 9. Timeline, period 14, `headline` (bar 30)

Eusebius says the Apology was put into Greek, and he quotes it. He does not say he read it in Greek, and at III.33 he speaks of taking his account "from the Latin Apology" (npnf201 10272-10304, 19555-19556).

- Old: `"headline": "Eusebius reads the Apology in Greek",`
- New: `"headline": "Eusebius quotes the Apology, put into Greek",`

### 10. The two keys that are not card fields (bar 30: the census rule that the card pass the validator)

`modernWorks` and `connections` are not in `CARD_KEYS` (`tools/validate-census.mjs` line 207). If the file is set into `card` as it stands, the validator fails. `modernWorks` is already on the entry, unchanged, so nothing moves.

- Old: the whole `"modernWorks": [ … ]` member (from line 1218) and the whole `"connections": [ … ]` member (from line 1259), with the comma before `"modernWorks"`.
- New: both members removed, so the file closes after the `timeline` array. The entry's own `modernWorks` stays as it is.

### 11. `Card_Edits.md`: changes the card makes that it does not list (step 2, bar 30)

Each change holds against its source (checked at the lines above). They are only unlisted. Add these bullets at the end of the section "Changed inside kept timeline lines", directly after the bullet that begins `- The old two-scenes period is split`:

```
- The first period: Jerome's "Born at Carthage" line and his "first of the Latin writers" line (from the About 393 period) are joined into one line; "Born" is dropped. Eusebius's "well versed in the laws" line moves to his own period, joined with the Greek translation. The old headline "A convert from Carthage" goes. R6, R86, R99.
- Apology 1: "Argues that to condemn the name of Christian unheard, out of ignorance, is unjust …" becomes "Says the truth asks one thing of earthly rulers: not to be condemned unheard." The hatred of the name goes to Connections. R3.
- Prescription 38: "Says one rival teacher cut the Scriptures with a knife, Marcion, and another kept them whole but bent their meaning, Valentinus." becomes "Says Marcion used the knife, not the pen, on the Scriptures, while Valentinus kept the whole text but bent its meaning by taking the proper sense from every word." R41.
- Prescription 36 adds "He calls the church of Rome happy …". R39.
- On Monogamy 1: "the unspiritual take them again and again" becomes "the Psychics, the merely natural ones, pile them up". R78.
- Against Praxeas 1, the withdrawal: "was separated from the carnally-minded by its acknowledgment" becomes "later withdrew from the carnally-minded, on its acknowledgment"; its note now says the text names no city. R54.
- Against Praxeas 1, the bishop: "and gave his peace to the churches of Asia and Phrygia" goes to Connections; "brought in heresy, put the Paraclete to flight" is added. R53.
- Against Praxeas 2: "three in degree, form and aspect, not in condition, substance or power, yet of one substance" becomes "three in degree, not in condition, yet of one substance, one condition and one power". R55.
- Against Praxeas 12: "in the sense of person, not of substance" is dropped. R58.
- Against Praxeas, the Latin words: the reference becomes Kroymann's lines, and the note adds "No old source says he coined them." R55, R57, R58.
- On Modesty 1: "I remit, to those who have done the repentance" becomes "I forgive, to those who have done penance", and "from one he mocks as the chief priest, the bishop of bishops" is added. R79.
- Jerome's list of the volumes against the church moves from the On Modesty period to Jerome's own period, joined with the old age line; the "Old age" period goes. R89.
- Augustine's period: "About 428" becomes "In Augustine's time as bishop", and the basilica line is reworded. R105; the Dates table.
- Vincent 18, the second line: "changed his belief" is dropped and "too little tenacious of Catholic doctrine" added. R110.
- The decree: "lists Opuscula Tertulliani among the books not received, beside the History of Eusebius and the works of Lactantius" becomes "lists the little works of Tertullian among the books not received, apocryphal". R113.
- Every kept line's reference now gives its file and lines.
- `uncertain`, The governors: "who sat as judges for Rome" becomes "who sat as judges". R1.
- `uncertain`, Why he turned: "whom he had earlier refuted" moves to the new item "Whom he had refuted", and "; he alone gives that reason" is added after Jerome's reason. R88, R106.
- `uncertain`, The witnesses: the label "The witnesses." is added.
- `uncertain`, The quoted Latin: "Kroymann's scan misreads one word of the sentence on the Spirit, which Oehler's print confirms" is dropped, as that quotation is no longer on the card.
- `sources.about`, Jerome's Lives: the title now names chapters 5, 7, 18, 24, 40, 53 and 70.
```

### 12. Entry field `dates` (step 8: not held)

"From about 197" rests on modern works (R1; Research, Census leads). The Dates table gives "around the year 200". This change of words does not move the entry on the map.

- Old: `"dates": "From about 197",`
- New: `"dates": "Around the year 200",`

### 13. Entry field `documentedStories[0]`, "The Soldier Who Would Not Wear the Crown" (step 8: false and not held)

`Card_Edits.md` changes `when` and one phrase. More of the item is false against The Chaplet 1 (`anf03_tertullian.xml` 7688-7728):

- "on the accession of new emperors" and "one by one" are not in the source, which says only "while the bounty of our most excellent emperors was dispensed in the camp".
- "He was stripped of his cloak and boots": in the source he puts them off himself.
- "to await execution": he "awaits in prison the largess of Christ", and his end is not told (Do not say, R28).
- "Many Christians, he reports, condemned the man": he says "whether on the part of Christians I do not know, for those of the heathen are not different". That is false as worded.
- "the Christians of Carthage" (teaser): the book names no place (R26).
- "not swearing by the emperor's genius": the Chaplet does not say it.
- "What interests Tertullian is not the soldier but …" and "The argument he started … never closed": not held, and a "not X but Y" turn and a summing-up line (bar 17).
- The dashes are for drama (bar 17).
- Barnes is a modern work in `sources` (census rule: a modern work goes in `modernWorks`). The date it was cited for is gone.

The quotation marks in the new text go only around the held English of The Chaplet 1. Change these members of the item:

- `when`: old `"c. 211"`, new `"date unknown"`
- `teaser`: old `"At a military donative one man carries his laurel wreath in his hand instead of on his head, and the Christians of Carthage argue about whether he was a fool."`, new `"At a bounty given out in a camp, one soldier holds his laurel crown in his hand instead of wearing it, says he is a Christian, and is judged headstrong and rash."`
- `text`: old, the whole text from `"Tertullian opens On the Military Crown with the event that prompted it.` to `before it becomes denial, never closed."`; new:

```
"Tertullian opens The Chaplet with the event that prompted it. A bounty from the emperors was being given out in a camp, and the soldiers came up for it crowned with laurel. One stood with his head uncovered and the crown in his hand. Asked why he was dressed differently, he said he had no liberty to wear the crown with the rest, and when pressed for his reasons he answered: I am a Christian. He was taken before the prefects. He put off his heavy cloak and his boots, gave up his sword, and was put in prison. Adverse judgments were then passed on him, Tertullian reports, as ‘headstrong and rash, and too eager to die’, for bringing trouble on the bearers of the Name over ‘a mere matter of dress’. Whether they came from Christians, he says he does not know, for the heathen's are no different. Tertullian took the soldier's side. The man had been ‘more stedfast than the rest of his brethren, who had imagined that they could serve two masters’, and the critics, he says, had rejected the prophecies of the Holy Spirit. The soldier is unnamed, and what became of him is not told."
```

- `caveat`: old `"Tertullian is a contemporary but a partisan; the soldier’s name and the outcome are not given, and the ‘many’ who criticized him are known only through Tertullian’s scorn for them."`, new `"Tertullian writes soon after the event and takes the soldier's side. The soldier's name, the place and the outcome are not given, and those who judged him are known only through Tertullian, who says he does not know whether they were Christians."`
- `sources[0].note`: old `"The soldier, the crown, and the reaction of other Christians."`, new `"The soldier, the crown, and the judgments passed on him."`
- `sources[2]` (Barnes): remove it from `sources`, and add after `sources` a new member: `"modernWorks": [{"title": "Tertullian: A Historical and Literary Study, rev. ed.", "author": "Timothy D. Barnes", "year": "1985", "note": "Covers the dating and context of the Chaplet."}]`

`tier` "1" (a named author's text, `kinds/story.md`) and `verification` hold.

### 14. Entry field `documentedStories[1]`, "'You Wretches, If You Want to Die…'" (step 8: false and not held)

`Card_Edits.md` takes out the year, "the proconsul of Africa" and three claims, but gives no new words. More of the item is false against To Scapula 5 (`anf03_tertullian.xml` 8880-8899):

- "‘all the Christians of the city’": the source says "the whole Christians of the province". That is false as worded, and it sits in quotation marks, in the text and the caveat.
- "‘vigorously persecuting’", "‘You wretches … cliffs to leap from and ropes to hang by’" and "‘perhaps even persons of your own household’" are in quotation marks but are not the held wording. "To leap from" and "to hang by" are added.
- "the proconsul did not know what to do with them" (teaser): he had a few led to execution and spoke to the rest.
- "Tertullian tells it with approval" is not held as worded.
- "The governor's remark … may be Tertullian's polish" is speculation that no source holds.
- The Martyrdom of Polycarp is cited only for the contrast that comes out. De Ste. Croix is a modern work in `sources`.
- `tier` "2" means a collection. This is a named author's own text, so it is tier 1 (`kinds/story.md`).
- `verification` says the primary text was not read. The new text is checked against it.

Change these members of the item:

- `when`: old `"c. 185 (event); 212 (written)"`, new `"date unknown"`
- `tier`: old `"2"`, new `"1"`
- `verification`: old `"from reference summaries; primary text not yet read"`, new `"checked against the primary text in translation"`
- `teaser`: old `"Tertullian warns a governor with a story from Asia: a whole town’s Christians once presented themselves for execution, and the proconsul did not know what to do with them."`, new `"Tertullian warns a governor at Carthage with a story from Asia: the Christians of a whole province once presented themselves at the governor's judgment-seat, and he had a few executed and told the rest to find precipices or halters."`
- `text`: old, the whole text from `"Writing an open letter to Scapula, the proconsul of Africa, in 212,` to `was its most eloquent defender."`; new:

```
"Writing an open letter to Scapula, a governor at Carthage, Tertullian told him what a governor in Asia had once faced. When Arrius Antoninus was ‘driving things hard in Asia’, he says, ‘the whole Christians of the province, in one united band, presented themselves before his judgment-seat’. The governor had a few led to execution and said to the rest: ‘O miserable men, if you wish to die, you have precipices or halters.’ Tertullian warned Scapula that if the Christians of Carthage did the same, he would face so many thousands, men and women of every age and rank. He would have to decimate the city, and would see there ‘either kinsmen or friends of those of your own circle’."
```

- `caveat`: old `"Reported by Tertullian a generation after the event, at second hand and to make a rhetorical point; the scale (‘all the Christians of the city’) is not verifiable. The governor’s remark is quoted in Latin and may be Tertullian’s polish."`, new `"Tertullian's own report of a past governor in Asia, with no year, told to make his point to Scapula. The size of the crowd is his, and no other held source tells the story."`
- `sources[1]` (Martyrdom of Polycarp, ch. 4): remove it.
- `sources[2]` (de Ste. Croix): remove it from `sources`, and add after `sources` a new member: `"modernWorks": [{"title": "Christian Persecution, Martyrdom, and Orthodoxy", "author": "G. E. M. de Ste. Croix", "year": "2006", "note": "Covers voluntary martyrdom and the Asian episode."}]`

The title stays. It is our English for the governor's words, and changing it is not needed for a finding.

## For Mark

1. **`start` 197 and `activeYear` 197** (step 8: a year that moves the entry on the map). 197 rests on modern works (R1; Research, Census leads, "From about 197" and "active year 197": not in any held old source). The words the evidence holds are "around the year 200" (the Dates table, R86, R94). If you agree: `"start": 200` and `"activeYear": 200`. `end` 220 is not flagged in `Card_Edits.md`, but no held source gives it either. Jerome says only that he flourished under Severus and Caracalla, and "is said to have lived to a decrepit old age" (R86, R89). Whether it moves is your call.
2. **`connections`** (FIX 10). The census has no card field for it, so the Told elsewhere list leaves the card when the key comes out. `steps/card.md` puts that list under Connections. Whether a field is added is for you; until then the list stays in `tertullian-s-voice.card.json` and `Card-Handover.md`.
3. `reviewStatus` and `kind`, as `Card_Edits.md` already asks.

## Notes (never blocking)

1. The brief's "theatre" (part 1) and "travellers" (part 2) are British spellings. The census rule on American spelling is for the card, and the brief has passed, so I give no FIX. "Theater" and "travelers" would match it.
2. Timeline, period 0, second line: `when` is "date unknown". The Chronicle sets the notice at the sixteenth year of Severus (R94), so "In the reigns of Severus and Caracalla", as on the line above, would place it better.
3. Timeline, period 18, first line: "though Tertullian upholds the faith" settles a "he" that the English leaves open ("though he is himself an upholder of our faith", npnf203 45565-45566). Rufinus's Latin is not held, so it stands, but "though he is himself an upholder of our faith" would keep the English's own doubt.
