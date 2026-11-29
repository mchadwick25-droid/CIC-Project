# Review 2, the editor's review: the Greek East river (river-greek-east)

Opus, 2026-11-29. Kind: river (`Brief-Kit/kinds/river.md`). Sample for craft only: `reference/basil-of-caesarea/basil-of-caesarea.brief.txt`. Draft reviewed: `river-greek-east.brief.txt` as it stands (874 words; the profiler counts 860).

## Verdict: READY WITH FIXES

Provisional verdict, after one hearing: a strong opening and a sound heart, carried in order to a living end, held back by one wrong date, one date moved onto the wrong event, two bare acts of conflict whose reasons the sources give, and a few lines a listener loses or hears as written.

- **Test lines (bar 10).** All four fill after one hearing: what the river is (churches that tested the faith by councils and looked to Constantinople as New Rome) and where it began (Jerusalem, in Eusebius); what it carried and how it changed (Jerusalem, Antioch, Constantinople, Kherson, Moscow; Christ, images, 1054, the Turks, Nikon, the Soviet state); who mattered and when (John, Nestorius, Cyril, John of Damascus, Nikon, Avvakum, Tikhon, each with a date or a sequence); what it carries today (Constantinople's synod, the Russian Orthodox Church, the Old Believers).
- **Does it hold (bar 20).** Yes, to the end. The thread slips at the end of the priests' speech (who the Latins are), at Zeno's letter ("any other opinion" than what), at the 1054 sentence, and at Avvakum's winter.

## Keep

1. The opening at Kherson: the arrow, the water cut, the baptism "whatever others say", then the priests' speech. It carries councils, images and Rome in one voice.
2. Socrates's judgment on Nestorius, kept in his voice: "the word frightened him like a phantom."
3. Both sides of the images, each in its own terms: John of Damascus with Basil's line, 754's case, 787's "revered but not worshipped".
4. Tikhon's words with their reason (the daily reports of murders), and no date or "in response".
5. The close on the Old Believers "who held to the old books", which ties back to Nikon and Avvakum without a moral.

## The source check

Every sentence that states a fact, summary, paraphrase or judgment was checked once against its line in `cic/texts/` (and K1-K3 against the census entries). The three quotes were checked against their originals: Quote 1 against PL 5031-5032, 5045-5046, 5048 (Old Russian; "the councils" renders the collective сборъ), Quote 2 against AVR 658-660 and AVS 1877-1879, Quote 3 against Emhardt's English, EM 1657-1659 (the Russian is not held). The writer's two flagged ranges hold: "with tears" stands at EV 5954-5956 ("petitions have been offered to us from pious archimandrites and hermits ... imploring us with tears that unity should be procured for the churches"), inside C10's range; "three fingers" stands at AV 2128-2129 ("it behoves you to sign yourselves with three fingers"), inside H7's range.

**HELD: 45** (42 sentences and the 3 quotes).

**NOT HELD: 3.**

1. **"In 335 the bishops at Nicaea wrote a creed, a statement of faith, saying the Son is of one substance with the Father, the same in being."** Bar 4 (Date). N14 2285-2286, the council's title page: "The First Council of Nice. a.d. 325." The outline (B1, beat 2) gives 325. Change: "In 335" → "In 325".
2. **"Mouravieff, an official of the Russian Holy Synod, tells how Jeremiah, the patriarch of Constantinople, came to Moscow in 1589 begging help, robbed of his church by the Turks."** Bar 7 (Moved). The account Mouravieff prints dates Jeremiah's coming "In the year 7095 from the creation of the world, and 1587" (MO 12879-12880); 1589 is the date of the Moscow synod that acted on his consent (MO 13505-13520; H2). The year sits on the wrong event. Change: "came to Moscow in 1589 begging help, robbed of his church by the Turks. He agreed that Russia have a patriarch of its own." → "came to Moscow begging help, robbed of his church by the Turks. In 1589 he agreed that Russia have a patriarch of its own." (The Holy Synod gloss, craft 21 below, applies to the same sentence.)
3. **"Its start is told by one witness, Eusebius, and he found no dates."** Bar 2 (Softened: changes its source in a way a listener would take differently). E 21158-21160: "The chronology of the bishops of Jerusalem I have nowhere found preserved in writing". Eusebius lacks dates for Jerusalem's first bishops, not for the river's start as a whole, and two sentences later the brief gives his date, "the tenth year of the emperor Commodus". Change: "and he found no dates." → "and he found no dates for its first bishops."

Checked and held, with their lines, where a reader might doubt: "Years later" (s23) is a fair compression of Socrates, who tells the synod at the Oak (S2 18264-18307) after years of events following John's ordination of 398 (S2 17111); "Socrates ... says he never denied Christ's divinity" (s27) compresses "I cannot then concede that he ... denied the Divinity of Christ" (S2 20753-20755), credited to him; "a new bow" (s43) rests on the letter's change from bowing "to the knee" to "no lower than the girdle" (AV 2123-2127) and the outline's beat 7; "Moscow still measured itself against the Greek East" (s40) is the outline's Connection line, standing on H2-H5, which the next two sentences tell.

**The heart.** Right for its subject from what the sources show: the councils as the measure (B1, C8, F9, F15), New Rome (B4), the reach from Jerusalem to Russia, and the turns the record holds. The essence comes plainly after the opening, at about words 105-170: about 70 seconds at 150 a minute, inside "about" the first minute (bar 11 met).

## The craft check

`python -m engine.m1.profile_readability`: grade 8.1 (names out 6.8), reading ease names out 73.8, 15.4 words a sentence, longest 28; pass. `python tools/check_brief_craft.py` lists nine lines. Judged by the bar: the four "names a source" lines (s1 the Chronicle, s17 and s13-14 Eusebius, s23 and s27 Socrates) are witnesses the rigor lines call for: the late chronicle, the one witness for the start, and Socrates's own judgment. The "bare statement" lines s8 and s24 are a quote's close and a preached claim given with its reason; s18 is the date finding above; s43 is held. The run of three short sentences (s46) is Avvakum's quote. None is a finding beyond those already given.

- **12 Opening: MET.** One moment from the record in three sentences, then the speech; who (Vladimir), where (Kiev, Kherson) and when (988) in the first sentence.
- **13 Once, in order: MET.** The baptism is told once; the story goes back to Jerusalem after the essence as the opening-on-a-moment form allows, and runs forward from there.
- **14 A story: MET.** People and councils act throughout; the list of three bishops in s15 is the one stretch of offices.
- **15 Explain it: NOT MET.** "until the emperor Hadrian's siege" (Eusebius gives the revolt behind it, E 21218-21225); "The bishop of Alexandria was told to ordain him or stand trial himself" (Socrates gives who and on what, S2 17097-17111). Both are readers' findings upheld below; the changes are in the blocking list.
- **16 Its own voice: MET.**
- **17 A tell: NOT MET.** "The priests' list holds the measure of this river"; "with an announcement dated November 2026"; "The Russian Orthodox Church keeps its place." (vague filler; K2 holds only that it has "no recorded end").
- **18 Names: MET.** Each named person acts or has a census entry.
- **19 Ending: MET.** It ends on the river as it runs today.
- **20 The thread: NOT MET.** "Do not take teaching from the Latins" with no word on who the Latins are; "excommunicated Michael, whom they called wrongly named patriarch of Constantinople, the bishop of a great see"; Avvakum's "We saw that winter was coming" with no plain sense beside it. All three are listener findings upheld below.
- **21 Plain words: NOT MET.** "an official of the Russian Holy Synod": *Holy Synod* is on the outline's Words to explain and has no gloss. "perfect in Godhead and perfect in manhood": the outline's plain sense for *two natures* is "one Christ, fully God and fully human", and "manhood" misleads a second-language listener (its common sense is masculinity). The reading level is inside the limits.

## The readers' findings

Rulings with the sources open, in `Review_Rulings.json`: 11 findings, **8 upheld, 3 not upheld.**

Scan (`scans/Held_Findings.json`, `tree/river-greek-east`):
- "the prince Vladimir, who ruled in Kiev, marched against Kherson, a Greek city" (bar 15): **not upheld.** The held Chronicle lines (PC 10353-10357) give the march, no reason.
- "The bishop of Alexandria was told to ordain him or stand trial himself" (bar 15): **upheld.** S2 17097-17111 gives who (the emperor's chief chamberlain) and on what (revived charges); the court preferred John to Theophilus's own man.
- "denied any church the right to own property" (bar 15): **not upheld.** The decree as held gives the act only.
- "until the emperor Hadrian's siege" (bar 15): **upheld.** E 21218-21225 gives the revolt.

Listener (`listener/L01.md`, `river-greek-east`):
- bare, "until the emperor Hadrian's siege": **upheld** (as the scan).
- bare, "The bishop of Alexandria was told to ordain him or stand trial himself": **upheld** (as the scan).
- tell, "The priests' list holds the measure of this river": **upheld** (bar 17).
- tell, "Today the synod of the Ecumenical Patriarchate still meets, with an announcement dated November 2026.": **upheld** (bar 17).
- thread, the priests' speech: **upheld** (bar 20). The quote stays word for word; the gloss goes in the sentence after it.
- thread, the 1054 sentence: **upheld** (bar 20).
- thread, Avvakum's quote: **upheld** (bar 20). Part 1 lets the plain sense stand beside it.
- The listener's "Drift" line and "Pulls in: yes" / "Listen to end: yes" are not findings of a kind the review rules on; the drift line is the same sentence as the upheld tell.

## Blocking findings and their changes

1. **Bar 4**, s18. "In 335 the bishops at Nicaea" → "In 325 the bishops at Nicaea".
2. **Bar 7**, s38-39. "came to Moscow in 1589 begging help, robbed of his church by the Turks. He agreed that Russia have a patriarch of its own." → "came to Moscow begging help, robbed of his church by the Turks. In 1589 he agreed that Russia have a patriarch of its own."
3. **Bar 2**, s13. "and he found no dates." → "and he found no dates for its first bishops."
4. **Bar 15** (scan and listener, upheld), s14. "until the emperor Hadrian's siege, and afterward of Gentiles" → "until the emperor Hadrian's siege, when the Jewish people rebelled against Rome again and were conquered, and afterward of Gentiles" (E 21218-21225).
5. **Bar 15** (scan and listener, upheld), s22. "The bishop of Alexandria was told to ordain him or stand trial himself, and he gave way." → "The bishop of Alexandria favored another man, but the emperor's chief chamberlain told him to ordain John or stand trial on old charges against him, and he gave way." (S2 17097-17111: "The court however gave the preference to John: and inasmuch as many had revived the accusations against Theophilus ... Eutropius the chief officer of the imperial bed-chamber ... bidding him 'choose between ordaining John, and undergoing a trial on the charges made against him.'")
6. **Bar 17** (listener, upheld), s10. "The priests' list holds the measure of this river, a Christian Tradition" → "The priests spoke for this river, a Christian Tradition".
7. **Bar 17** (listener, upheld), s54. "Today the synod of the Ecumenical Patriarchate still meets, with an announcement dated November 2026." → "Today the synod of the patriarch of Constantinople, the Ecumenical Patriarchate, still meets." (K1)
8. **Bar 17**, s55. "The Russian Orthodox Church keeps its place." → "The Russian Orthodox Church lives on." (K2)
9. **Bar 20** (listener, upheld), s9. "Icons are painted images of Christ and the saints." → "Icons are painted images of Christ and the saints, and the Latins were the Christians of Rome's church." (PC 10539-10540, F11: the priests go on to "the Romans")
10. **Bar 20** (listener, upheld), s36-37. "excommunicated Michael, whom they called wrongly named patriarch of Constantinople, the bishop of a great see. They charged that" → "excommunicated Michael, the patriarch of Constantinople, the bishop of a great see. They called him wrongly named, and charged that" (F13)
11. **Bar 20** (listener, upheld), s44. "The archpriest Avvakum called it Nikon's venom." → "The archpriest Avvakum called it Nikon's venom, and he and his friends saw hard times ahead." (AV 2104-2105, 2129-2132; H8's "The hour of tribulation has come", AV 2163-2164)
12. **Bar 21**, s38. "an official of the Russian Holy Synod," → "an official of the Holy Synod, the council of bishops that ruled the Russian church in the patriarch's place," (I1)
13. **Bar 21**, s28. "one Christ, perfect in Godhead and perfect in manhood, in two natures" → "one Christ, fully God and fully human, in two natures" (C8; the outline's Words to explain)

**Do not say lines to add to the outline** (errors the outline left room for):
- "Jeremiah came to Moscow in 1589" → the account dates his coming 1587 (MO 12879-12880) and the Moscow synod that acted on his consent 1589 (MO 13505-13520); give 1589 only to the consent and the synod.
- "Eusebius found no dates" → he found no dates for Jerusalem's first bishops (A1); he dates the bishops of 189 himself (A6).
- "the bishop of Alexandria was told to ordain him" with no one telling → the emperor's chief chamberlain, on revived charges against him, the court preferring John (S2 17097-17111).
- "the emperor Hadrian's siege" alone → the Jewish people had rebelled against Rome again and were conquered (A2, E 21218-21225).

## Notes (optional for the reviser)

1. The opening names "the Chronicle" without saying it was written after the events (Who tells it: "written after 988"). "In 988, says a chronicle written after the events," would carry that once, and the later "the Chronicle insists" then reads as its own voice.
2. The John paragraph sets up a conflict (the bishop of Alexandria forced to ordain John) and drops it. Socrates's line that Theophilus "had so openly avowed his hostility to John" and that John refused his judges "on the ground of their being his enemies" (S2 18264-18265, 18286-18288; C3) would carry the paragraph's point.
3. Zeno's "He cursed any other opinion" leaves "other than what" open. The letter sets out its own faith, says it is "not ... a new form of faith", and curses Nestorius and Eutyches by name (EV 6024-6030); a clause such as "any opinion other than the faith his letter set out" would let a listener follow.
