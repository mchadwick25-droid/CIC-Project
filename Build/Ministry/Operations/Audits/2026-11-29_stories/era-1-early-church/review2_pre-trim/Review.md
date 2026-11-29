# Review 2, the brief review: The Early Church Era (`era-1-early-church`)

Kind: era (`kinds/era.md`). The era kit has no tiers and names no sample brief, and `reference/` holds no era brief, so the brief is judged against the bar and the era kit's form alone. Approved length (story header): 450 to 475 words, about 3:00.

## Verdict: READY WITH FIXES

Provisional verdict, after one hearing: a clear, well-ordered story of the age that holds to the end, with six small blocking faults, each settled by an exact change below.

- Test lines (bar 10): what was happening to the church (persecutions under Trajan's rule, Decius, 303; the fallen; baptism; the long peace), in the world (a Roman army taking Jerusalem, crowds blaming floods and famine, emperors' edicts, a civil war for Rome), where (Jerusalem and Pella, Gaul to Edessa, Carthage, Alexandria, Rome), and the questions left (the fallen, baptism, the Father and the Son): each can be filled after one hearing.
- Does it hold? Yes. The one place the thread slips is the Novatian sentence (paragraph 5).

## Keep

1. The opening: the Temple burning, Josephus who saw it, and the church already gone to Pella.
2. Tertullian's cry, "The Christians to the lion!", set up by the Tiber and the Nile.
3. Dionysius at Alexandria and Q2, the pale and trembling who went up to sacrifice.
4. Galerius's edict in its own words, the concession closing on Q3.
5. The close on the questions still open: the fallen, a true baptism, the Father and the Son.

## The source check

29 sentences checked (the quotes counted as sentences). **HELD: 27. NOT HELD: 2.**

A note on one HELD sentence: "Many gave way, and some held under torture." The cited row E18 (NP1 37955-37962, and 37965-37968) tells of those who gave way under torture; the holding under torture is held a few lines on, in the same letter: Julian and Cronion confessed and "were beaten and finally burned" (NP1 37970-37981, VI.41.14-15).

**NOT HELD 1 (bar 2, Softened).** "A long peace followed."
- Source: E23-E24 (NP1 39929-39959, 40489-40528): after the baptism quarrel (E21) came Valerian's persecution, ended when he was taken captive and his son freed the bishops; only then the peace Eusebius describes (E28, "before the persecution in our day"). Told straight after the baptism quarrel, the sentence tells a listener there was peace from the 250s to 303. That changes the record and drops a persecution.
- Change: "A long peace followed." becomes "After one more persecution, a long peace followed."

**NOT HELD 2 (bar 7, Moved).** "In 311 the emperor Galerius, whom Eusebius calls the author of it all, fell gravely ill."
- Source: E33-E34 (NP1 45403-45428, 45443-45450): Eusebius gives the illness no year, and 311 is the year of the edict. The illness came before it (the editor's note at NP1 45413-45419 places it before the end of 310, and On the Deaths of the Persecutors puts it in Galerius's eighteenth year). The year has moved from the edict onto the illness.
- Change: "In 311 the emperor Galerius, whom Eusebius calls the author of it all, fell gravely ill." becomes "By 311 the emperor Galerius, whom Eusebius calls the author of it all, had fallen gravely ill."

**The heart.** It is the right heart for an era from what the sources show: churches spreading through the cities under an empire that punished them, the force of 250 and 303, the persecutor's own concession, and the questions the age left open. Its essence (paragraph 2: churches from Gaul to Edessa, 70 to 312, and an empire that punished them and at times turned on them in force) is told by about word 95, inside the first minute (bars 10 and 11 met). The outline's fuller essence, with the turn of 311 and the questions, was cut under Cut first 11, which the approved length took.

## The craft check

Tool output (warnings, not findings): `profile_readability`: 552 words, grade 9.2 (8.2 names out), reading ease 70.2 names out, 19.0 words a sentence, longest 35: pass. `check_brief_craft.py` listed 7 lines:
- Sentences 3, 7, 19 and 26, "names a source": each credit is one the witness rule requires (a wonder; Tertullian's account of Pliny; Eusebius's praise of the peace; Constantine's prayer in Eusebius's report). Not findings.
- Sentence 8, "not X but Y": this is Trajan's ruling as the record gives it (E6, ANF3 1581-1583), not a rhetorical turn. Not a finding.
- Sentence 10, "well past 30 words (63)": the tool has joined Q1's sentence to the next one at the closing quote mark. The real sentences are 35 and 28 words. Not a finding.

| Bar | Mark | Where not met |
|---|---|---|
| 12 Opening | MET | |
| 13 Once, in order | MET | |
| 14 A story | MET | |
| 15 Explain it | NOT MET | "defeated his rival at Rome": the act of war is given with no reason, though Eusebius gives one (NP1 48411-48422), and the rival is not said (scan finding, upheld) |
| 16 Its own voice | MET | |
| 17 A tell | NOT MET | "Now an emperor prayed to Christ.": a summing-up close (listener finding, upheld) |
| 18 Names | MET | |
| 19 Ending | MET | |
| 20 The thread | NOT MET | "Novatian's party, who held, his opponents said, that there was no hope for them, was treated as strangers." (listener finding, upheld) |
| 21 Plain words | NOT MET | "saw the decree arrive": "decree" is on Words to explain ("an emperor's order") and is first heard here with no plain sense. "Edicts" later carries its sense in the sentence ("edicts ordered"). |

## The readers' findings

| From | Finding | Bar | Ruling | Why |
|---|---|---|---|---|
| scan (S010) | "defeated his rival at Rome" | 15 | upheld | Eusebius gives the reason (to free those oppressed at Rome, NP1 48411-48422), and the brief gives neither the reason nor who the rival was |
| listener, tell | "Now an emperor prayed to Christ." | 17 | upheld | It repeats the praying told one sentence before, as the narrator's closing flourish; the era closes on its questions |
| listener, thread | "Novatian's party, who held, his opponents said, that there was no hope for them, was treated as strangers." | 20 | upheld | Novatian is never introduced, "them" can be heard as his party, and "strangers" is not tied to the church |

Upheld: 3. Not upheld: 0. Rulings are in `Review_Rulings.json`.

## Blocking findings and exact changes

1. **Bar 2.** "A long peace followed." becomes "After one more persecution, a long peace followed."
   - Do not say, to add: "A long peace followed" told straight after the baptism quarrel → "After one more persecution, a long peace followed" (Valerian's persecution, E23-E24, came between).
2. **Bar 7.** "In 311 the emperor Galerius, whom Eusebius calls the author of it all, fell gravely ill." becomes "By 311 the emperor Galerius, whom Eusebius calls the author of it all, had fallen gravely ill."
   - Do not say, to add: "In 311 Galerius fell ill" → "By 311 Galerius had fallen gravely ill" (311 is the edict's year; the old sources do not date the illness to it, E33, E34).
3. **Bar 15.** "In 312 Constantine, praying, Eusebius says, to God and to Christ, defeated his rival at Rome." becomes "In 312, Eusebius says, Constantine prayed to God and to Christ and marched on the rival who held Rome, to free its people, and defeated him." (E35, NP1 48411-48422; ANF7 10616, Maxentius "kept himself within Rome".)
   - Do not say, to add: "defeated his rival at Rome" with no reason → Eusebius's reason, credited: to free those oppressed at Rome (E35).
4. **Bar 20.** "Novatian's party, who held, his opponents said, that there was no hope for them, was treated as strangers." becomes "Novatian, a priest at Rome, held, his opponents said, that there was no hope for the fallen. The bishops ruled that he and his party were strangers to the church." (E20, NP1 38265-38294: "a presbyter of the church at Rome"; "should be considered by the church as strangers".)
5. **Bar 21.** "saw the decree arrive" becomes "saw the emperor's order arrive".
6. **Bar 17.** Cut the closing sentence "Now an emperor prayed to Christ." The brief then ends "...and how the Father and the Son are one God."

## Notes (optional for the reviser)

1. **Length.** The draft runs 552 words, about 3:40 at 150 a minute, against the approved 450 to 475 words, about 3:00. The fixes above add about 20 more words. There is no bar line for a brief's length, so this does not block. The thread should take it to Mark: the outline's Cut first list is spent, so either he widens the length or the reviser cuts, with the cuts listed for review 3.
2. "His edict gave the reason:" follows "fell gravely ill", so a listener can hear it as the reason for the illness or for the edict of release. "His edict gave the reason for the persecution:" ties it to 303.
3. "All he found, Tertullian says, was a refusal to sacrifice": Tertullian has Pliny also find dawn hymns and a pledge against crime (ANF3 1574-1581). "The only fault he found" is closer.
