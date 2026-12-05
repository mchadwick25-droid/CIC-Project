sentences: 7
not_held: 0
findings: 0
bars: 

The mend tested is the Tells mend under Changed in the mend in `Evidence.md`. `git diff 7b3410dda` on the brief's `.txt` files shows the same changes as that table and no others. `brief.txt` matches the three parts.

## Changed or added sentences

| Sentence | Held | Rows and Library lines | Bar 1 to 9, 15, 18, 22, 25 | Bar 17 (tell) | Bar 12 (opening) |
|---|---|---|---|---|---|
| 1.2.5 "At Smyrna and at Lyons, Christians brought before a governor held to Christ, though some gave way." | Held | R40 (anf01 3985-3992: Polycarp before the proconsul holds); R39 (anf01 3843-3849: Quintus gives way); R79 (npnf201 27075-27090: Blandina confesses); R110 (npnf201 26988-26996: about ten fail) | None. It names its two places, so it is not one place told as many (bar 25). "Some gave way" is not the barred "About ten apostatized" (R110, R113), and part three tells what followed. | None. The heroic close and "whatever it cost" are gone. "Though" is not a "not X but Y" turn. It is tested as an ordinary sentence: the center paragraph does not shield a tell, since `steps/claims-check.md` lifts only bar 6 from the center told once, and it passes on its own. | — |
| 1.5.3 cut ("That was his plea…") | — | No rows lost. "Urged" in 1.5.1 still keeps R24's Do not say. The paragraph now closes on Ignatius's own words. | None | None | — |
| Old 2.1.1 cut (premise sentence) | — | No rows lost | None | None | — |
| 2.1.1 "While he was being taken to Rome under guard, early in the second century, a bishop named Ignatius wrote to the believers at Smyrna." | Held | S3; R26 (anf01 8503-8508, the letter to Smyrna); anf01 7087 ("bound to ten leopards, I mean a band of soldiers"); Dates table, Ignatius's letters ("early in the second century") | None | None. The wording is fresh beside 1.5.1. The date phrase is the Dates table's own (see Disputed). | Passes. It opens on one moment from the record, a bishop under guard writing to Smyrna. Who, where and when all come in the first sentence. The opening "he" is named within the same sentence, so the name is not held back as a reveal. It does not say the center again. |
| 2.1.2 "Among his greetings were these: 'I greet the households of my brothers, …'" | Held | R26: the line is one of several greetings at anf01 8503-8508. The quote is unchanged. | None | None. "Among his greetings were these" brings in the quote and marks it as one of several. It does not signpost a later sentence. | — |
| 2.2.2 "The Didache, a church manual that never says who wrote it, or where or when, told masters…" | Held | S2 (author, place and date not given by the text); R13 (anf07 12829-12835) | None. It keeps R12-R23's Do not say (no place or year; "a church manual"). | None. The gloss is in fresh words beside 1.2.4. | — |
| Old 2.6.1 cut ("Not every leader kept faith with this.") | — | No rows lost. "Deacons" and "a former elder" still show they were leaders. | None | None | — |
| 2.5.1 "Yet in one of Hermas's visions, deacons robbed widows and orphans of their living and grew rich from their service." | Held | R104 (anf02 4910-4912; "deacons" for diakonoi follows the editor's note, as in the checked brief) | None | None. "Yet" carries the contrast with Aristides's care just before. | — |
| Old 3.1.1 cut (premise summary) | — | No rows lost | None | None | — |
| 3.1.1 "In a letter written near the end of the first century, the church at Rome prayed for the rulers who could punish its people." | Held | R1 (anf01 519-520); R10 (anf09 17588-17593, the prayer); Dates table, Rome's letter ("near the end of the first century"); R86 as the table's own ground | None. The date is told as the Dates table allows (bar 4). | None. The date phrase is the table's own (see Disputed). | Passes. It opens on one line from the record, Rome's prayer for its rulers. Who (the church at Rome), where (Rome) and when come in the first sentence. It does not say the premise again. |
| 3.1.2 "It asked God, who had given them their power, to grant them health, peace, harmony and stability, so that they might rule without fault." | Held | R10 (anf09 17588-17593: "Thou, Lord, gavest the power of the kingdom … give health, peace, concord, stability, that they may exercise the authority given to them without offence") | None. All four of the letter's items are there, and "who had given them their power" is the letter's own. | None. The list is the source's own four. | — |
| Old 3.4.1 cut ("Some accusers came from close by.") | — | No rows lost. 3.3.1 now opens its paragraph on the act itself (Justin, the wife, the husband's charge). | None | None | — |

Words past 25 (`check_brief.py`): 2.1.2 (27) is long because of the quote, which is the source's own. 2.2.2 (32) carries one fact with a short gloss inside it. A listener still hears "The Didache … told masters", so it is not one to recast. 3.1.1 and 3.1.2 are 24 words each.

## Disputed

| Finding | Ruling |
|---|---|
| check_tree_overlap SPELLING Martinus (bar 18) | Falls. Justin's own word at his trial (R53). He is not on the tree, so no census spelling governs. |
| check_tree_overlap SPELLING Celsus (bar 18) | Falls. That is the source's spelling (R91). He is not on the tree, and "Census" only shares letters. |
| Mark's ruling A1, the Two Ways | No dispute. It rests on Library lines (Didache 1.1-3) and is outside this mend. |
| Mark's ruling A3, elders and deacons | No dispute. It rests on Library lines (Smyrnaeans 8, Trallians 3) and is outside this mend. |
| Recheck 1.2.1, bar 4 ("to about 189") | Falls. "About 189" is the Dates table's own wording, and 1.8.1 in the same part gives its reckoning (the tenth year of Commodus). No listener is misled. |
| Skeptic 3.10, bar 17 (hopeful close) | Falls. The close is credited to the churches ("they wrote"; R113, npnf201 27330-27338). The Do not say (R110, R113) requires what followed, and the part ends on the subject's own words. |
| check_brief "phrase used again": "early in the second century" (2.1.1), "near the end of the first century" (3.1.1) | Falls. Each is the Dates table's wording for its event, not a phrase of the narrator's. Each later part must give its own when so that it can be started alone (`standard/telling.md`, Parts), and the dates keep their phrasing by Mark's ruling. |
| check_record `core` and `quote` lines | Waived for this brief by Mark's ruling. Not raised. |

## Notes (not blocking)

- 1.2.5 now tells the center's "we hold to Christ before the governor" with "though some gave way". The center is still told plainly within the first minute (bar 11), and the sentence is truer to part three's record.
- 2.2.2's gloss could stand as its own sentence if the sentence ever needs to be shorter.
