# Final check: the Scattered Households (`post-apostolic-house-church`), structural pass

Final checker: Opus, 2026-11-30. Review 3 of 3 for this pass, a fresh hand.

**Verdict: PASS.** No blocking finding. Every changed, added, moved or removed sentence is HELD, and every craft line they touch is MET.

## How it ran and what stood in

- Read: `CLAUDE.md`; `Brief-Kit/roles/final-check.md`; `Kit-3/roles/final-check.md`; `Brief-Kit/Kit.md` Part 1 and the bar; `Brief-Kit/kinds/tradition.md`; `Kit-3/Kit.md`; `Outline.md` (for the quotes, Names, Setting, Contested claims and Do not say rows only); and the cited ranges of `cic/texts/` listed below. Not opened: any `Review_*.md` or review file, `Self_Check.md`, `Grade_Report.md`, `panel/`, any `grade*/scans` or `listener`, or any earlier Final Check.
- Stand-ins, as the coordinator set them: the revision list is `grade/post-apostolic-house-church/Revision.md` (rewritten for the structural pass); the revised draft is `brief.txt`; the reviewed earlier draft is `brief.v2.txt`. There is no card (Kit 3: Cards are not touched), so section 4 and bar 27 do not apply.
- Blind renderings (section 1): none needed. No quote of six words or more was changed or added; the three main quotes are unchanged. No `Second_Reading_Requests.md` was used.
- Mark dropped the 675-word cap: length was not judged. The brief is 864 words (`wc -w`).
- Diff: the two drafts were split into sentences and compared by script. The only sentences that differ are the nine the revision lists (changes 1 to 9). Every other sentence is word for word, and the common sentences differ in order only by the listed move: old paragraphs 6, 7 and 8 (Rome's letter, Hermas, Ignatius and Polycarp) now come before old paragraphs 4 and 5 (Pliny, Justin). Nothing else moved.
- Scripts: `python -m engine.m1.profile_readability brief.txt`: 864 words, grade 8.7 (names out 8.4), reading ease names out 69.2, longest sentence 31 words, pass. The essence ends at word 146 ("... bound the churches together."), counted by script.

## The quotes

The three main quotes stand word for word in the brief as the outline's modern renderings, and each printed wording was re-read at its lines.

| Quote | Brief equals outline rendering | Printed wording at its lines | Mark |
|---|---|---|---|
| Q1, the bread prayer | yes | anf07 12966-12968: "Even as this broken bread was scattered over the hills, ... and was gathered together and became one, so let Thy Church be gathered together from the ends of the earth into Thy kingdom;" (an editor's footnote stands between, as the outline notes) | SAME, unchanged |
| Q2, Pliny on the dawn hymn | yes | mirbt 2790-2791 ("sohti", OCR for soliti) and anf05 60209-60211 ("soliti ... stato die, ante lucem convenire, carmenque Christo, quasi Deo, dicere secum invicem") | SAME, unchanged |
| Q3, Justin, "we always keep together" | yes | anf01 16496-16497: "And the wealthy among us help the needy; and we always keep together;" | SAME, unchanged |

Counts: 3 quotes checked, 3 SAME, 0 MINOR, 0 MEANING. The short phrases still told ("one or two persons", "fill the hungry", "buy afflicted souls", "seek out everyone by name") stand in unchanged sentences. The one phrase removed, "written to us through Clement", is under six words and is judged with change 9.

## What changed: sentence by sentence

Rigor marks are bars 1 to 9. Craft marks are the bar's 10 to 22 and Kit 3's 28 and 29, for each line a change touches; a line not listed is not touched.

### 1. Opening, third sentence (changed)

"In the generations after the apostles, churches were scattered from Antioch in Syria, through Asia Minor and Greece, to Rome."

- **HELD.** Churches in each place stand on old lines: Rome and Corinth, anf01 519-520 ("The Church of God which sojourns at Rome, to the Church of God sojourning at Corinth"); Philippi, anf01 3232-3234; Smyrna, anf01 3749-3750 and 8534-8536; Antioch through its bishop Ignatius (Outline Names). The claim is the opening's replacement for the old overstatement, and it is sourced: it now says only that churches stood in those places and nothing about where the manual's prayer was used, so it no longer contradicts "No one knows ... when or where" two paragraphs on. "Scattered" means spread out; no cause (such as flight) is stated or implied.
- Craft: 11 MET (essence still complete at word 146, inside about 150); 12 MET (who, where and when are all given by this third sentence, and the opening is still the prayer in about three sentences); 16 MET ("scattered" carries the prayer's own image without old wording); 21 MET; 22 MET.

### 2. Paragraph 2, Hermas introduced (added)

"Hermas, a Christian at Rome, wrote down his visions in a book called the Shepherd."

- **HELD.** Rome: anf02 649 ("sold me to one Rhode in Rome") and anf02 1025 ("in this city"). Writing down his visions: anf02 1010-1026 ("You will write therefore two books"). The title: npnf201 14754 ("the book called The Shepherd"), anf02 224 ("The Pastor of Hermas"). No date given; the outline rates his date Contested and bars one.
- Craft: 13 MET (Hermas is now introduced once; his book is said once, here); 15 MET (says what the book is); 18 MET (Kit 3 Names: name and role at first mention; he acts and links to `hermas`); 11 MET (the essence still ends inside the first minute).

### 3. Paragraph 2, the bishops line (changed)

"In it, bishops, a word meaning overseers, gladly take God's servants into their homes."

- **HELD.** anf02 4946-4953 ("bishops given to hospitality, who always gladly received into their houses the servants of God"). "In it" points to the Shepherd, named in the sentence before; the claim is unchanged and still credited to the book.
- Craft: 20 MET ("it" has one plain antecedent); 13 MET.

### 4. "Now go back in time." (removed)

- Nothing to hold. Craft: 13 MET. The jump back after the essence and its bridge are gone; Rome's paragraph opens on its own sourced time clause, "Near the end of the first century" (unchanged sentence). 17 MET (the stagey bridge is gone).

### 5. Rome's letter, the removal (changed)

"Yet Corinth, it says, had risen against its elders, as it calls those leaders, men who had served with honor."

- **HELD.** anf01 2053-2055 ("engage in sedition against its presbyters"); anf01 1941-1943 ("ye have removed some men of excellent behaviour from the ministry, which they fulfilled blamelessly and with honour"). Still credited to the letter ("it says"), the one witness written to help.
- Craft: 13 MET (the removal is now told once, in the paragraph's first sentence, "removed some of its leaders"); 20 MET (the appositive "men who had served with honor" reads plainly as the elders); 2 not touched (the conflict keeps its force).

### 6. Hermas paragraph, first sentence (changed)

"In one vision, Hermas is told to send its words to Grapte, a woman who will teach the widows and orphans, and to read them himself with the elders who preside."

- **HELD.** anf02 1010-1026 ("send the one to Clemens and the other to Grapte ... Grapte will admonish the widows and the orphans. But you will read the words in this city, along with the presbyters who preside over the Church"). Clemens is left out, as the outline's Do not say requires.
- Craft: 13 MET (no second introduction; "Hermas" by name alone on a repeated mention, Kit 3 Names); 20 MET ("its words" belongs to "one vision" in the same sentence, and the name with "vision" recalls paragraph 2); the 31-word length is a word over the target, which the kit says never to trim.

### 7. Ending, the Dionysius sentence (changed)

"Dionysius, bishop of Corinth, praised the Romans in a letter that Eusebius, the church historian, later quoted."

- **HELD.** npnf201 25083-25096 ("epistle written by Dionysius to the Romans ... he commends the practice of the Romans ... His words are as follows"). "Later" is plain fact: Eusebius quotes it in his own history.
- Craft: 18 MET (Eusebius named for what he did with the text, as Part 1 allows); 12 not touched; 20 MET (the ending now opens on Dionysius, the actor).

### 8. Ending, the Soter sentence (changed)

"Soter, Rome's bishop at the time, had kept this custom and added to it."

- **HELD.** npnf201 25083-25093 ("addressed to Soter, ... who was bishop at that time"); 25104-25105 ("your blessed bishop Soter has not only maintained, but also added to"). This is now Soter's first mention, and it carries name and role (Kit 3 Names, bar 18 MET). It also gives the ending its time, as the outline's Setting allows.

### 9. Ending, the last sentence (changed)

"They would always draw advice from it, as from the earlier letter Rome had sent them in the quarrel."

- **HELD.** npnf201 25114-25117 ("From it, whenever we read it, we shall always be able to draw advice, as also from the former epistle, which was written to us through Clement"). "In the quarrel" stands on Eusebius's identification of that former letter as Clement's epistle to the Corinthians (npnf201 25109-25110) and on his note that Clement wrote it from the church of Rome to Corinth "when a sedition had arisen in the latter church" (npnf201 16679), as well as on the letter itself (anf01 2053-2055). "Them" is Corinth ("to us").
- Craft: 2 MET (dropping "through Clement" changes nothing a listener would take differently about what Dionysius says); 16 MET (the line is still Dionysius's own image of drawing advice); 18 MET (Clement, named only in passing with no role, is gone); 19 MET (ends on the subject: Corinth on the Lord's day, reading a letter from another church); 20 MET; 13 MET ("earlier" now looks back to a beat told earlier in forward order, not a jump back).

### The move: the order now runs forward

The reordered story runs forward wherever the sources give a time: Rome's letter "near the end of the first century"; Pliny writing to Trajan; Justin writing to Antoninus Pius; Dionysius when Soter was bishop. The manual stays where it was in relation to Rome's letter, and its paragraph still says no one knows "when or where", so no order is implied. **Bar 13 MET.**

- **Hermas between Rome's letter and Ignatius. MET (bars 6 and 22).** No sentence dates Hermas, and no time word joins his paragraph to the one before or after. The old sources differ on his date: the Muratorian Fragment, which places him under his brother Pius, against the tradition Eusebius reports of the Hermas in Romans 16 (npnf201 14748-14793, the editor's survey, read only to see that the old witnesses differ). Any place in a forward story would sit somewhere in that range, and this one states nothing as fact. The outline's Contested claims row records the placement as order only. No sentence after which a listener would believe something false.
- **Ignatius and Polycarp before Pliny. MET.** Neither paragraph gives a time, and nothing the brief tells sets one before the other.
- **Pliny and Justin still paired** as "From outside" and "From inside" (K22 kept). "From outside" now follows the churches' own letters, so the contrast reads more plainly. MET.
- **Hermas introduced once. MET** (bar 13, Kit 3's Told once, Names).
- **Kit 3's 28, Not darkened, not spun. MET.** The move changes no weight: the Corinth quarrel and Pliny's torture of the two women are told in the same words, and each still sits beside faith and care in its paragraph.
- **Kit 3's 29, Life gathered.** Not touched: the heart and how they lived are unchanged.

### The whole brief, heard once (bars 10, 20 and 22)

Heard once as the standard's listener, the brief now moves forward without a turn back. The test, for a tradition, is filled: who these people were (churches calling themselves God's guests, from Antioch to Rome), what happened to them (a quarrel at Corinth, trials before a governor), what their faith was about (the shared bread, the Sunday gathering, care for widows, orphans and the poor), and why the connection matters (letters and gifts binding the churches). MET on 10, 20 and 22.

## Notes (optional, not findings)

1. In `Revision.md`, change 9 cites only npnf201 25114-25117. "In the quarrel" rests also on npnf201 25109-25110 and 16679 (above). Noted for the record. Nothing in the brief needs to change.

## Card

None. Kit 3: Cards are not touched. Section 4 and bar 27 do not apply.
