# Check: river Africa (lane 4), before release (2026-11-29)

**Counts.** Timeline lines checked: 17. Held: 16. Not held: 1. Headlines checked: 6. Headlines held: 5. Card findings: 13 (blocking 12, craft 1), of which 5 are period dates. Origin-record change: 1. Flags for Mark: 14.

Checker: independent card checker (Opus); wrote none of these cards. Read: `CLAUDE.md` (Trust and source fidelity; Accessible and rigorous), Brief Kit Part 1 and Part 3 (the bar), `River_Card_Spec.md`, `2026-11-26_era1-cards/Header.md` (the card standard, the date rule, modern works), `river-africa.layout.json`, `Card_Edits_river-africa.md`, `Card_Check_B.md` section 5, `Applied.md` (R1 to R4), the lane 4 record in `RIVER_ORIGINS` (`cft-website/index.html` lines 150391-150408; the Card_Edits and Card_Check_B line numbers 133340-133387 are stale), and the census entry `alexandria-catechetical`. The stored card is `riverCards` → `river-africa` in the working copy of `cic-website/data/world-census.json` (uncommitted); its fields equal the layout's (timeline identical), except that it stores `legacy` as a list where the layout has `legacyAndToday.text`. Every line below was opened in its file with XML tags and editor's notes stripped. No writer's or checker's "verified" mark was relied on.

File short form: **E** = `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`; **J** = `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml`. "Both files" = `cic-website/data/world-census.json` (`riverCards`, id `river-africa`) and `Build/Ministry/Operations/Audits/2026-11-26_era1-cards/river-africa.layout.json`. Period numbers count from 1 in `timeline`.

A card is judged on bar 27 and on 1 to 9 for its text (Kit Part 3, The bar). The Header's card standard also holds card text to Part 1's Accessibility; finding 11 rests on that alone and is marked craft.

---

## 1. The timeline, re-opened line by line

| # | Period, line | Verdict | Bar | Held by (E lines, verbatim) |
|---|---|---|---|---|
| 1.1 | P1, "They say ... Mark was the first sent to Egypt" | HELD | - | II.16.1, 11849-11853: "they say that this Mark was the first that was sent to Egypt, and that he proclaimed the Gospel which he had written, and first established churches in Alexandria" |
| 1.2 | P1, Annianus succeeds Mark | HELD | - | II.24.1, 13780-13795: "When Nero was in the eighth year of his reign, Annianus succeeded Mark the evangelist in the administration of the parish of Alexandria" |
| 2.1 | P2, Julian bishop | HELD | - | V.9, 28467-28479: "In his first year Julian became bishop of the Alexandrian churches" |
| 2.2 | P2, Pantaenus, the school from ancient times | HELD | - | V.10.1, 28488, 28537-28539: "had charge of the school of the faithful in Alexandria"; 28560-28576: "A school of sacred learning, which continues to our day, was established there in ancient times"; "educated in the philosophical system of those called Stoics" |
| 2.3 | P2, Clement succeeds; Origen his pupil | HELD | - | VI.6, 33012-33080: "having succeeded Pantænus, had charge at that time of the catechetical instruction in Alexandria, so that Origen also, while still a boy, ... was one of his pupils" |
| 3.1 | P3, persecution; Leonides beheaded | HELD | - | VI.1, 32397, 32426-32433: "When Severus began to persecute the churches ... especially the case in Alexandria"; 32459-32460: "who was beheaded while his son was still young"; VI.2.12, 32607: "when his father ended his life by martyrdom" |
| 3.2 | P3, Origen takes charge of the school | HELD | - | VI.3.3, 32732-32733: "He was in his eighteenth year when he took charge of the catechetical school" |
| 3.3 | P3, Origen to Caesarea; school to Heraclas | HELD | - | VI.25, 36115: "during the reign of Alexander"; VI.26, 36326-36334: "in the tenth year of the above-mentioned reign that Origen removed from Alexandria to Cæsarea, leaving the charge of the catechetical school in that city to Heraclas" |
| 4.1 | P4, Dionysius follows Heraclas at the school | HELD | - | VI.29.4, 36552-36559: "Heraclas, having received the episcopal office after Demetrius, was succeeded in the charge of the catechetical school by Dionysius, who had also been one of Origen's pupils" (but see finding 4: the period's date does not fit it) |
| 4.2 | P4, Heraclas dies; Dionysius bishop | HELD | - | VI.35, 37066-37081: "In the third year of this emperor, Heraclas died ... and Dionysius received the episcopate of the churches of Alexandria" |
| 4.3 | P4, persecution a year before the decree | HELD | - | VI.41.1, 37805-37809: "the sufferings of the martyrs in Alexandria under Decius: 'The persecution among us did not begin with the royal decree, but preceded it an entire year.'" |
| 4.4 | P4, plague; Christians nursed the sick | HELD | - | VII.22.1, 41026-41028: "a pestilential disease followed the war"; VII.22.5-7, 41065-41091: "war and famine followed"; "visited the sick fearlessly"; "they died with them"; "many who cared for the sick ... died themselves" |
| 5.1 | P5, Anatolius in the Pyrucheium siege | **NOT HELD** | 1 | VII.32.11, 42753-42755: "he saved almost all the besieged. He provided that first, those belonging to the church"; VII.32.12, 42764-42767. See finding 7. |
| 5.2 | P5, Eusebius meets Pamphilus under Agapius | HELD | - | VII.32.24-25, 42990-43010: "In Cæsarea in Palestine, Agapius succeeded Theotecnus"; "In his time we became acquainted with Pamphilus" (but see Flag 9) |
| 6.1 | P6, Peter after Theonas | HELD | - | VII.32.31, 43214-43262: "After Theonas had held the office for nineteen years, Peter received the episcopate in Alexandria" |
| 6.2 | P6, Pamphilus put to death | HELD | - | VIII.13.6, 44790-44792: "Pamphilus, a presbyter, who was the great glory of the parish of Cæsarea" (among those who "suffered death", VIII.13.5) |
| 6.3 | P6, Peter seized and beheaded | HELD | - | IX.6.2, 47990-47999: "being seized for no cause and quite unexpectedly, was, as if by command of Maximinus, immediately and without explanation, beheaded. With him also many other bishops of Egypt suffered the same fate"; VII.32.31, 43266-43267: "beheaded in the ninth year of the persecution"; VIII.13.7, 44798-44802 |

| Period | Headline | Verdict | Bar |
|---|---|---|---|
| P1 | What was said of the church's founding | HELD | - |
| P2 | Bishops and a school of teachers come into view | **NOT HELD** | 3, 27 (finding 2) |
| P3 | Origen, from a martyr's son to the head of the school | HELD (VI.2.12, 32607; VI.3.3, 32732-32733) | - |
| P4 | Dionysius leads the church through persecution and plague | HELD (VI.35; VI.41.1; VII.22) | - |
| P5 | The siege of the Pyrucheium, and Pamphilus at Caesarea | HELD | - |
| P6 | Bishop Peter beheaded | HELD | - |

Period dates (`when`): P2 "From the reign of Commodus" holds (V.9, 28467-28479). P1, P3, P4, P5 and P6 do not (findings 1, 3, 4, 5, 6).

---

## 2. Card findings

**1. P1 `when`. Bar 3, 4.** "Before the record is clear" is a judgment on the record, not a date, and it is the NPNF editor's view (E 28490-28492, note: "with whom the Alexandrian school first steps out into the full light of history"; 28544, note: "first comes out into the light of history at this time"). The period's own clue is Nero's eighth year (II.24.1, 13780-13795), and Mark's work comes before it.
- Both files, `timeline[0].when`. Old: "Before the record is clear". New: "By the eighth year of Nero".

**2. P2 headline. Bar 3, 27.** "come into view" carries the same editor's view (28490-28492, 28544), and the card's own P1 has already named a bishop, Annianus (13780-13795), so a visitor would read that no bishop was known before Commodus.
- Both files, `timeline[1].headline`. Old: "Bishops and a school of teachers come into view". New: "Bishop Julian, and the school under Pantaenus and Clement".
- Rests on: V.9 (28467-28479); V.10.1 (28537-28539); VI.6 (33012-33044).

**3. P3 `when`. Bar 4.** "the 230s" is a decade only a modern count gives, with no old reckoning beside it. The period ends on Eusebius's own clue, "the tenth year of the above-mentioned reign" of Alexander (36115, 36326-36334).
- Both files, `timeline[2].when`. Old: "Under Severus to the 230s". New: "From Severus to the tenth year of Alexander".

**4. P4 `when`. Bar 4, 7.** "About 247" is Philip's third year counted by us (VI.35, 37066-37081), with no reckoning beside it. It is also put over line 4.1, which happened earlier: Heraclas succeeded Demetrius "not long afterward" Origen left in Alexander's tenth year (VI.26, 36326-36338), and Dionysius then took the school (VI.29.4, 36552-36559). "the 260s" stands on no line in the period (Dionysius's death, "in the twelfth year of the reign of Gallienus", VII.28.3, 41896-41906, is not on the card).
- Both files, `timeline[3].when`. Old: "About 247 to the 260s". New: "Under Bishops Heraclas and Dionysius".
- Rests on: VI.26 (36334-36338, "Heraclas succeeded him"); VI.35 (37078-37080).

**5. P5 `when`. Bar 4, 7.** No old source dates the siege. "The later third century" follows Eusebius's order of telling and puts the siege after Dionysius (P4). The NPNF editor dates it to 260, which falls in Dionysius's time, or to a later siege (42700-42705, note). Either way, the label gives a placement that only a modern count supports. Eusebius's own frame holds: Book VII tells "the successions from the birth of our Saviour to the destruction of the places of worship" (VII.32.32, 43268-43274).
- Both files, `timeline[4].when`. Old: "The later third century". New: "Before the Great Persecution".

**6. P6 `when`. Bar 4, 3.** "311" is the census card's year for Peter's death, which `Card_Edits_river-africa.md` gives as "Bell's date". That is a modern work, and the card states the year bare. Eusebius gives "in the ninth year of the persecution" (43266-43267).
- Both files, `timeline[5].when`. Old: "The Great Persecution, to 311". New: "The Great Persecution, to its ninth year".

**7. Line 5.1 text. Bar 1.** "gets the besieged out" says all; Eusebius says "almost all" (VII.32.11, 42753-42754).
- Both files, `timeline[4].lines[0].text`. Old: "In the siege of the Pyrucheium quarter of Alexandria, Anatolius gets the besieged out, those of the church first. Later he becomes a pastor at Laodicea in Syria." New: "In the siege of the Pyrucheium quarter of Alexandria, Anatolius gets almost all the besieged out, those of the church first. Later he becomes a pastor at Laodicea in Syria."

**8. `uncertain` item 1. Bar 1, 3.** "Its founding is obscure" stands on no old line. It is the editor's word (28540-28541, note, of the school: "is involved in obscurity"; 28489, note, of Pantaenus: "his life is involved in obscurity"). The held uncertainty is narrower: Mark's founding is report (11849-11853), and for the bishops before Commodus Eusebius gives only names and terms (III.14, 16611-16617; III.21, 16976-16979; IV.1, 20879-20880; IV.4, 21132-21142; IV.5, 21282-21289; IV.11, 22346-22361; IV.19, 24390-24393; V.9, 28467-28479).
- Census `riverCards` `uncertain[0]` and layout `uncertain[0]`. Old: "How it began. Its founding is obscure. Eusebius gives Mark's founding as something people say, and names Annianus as Mark's successor in the eighth year of Nero." New: "How it began. Eusebius gives Mark's founding of the church as something people say. He writes that Annianus succeeded Mark in the eighth year of Nero. Until the reign of Commodus, he gives the bishops after Annianus only by name and years in office."

**9. `uncertain` item 2. Bar 1, 2.** The item asks "Whether there was one school", but it then gives only Eusebius's side, so no uncertainty is stated. A visitor takes the school as settled. "in each generation" is more than the lines give: Eusebius names who had charge in turn (Pantaenus, V.10.1; Clement, VI.6; Origen, VI.3.3; Heraclas, VI.26; Dionysius, VI.29.4), not one per generation. The uncertainty the held lines do give is how the school began. Eusebius gives no founder and no year, only "in ancient times" (28560-28561). For its early teachers he writes from report: "as we have been informed" and "it is reported" (28571-28575). The tradition card's version of this item rests on a modern debate (Flag 10), so the river card does not carry it.
- Census `riverCards` `uncertain[1]` and layout `uncertain[1]`. Old: "Whether there was one school. Eusebius, who says a school of sacred learning had stood there from ancient times and continued to his own day, calls the instruction a school and names the teacher in charge of it in each generation." New: "How the school began. Eusebius says a school of sacred learning had stood in Alexandria from ancient times and lasted to his own day. He names no founder and gives no year. For its early teachers, he writes from what he was told."

`uncertain` item 3 ("Where the river begins on the map ...") holds.

**10. Legacy and today. Bar 27; card standard (no process note; each text stands alone).** "An episode of the church of Alexandria" is the census `group` word ("episode"), and on a river card it names no subject a visitor can place. "built from this entry" is a process note. What the census `livingEvidence` of `alexandria-catechetical` lets a visitor-facing line say has three parts. The church of Alexandria lives on (basis: "which lives on today"). The built Tradition names the Coptic Orthodox Church as its main living heir (basis; the world's own record, `Build/worlds/alx/Doc_01_World_Identification_Boundaries_Orientation.md` line 194, "Primary living heir: the Coptic Orthodox Church", Widely Accepted). The river's line on the tree runs on to the present through its carrier, `the-coptic-monastic-and-sunday-school-revival`, a lane 4 entry in era 10 whose census name is "The Coptic Monastic & Sunday-School Revival". Alexandria is one of the built Traditions, so "Church in Conversation Tradition" may stand. No "world".
- Census `riverCards` `legacy`. Old: `["An episode of the church of Alexandria, which lives on today. The Church in Conversation Tradition built from this entry names the Coptic Orthodox Church as its main living heir."]`. New: `["The church of Alexandria lives on today.", "The Church in Conversation Tradition for Alexandria names the Coptic Orthodox Church as its main living heir.", "On the tree, its line runs on to today through the Coptic Monastic & Sunday-School Revival."]`
- Layout `legacyAndToday.text`. Old: "An episode of the church of Alexandria, which lives on today. The Church in Conversation Tradition built from this entry names the Coptic Orthodox Church as its main living heir." New: "The church of Alexandria lives on today. The Church in Conversation Tradition for Alexandria names the Coptic Orthodox Church as its main living heir. On the tree, its line runs on to today through the Coptic Monastic & Sunday-School Revival."

**11. `datesNote`. Craft (card standard, Accessibility; not blocking).** "a placing year only" is in-house wording. "The era's end in 312 is the map's" is unclear read once. "Eusebius lists bishops of Alexandria from Annianus, Mark's successor, in the eighth year of Nero" can be read as saying the list was made in that year. The claims hold (II.16.1; II.24.1).
- Both files, `datesNote`. Old: "The map places the river's first tradition from 150, a placing year only. Eusebius lists bishops of Alexandria from Annianus, Mark's successor, in the eighth year of Nero, and gives Mark's founding as report. The era's end in 312 is the map's." New: "The map sets the river's first tradition at 150 only to place it there. No old source gives that year. Eusebius lists the bishops of Alexandria from Annianus, who followed Mark in the eighth year of Nero. He gives Mark's founding of the church as report. The map ends this era in 312."

**12. Layout `directLine.parent.basisInWords`. Bar 1, 3** (layout only; the stored card does not carry it). "its founding is obscure": see finding 8.
- Layout `directLine.parent.basisInWords`. Old: "declared: the tree sets it as growing from the first churches; its founding is obscure". New: "declared: the tree sets it as growing from the first churches".

**13. Layout `howItBegan.reason`. Bar 1, 3** (layout only; the page builds this section from the origin record). It copies the origin record word for word, so it takes the origin-record change below.
- Layout `howItBegan.reason` and `howItBegan.sources`: the same old and new text as the origin record, below.

**Checked and holding.** `shortDescription` holds and meets the rulings (R1 as applied): Alexandria in Egypt (VI.41.1, 37805-37806); "school of Christian teachers" (V.10.1, 28537-28539); Clement and Origen (VI.6, 33012-33080); bishops through persecution (VI.41.1) and plague (VII.22), and Peter's death in the persecution (IX.6.2; VII.32.31). `dates` ("From the first bishops Eusebius names to 312") holds: II.24.1 and III.14, 16611-16617 ("Annianus, the first bishop of the parish of Alexandria"); 312 is the era's end, as the spec allows.

Readability (`python -m engine.m1.profile_readability`, on every new text above together): grade 6.8, names out 4.3, reading ease (names out) 86.0, 12.4 words a sentence, longest 23. This passes. Under grade 8 is a warning only.

---

## 3. The origin-record change (lane 4)

**What the held sources let one say about when the church of Alexandria first appears in the record:**
- Mark's founding is given only as report: "they say" (II.16.1, E 11849-11853).
- In his own voice, Eusebius dates Annianus's succession to Mark to "the eighth year of [Nero's] reign" (II.24.1, E 13780-13795).
- He names each bishop after Annianus (Abilius, Cerdon, Primus, Justus, Eumenes, Marcus, Celadion, Agrippinus). Until Commodus he gives only their names and terms (E 16611-16617, 16976-16979, 20879-20880, 21132-21142, 21282-21289, 22346-22361, 24390-24393).
- Julian becomes bishop "in his first year" of Commodus (V.9, E 28467-28479). "About that time" Pantaenus had charge of the school of the faithful, which Eusebius says was "established there in ancient times" (V.10.1, E 28488-28576).
- The first witness held from the time itself is Justin. Writing to Antoninus Pius (J 13958-13962), he tells of "one of our number" who "a short time ago presented to Felix the governor in Alexandria a petition" (First Apology 29, J 15042-15048).
- Eusebius also says Basilides, "an Alexandrian", "established schools of godless heresy ... in Alexandria" under Hadrian (IV.7.3, E 21493-21523). This is an opponent's charge.

So "first seen clearly late in the second century" is no held line. It restates the NPNF editor's view (E 28490-28492, 28544), and the held lines show the church in the record before then. The new text keeps to Eusebius, the record's one source, and leaves out the Justin and Basilides lines for brevity. Each can be added on Mark's word.

**File:** `cft-website/index.html`, `RIVER_ORIGINS`, record `"lane": 4` (line 150396), field `reason`. The same change goes to `river-africa.layout.json` `howItBegan.reason` (finding 13).

**Old:** "The church at Alexandria grew from the first churches; it is first seen clearly late in the second century. Its founding is obscure. The tradition that Mark founded it is reported by Eusebius as something people say."

**New:** "The church at Alexandria grew from the first churches. They say, Eusebius writes, that Mark was the first sent to Egypt and first set up churches in Alexandria. Eusebius writes that Annianus succeeded Mark in charge of the church there in the eighth year of Nero. He names the bishops after Annianus, but until the reign of Commodus he gives only their names and how long each held office. In the first year of Commodus, Julian became bishop. About that time, Eusebius writes, Pantaenus had charge of the school of the faithful in Alexandria."

| Clause | Held by |
|---|---|
| grew from the first churches | The record's `basis` "declared" (Widely Accepted), kept as it stands. Eusebius in his own voice has Annianus succeed "Mark the evangelist" (E 13794-13795). |
| They say ... first sent to Egypt and first set up churches in Alexandria | II.16.1, E 11849-11853: "they say that this Mark was the first that was sent to Egypt, ... and first established churches in Alexandria" |
| Annianus succeeded Mark in charge of the church there in the eighth year of Nero | II.24.1, E 13780-13795: "When Nero was in the eighth year of his reign, Annianus succeeded Mark the evangelist in the administration of the parish of Alexandria" |
| names the bishops after Annianus ... only their names and how long each held office | III.14, E 16611-16617 ("died after holding office twenty-two years, and was succeeded by Abilius"); III.21, 16976-16979; IV.1, 20879-20880; IV.4, 21132-21142; IV.5, 21282-21289; IV.11, 22346-22361; IV.19, 24390-24393 |
| In the first year of Commodus, Julian became bishop | V.9, E 28467-28479: "In his first year Julian became bishop of the Alexandrian churches" |
| About that time ... Pantaenus had charge of the school of the faithful in Alexandria | V.10.1, E 28488, 28537-28539: "About that time, Pantænus, a man highly distinguished for his learning, had charge of the school of the faithful in Alexandria" |

No modern view, and no year that only modern reckoning gives: every date is a regnal year as Eusebius gives it.

**Field `sources`:** the new reason needs its lines in the record. After the existing II.16 object, add these objects, quotes verbatim from E with the notes removed:

```
{"kind": "primary", "work": "Eusebius, Church History 2.24 (NPNF 2.1)", "file": "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml", "lines": "13780-13795", "locus": "Historia ecclesiastica 2.24.1", "quote": "When Nero was in the eighth year of his reign, Annianus succeeded Mark the evangelist in the administration of the parish of Alexandria.", "license": "public-domain"},
{"kind": "primary", "work": "Eusebius, Church History 3.14, 3.21, 4.1, 4.4, 4.5, 4.11, 4.19 (NPNF 2.1)", "file": "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml", "lines": "16611-16617, 16976-16979, 20879-20880, 21132-21142, 21282-21289, 22346-22361, 24390-24393", "locus": "Historia ecclesiastica 3.14; 3.21.1; 4.1; 4.4; 4.5.5; 4.11.6; 4.19", "quote": "In the fourth year of Domitian, Annianus, the first bishop of the parish of Alexandria, died after holding office twenty-two years, and was succeeded by Abilius", "license": "public-domain"},
{"kind": "primary", "work": "Eusebius, Church History 5.9 (NPNF 2.1)", "file": "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml", "lines": "28467-28479", "locus": "Historia ecclesiastica 5.9.1", "quote": "In his first year Julian became bishop of the Alexandrian churches, after Agrippinus had held the office for twelve years.", "license": "public-domain"},
{"kind": "primary", "work": "Eusebius, Church History 5.10 (NPNF 2.1)", "file": "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml", "lines": "28488-28539", "locus": "Historia ecclesiastica 5.10.1", "quote": "About that time, Pantænus, a man highly distinguished for his learning, had charge of the school of the faithful in Alexandria.", "license": "public-domain"}
```

---

## Flags for Mark

Not fixed here. Each one quotes the words, says where they are, and gives the held line.

**(a) Unnamed figures that the held source names**

1. **Card line 4.3, "the emperor's decree"** (both files, `timeline[3].lines[2].text`). Eusebius names him: "the sufferings of the martyrs in Alexandria under Decius" (VI.41.1, E 37805-37806). R4 rightly took "under Decius" out of the `when`, because the persecution began a year before the decree. The decree itself is still Decius's in the source.
2. **Card line 6.3, "many bishops of Egypt die with him"** (`timeline[5].lines[2]`). IX.6.2 (E 47998-47999) names none. VIII.13.7 (E 44798-44834), already cited on this line, names "the presbyters with him Faustus, Dius and Ammonius" and "Phileas, Hesychius, Pachymius and Theodorus, bishops of Egyptian churches". Caution: VIII.13.7 lists those who died over the whole persecution. Putting its names on IX.6.2's "with him" would move them (bar 7).
3. **Card line 5.1**: the rescue was done with Eusebius, the deacon of Alexandria, who received the besieged in the Roman camp "like a father and physician" (VII.32.8-11, E 42705-42760). The card leaves him out and names no stand-in, so this is noted only.

**(b) Inferences no held line supports**

4. **RIVER_ORIGINS lane 4 `reason`, "it is first seen clearly late in the second century"** (`cft-website/index.html` 150396; copied in the layout `howItBegan.reason`). Held lines contradict it: II.24.1 (E 13780-13795) and the bishop list; Justin, First Apology 29 (J 15042-15048); IV.7.3 (E 21493-21523). The change is given in section 3.
5. **"Its founding is obscure"**, in four places: RIVER_ORIGINS lane 4 `reason`; census `riverCards` `uncertain[0]`; layout `uncertain[0]`; layout `directLine.parent.basisInWords`. No old line says it. It is the NPNF editor's wording (E 28489, 28540-28541). Fixes are in findings 8 and 12 and section 3.
6. **Census `alexandria-catechetical` `uncertain[0]`**: "Clement's and Origen's own surviving words describe teachers and pupils, never a head's office." This "never" is a claim about the whole of both men's works, and no line is cited for it. The river card does not carry it (finding 9).
7. **Census `alexandria-catechetical` `livingEvidence.basis`**: "names the Coptic Orthodox Church as its main living heir". This matches the world's record (Doc_01 line 194; World Profile line 69). But the same world's `Alexandria_Facilitation_Brief_v1_0.md` line 61 adds "Eastern Orthodoxy and the Catholic tradition as secondary inheritors", and Doc_01 line 62 names the Chalcedonian ("Melkite") stream of Alexandrian Christianity. Mark may want the card to name only the main heir (as finding 10 does) or the others too.
8. **Census carrier `the-coptic-monastic-and-sunday-school-revival`**: `dates` "1940s-c. 2010", but its `why` says the Sunday-school movement ran "from the 1890s". This entry is not the river card's text. It is the carrier that finding 10 names.

**(c) Modern views, dates or identifications stated as fact**

9. **Pamphilus on lane 4** (census `pamphilus-of-caesarea`, `laneOrder` 4; card lines 5.2 and 6.2). Every held old line places him at Caesarea: VII.32.25 (E 43009-43010); VIII.13.6 (E 44790-44792); Martyrs of Palestine 11 (E 47068-47080, "the only one honored with the position of presbyter at Cæsarea"). His tie to Alexandria rests on the NPNF editor's note (E 43010-43016: "He pursued his studies in Alexandria (according to Photius, under Pierius, more probably under Achillas ...)"). Eusebius himself names Alexandria's own figures of that time: Maximus and Theonas, bishops; Achillas, "placed over the school of the sacred faith"; and Pierius (VII.32.30, E 43150-43213). None of them is on the card.
10. **Census `alexandria-catechetical` `uncertain[0]`, "Whether there was one school"**. The question is a modern debate. The world's own record frames it so: World Profile line 21, "Contested — van den Broek 1995, van den Hoek 1997 vs. Scholten 1995". Held lines show only that Eusebius calls it a school and writes of its early days from report (E 28560-28576).
11. **Census `peter-of-alexandria`, "died 311"**, which `Card_Edits_river-africa.md` gives as "Bell's date". The river card took it into P6's `when` (finding 6). Eusebius: "in the ninth year of the persecution" (E 43266-43267).
12. **Census `alexandria-catechetical` `why`**: "a method that shaped how much of the church has read the Bible ever since". Also its `legacy`: "became one of Christianity's most influential approaches, shaping how the East and West alike read Scripture for centuries", and "Whether the tradition also fed Egypt's monks is still argued". These are judgments and a modern debate, with no held line. The river card does not draw on them; they are noted because they sit on the lane's one tradition.
13. **Census `alexandria-catechetical` `dates` "c. 180 to 4th c."** against its `start` 150. The river card's datesNote and `uncertain[2]` use 150. Applied.md left A4 (this `dates`) unplaced. The end "4th c." comes from no old line on the card.
14. **Census person dates the river card lists** (layout `peopleAndStories.people`): Dionysius "bishop from c. 247; died c. 264-265"; Peter "bishop from c. 300; died 311". These are counted years shown with no old reckoning beside them. Eusebius gives Philip's third year (E 37066-37081) and "the twelfth year of the reign of Gallienus" (VII.28.3, E 41896-41906). For Peter he gives twelve years in office ending in the persecution's ninth year (E 43214-43267).

Nothing in a live file was edited. Nothing was committed.
