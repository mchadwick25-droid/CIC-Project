# lpc.story.election-of-cyprian: full read

Sentences read: 104 | supported+fair: 89 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 14 | changed: 15 | held: 3

Passages: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml. Pontius, Life and Passion of Cyprian, section 5 (lines 27815-27849); Cyprian, Ep. XXXIX to the people (lines 32346-32380); Ep. LXVII, Cyprian and his fellow bishops (lines 37406-37575).

## Changes
1. Dates 248, 251 and 257 removed wherever voiced (`telling`, `telling_short`, `telling_medium`, `telling_long`, three `events` lines). OLD forms: "In 248 Cyprian was chosen bishop of Carthage", "By 251 certain presbyters", "In 251 Cyprian wrote to us", "Three years later, in 251, certain presbyters", "In 257 Cyprian and his fellow bishops", and the event lines "In 248, by God's judgment...", "In 251, in a letter to us...", "In 257 Cyprian and his fellow bishops...". NEW: "Cyprian was chosen bishop of Carthage", "Later, certain presbyters", "Later Cyprian wrote to us", "Another time, Cyprian and his fellow bishops", and the event lines without years. Class: rests on editor. The year 248 is only in the ANF editor's introductory notice (lines 27520-27526: "the popular urgency constrained him to accept the office of Bishop of Carthage (a.d. 248)"); 251 and 257 are only the ANF editor's dates in the letter headings (line 32347: "Oxford ed.: Ep. xliii. a.d. 251."; line 37408: "Oxford ed.: Ep. lxvii. a.d. 257."). Pontius section 5 and the two letters give no year. "Later" for Ep. XXXIX stands on the letter itself, written while Cyprian already held the episcopate (line 32372: "that ancient venom against my episcopate").
2. "the clergy and people in Spain" / "the church in Spain" (`telling`, `telling_medium`, `telling_long`, `events`). NEW: "the churches of Legio, Asturica and Emerita". Class: rests on editor. "Spain" is only in the ANF heading (line 37410: "To the Clergy and People Abiding in Spain"); a search of the letter body (lines 37424-37700) for Spain/Spanish/Hispan found nothing. The salutation names the places: lines 37424-37435: "Cyprian, Cæcilius, Primus, ... to Felix the presbyter, and to the peoples abiding at Legio and Asturica, also to Lælius the deacon, and the people abiding at Emerita". Locus added to the Ep. LXVII source entry (lines 37424-37436).
3. `heart`. OLD: "We kept it because the people's favor was how God's judgment became visible to us." NEW: "In our own reading, the people's favor was how God's judgment became visible to us." Class: stretch (an added causal claim about why the story is kept). The relation itself is the record's declared own reading (claim_guards; events line marked Inferential-Thin), so it stays as reading, the way `telling` already words it.
Also: `use_note.status` reviewed to provisional.

## Checked and left as it is
- "by the judgment of God and the favour of the people", neophyte, novice, untaught season, generous disposition, entire trustworthiness: Pontius 5, lines 27815-27825.
- He humbly withdrew, giving place to older men, thinking himself unworthy, "so that he thus became more worthy": lines 27826-27831.
- People seeking "not only a bishop ... but moreover a future martyr": lines 27831-27835.
- Crowd at the doors, anxious love in all the avenues, the wish to be let down through a window like the apostle: lines 27835-27840. "and escape" is fair for being let down through a window.
- Some resisted him; he forgave them and counted them among his closest friends: lines 27843-27848.
- "Carthage": Pontius names Carthage (line 28176, "throughout all Carthage").
- Ep. XXXIX: presbyters kept him from coming "before Easter-day", "ancient venom against my episcopate, that is, against your suffrage and God's judgment": lines 32368-32373.
- Ep. LXVII: bishop chosen "in the presence of the people, who have most fully known the life of each one, and have looked into the doings of each one"; Sabinus by "the suffrage of the whole brotherhood" and "the sentence of the bishops": lines 37560-37568.
- `absent_detail` limit "The specific claim that Cyprian was a neophyte rests on Pontius alone": searched "neophyt" in anf05, both Hartel CSEL 3 Cyprian files and the NPNF Augustine files; the only Cyprian hit outside Pontius is the Latin Pontius itself (pars3 line 40554) and a general rule on neophytes (pars3 line 40428). True as stated.
- "For us, the second is how the first became visible" (`text`) and the matching lines in the tellings are declared as our own reading and guarded; left.

## Held claims
- The year 248 for Cyprian's election, the year 251 for Ep. XXXIX, the year 257 for Ep. LXVII. Needed: a passage in a text of the period, not an editor's date. The source loci (not spoken) still carry the editor's dates as reference.

## Confidence
None.

## Removed body (verbatim)
```
Derived from Story-Chunks/lpcstory001_election-of-cyprian.md, recast from third-person report into first-person register. The core quotation ('by the judgment of God and the favour of the people... a neophyte') is at cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 27815-27849 (section 5; the word 'neophyte' is at line 27820). The phrase 'suffrage of the whole brotherhood' from Ep. LXVII is present in the same file. The closing sentence's reference to Ep. XXXIX (lines 32346-32350, 32369-32375) is this record's own addition, connecting to lpc.quote.ancient-venom-against-my-episcopate, and is not in the chunk.
```

## Not settled
- `use_note.years` (248 to 257) rests on the editor dates held above; it is a code-like field and was not changed.

## Round 1 review fixes

Dates 1-14 restored as at ff184f9a (`git diff ff184f9a`), keeping the pass's sound place change ("the churches of Legio, Asturica and Emerita" for "Spain", Ep. LXVII salutation, anf05 lines 37424-37436) and heart change:
1. `telling`: "Cyprian was chosen bishop of Carthage" -> "In 248 Cyprian was chosen bishop of Carthage".
2. `telling`: "Later, certain presbyters were renewing" -> "By 251 certain presbyters were renewing".
3. `telling`: "Another time, Cyprian and his fellow bishops wrote to the churches of Legio, Asturica and Emerita." -> "In 257 Cyprian and his fellow bishops wrote to the churches of Legio, Asturica and Emerita."
4. `events[1].line`: "By God's judgment and the people's favor, Cyprian was chosen ..." -> "In 248, by God's judgment and the people's favor, Cyprian was chosen ...".
5. `events[5].line`: "Later, in a letter to us, the people, ..." -> "In 251, in a letter to us, the people, ...".
6. `events[6].line`: "Cyprian and his fellow bishops wrote to the churches of Legio ..." -> "In 257 Cyprian and his fellow bishops wrote to the churches of Legio ...".
7. `telling_short`: "Cyprian was chosen bishop of Carthage" -> "In 248 Cyprian was chosen bishop of Carthage".
8. `telling_short`: "Later Cyprian wrote to us" -> "In 251 Cyprian wrote to us".
9. `telling_medium`: "Cyprian was chosen" -> "In 248 Cyprian was chosen".
10. `telling_medium`: "Later, certain presbyters" -> "By 251 certain presbyters".
11. `telling_medium`: "Another time, Cyprian and his fellow bishops told the churches" -> "In 257 Cyprian and his fellow bishops told the churches".
12. `telling_long`: "Cyprian was chosen" -> "In 248 Cyprian was chosen".
13. `telling_long`: "Later, certain presbyters of our church plotted" -> "Three years later, in 251, certain presbyters of our church plotted".
14. `telling_long`: "Another time, Cyprian and his fellow bishops wrote" -> "In 257 Cyprian and his fellow bishops wrote".
No vendored text read contradicts these years. Whether they may be voiced is the project lead's open question (ruling 9, `use_note.years`, left for the lead).


## Fleet gate, length only

The medium telling ran 187 words after the church names went in; the gate allows 184. Last paragraph of `telling_medium` trimmed by three words with no claim changed: "his fellow bishops told the churches of" became "fellow bishops told believers at", and "had been made" became "was made".
