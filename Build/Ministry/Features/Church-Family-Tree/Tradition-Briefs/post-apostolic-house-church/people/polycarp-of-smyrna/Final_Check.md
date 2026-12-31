# Final check: Polycarp of Smyrna

**FIX.** Nine changes, below, and the eighteen `secondReading` values. Fixes 1 and 2 correct failures in the card's content: a placeholder line ("XX") and a legacy line that claims more than its sources hold. The others are worded fixes. The brief needs no change. The entry fields `start`, `end` and `activeYear` go to Mark (last section).

The card is `polycarp-of-smyrna.card.json`. Each old text occurs once in its file. `anf01` is `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml`; `Guidi` is `cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt`.

## What was checked

- Step 1. Each field and each edit was tested against its rows and lines. The card's text was tested against bars 1 to 9. Findings: fixes 1, 2, 3, 5, 6 and 7.
- Step 2. The card was compared with the census card, line by line. Changes that `Card_Edits.md` does not list: fixes 4 and 8.
- Step 3. Every item the plan sends to the card is on it: who made him bishop, later memory, the year and the reigns, the eighty-six years, "conceded", the dove, the charges against the Jewish residents, and the rest of his letter.
- Step 4. All 18 renderings match the brief. Entry 2 joins the two spans the brief splits around "he told the church". All 18 printed wordings stand at their files and lines: the validator, run on a scratch census, finds no printed-wording error. Its 23 errors are all the `tools/quote_renderings.json` listing, which release step 3 rewrites.
- Step 5. See the table below.
- Step 6. Timeline lines and headlines: fixes 1, 3 and 4.
- Step 7. Census rules: fix 9. Quotation marks stand only around a source's own words. The card validates apart from the quote-renderings listing above.

## The fixes

**1. Bar 30 (a content failure): the Syriac chronicles line is a placeholder, "XX".** **Bar 30 and the timeline's time order: Photius (ninth century) sits before Bede (725) and the chronicles to 724 and 846.** The new text stands on Guidi 7214–7215 (R111), 10475–10476 (R112), 10499–10503 (R109) and 10683–10687 (R110).

File: `polycarp-of-smyrna.card.json`. Old:

```
    {
     "when": "Ninth century",
     "text": "Photius reads Polycarp's letter to the Philippians and finds it full of good advice, clear and simple.",
     "reference": "Photius, Library 126"
    },
    {
     "when": "725",
     "text": "Bede carries on the visit to Rome, where Polycarp cleansed many corrupted by Valentinus and Cerdo, and his martyrdom with Pionius.",
     "reference": "Bede, Greater Chronicle"
    },
    {
     "when": "Eighth and ninth centuries",
     "text": "XX",
     "reference": "Chronicles to 724 and to 846, in Chronica minora (Guidi)",
     "note": "They disagree with the earlier sources and with each other.",
     "confidence": "Contested"
    },
```

New:

```
    {
     "when": "725",
     "text": "Bede carries on the visit to Rome, where Polycarp cleansed many corrupted by Valentinus and Cerdo, and his martyrdom with Pionius.",
     "reference": "Bede, Greater Chronicle"
    },
    {
     "when": "Eighth and ninth centuries",
     "text": "The Syriac chronicle to 724 says Polycarp and Papias were martyred when persecution arose in Asia. The chronicle to 846 names him a disciple of John, ordained by the holy apostles. It says Trajan ordered him burned, and that the flame of the pyre stood like an arch over his head. It later names him among the many martyred under Marcus Aurelius and Lucius Verus, and says he ruled for seventy years.",
     "reference": "Chronicles to 724 and to 846, in Chronica minora (Guidi)",
     "note": "They disagree with the earlier sources and with each other.",
     "confidence": "Contested"
    },
    {
     "when": "Ninth century",
     "text": "Photius reads Polycarp's letter to the Philippians and finds it full of good advice, clear and simple.",
     "reference": "Photius, Library 126"
    },
```

**2. Bar 30 (a content failure): `legacy.traces[3]` claims more than its sources hold.** It says the two Syriac chronicles carry on his visit to Rome. They carry on only his death and his teacher (R109–R112). Michael the Syrian gives both the visit and the death (R105, R108). No held source shows that Michael gives "other reigns and other companions".

File: `polycarp-of-smyrna.card.json`. Old:

`Two Syriac chronicles and Michael the Syrian, in the twelfth century, do the same, with other reigns and other companions.`

New:

`Michael the Syrian, in the twelfth century, does the same. Two Syriac chronicles carry on his death, under other reigns, and one joins Papias to it.`

**3. Bar 1 and bar 24: a motive is added in a timeline note.** The note on the crowd at Martyrdom 12 says "told by people who had reason to blame them". No old source gives that motive. A listener could also hear it as saying that the blame was deserved. The note on Martyrdom 18 already says it rightly.

File: `polycarp-of-smyrna.card.json`. Old:

`The charge is the church's own, told by people who had reason to blame them.`

New:

`The charge is the church's own.`

**4. Bar 30: a held detail is dropped without a listing.** The Philomelium line loses "which had asked for it" from the census card. It stands at anf01 4263 ("Since, then, ye requested"). `Card_Edits.md` lists only the names that were added. Keep what holds.

File: `polycarp-of-smyrna.card.json`. Old:

`The church sends its account to the church at Philomelium by its brother Marcus, and asks`

New:

`The church sends its account to the church at Philomelium, which had asked for it, by its brother Marcus, and asks`

**5. Bar 3: a reckoning that only a modern work makes.** `uncertain[8]` gives two reckonings from the modern dates in McGiffert's notes: "only a little before" and "about thirty-five". Rigor keeps a date that only a modern work gives off the card. Eusebius's own figures stay.

File: `polycarp-of-smyrna.card.json`. Old (first):

`Eusebius tells it first, and the modern dates in McGiffert's notes would put it only a little before.`

New:

`Eusebius tells it first.`

Old (second):

`Eusebius's own figures give about twenty-one to thirty-two years, and the modern dates in McGiffert's notes about thirty-five.`

New:

`Eusebius's own figures give about twenty-one to thirty-two years.`

**6. Bar 30: a field its evidence does not hold.** `uncertain[11]` says only the church's account of his death is held in Greek. The Martyrdom of Pionius is also held in Greek (Gebhardt 4800–4808, S16), and the card renders quotation 17 from that Greek.

File: `polycarp-of-smyrna.card.json`. Old:

`only the church's account of his death is held in Greek.`

New:

`only the church's account of his death, and the account of Pionius, are held in Greek.`

**7. Bar 30: a later writer's work credited to Ignatius.** One `sources.about` entry names Ignatius as the author of the Martyrdom of Ignatius and of the later letters "written under Ignatius's name". The card says elsewhere that both were written later than Ignatius. Split the entry in two.

File: `polycarp-of-smyrna.card.json`. Old:

```
    "title": "Letters to Polycarp, to the Smyrnaeans and to the Ephesians; the Martyrdom of Ignatius; later letters written under Ignatius's name",
    "author": "Ignatius of Antioch",
    "date": null,
    "language": "English translation",
    "file": "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml"
   },
```

New:

```
    "title": "Letters to Polycarp, to the Smyrnaeans and to the Ephesians",
    "author": "Ignatius of Antioch",
    "date": null,
    "language": "English translation",
    "file": "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml"
   },
   {
    "title": "The Martyrdom of Ignatius; later letters written under Ignatius's name",
    "author": null,
    "date": null,
    "language": "English translation",
    "file": "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml"
   },
```

**8. Bar 30: timeline changes that `Card_Edits.md` does not list.** Each one below is held at the evidence given. Only the listing is missing.

File: `Card_Edits.md`. Old:

`- The Irenaeus lines carry "About 180", the letter to Victor "About 190"; each was "Date unknown" or "In Victor's time". R7, R84-R86.`

New:

```
- The Irenaeus lines carry "About 180", the letter to Victor "About 190"; each was "Date unknown" or "In Victor's time". R7, R84-R86.
- The first period, and its lines on Ignatius and the letter, are now "Early in the second century", where each was "Date unknown". The brief, 1.1.1; R6, R36, R41. Tertullian is now "About 200" (R44), and Eusebius and Jerome are dated as their rows date them (R77, R88).
- Made bishop: Tertullian and Jerome move from the note into the line, Eusebius is added, and the line is rated Contested. R7, R44, R88, R118.
- Troas adds the rock (R145). Philippi adds his word that he writes only because they asked (R26). Valens adds his wife, greed and the call back (R38).
- Irenaeus as a boy adds the comings and goings, and what Polycarp told of the Lord's miracles and teaching. R8-R10.
- Anicetus: "Anicetus gives place to him" is added, and the note gives the two readings. R16, R45. The turning back adds Valentinus and Marcion. R18, R150.
- Martyrdom 7 adds that many were sorry they had come (anf01 3925-3926). The crowd at Martyrdom 12 adds the pagans and Jewish residents, with a note (R5, R64). The sail adds the bread, the metal and the smell (Martyrdom 15). The dagger adds the blood, and its note the dove (Martyrdom 16; R69). The trial line no longer opens "In the stadium", which the line before now gives.
- The Nicetes line becomes two: Nicetes's reason and the church's answer, then the centurion. R64; Martyrdom 17 and 18. The twelfth martyr adds the pagans and the crown. R4, R73, R143.
- The Victor line becomes three: Victor's accession, Asia's custom and Polycrates. R82-R85. Irenaeus to Victor adds the brethren in Gaul, the fasting and "no one was ever cast out". R86, R87, R146.
- The copyists' reference becomes "Martyrdom of Polycarp 22". Eusebius's line adds the persecutions, First Peter and Ignatius's letters (R77, R92, R93). Jerome's line adds John, the Passover, Marcion and Valentinus (R88).
```

**9. Bar 30 and census rule (the entry's short texts, bar 18): the entry's `legacy` gives a note as the witness.** It says "The Library's note says it was Anicetus." An old source names Anicetus: Irenaeus (R13), and Socrates after him (R94). A listener would think only a modern note does.

File: `Card_Edits.md`. Old:

```
| `why`, `voices`, `relationsSummary`, `legacy` | — | No change: none repeats a claim the brief no longer makes. |
```

New:

```
| `why`, `voices`, `relationsSummary` | — | No change: none repeats a claim the brief no longer makes. |
| `legacy` | "The Library's note says it was Anicetus." | "Irenaeus, who knew Polycarp, says it was Anicetus." The old source names him (R13); a note is no witness. |
```

## secondReading

Each rendering was compared with the source checker's rendering in `Source-Check.md`. "By grace you are saved, not by works" came in with the M13 mend after the source check, so it was compared with the original at anf01 3255–3258. None changes meaning.

| # | Quote (opening) | Set `secondReading` to | Why |
|---|---|---|---|
| 0 | as on a rock that cannot move | same | |
| 1 | Stand firm, like an anvil under the hammer | minor | "takes blows" for "is wounded"; "great" for "noble" |
| 2 | Do not treat them as enemies | minor | "treat" for "count" |
| 3 | antichrist | same | |
| 4 | the firstborn of Satan | same | |
| 5 | by grace you are saved, not by works | same | Compared with the printed English (it was added after the source check) |
| 6 | Do you know me? | same | |
| 7 | I know you: the firstborn of Satan. | same | |
| 8 | Good God, what times you have kept me for | minor | The question becomes an exclamation |
| 9 | Away with the atheists! Find Polycarp! | minor | "Find" for "let him be searched out" |
| 10 | God's will be done. | same | |
| 11 | Away with the atheists. | same | |
| 12 | I have served him eighty-six years | minor | "curse" for "blaspheme" (said in `uncertain`) |
| 13 | Hear me say it plainly: I am a Christian. | same | |
| 14 | You threaten me with a fire | same | |
| 15 | This is the teacher of Asia | minor | The closing "the gods" comes from the printed English (said in the entry) |
| 16 | more precious than the finest jewels | same | |
| 17 | the birthday of the blessed martyr Polycarp | same | |

## Entry fields for Mark: `start`, `end`, `activeYear`

No held source settles any of the three numbers, so none is given as a FIX.

- **`end` (155) and `activeYear` (155).** The year 155 rests only on a modern reckoning, which the research file rates Dominant Modern Reconstruction (R80). The old sources differ. The church's account gives a day and a month and no year (R75). Eusebius puts his death under Marcus Aurelius, who reigned 161 to 180 (R77). Plain counting from Jerome's Chronicle, the seventh year of Marcus, gives about 167 (R80). Socrates puts it under Gordian (R94), and a Syriac chronicle under Trajan (R109). Choosing among them is a judgment the sources do not make.
- **`start` (110).** No held source gives a year. The earliest datable moment is his meeting with Ignatius, "early in the second century", which no source fixes to a year.
- For Mark: keep the map's numbers as a placement and say so, or set them to a reading the sources hold: Eusebius's reign (161 to 180) or Jerome's Chronicle (about 167). Under rigor, 155 itself cannot appear in any text on the card.
