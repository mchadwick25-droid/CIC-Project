# Census entry edits: The Latin Apologists

The entry-field fixes from `Final_Check.md` (item 8), with Mark's rulings on the dates and the Gelasian words. The census, `cic-website/data/world-census.json`, entry `latin-apologists`, was not edited. The other E9 changes in `Card_Edits.md` stand as listed there.

field | old value | new value
---|---|---
start | 197 | 200
end | 320 | 317
dates | c. 200 to early 4th c. | c. 200 to early 4th c. (unchanged)
people, Minucius Felix, year | 205 | 197 (a sort position only, at Tertullian's year, the start of tertullian-s-voice; no year is held)
people, Arnobius of Sicca, year | 295 | 300
people, Commodianus, year | 250 | 303 (a sort position only, at Lactantius's year, the start of lactantius; no year is held)
people, order | tertullian-s-voice, Minucius Felix, Commodianus, Arnobius of Sicca, lactantius | tertullian-s-voice, Minucius Felix, Arnobius of Sicca, lactantius, Commodianus
voices[2] | Arnobius of Sicca - a teacher of rhetoric who wrote seven books against the gods, by one account to convince his bishop that he meant it | Arnobius of Sicca - a teacher of rhetoric who wrote seven books against the gods, by the account of Jerome's Chronicle to convince his bishop that he meant it
voices[3] | Commodianus - who wrote catechism in acrostic verse that does not scan, and whose date is not known | Commodianus - who wrote instructions in acrostic verse, and whose home and date are not known
legacy | Lactantius named the Latin defenders before him and judged them. Minucius Felix, he wrote, might have been a fit champion of truth had he given himself wholly to it; Tertullian was skilled in literature of every kind but had little readiness in eloquence; and Tertullian's Apology had pleaded the cause in full, but only by answering accusers, where Lactantius set out to teach the whole faith. Eusebius, writing in Greek, quoted Tertullian's Apology from a Greek translation and called him well versed in the laws of the Romans. Jerome named Tertullian, Minucius, Arnobius and Lactantius together to defend a Christian's use of pagan books, and judged their style: Tertullian rugged and uncouth, Lactantius with a flow of eloquence worthy of Cicero, Arnobius lengthy and unequal. A later Latin list of books the church was not to receive, carried under the name of Gelasius, set the works of Tertullian, Lactantius, Commodian and Arnobius among the apocrypha. And Lactantius' Latin was good enough that the Renaissance called him the Christian Cicero and printed him before it printed most of the Fathers - the Divine Institutes was among the first books off a press in Italy, in 1465. | Lactantius named the Latin defenders before him and judged them. Minucius Felix, he wrote, might have been a fit champion of truth had he given himself wholly to it; Tertullian was skilled in literature of every kind but had little readiness in eloquence; and Tertullian's Apology had pleaded the cause in full, but only by answering accusers, where Lactantius set out to teach the whole faith. Eusebius, writing in Greek, quoted Tertullian's Apology from a Greek translation and called him well versed in the laws of the Romans. Jerome named Tertullian, Minucius, Arnobius and Lactantius together to defend a Christian's use of pagan books, and judged their style: Tertullian rugged and uncouth, Lactantius with a flow of eloquence worthy of Cicero, Arnobius lengthy and unequal. A later Latin list of books the church was not to receive, carried under the name of Gelasius, set the works of Tertullian, Lactantius, Commodian and Arnobius among the apocrypha, which ends by declaring such books condemned with their authors; who made it, and when, is disputed.

Not applied:

- people, Cyprian: not added. His entry, cyprian-of-carthage, is told within latin-pastoral-congregational-christianity, and the validator rejects it here. The check recommends a census link for later: latin-apologists to cyprian-of-carthage, "in contact with", on Lactantius's judgment of him (anf07 4472-4474, 4571-4573) and Part 2's use of To Demetrianus.
- documentedStories, "The Morning the Church at Nicomedia Came Down": flagged by the check, not rewritten here. It needs its own rewrite before the entry closes.

## documentedStories: The Morning the Church at Nicomedia Came Down (rewritten)

The rewrite of the entry's one documented story, flagged in `Final_Check.md` (item 8, and For Mark 5) and in `Card_Edits.md` E7. It replaces the bullet "documentedStories ... not rewritten here" under Not applied above. The census was not edited. The full replacement object, in the census shape:

```json
{
 "title": "The Morning the Church at Nicomedia Came Down",
 "when": "303, the feast of Terminus and the day after",
 "tier": "1",
 "verification": "checked against the primary text in translation",
 "teaser": "On the feast of Terminus in 303, soldiers pulled down the church at Nicomedia in a few hours, and the next day a man tore down the edict against the Christians.",
 "text": "At first light on the feast of Terminus, the Roman god of boundary stones, in 303, the prefect arrived at the church at Nicomedia in Bithynia. Army commanders, tribunes and officials of the treasury came with him, and once the gates had been forced open, they searched everywhere for an image of the Christians' God. They found the books of Scripture and burned them, while the church's vessels and furniture were left to be plundered. The fullest account of that morning is a book called On the Deaths of the Persecutors, addressed to a Christian named Donatus, which does not name its author. Written after the persecution had ended, it says the feast was chosen to put an end, as it were, to the Christian religion. The church stood on rising ground within view of the palace. According to the book, the emperor Diocletian and Galerius, who ruled under him as Caesar, watched as if from a watchtower and argued at length over whether to burn it. Diocletian's view won, since many large buildings surrounded the church and he feared a fire that size would burn part of the city. Then the Praetorian Guards, the emperor's own soldiers, came in battle order, carrying axes and other iron tools. Once they were let loose all over the site, they leveled that lofty building to the ground in a few hours. Lactantius, a Christian who taught rhetoric, the art of public speaking, had been called to Bithynia to teach it. In his Divine Institutes, a handbook of the Christian faith, he says that he was teaching there at the time God's church was overthrown. On the next day an edict, an emperor's written order, was published. It stripped Christians of every honor and office, and laid them open to torture whatever their rank or standing. Any lawsuit brought against them was to be heard, yet they could not themselves go to court over a wrong, adultery or theft. Nor could they gain their freedom or cast a vote. A man tore the edict down and cut it in pieces, saying in scorn, \"These are the triumphs of Goths and Sarmatians.\" The book calls what he did improper, though done with high spirit. Eusebius of Caesarea, who wrote in the same years, adds that the man held high honors in public life. He says it happened while two of the rulers were in the city. The man was seized at once and brought to judgment. The book says he was tortured and then burned alive by the forms of the law, and that he bore his sufferings with admirable patience until he was burned to ashes.",
 "caveat": "The fullest account is On the Deaths of the Persecutors, written after the persecution ended, and the book names no author. Jerome lists a book On Persecution among Lactantius's works, but no old source says the two are one book. Lactantius's own Divine Institutes says only that he was teaching in Bithynia when the church was overthrown. Neither the book nor Eusebius gives the name of the man who tore down the edict.",
 "sources": [
  {
   "work": "On the Deaths of the Persecutors, addressed to Donatus, ch. 12-13 (the book names no author)",
   "type": "primary",
   "note": "The church leveled on the feast of Terminus, the edict the next day, and the man who tore it down.",
   "file": "cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml",
   "lines": "10152-10174",
   "quote": "A certain person tore down this edict, and cut it in pieces"
  },
  {
   "work": "On the Deaths of the Persecutors, ch. 1",
   "type": "primary",
   "note": "The book's address to Donatus, and its opening, written once the persecution had ended.",
   "file": "cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml",
   "lines": "9975-9983",
   "quote": "tranquillity having been re-established throughout the Roman empire"
  },
  {
   "work": "Lactantius, Divine Institutes V.2",
   "type": "primary",
   "note": "Lactantius was teaching rhetoric in Bithynia when the church was overthrown.",
   "file": "cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml",
   "lines": "4487",
   "quote": "When I was teaching rhetorical learning in Bithynia, having been called thither"
  },
  {
   "work": "Eusebius, Church History VIII.5",
   "type": "primary",
   "note": "A second witness to the man who tore down the edict, his high rank, and two rulers in the city.",
   "file": "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml",
   "lines": "43830-43858",
   "quote": "seized the edict as it was posted openly and publicly, and tore it to"
  }
 ],
 "modernWorks": [
  {
   "title": "Constantine and Eusebius",
   "author": "T. D. Barnes",
   "year": "1981",
   "publisher": "Harvard",
   "note": "Chronology of the edicts."
  }
 ]
}
```

### Old and new, field by field

field | old value | new value
---|---|---
title | The Morning the Church at Nicomedia Came Down | The Morning the Church at Nicomedia Came Down (unchanged)
when | 23–24 February 303 | 303, the feast of Terminus and the day after
tier | 1 | 1 (unchanged)
verification | checked directly against the primary text | checked against the primary text in translation
teaser | A professor of rhetoric in Diocletian’s capital watches the Great Persecution begin from across the street. | On the feast of Terminus in 303, soldiers pulled down the church at Nicomedia in a few hours, and the next day a man tore down the edict against the Christians.
text | Lactantius was teaching Latin rhetoric at Nicomedia when, at first light on the feast of the Terminalia, the prefect arrived at the city’s church with officers and soldiers. It stood on rising ground in full view of the palace, and Lactantius says Diocletian and Galerius watched from a height, arguing about whether to burn it. Fire might spread to the houses; so the Praetorians came with axes and leveled it ‘in a few hours’. The doors were forced, the Scriptures found and burned, the building plundered. The next day the edict was posted: Christians stripped of legal standing, their books surrendered, their assemblies forbidden. A man — Lactantius gives no name; Eusebius says he was of high rank — tore the edict down, mocking it aloud as a proclamation of victories over Goths and Sarmatians; he was arrested, ‘not only tortured, but burnt alive’, and, the text says, bore it with patience. Lactantius lost his post. He wrote the Divine Institutes over the following years to make the Christian case to exactly the educated class that had watched the church come down, and in old age wrote On the Deaths of the Persecutors to record how each emperor who signed the edict died. It is a partisan book, unsparing about its enemies’ agonies; but for the first day of the persecution it is the only eyewitness. | At first light on the feast of Terminus, the Roman god of boundary stones, in 303, the prefect arrived at the church at Nicomedia in Bithynia. Army commanders, tribunes and officials of the treasury came with him, and once the gates had been forced open, they searched everywhere for an image of the Christians' God. They found the books of Scripture and burned them, while the church's vessels and furniture were left to be plundered. The fullest account of that morning is a book called On the Deaths of the Persecutors, addressed to a Christian named Donatus, which does not name its author. Written after the persecution had ended, it says the feast was chosen to put an end, as it were, to the Christian religion. The church stood on rising ground within view of the palace. According to the book, the emperor Diocletian and Galerius, who ruled under him as Caesar, watched as if from a watchtower and argued at length over whether to burn it. Diocletian's view won, since many large buildings surrounded the church and he feared a fire that size would burn part of the city. Then the Praetorian Guards, the emperor's own soldiers, came in battle order, carrying axes and other iron tools. Once they were let loose all over the site, they leveled that lofty building to the ground in a few hours. Lactantius, a Christian who taught rhetoric, the art of public speaking, had been called to Bithynia to teach it. In his Divine Institutes, a handbook of the Christian faith, he says that he was teaching there at the time God's church was overthrown. On the next day an edict, an emperor's written order, was published. It stripped Christians of every honor and office, and laid them open to torture whatever their rank or standing. Any lawsuit brought against them was to be heard, yet they could not themselves go to court over a wrong, adultery or theft. Nor could they gain their freedom or cast a vote. A man tore the edict down and cut it in pieces, saying in scorn, "These are the triumphs of Goths and Sarmatians." The book calls what he did improper, though done with high spirit. Eusebius of Caesarea, who wrote in the same years, adds that the man held high honors in public life. He says it happened while two of the rulers were in the city. The man was seized at once and brought to judgment. The book says he was tortured and then burned alive by the forms of the law, and that he bore his sufferings with admirable patience until he was burned to ashes.
caveat | Lactantius was in the city and is the primary witness, but wrote On the Deaths of the Persecutors more than a decade later with an openly providential thesis; the man who tore down the edict is named only in later tradition. | The fullest account is On the Deaths of the Persecutors, written after the persecution ended, and the book names no author. Jerome lists a book On Persecution among Lactantius's works, but no old source says the two are one book. Lactantius's own Divine Institutes says only that he was teaching in Bithynia when the church was overthrown. Neither the book nor Eusebius gives the name of the man who tore down the edict.
sources | 1. Lactantius, On the Manner in Which the Persecutors Died, ch. 12–13 (primary): The demolition, the edict, the man who tore it down. 2. Lactantius, Divine Institutes, book V (primary): Written during the persecution; the argument against persecutors. 3. Eusebius, Church History VIII.5 (primary): Independent notice of the man who tore down the edict. | Four items, each with its file, lines and a verbatim quote (in the JSON above): the book ch. 12-13; the book ch. 1; Lactantius, Divine Institutes V.2; Eusebius, Church History VIII.5.
modernWorks | Constantine and Eusebius, T. D. Barnes, 1981, Harvard: Chronology of the edicts. | kept as it was

### Why each change

- Removed, as E7 lists them not found: "over the following years", "to make the Christian case to exactly the educated class that had watched the church come down", and "It is a partisan book" (Research, Census leads). Also removed, as held by no source: "Lactantius lost his post" (Jerome says only that he had few pupils and turned to writing, R118); "their books surrendered, their assemblies forbidden" (the book's edict, 10174, says neither); "to record how each emperor who signed the edict died"; "the only eyewitness".
- On the Deaths of the Persecutors is no longer told as Lactantius's (Do not say, R110, R111, R154). The text calls it "the book" and says it names no author. The caveat gives Jerome's book On Persecution and says no old source joins the two. The first source's `work` drops "Lactantius," and says the book names no author. Lactantius stands in the story only for what his own Divine Institutes V.2 says.
- `when`: "23-24 February" is the translator's footnote conversion (`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10152-10154, footnote "23d of February"), not the book's words. The Research Dates table gives "in 303" and "on the feast of Terminus".
- `verification`: the book survives in the Library only in English (no Latin De mortibus is vendored), and Eusebius only in English. So "in translation", not "directly".
- The caveat's "openly providential thesis" was a judgment, and "named only in later tradition" rested on the translator's note (`npnf201_eusebius-church-history-life-of-constantine.xml` 43841-43844), a modern work. Both are gone. The caveat now says neither old witness names the man.
- Tier 1 holds. The happening stands in named authors' texts of the same years: Lactantius (V.2, the church overthrown while he taught in Bithynia) and Eusebius (VIII.5, the edict torn down, the man's rank). The fullest scene comes from a book of the same time whose author is not named, and the text and caveat say so aloud. No collection, attributed tradition or reconstruction is involved.
- Form: straight quotes only, no en or em dashes, no non-ASCII characters in the new object; no modern work in the text; American spelling (honor, leveled, plundered). The one quotation in the text is the book's own words, verbatim at `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174.
- Reading level (`Engine/checks/check_brief.py`, `check()`, run on the eight paragraphs of the text): 443 words, 22 sentences, mean 20.1 words, grade 8.3, reading ease 71.5 (names left out). Sentences past 25 words: the opening (26), the commanders and the gates (29), the book named (28), the watchtower (30), the burning (31); each carries one chain of events. The "pattern of three" flags are the source's own lists (commanders, tribunes, treasury officials; wrong, adultery, theft; axes and iron tools).

### Each sentence and its source

Paragraphs as written (the census `text` is one string): 1 = sentences 1-3; 2 = 4-5; 3 = 6-8; 4 = 9-10; 5 = 11-12; 6 = 13-16; 7 = 17-20; 8 = 21-22.

n | sentence | source lines
---|---|---
1 | At first light on the feast of Terminus, the Roman god of boundary stones, in 303, the prefect arrived at the church at Nicomedia in Bithynia. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10152 ("the festival of the god Terminus"), 10161 ("When that day dawned, in the eighth consulship of Diocletian and seventh of Maximian, suddenly, while it was yet hardly light, the prefect ... came to the church in Nicomedia"). 303 from the consuls, Widely Accepted (Research, Dates, R110). Bithynia: `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4487 (Lactantius in Bithynia), `npnf203_theodoret-jerome-gennadius-rufinus.xml` 41033-41035 (Nicomedia). The gloss on Terminus is Research, Words to explain.
2 | Army commanders, tribunes and officials of the treasury came with him, and once the gates had been forced open, they searched everywhere for an image of the Christians' God. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "together with chief commanders, tribunes, and officers of the treasury ... the gates having been forced open, they searched everywhere for an image of the Divinity."
3 | They found the books of Scripture and burned them, while the church's vessels and furniture were left to be plundered. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "The books of the Holy Scriptures were found, and they were committed to the flames; the utensils and furniture of the church were abandoned to pillage".
4 | The fullest account of that morning is a book called On the Deaths of the Persecutors, addressed to a Christian named Donatus, which does not name its author. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 9960-9975: the title and "Addressed to Donatus", with no author named; 9981 ("my best beloved Donatus"). R110, R111; Do not say (R110, R111, R154). "Fullest": no other held source gives the scene (R102 and R112 give the overthrow and the man only).
5 | Written after the persecution had ended, it says the feast was chosen to put an end, as it were, to the Christian religion. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 9983 ("all the adversaries are destroyed, and tranquillity having been re-established throughout the Roman empire"); 10152 ("was chosen, in preference to all others, to terminate, as it were, the Christian religion").
6 | The church stood on rising ground within view of the palace. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "That church, situated on rising ground, was within view of the palace".
7 | According to the book, the emperor Diocletian and Galerius, who ruled under him as Caesar, watched as if from a watchtower and argued at length over whether to burn it. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161 ("Diocletian and Galerius stood, as if on a watch-tower, disputing long whether it ought to be set on fire"); Galerius as Caesar: 10141, where Diocletian "could struggle no longer against his friends, and against Cæsar and Apollo", after "the will of Galerius" in the same chapter.
8 | Diocletian's view won, since many large buildings surrounded the church and he feared a fire that size would burn part of the city. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "The sentiment of Diocletian prevailed, who dreaded lest, so great a fire being once kindled, some part of the city might he burnt; for there were many and large buildings that surrounded the church."
9 | Then the Praetorian Guards, the emperor's own soldiers, came in battle order, carrying axes and other iron tools. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "Then the Pretorian Guards came in battle array, with axes and other iron instruments". The gloss on the guards is the narrator's plain word.
10 | Once they were let loose all over the site, they leveled that lofty building to the ground in a few hours. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10161: "having been let loose everywhere, they in a few hours levelled that very lofty edifice with the ground."
11 | Lactantius, a Christian who taught rhetoric, the art of public speaking, had been called to Bithynia to teach it. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4487: "When I was teaching rhetorical learning in Bithynia, having been called thither" (Latin `lactantius_divinae-institutiones-lat_brandt1890-csel-tei.txt` 22773-22777); R102. Jerome, `npnf203_theodoret-jerome-gennadius-rufinus.xml` 41033-41036: "summoned to Nicomedia ... taught rhetoric there" (R118).
12 | In his Divine Institutes, a handbook of the Christian faith, he says that he was teaching there at the time God's church was overthrown. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4487: "and it had happened that at the same time the temple of God was overthrown"; R102. The gloss: Research, Words to explain (Institutes), and R104 ("another thing to instruct, which we do", `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4569-4571).
13 | On the next day an edict, an emperor's written order, was published. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "Next day an edict was published". Gloss: Research, Words to explain.
14 | It stripped Christians of every honor and office, and laid them open to torture whatever their rank or standing. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "depriving the Christians of all honours and dignities; ordaining also that, without any distinction of rank or degree, they should be subjected to tortures".
15 | Any lawsuit brought against them was to be heard, yet they could not themselves go to court over a wrong, adultery or theft. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "that every suit at law should be received against them; while, on the other hand, they were debarred from being plaintiffs in questions of wrong, adultery, or theft".
16 | Nor could they gain their freedom or cast a vote. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "and, finally, that they should neither be capable of freedom, nor have right of suffrage."
17 | A man tore the edict down and cut it in pieces, saying in scorn, "These are the triumphs of Goths and Sarmatians." | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "A certain person tore down this edict, and cut it in pieces, improperly indeed, but with high spirit, saying in scorn, “These are the triumphs of Goths and Sarmatians.”" The quote is verbatim, printed English (the Latin is not held).
18 | The book calls what he did improper, though done with high spirit. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "improperly indeed, but with high spirit". The book's judgment, in its voice.
19 | Eusebius of Caesarea, who wrote in the same years, adds that the man held high honors in public life. | `npnf201_eusebius-church-history-life-of-constantine.xml` 43830-43838: "a certain man, not obscure but very highly honored with distinguished temporal dignities ... seized the edict as it was posted openly and publicly, and tore it to pieces" (R112). Same years: `npnf201_eusebius-church-history-life-of-constantine.xml` 43431-43433 ("we saw with our own eyes the houses of prayer thrown down"); Research S17.
20 | He says it happened while two of the rulers were in the city. | `npnf201_eusebius-church-history-life-of-constantine.xml` 43857-43858: "and this was done while two of the sovereigns were in the same city,—the oldest of all, and the one who held the fourth place in the government after him."
21 | The man was seized at once and brought to judgment. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "Having been instantly seized and brought to judgment".
22 | The book says he was tortured and then burned alive by the forms of the law, and that he bore his sufferings with admirable patience until he was burned to ashes. | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "he was not only tortured, but burnt alive, in the forms of law; and having displayed admirable patience under sufferings, he was consumed to ashes." Praise in the book's voice.

Each source item's `quote` was checked verbatim at its `file` and `lines` (anf07 10152-10174, 9975-9983, 4487; npnf201 43830-43858).
