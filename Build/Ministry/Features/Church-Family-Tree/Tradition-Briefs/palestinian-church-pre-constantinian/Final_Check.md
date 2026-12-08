# Final check: The Church of Roman Palestine before Constantine

**FIX: 21 changes, all in `palestinian-church-pre-constantinian.card.json`, plus the four `secondReading` verdicts below. Three points go to Mark.**

Scope: the whole card, which had no card check before. I read the brief as it now stands, `Plan.md`, `Source-Check.md`, `Card_Edits.md` with its "After the batch review" section, the live census entry, and every timeline line, open question and quotation against its file and lines.

What passes:

- The brief's three parts, joined by a blank line, equal `palestinian-church-pre-constantinian.brief.txt`. They hold 9, 7 and 9 paragraphs, as "Entry fields, as they now stand" says.
- Step 2. The diff between the first card commit and the card now shows exactly the 17 listed edits on 18 lines, and nothing else. The first build's changes against the census entry match the 22 listed edits: eight open questions kept word for word, the others changed or added as listed, eight sources grown to seventeen, and `modernWorks` unchanged.
- Step 3. Every item the plan sent to the card is on it. That covers the Contested rows (R20, R21, R58, R115, R120, R128, R129, R133, R140, R142), Narcissus's age, Theoctistus and Theotecnus, the library claims, the dating of Africanus's letters, the tie to later Jerusalem, and the four wonders in their witnesses' voices (R7, R66, R77, R87).
- Step 4. Every `modern` rendering equals the brief's quote word for word. Printed wordings 1, 3 and 4 stand as printed at their files and lines. Printed wording 2 is short of its rendering (fix 1).
- `briefSources`. Every file exists, and every quotation and timeline file is among them.
- I did not run `node tools/validate-census.mjs`, since this check uses only read and search commands. `Card_Edits.md` says its only errors were the four missing `secondReading` values, which are set below.

## Fixes

### 1. `quotationOriginals[1]`, `printed` (bar 8: printed wording short of its rendering)

The rendering opens "Wherever people are found who are fit to help". The printed Greek starts one clause too late, at ἐπιτήδειοι, so it leaves out ὅπου γοῦν εὑρίσκονται οἱ ("wherever are found those"). Those words stand on line 3855, inside the card's own range 3855-3857 (the scan reads "oí" for οἱ).

- Old: `"printed": "ἐπιτήδειοι πρὸς τὸ ὠφελεῖν τοὺς ἀδελφούς, καὶ παρακαλοῦνται τῷ λαῷ προσομιλεῖν ὑπὸ τῶν ἁγίων ἐπισκόπων",`
- New: `"printed": "ὅπου γοῦν εὑρίσκονται οἱ ἐπιτήδειοι πρὸς τὸ ὠφελεῖν τοὺς ἀδελφούς, καὶ παρακαλοῦνται τῷ λαῷ προσομιλεῖν ὑπὸ τῶν ἁγίων ἐπισκόπων",`

### 2. Timeline, period "Early third century", Narcissus leaves (bar 28: a reason cut before its act)

Eusebius gives the reason first: base men spread a slander against Narcissus and swore oaths to it. "He could not in any wise endure the wickedness of these men", and so he fled (HE VI.9.4-6, npnf201 33353-33372). The card gives the flight with no reason.

- Old text: `Narcissus had long followed the philosophic life, a strict, simple life of study and prayer. He left the whole body of the church and hid for many years in desert and secret places.`
- New text: `The people of Jerusalem tell that base men spread a terrible slander against Narcissus and swore to it with oaths, though the believers knew his life too well to be moved. He could not endure their wickedness, and since he had long followed the philosophic life, a strict, simple life of study and prayer, he left the whole body of the church and hid for many years in desert and secret places.`
- Old reference: `Eusebius, Church History VI.9.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 33368-33372`
- New reference: `Eusebius, Church History VI.9.4-6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 33353-33372`

### 3. Timeline, same period, Narcissus returns (bar 7: moved onto the wrong bishop)

The card says he came back "in that bishop's time". That is the time of the bishop first ordained in his place. Eusebius names three bishops: "His name was Dius. He presided but a short time, and Germanio succeeded him. He was followed by Gordius, in whose time Narcissus appeared again" (npnf201 33399-33416).

- Old: `With Narcissus gone and no one knowing where he was, the heads of the neighboring churches thought it best to ordain another bishop. In that bishop's time Narcissus appeared again, as if raised from the dead, and the brethren begged him to take the bishopric back.`
- New: `With Narcissus gone and no one knowing where he was, the heads of the neighboring churches thought it best to ordain another bishop, Dius. Germanio followed him, and then Gordius, in whose time Narcissus appeared again, as if raised from the dead, and the brethren begged him to take the bishopric back.`

### 4. Timeline, same period, Alexander's letter to the Antinoites (bar 22: "there" is heard as Antinoë)

The letter says Narcissus "held the episcopate here before me": that is, at Jerusalem (npnf201 33553-33556). Coming straight after "the Antinoites", "there" puts Narcissus's see at Antinoë.

- Old: `Alexander wrote to the Antinoites that Narcissus, who held the bishopric there before him, now joined him in prayer.`
- New: `Alexander wrote to the Antinoites that Narcissus, who held the bishopric of Jerusalem before him, now joined him in prayer.`

### 5. Timeline, period "About 220 and after", Origen's inquiry (bar 1: a detail added)

Origen "consulted not a few Jews" (anf04 35299-35318). "Teachers" is not in the line.

- Old: `Origen says he asked not a few Jewish teachers for the Hebrew words behind the play on words,`
- New: `Origen says he asked not a few Jewish people for the Hebrew words behind the play on words,`

### 6. Timeline, period "In the reign of the emperor Alexander", Origen's pupils (bar 30: the line is not held at its cited lines)

The five years and the two bishoprics in Pontus stand at npnf201 36676-36684 ("Remaining with him five years ... both of them were honored with a bishopric in the churches of Pontus"). They are not in 36568-36571.

- Old: `"reference": "Eusebius, Church History VI.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 36568-36571"`
- New: `"reference": "Eusebius, Church History VI.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 36568-36571, 36676-36684"`

### 7. Timeline, the jar at Jericho: out of time order, and its reference (bar 30: `steps/card.md`, time order; the line is not held at its cited lines)

The line is dated "in the time of Antoninus, the son of Severus", which is before the reign of Alexander. Yet it sits in the period "In the reign of the emperor Alexander, about 231, and after", after Origen's return from Athens. The fifth, sixth and seventh translations stand at npnf201 34705-34706, outside the cited 34711-34713.

a. In that object, change the reference:
- Old: `"reference": "Eusebius, Church History VI.16.3, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 34711-34713"`
- New: `"reference": "Eusebius, Church History VI.16.3, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 34705-34713"`

b. Cut the whole object (`"when": "in the time of Antoninus, the son of Severus"` ... its reference), with its trailing comma, from the period "In the reign of the emperor Alexander, about 231, and after". Paste it as the last line of the period "Early third century", after the object whose text begins `Eusebius says letters of learned men of that time were kept`. Put a comma after that object's closing brace, and none after the pasted one.

c. That period's headline:
- Old: `"headline": "Narcissus and Alexander lead the church at Jerusalem together",`
- New: `"headline": "Narcissus and Alexander lead the church at Jerusalem together, and Origen finds a translation of the Psalms at Jericho",`

### 8. Timeline, period "About 251 to the 260s", Dionysius and the synod at Antioch (bar 2 and bar 22: the invitation is turned round)

Eusebius: "He states in this that he had been invited by Helenus, bishop of Tarsus, ... and the others who were with him, Firmilianus ... and Theoctistus, of Palestine, to meet them at the synod in Antioch" (npnf201 39022-39057). The card has Dionysius doing the inviting.

- Old text: `Dionysius, bishop of Alexandria, writes to Helenus, bishop of Tarsus, and others with him. They are Firmilian, bishop in Cappadocia, and Theoctistus of Palestine. He asks them to meet at the synod in Antioch, where some persons were trying to establish the schism of Novatus.`
- New text: `Dionysius, bishop of Alexandria, writes that Helenus, bishop of Tarsus, and others with him, Firmilian, bishop in Cappadocia, and Theoctistus of Palestine, invited him to meet them at the synod in Antioch, where some persons were trying to establish the schism of Novatus.`
- Old reference: `lines 39034-39057",`
- New reference: `lines 39022-39057",`

### 9. Timeline, same period, the three martyrs under Valerian (bar 2: the record sharpened, its reason cut; bar 7; bar 18)

Eusebius says they acted "at first in a cowardly manner, as if they were careless and thoughtless". He gives the reason: they "treated it lightly, lest they should seize the Crown of martyrdom prematurely", and then "hastened to Caesarea, and went before the judge". Told without that reason, the card makes them cowards. The woman was not "with them": she suffered "in the same persecution and the same city". The three are named: Priscus, Malchus and Alexander (npnf201 40459-40474).

- Old: `Eusebius says three men in Caesarea in Palestine, conspicuous in their confession of Christ, were adorned with divine martyrdom, becoming food for wild beasts. They say these men, who lived in the country, at first acted in a cowardly manner. A woman with them is reported to have belonged to the sect of Marcion, a separate Christian group.`
- New: `Eusebius says three men in Caesarea in Palestine, Priscus, Malchus and Alexander, conspicuous in their confession of Christ, were adorned with divine martyrdom, becoming food for wild beasts. They say these men, who lived in the country, at first seemed careless and cowardly, holding back lest they seize the crown of martyrdom too soon; then they hastened to Caesarea and went before the judge. In the same persecution and the same city a woman endured the same, but she is reported to have belonged to the sect of Marcion, a separate Christian group.`

### 10. Timeline, period "The decades before 303", Pamphilus's catalog (census rule: American spelling)

The census entry's own card spelled it "catalog".

- Old text: `he gives a catalogue of the library Pamphilus collected.`
- New text: `he gives a catalog of the library Pamphilus collected.`
- Old note: `"note": "The catalogue is not held."`
- New note: `"note": "The catalog is not held."`

### 11. Timeline, same period, Achillas (bar 30: the line is not held at its cited lines)

The cited range ends at "who had been appointed a". "Presbyter in Alexandria at the same time with Pierius ... He was placed over the school of the sacred faith" runs on to line 43204.

- Old: `"reference": "Eusebius, Church History VII.32.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 43172-43201"`
- New: `"reference": "Eusebius, Church History VII.32.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 43172-43204"`

### 12. Timeline, period "The first year of the persecution", Procopius before Flavianus, `note` (bar 22: false)

The shorter form does give the line of Homer. The Greek reads "τὸ ποιητικὸν εἰπὼν ἐκεῖνο »οὐκ ἀγαθὸν πολυκοιρανίη" (Schwartz 22880-22881). The English reads "The quotation was from the poet: 'The rule of many is not good; let there be one ruler and one king'" (npnf201 45966-45969, in the text and not in a note). R59 in `Research.md` cuts this sentence with an ellipsis.

- Old: `"note": "The shorter form does not give the line of Homer."`
- New: `"note": "The shorter form gives the same line of Homer, in Greek."`

### 13. Timeline, period "The third to the fifth year", Apphianus's deed and death (bar 7: dated after the death it tells; bar 30: not held at its cited lines)

The line tells his deed, his tortures and his death, so it does not fall "after Apphianus's death". The deed and tortures are at MP 4.8-13 (npnf201 46389-46436). His day, "the second day of the month Xanthicus", is at 46457-46458. The cited 46438-46451 holds only the sea's wonder.

- Old: `"when": "after Apphianus's death",`
- New: `"when": "the third year, the second of Xanthicus",`
- Old: `"reference": "Eusebius, Martyrs of Palestine 4.14-15, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 46438-46451",`
- New: `"reference": "Eusebius, Martyrs of Palestine 4.8-15, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 46389-46458",`

### 14. Timeline, same period, Pamphilus jailed (bar 30: not held at its cited lines)

The scrapings and "he put him also with the confessors in prison" are at MP 7.6 (npnf201 46706-46709).

- Old: `"reference": "Eusebius, Martyrs of Palestine 7.4-5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 46694-46702",`
- New: `"reference": "Eusebius, Martyrs of Palestine 7.4-6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 46694-46709",`

### 15. Timeline, period "February, about 310", the Egyptians seized (bar 30)

"Questioned them", "seized as malefactors taken in the very act" and "They were five in number" are at npnf201 47113-47117.

- Old: `"reference": "Eusebius, Martyrs of Palestine 11.5-6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47106-47113",`
- New: `"reference": "Eusebius, Martyrs of Palestine 11.5-6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47106-47117",`

### 16. Timeline, same period, the prophets' names and the heavenly Jerusalem (bar 30)

The tortures, the prophet's name and the custom of taking names such as Elijah are at MP 11.8 (npnf201 47138-47150), before the cited range.

- Old: `"reference": "Eusebius, Martyrs of Palestine 11.9-12, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47151-47180"`
- New: `"reference": "Eusebius, Martyrs of Palestine 11.8-12, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47138-47180"`

### 17. Timeline, same period, Porphyry (bar 18: given by role alone; bar 22: the note is false)

The shorter form names him: "One could then see Porphyry" (MP 11.19, npnf201 47219, inside the cited lines). The brief names him too. The note says the longer form names him, which a reader takes to mean the shorter form does not.

- Old text: `A young man of Pamphilus's household, educated in the life and teaching of such a man, heard the sentence on his master.`
- New text: `Porphyry, a young man of Pamphilus's household, educated in the life and teaching of such a man, heard the sentence on his master.`
- Old note: `"note": "The longer form names him Porphyry. Eusebius gives no age."`
- New note: `"note": "Eusebius gives no age."`

### 18. Timeline, same period, Seleucus (bar 30)

The message, his arrest and death, and "from Cappadocia" are at MP 11.20-21 (npnf201 47247-47262), before the cited range.

- Old: `"reference": "Eusebius, Martyrs of Palestine 11.22, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47265-47270"`
- New: `"reference": "Eusebius, Martyrs of Palestine 11.20-22, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47247-47270"`

### 19. Timeline, same period, the twelve (bar 30)

"He was the tenth athlete" stands on line 47274.

- Old: `"reference": "Eusebius, Martyrs of Palestine 11.23-25, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47275-47302",`
- New: `"reference": "Eusebius, Martyrs of Palestine 11.23-25, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 47274-47302",`

### 20. Timeline, period "After the persecution, and in later centuries", `witness` (bar 30: a head its source does not hold)

No held line has Jerome seeing the library in the 380s. Letter 34 (the 380s) does not say he saw it. Lives 75 (392) says the copies "are still preserved" there. Only the Apology (about 402) says "in the library of Caesarea I found".

- Old: `Jerome, who saw the library in the 380s and after;`
- New: `Jerome, who wrote of the library from the 380s and found books in it;`

### 21. `uncertain`, "The two forms of the Martyrs of Palestine" (bar 22: false; see fix 12)

The shorter form gives the line of Homer. Its "them" is not named as the emperors' officers.

- Old: `The shorter form says Procopius quoted a sentence that displeased the emperors' officers; the line of Homer is given only in the Latin Passion.`
- New: `The shorter form says Procopius quoted a sentence that displeased them, and gives it as the line of Homer the Latin Passion also gives.`

## Second readings

Each brief rendering is compared with the source checker's own rendering in `Source-Check.md`. None of the four quotes was reworded after the source check. Add `"secondReading"` to each entry, after its last field:

| Entry (its `modern` begins) | Verdict | Why |
|---|---|---|
| "Try to send copies of our letter" | same | "Opening" for "handle", "lead their own souls astray" for "deceive their own souls". Both drop "indeed". |
| "Wherever people are found who are fit" | same | "Help" for "benefit", "call on them to speak" for "urge them to address". |
| "I have struck the blow" | same | "Send back" for "give back", "Answer me" for "Answer". |
| "The only truth to be received" | same | "The one that in nothing goes against what the apostles and the church teach" for "which in nothing opposes the teachings of the apostles and the church". |

No printed wording rests on a damaged scan with no held print to confirm it. The Schwartz Greek has the NPNF English beside it, and the Lommatzsch Latin reads clean at 15199-15201.

## Census rules and headlines

- Short description: it names the tree's own name. Quotation marks stand only around sources' own words. No audit file or ruling is named. Apart from fix 10 the spelling is American. `modernWorks` notes say what each work covers.
- Timeline: every line carries its reference. Every line was tested against its source at the lines cited. Apart from fixes 2 to 9, 11 to 19 and 20, the lines and heads hold. Dates follow `standard/rigor.md`, and each "about" year says in its note what it is counted from.

## For Mark

1. **The brief, part 1, paragraph 7, still gives Agapius's care for the poor to Theotecnus** (bar 7). Church History VII.32.24 reads "In Cæsarea in Palestine, Agapius ... succeeded Theotecnus, who had most zealously performed the duties of his episcopate. Him too we know to have labored diligently ... particularly caring for all the poor with liberal hand" (npnf201 42995-43007). `Card_Edits.md` raised this, and the batch check passed the line unchanged. The card tells it rightly of Agapius. The brief is outside this check's scope, but the fault blocks: the sentence should read "At Caesarea, Eusebius says, the bishop Agapius, who followed Theotecnus, cared for the poor with a generous hand", or be cut. Changing it would also touch the paragraph's evidence line (R106).
2. **R59 in `Research.md` hides the Homer line of the shorter form** behind an ellipsis. `Card_Edits.md` item 11 and the card's two notes (fixes 12 and 21) followed it. The brief's sentence, "he quoted a line of Homer", holds for both forms, so the brief needs no change.
3. **The short description has three sentences.** The layout in `steps/card.md` asks for one or two. The third is the name sentence the census rule asks for. The layout is not among the census rules, so this is not a finding. Folding the name in would make the first sentence over 50 words.

Notes, not blocking: the first quotation's `lines` (31691-31696) run one sentence past its printed wording, which ends at 31694. The period head "Julius Africanus restores Emmaus" is a little stronger than Jerome's "received a commission to restore"; the old card said "works for Emmaus".
