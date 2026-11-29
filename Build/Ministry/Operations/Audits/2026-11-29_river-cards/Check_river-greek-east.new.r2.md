# Check, round 2: river Greek East (lane 3), whole-river card (2026-11-29)

**Counts.** Round-1 changes checked: 38 (the report's numbered findings; its header's "48" counts sub-changes). Applied word for word: 36 (32 as written, 4 with a note: findings 5, 7, 24, 35). Applied in part: 2 (finding 18 `reference`, finding 26 `note`, both settled below). Cited ranges re-opened: 42. Touched lines re-read: 34 of 45; held 27, not held 7 (P3.1 reference, P5.4 text, P7.2 reference, P9.2 reference, P9.3 text, P10.1 reference, P10.4 reference), plus the unapplied P10.2 note. Card counts confirmed: 10 periods (none empty; P4 3 lines, P5 4, P7 2), 45 lines, 24 influential (18 traditions, 6 people), 19 `briefSources`, 15 `modernWorks`. Validator (scratch census, card in top-level `riverCards`): 0 errors, the same 4 shortName warnings as the stored census. Remaining findings: 11 (9 blocking, 2 craft).

Checker: independent card checker (Opus); wrote none of the card, the Applied changes or round 1. Read: `Check_river-greek-east.new.md`, `library/river-greek-east.new.layout.json`, `library/Applied_river-greek-east.md`, `library/River_GreekEast_Draft_Notes.md`, Brief Kit `Kit.md` (sentence length, line 16). Every range below was opened with tags stripped. Fortescue and Stanley: the archive.org djvu texts were downloaded fresh into the scratchpad (`orthodoxeasternc00fortuoft`, `lectureseasternc00stanuoft`). Targeted recheck only (CLAUDE.md, round 2 onward). Short forms as in round 1.

---

## 1. The 38 changes

Each field was compared with round 1's new text. All of findings 1-17, 19-25, 27-38 stand in the card as written, including every sub-change: the five start fields (1), the three "philosophy" fields (4), the Eutyches and "Instrument of Union" edits (10; Walford's contents line 590 has "The Henoticon (Instrument of Union)"), the Hefele deletions (12), the Emhardt-to-document rewrite of P10.1 (25), both new `briefSources` (26, 28), the process-word deletions in all 14 `modernWorks` notes (32), and all eight glosses (38). Finding 18's text and finding 26's `when`, `text`, `reference`, `uncertain[7]` and `briefSources` entry are in.

The four "with a note" items: finding 5's range is short by one line (R2-5); finding 7's quote joins across the translator's footnotes at S2 20705-20716, which is allowed, the words are verbatim; finding 24's "Orthodox, Catholic, Eastern Church" is the right reading of the OCR at Schaff 38371-38372; finding 35's candidates page is not held in the repo or this container, so the Meyendorff 1989 and Runciman 1955 entries rest on round 1's reading of it (not re-checkable here; no change).

## 2. Finding 18: the Fortescue page (task 2)

The hand is right. In the scan, the page head "THE REUNION COUNCILS 217" is at line 10607 and "218 THE ORTHODOX EASTERN CHURCH" at 10651, so lines 10632-10642 are on p. 217. The contents (lines 302-322) put "The Reunion Councils" in chapter VI and "Under the Turk" (p. 229 on) in chapter VIII. Lines 10632-10642 hold what the card's new clause needs: the union "was formally repudiated" after the fall, Scholarios "had him made Patri-arch (p. 241)", and in 1472 a synod "anathematized the Council of Florence". On p. 241, the head is at 11676 and the "242" head at 11722, so 11681-11716 is all p. 241; round 1's "pp. 241-242" fault stands. Exact change: R2-1.

## 3. Finding 26: Fedotoff on Tikhon (task 3)

Re-opened, Fedotoff 553-577: Tikhon, "entirely in the spirit of this proclamation of the Sobor, ... placed an anathema on the Bolsheviks" (553-557); "This famous proclamation of the Patriarch is dated January 19, 1919" (571-572). The "proclamation of the Sobor" is the council's of November 1917 (530-547). Fedotoff does not say the message came before the decree, and does not tie it to the decree at all; his decree is "published on January 23, 1918" (611-612), in the next chapter. Round 1's note ("before the decree was published") is not true to him, and the hand was right not to apply it. Emhardt: "In response to this decree, the Patriarch, in his own name, during the Christmas recess of the Sobor, issued the following" (1624-1625). The true note is R2-2. Whether Fedotoff's 1919 is a misprint stays Mark's flag 14; the note gives the printed date and credits it.

`uncertain[7]`, applied from round 1, says the books "differ ... on whether it answered the decree". Fedotoff is silent on the decree, not contrary. R2-3 states what each says.

## 4. Finding 12: Hefele, nothing dangling (task 4)

- P4 keeps 3 lines (482, Hagia Sophia, 553); its `when` "From Zeno's Henoticon, 482, to the council of 553" and headline (the council "against defenders of Theodore and Ibas") still rest on P4.3, the capitula line. P5 keeps 4 lines; `when` "From the Sixth Council, 680 to 681, to 787" and headline "Two wills defined, and images attacked and defended" rest on P5.1 (680-681), P5.2-P5.4. No period is thin past round 1's design.
- `influential.traditions[5]` (`years` from 680 to 681; `why` the Sixth Council and the epitome of 754) points to "period 5", which holds both. `influential.people` has no Maximus; no other entry names him.
- "Hefele" now appears twice in the card: the P5.3 note ("He says his shortened text follows Hefele for the most part"), which is the NPNF translator's own statement (N14 39208-39210) and must stay with the epitome; and `modernWorks[2]` as further reading, which round 1 kept. Neither is a source the card rests on. No 648 or 655 is left (`uncertain[3]`); `briefSources` has no Hefele.
- The notes file says the same (notes lines 9-17, 207, 211). Nothing dangles.

## 5. Touched lines, re-opened (task 5)

| Field | Verdict | Held by, or the fault |
|---|---|---|
| `dates`, `datesNote`, P1 `when`, P1.1 `when`/`reference`, `uncertain[0]`, traditions[0] `years` | HELD | E 21180-21183 "until the siege of the Jews, which took place under Adrian ... fifteen bishops"; 21222-21225; 21227-21230 "the first, then, was James". **The river no longer dates from a siege its first line precedes.** |
| P1.2 text, reference | HELD | E 21223-21225 the siege and revolt; "the Jewish revolt" in our own words (Kit line 35) |
| P1.3, P1.6, P1.7, P2.1, P2.2 glosses | HELD | |
| P2.3, traditions[2] `why`, people[0] `why` | HELD | Macrina line 136 |
| P3.1 note | HELD; **reference NOT HELD** | S2 17045-17047, 17109-17111, 17114-17115; "Eutychian" is at 17115, past the range 17038-17114. R2-5 |
| P3.2 | HELD | S2 18286-18297, 18301-18303 |
| P3.3 | HELD | S2 20526, 20551, 20701-20716 |
| P3.5 | HELD | N14 16299-16301, 16311-16318: each curses the other's teaching. **Nestorius's anathema is no longer reversed.** |
| P3.6 gloss, P3.7 | HELD | N14 22217-22242 |
| P4.1 | HELD | Evagrius 5990-5996 "Nestorius we also anathematise, together with Huty-ches" |
| P4.2 | HELD | Procopius 398 |
| P4.3 (was P4.4) | HELD | N14 23902-23908, 23970-23979 |
| P5.2 (John of Damascus) | HELD | npnf209 36231-36242 |
| P5.3 (754) | HELD in its frame; **text NOT HELD** (2) | **No longer quoted as the council's words**: no quotation marks, "In the translator's shortened English", and the note gives his Hefele statement (N14 39206-39211). But the paraphrase drops the definition's own judgment, "the unlawful art of painting" (39251). R2-8 |
| P5.4 (787) | HELD | N14 39743-39753, the latria distinction in |
| P6.4 | HELD | Mirbt 9953, 9960-9961, 9977-9990 |
| P7.1 gloss | HELD | |
| P7.2 text | HELD | FORT 11701-11704 "because he was a bitter enemy of the union"; FORT 10632-10642 for Florence |
| P7.2 reference | **NOT HELD** (27) | p. 217 and pp. 241-242: section 2. R2-1 |
| P8.3, P8.5 | HELD | Robertson 140-150, 4404-4419 |
| P8, P9 headlines | HELD | |
| P9.2 text | HELD | STAN 22663-22666, 22674-22676 |
| P9.2 reference | **NOT HELD** (27) | Round 1 misread its own finding: every cited word is on p. 380 (head 22655; "381" head at 22698). The range ran onto p. 381 only because it ended at 22700. R2-7 |
| P9.3 `when`, confidence | HELD | Platon 146-149 "late Metropolitan of Moscow, and first pubhshed in 1765"; 5762-5767 |
| P9.3 text | **NOT HELD** (1; Header, people named by what they were then) | "Platon, metropolitan of Moscow, wrote" makes him metropolitan when he wrote in 1765, the fault round 1's finding 30 fixed in the headline. Pinkerton: "late Metropolitan". R2-9 |
| P9.4 | HELD | FORT 14796-14809 (p. 312), 14856-14861 (p. 313) |
| P9.5, traditions[15] `why` | HELD | Schaff 38371-38379 |
| traditions[15] `years` | **NOT HELD** (craft, consistency) | still "the year in the catechism's title"; P9.5 `when` now "on the catechism's title page". R2-10 |
| P10.1 text, `when`, note | HELD | Emhardt 1532, 1557, 1609-1610; Fedotoff 611-612 |
| P10.1 reference | **NOT HELD** (27) | Fedotoff's article 12 runs over a page: "the right to possess" (636), "property" (643). R2-4 |
| P10.2 `when`, text | HELD | Emhardt 1628-1630, 1641, 1657-1663 |
| P10.2 note | **NOT HELD** (not applied; old text) | section 3. R2-2 |
| P10.3 | HELD | Stockholm 129-131 |
| P10.4 `when`, note, confidence | HELD | Bell 3121 "(January 1920)", 3315-3320, and eleven metropolitans at 3322-3335 |
| P10.4 reference | **NOT HELD** (27) | the eleven names are past the cited 3315-3320. R2-6 |
| `uncertain[7]` | **NOT HELD** (1) | section 3. R2-3 |
| `uncertain[1]`-[4], [8], [9]; `legacy[5]`; `shortDescription`; `modernWorks` | HELD | as round 1 worded them |

## 6. What the changes broke (task 6)

No empty period, no reference to a deleted line or entry, and no dangling "Hefele", "Maximus", "655" or "Library". The influential `reference`s cite period numbers, which did not shift. Humbert stays in P6.4 and in traditions[7] and [10], as round 1 intended.

**Validator.** I wrote the card into a scratch copy of `cic-website/data/world-census.json` under top-level `riverCards`, beside `river-africa`, and ran `node tools/validate-census.mjs <scratchpad>/census.json --atlas cft-website/index.html --skip-quotes` from the repo root on this branch. Result: 628 movements, 736 edges, **0 errors**, 4 warnings, the same as the stored census.

**Sentence length.** There are 28 sentences over 25 words. Kit line 16 ("Aim to keep sentences under about 30 words ... never split or trim a sentence that runs a word or two over") governs this card. So the 12 sentences of 26-27 words stand: P3.4, P3.5, P3.7, P4.1, P8.1, P8.3, P9.4 (twice), traditions[2] (twice) and [4], [15]. P8.4 (44 words) stands too, because the length is one printed quotation, Nikon's letter, which cannot be cut. The other 15 get the exact splits in R2-11, and every held fact is kept. P5.4 (42 words, the definition's phrases) is split only at its seam.

---

## 7. Remaining findings, each with its exact change

All paths are in `library/river-greek-east.new.layout.json`.

**R2-1. P7.2 reference (bar 27; round-1 finding 18 corrected).** `timeline[6].lines[1].reference`. Old: "Fortescue, The Orthodox Eastern Church (1908), ch. 8, pp. 241-242, archive.org item orthodoxeasternc00fortuoft, scan text lines 11680-11716". New: "Fortescue, The Orthodox Eastern Church (1908), ch. 6, p. 217, and ch. 8, p. 241, archive.org item orthodoxeasternc00fortuoft, scan text lines 10632-10642, 11681-11716".

**R2-2. P10.2 note (bar 6, 7; round-1 finding 26 corrected).** `timeline[9].lines[1].note`. Old: "Tikhon's words are in the English of Emhardt's book. Emhardt gives no date on these lines. The words are Tikhon's own, in a document issued in his name." New: "Emhardt sets the message in the church council's Christmas recess and calls it a response to the decree. Fedotoff prints its date as January 19, 1919, and says it was in the spirit of the council's own proclamation." (Emhardt 1624-1625; Fedotoff 553-557, 571-572.)

**R2-3. `uncertain[7]` (bar 1).** Old: "The decree of 1918 and Tikhon's message are read in two English books, Emhardt's of 1929 and Fedotoff's of 1928. They differ on when Tikhon's message was sent, and on whether it answered the decree." New: "The decree of 1918 and Tikhon's message are read in two English books, Emhardt's of 1929 and Fedotoff's of 1928. Emhardt calls the message a response to the decree. Fedotoff dates it January 19, 1919, a year after the decree, and ties it to the church council's own proclamation."

**R2-4. P10.1 reference (bar 27).** `timeline[9].lines[0].reference`: "fedotoff_russian-church-since-the-revolution_1928.txt lines 611-613, 631-636" becomes "fedotoff_russian-church-since-the-revolution_1928.txt lines 611-613, 631-636, 643".

**R2-5. P3.1 reference (bar 27).** `timeline[2].lines[0].reference`: "lines 17038-17114" becomes "lines 17038-17115".

**R2-6. P10.4 reference (bar 27).** `timeline[9].lines[3].reference`: "bell_documents-on-christian-unity-1920-24_1924.txt lines 3112-3121, 3315-3320" becomes "bell_documents-on-christian-unity-1920-24_1924.txt lines 3112-3121, 3315-3335".

**R2-7. P9.2 reference (bar 27; round-1 finding 21 corrected).** `timeline[8].lines[1].reference`. Old: "Stanley, Lectures on the History of the Eastern Church, lecture 12, pp. 380-381, archive.org item lectureseasternc00stanuoft, scan text lines 22655-22700". New: "Stanley, Lectures on the History of the Eastern Church, lecture 12, p. 380, archive.org item lectureseasternc00stanuoft, scan text lines 22663-22676".

**R2-8. P5.3, the 754 definition (bar 2; with the R2-11 split).** `timeline[4].lines[2].text`. Old: "The acts of 787 preserve the definition of an iconoclast council of 754. In the translator's shortened English, it says that the art of painting living creatures blasphemed the Incarnation, and that a painter who makes an image and calls it Christ depicts the Godhead, which cannot be depicted." New: "The acts of 787 preserve the definition of an iconoclast council of 754. In the translator's shortened English, it says that the unlawful art of painting living creatures blasphemed the Incarnation. It says that a painter who makes an image and calls it Christ depicts the Godhead, which cannot be depicted." (N14 39251-39253, 39268-39272.)

**R2-9. P9.3, Platon's title (bar 1; Header).** `timeline[8].lines[2].text`. Old: "Platon, metropolitan of Moscow, wrote a Summary of Christian Divinity." New: "Platon, whom his translator Pinkerton calls the late metropolitan of Moscow, wrote a Summary of Christian Divinity." (Platon 148.)

**R2-10. (Craft) traditions[15] `years`.** `influential.traditions[15].years`. Old: "1839, the year in the catechism's title". New: "1839, the year on the catechism's title page".

**R2-11. (Craft; Kit line 16; CLAUDE.md, nothing past about 25 words) Splits.** Each old sentence becomes the new text, and the rest of the field is unchanged.
- `timeline[1].lines[2].text` (36). Old: "She drew him from the pride of oratory toward what Gregory calls philosophy: Basil gave up the fame of speaking for a life of work with his own hands, and his renunciation of property was complete." New: "She drew him from the pride of oratory toward what Gregory calls philosophy. Basil gave up the fame of speaking for a life of work with his own hands, and his renunciation of property was complete."
- `timeline[2].lines[2].text` (42). Old: "Socrates writes that Anastasius, a presbyter whom Nestorius, the new bishop of Constantinople, had brought from Antioch, preached, \"Let no one call Mary Theotocos: for Mary was but a woman; and it is impossible that God should be born of a woman.\"" New: "Socrates writes that Nestorius, the new bishop of Constantinople, had brought a presbyter named Anastasius from Antioch. Anastasius preached, \"Let no one call Mary Theotocos: for Mary was but a woman; and it is impossible that God should be born of a woman.\""
- `timeline[2].lines[5].text` (33). Old: "At Chalcedon the council teaches one Christ, \"perfect in Godhead and perfect in manhood\", \"consubstantial\", of one being, \"with the Father\" as to his Godhead and \"consubstantial with us\" as to his manhood." New: "At Chalcedon the council teaches one Christ, \"perfect in Godhead and perfect in manhood\". He is \"consubstantial\", of one being, \"with the Father\" as to his Godhead and \"consubstantial with us\" as to his manhood."
- `timeline[3].lines[2].text` (28). Old: "The council's twelfth capitulum, or chapter, anathematizes anyone who defends Theodore of Mopsuestia, who, it says, taught that the Word of God is one person and Christ another." New: "The council's twelfth capitulum, or chapter, anathematizes anyone who defends Theodore of Mopsuestia. The council says Theodore taught that the Word of God is one person and Christ another."
- `timeline[4].lines[2].text` (36): R2-8.
- `timeline[4].lines[3].text` (42, at the seam only). Old: "It says they are to be given \"due salutation and honourable reverence\", \"not indeed that true worship of faith\" which belongs to God alone, and that \"the honour which is paid to the image passes on to that which the image represents\"." New: "It says they are to be given \"due salutation and honourable reverence\", \"not indeed that true worship of faith\" which belongs to God alone. It says, too, that \"the honour which is paid to the image passes on to that which the image represents\"."
- `timeline[5].lines[0].text` (29). Old: "Mouravieff, in History of the Church of Russia, writes that the Bulgarians, the Moravians and the Slavonians of Illyria had received baptism about the middle of the ninth century." New: "Mouravieff tells of the ninth century in History of the Church of Russia. He writes that the Bulgarians, the Moravians and the Slavonians of Illyria had received baptism about its middle."
- `timeline[6].lines[1].text` (47). Old: "Fortescue, in The Orthodox Eastern Church, writes that after the Turks took the city on 29 May 1453, Mehmed II had the metropolitans choose George Scholarios as patriarch, Gennadios II, because he was \"a bitter enemy of the union\" with Rome made at the Council of Florence." New: "Fortescue, in The Orthodox Eastern Church, writes that the Turks took Constantinople on 29 May 1453. Mehmed II then had the metropolitans choose George Scholarios as patriarch, Gennadios II. He was chosen, Fortescue says, because he was \"a bitter enemy of the union\" with Rome made at the Council of Florence." ("Constantinople" for "the city": the line must stand alone, spec 7; FORT 11685 "taken New Rome".)
- `timeline[7].lines[4].text` (31). Old: "In its third decree it says God predestined to glory those he had chosen and condemned those he rejected, because he foreknew who would use free will rightly and who wrongly." New: "In its third decree it says God predestined to glory those he had chosen and condemned those he rejected. He did so, it says, because he foreknew who would use free will rightly and who wrongly."
- `timeline[8].lines[1].text` (45). Old: "Stanley, in Lectures on the History of the Eastern Church, lecture 12, says the main constitutional change of Peter's reform was the abolition of the office of patriarch and \"the substitution of a Synod consisting of prelates, presided over by the Emperor or his secretary\"." New: "In lecture 12 of his Lectures on the History of the Eastern Church, Stanley writes of Peter's reform. Its main constitutional change, he says, was the abolition of the office of patriarch. In its place came \"a Synod consisting of prelates, presided over by the Emperor or his secretary\"." (STAN 22663-22666.)
- `timeline[8].lines[4].text` (30). Old: "The Longer Catechism of the Orthodox, Catholic, Eastern Church, approved by the Most Holy Governing Synod and printed at Moscow in 1839, answers that there have been seven ecumenical councils." New: "The Longer Catechism of the Orthodox, Catholic, Eastern Church was approved by the Most Holy Governing Synod and printed at Moscow in 1839. It answers that there have been seven ecumenical councils."
- `timeline[9].lines[1].text` (31). Old: "He tells those who kill innocent people that what they do is \"a satanic act\", and writes, \"we forbid you to present yourselves for the sacraments of Christ, and anathematize you\"." New: "He tells those who kill innocent people that what they do is \"a satanic act\". He writes, \"we forbid you to present yourselves for the sacraments of Christ, and anathematize you\"."
- `influential.traditions[13].why` (31). Old: "The tree records that this church broke with the Old Believers and argued against them, gave rise to the Optina elders, and continued as the Russian church of the synodal century." New: "The tree records that this church broke with the Old Believers and argued against them. It records that it gave rise to the Optina elders and continued as the Russian church of the synodal century."
- `influential.people[0].why` (29). Old: "Gregory of Nyssa writes that she took her brother Basil in hand and drew him from the pride of oratory to a life of work with his own hands." New: "Gregory of Nyssa writes that she took her brother Basil in hand. She drew him from the pride of oratory to a life of work with his own hands."
- `uncertain[9]` (46, a list). Old: "It has no dated line for Photius, the Judean desert monks, the Fourth Crusade, Mount Athos before the Palaiologan period, the Kievan church after 1054, the Philokalia, the Optina elders, the Alaskan mission, the persecuted Russian church after 1918, the Russian church abroad, or American Orthodoxy." New: "It has no dated line for Photius, the Judean desert monks, the Fourth Crusade, or Mount Athos before the Palaiologan period. It has none for the Kievan church after 1054, the Philokalia, the Optina elders or the Alaskan mission. It has none, either, for the persecuted Russian church after 1918, the Russian church abroad, or American Orthodoxy."

**For the notes file (not the card).** When the changes go in, update `River_GreekEast_Draft_Notes.md` to match: the P7.2 row and reference (R2-1), the P10.2 note row (R2-2), the open question on the 1918 printings (R2-3), and the Stanley entry at notes line 213, whose heading still says "p. 380 ... scan lines 22655-22700" beside "Pp. 380-381" (R2-7: p. 380, lines 22663-22676).

---

## Verdict

**FIX.** Round 1's changes went in faithfully. The three faults the brief named are cured: the river starts at James, not at the siege; Nestorius curses the teaching he rejects; the 754 epitome is the translator's English, not quoted as the council's. The Hefele default leaves nothing dangling. What remains is two corrections of round 1 itself (R2-1, the Fortescue page; R2-2, the Fedotoff note), one overstatement (R2-3), four short references (R2-4 to R2-7), one cut judgment (R2-8), one anachronistic title (R2-9) and craft (R2-10, R2-11). Every change is exact, and none needs a source the repo lacks. Mark's flags 14 (Fedotoff's 1919) and 22 (Emhardt and Fedotoff as printers) and his ruling on Hefele stay open.

Nothing in a live file was edited. Nothing was committed.
