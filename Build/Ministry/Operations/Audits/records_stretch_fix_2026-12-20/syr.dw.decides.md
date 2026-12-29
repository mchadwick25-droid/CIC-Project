# Notes: syr.dw.decides

Sibling pass against the revised records of 2026-12-19 (assignment type B).

## 1. Changes
- `text`. OLD "There were teachers whose word carried because their teaching held." NEW "The sage said he wrote by the mind of the whole Church." Class: staged scheme (teaching as a path of authority beside office), dropped in the revised syr.dw.authority-lived; replaced with what the located passage says. Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 28562-28567 (Demonstration XXII.26: "whatsoever is written in these chapters was not written according to the thought of one man ... but according to the thought of all the Church").
- `text`. OLD "And only at the very end of our years did a synod under the king's protection give the Persian church a settled order." NEW "In 410, at the very end of our years, a synod met under the king's peace. It set the seat of Seleucia and Ctesiphon first and named its bishop head of all the bishops. The same canon tells of bishops who each tried to seize authority for himself." Class: overreach ("only", "a settled order"; the canon shows rival claims and the 424 synod shows the head still contested). Passages: cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 16153-16172 (preamble, year 11 of Yazdgird, peace restored), 17637-17656 and 17716-17720 (Canon XXI).
- `positions[1]`. OLD "teaching authority ran alongside office - the sage's letters were received as weighty". NEW "the sage said he wrote by the mind of the whole Church, and he wrote the letter of 344 in an assembly's name". Class: staged scheme plus an unsupported reception claim ("received as weighty": no passage). Passages: XXII.26 as above; cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 33095-33111 (XIV.1).
- `positions[2]`. OLD "no settled way of deciding disputes stood over the whole church until the synod at the end of our years". NEW "no settled way of deciding disputes stood over the whole church; in 410 a synod set one seat first". Class: overreach ("until" implied the synod settled it).
- `tensions[0]`. OLD "whether the sage himself held office is unknown". NEW "the sage's own writings never name his rank". Class: limit narrowed to what was tested, as in the revised syr.dw.authority-lived.
- `use_note.means`. OLD "...among bishops, occasional synods and trusted teachers until a royally protected synod at the end of our years." NEW "...among bishops, occasional synods and our teachers' writings, and that in 410 a synod under the king's peace set one seat first." Same two findings.
- `sources`: added the Synodicon (preamble and Canon XXI) and Aphrahat XXII.26 with exact lines.
- `use_note.status`: reviewed -> provisional.

## 2. Checked and left as it is
- "our tradition remembers that one of them sat at the great council of Nicaea": Theodoret I.7 names "James, bishop of Antioch, a city of Mygdonia, which is called Nisibis" among the fathers of the council (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 6248-6253). A later teller, voiced as "our tradition remembers". Left.
- The letter of 344 against pride, envy and quarreling: agrees with the revised syr.dw.unsettled notes (cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt XIV.1, XIV.13, XIV.25, XIV.50).
- "They say the persecution left the chief seat empty for about twenty years. Some count it longer." Bar Hebraeus's own text (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2485-2489) says only that the bishops set no head over themselves because all they had set up were killed; "about twenty years" is the editors' report of the Acts (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt 2514-2519). Not part of the revision; left. See Not settled.

## 3. Held claims
None.

## 4. Confidence
None. (B / verified-via-authority left; not raised.)

## 5. Removed body (verbatim)
```
Built on the authority-ambiguity complex (syr.gravity.authority-ambiguity, syr.contested.aphrahat-episcopacy, syr.contested.papa-primacy). The ambiguity is the answer, stated as the world's own condition.
```

## 6. Not settled
- The vacancy sentence voices a figure ("about twenty years") that stands in the vendored file only in the modern editors' note (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt 2514-2519). COMMON.md says a modern editor's note is never voiced. It was outside this pass's targeted claims, and syr.force.shapur-persecution, syr.gravity.authority-ambiguity and syr.contested.papa-primacy carry the same figure; I left it for a decision across all four.

## Round 1 review fixes
Review file: syr_stretch_fix_review_round1_part2_2026-12-20.md. 
- R4, applied as worded (one word changed). text. OLD: "They say the persecution left the chief seat empty for about twenty years. Some count it longer." NEW: "A later chronicle says the bishops set no head over themselves for a time. All whom they had set up had been killed. A new head was chosen only after Julian died and Shapur let the churches be restored." Class: unsupported figure (Braun has no syr source record; "longer" rests only on the editors' note). I wrote "restored" for "rebuilt" to match "restitui". Passage: cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2485-2489 ("Tum episcopi caput sibi constituere praetermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent") and 2577-2588 ("Sapor ... jussitque dirutas in Perside ecclesias restitui. Tum episcopi congregati Tamuzam elegerunt atque catholicum ordinarunt"). The Bar Hebraeus locus that cited the editors' note on the vacancy now cites these lines instead.
- N9, applied as worded. text. OLD: "our tradition remembers that one of them sat at the great council of Nicaea" NEW: "later tellers say that one of them sat at the great council of Nicaea". Class: later history voiced as our own word. Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, I.7, lines 6248-6253 ("James, bishop of Antioch, a city of Mygdonia, which is called Nisibis") within the council's account (lines 6244 "Three hundred and eighteen bishops were assembled" and 6269-6270 "the Council looked like an assembled army of martyrs"). Added a Theodoret sources entry. positions[0] "one bishop at Nicaea" left: the text now attributes it.
