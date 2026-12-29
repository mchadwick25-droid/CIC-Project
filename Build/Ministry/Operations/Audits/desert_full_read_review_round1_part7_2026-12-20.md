# Desert full-read fix pass: independent review, round 1, part 7

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE (3 blocking, 10 non-blocking; 0 dates to restore)

## Records reviewed

All five records in this set were changed. The unchanged list for this set is empty.

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| desert.gravity.authority-tension | 5 | REVISE: 1 blocking, 3 non-blocking |
| desert.gravity.diakrisis | 11 | PASS WITH NON-BLOCKING: 2 non-blocking |
| desert.gravity.economic-embeddedness | 4 | PASS WITH NON-BLOCKING: 1 non-blocking |
| desert.gravity.elder-authority | 7 | REVISE: 1 blocking, 1 non-blocking (shared) |
| desert.gravity.evagrian-systematization | 14 | REVISE: 1 blocking, 4 non-blocking |

Front matter in all five: no confidence field changed; `use_note.status` is `provisional`; body empty; `use_note.means` is one sentence; `not_for` has two or three lines; no quote record in the set. All new source entries (cassian-institutes, cassian-conferences, athanasius-vita-antonii, palladius-lausiac-history, apophthegmata-patrum) point to source records of `kind: vendored`. No unvendored-kind entry was added or removed.

## Findings

### 1. BLOCKING. desert.gravity.authority-tension, `manifestations[0]` and the apophthegmata `sources` locus
Words: "the sayings collections, which hand on most sayings under the name of the elder who spoke them (the Syriac collection we read gathers them by theme)"; locus: "most under an elder's name".
Passage: the only vendored collection is Budge's Syriac, `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt` (header lines 34-37: "arranged in fourteen THEMATIC chapters"). I counted every numbered saying in the file (1323). About 660 name an elder in the opening words or continue a named elder's sayings ("He also used to say"). About 660 are given to "an old man", "one of the fathers", "the brethren", or are question-and-answer items with no name, for example saying 326, "An old man said", and saying 360, "A brother asked an old man". The fixer's note says only 97 sayings go to "an old man"; that count is far too low.
Why: "most" is a quantity the vendored text does not bear out. In this collection named and unnamed sayings are about even.
Fix: "the sayings collections, which hand on many sayings under the name of the elder who spoke them, and many others under 'an old man'". In the locus: "many under an elder's name, many under 'an old man'".

### 2. BLOCKING. desert.gravity.elder-authority, `description`, `manifestations[0]` and the apophthegmata `sources` locus
Words: "In the sayings most words are handed on under the name of the elder who spoke them."; "the sayings collections' handing on of most sayings under a named elder"; locus "most sayings handed on under an elder's name".
Passage and why: as in finding 1. The record itself is right that this order is "only an arrangement"; the fault is the word "most".
Fix: "In the sayings many words are handed on under the name of the elder who spoke them. Many others are given only to an old man." In the manifestation and locus, change "most" to "many".

### 3. BLOCKING. desert.gravity.evagrian-systematization, `description` (over-removal)
Removed: "This system belongs to one author's writings and his learned circle at Kellia." (now "This worked system belongs to one author's writings."). The notes hold "his learned circle at Kellia" as having no passage in any file this world's source records name.
Passage: Palladius, Lausiac History, `cic/texts/palladius_lausiac-history_clarke1918.txt`. Line 423: "by we I mean myself and the blessed Evagrius and his companions"; John of Lycopolis says "I conjecture that you belong to the convent of Evagrius," and Palladius answers "I confessed that I belonged to Evagrius' society." Line 375: Heron, "a neighbour of mine," insults "the blessed Evagrius by saying: 'Those who obey your teaching are dupes'". Line 365: "the holy Ammonius and Evagrius and their companions". Line 459: Evagrius "lived fourteen years in the place they call Cellia". Socrates VI.7, `npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 17616-17619, on the Tall Monks (Ammonius among them): "distinguished both for the sanctity of their lives, and the extent of their erudition". The Palladius source record is already in this record's sources.
Why: a vendored text with a source record in this world supports a circle of companions who followed Evagrius's teaching. The cut also leaves paragraph 3's "the learned push at Kellia" with nothing in the record to stand on.
Fix: after "He lived fourteen years at Kellia." add: "Palladius tells of Evagrius and his companions there. He calls himself one of Evagrius's society, and he tells of those who obeyed Evagrius's teaching."

### 4. NON-BLOCKING. desert.gravity.authority-tension, `description`, paragraph 2
Words: "Sozomen says the dress and government of the Tabennesians differed from those of other monks."
Passage: Sozomen III.14, npnf202 lines 31683-31684: "The attire and government of this sect differed in some respects from those of other monks."
Why: dropping "in some respects" makes the difference sound total.
Fix: "Sozomen says the dress and government of the Tabennesians differed in some ways from those of other monks."

### 5. NON-BLOCKING. desert.gravity.authority-tension, `description`, paragraph 2 (unchanged sentence; the notes' support)
Words: "Each place handled succession, discipline and common life in its own way." The notes cite Cassian, Institutes II.3 (lines 17090-17095, "there is a variety of rules and regulations in use throughout other districts") as support.
Passage: the chapter title and opening say the reverse for Egypt: "Of the observance of one uniform rule throughout the whole of Egypt" and "throughout the whole of Egypt and the Thebaid ... a prescribed system of prayers is observed" (lines 17047-17062). The "variety" is in "other districts", that is, outside Egypt.
Why: the sentence still stands on Palladius VII.2 (line 225, Nitria, "each living in accordance with his own powers and wishes") and on Sozomen III.14. But the cited Cassian passage does not support it, and it tells against it for prayer.
Fix: none needed in the record. Drop the Cassian citation from the notes as support for this sentence.

### 6. NON-BLOCKING. desert.gravity.diakrisis, `description`
Words: "It is learned under elders. Antony says that those who fell had not been taught enough by their elders."
Passage: Cassian, Conference II.2, npnf211 lines 27166-27247 (Antony begins at line 27224). Abbot Moses recalls, from his boyhood in the Thebaid, what "the blessed Antony spoke and said": "as they were not sufficiently instructed by their elders they could not obtain judgment and discretion".
Why: the words are Antony's as Moses recalls them in Cassian's book. "Antony says" drops two steps of telling, while the record's own `not_for` warns against reading Conference II as a transcript.
Fix: "Moses recalls Antony teaching that those who fell had not been taught enough by their elders."

### 7. NON-BLOCKING. desert.gravity.diakrisis, `manifestations[2]`
Words: "its sustained treatments are Cassian's Conference II, ... and Antony's long address to the monks in Athanasius's Life on the discerning of spirits".
Passage: Cassian, Conference I.20-22, npnf211, chapter titles at lines 26859 and 27020: "About discerning the thoughts, with an illustration from a good money-changer" and "Of the fourfold method of discrimination". Conference II.1 (lines 27160-27161) says "our discourse of last night had entered" on discretion.
Why: the list reads as complete, and it leaves out the close of Conference I. The main point (taught mostly in single sayings; no systematic handbook) still holds.
Fix: "its longer treatments include Cassian's Conference II, with the close of Conference I, ... and Antony's long address".

### 8. NON-BLOCKING. desert.gravity.economic-embeddedness, `description` paragraph 3 and `manifestations[0]`
Words: "For Kellia and Scetis the sayings tell less. Still, they show brothers going out to reap the harvest, some for an agreed sum."; "the sayings' brothers going out to reap at harvest, at Scetis and in a field seen by the priest of the Cells, some for an agreed sum of money".
Passage: Budge Syriac, saying 416, line 902: "three brethren went to harvest, and the three of them undertook to reap the harvest [in certain fields] together for a certain sum of money". The saying names no place. Saying 18, line 88, the Scetis case cited, is a brother whom Abba Moses tells to "release thyself from going to the harvest". Stronger Scetis cases are in the same file: saying 614, line 1316, "When we were in Scete, with Abbâ Macarius, seven of us went up to reap with him"; saying 414, line 2214, the brethren "coming down from the harvest to Scete".
Why: "some for an agreed sum" is tied to Kellia and Scetis, but the passage that gives the sum names no place.
Fix (description): "Still, they show brothers of Scetis going up to reap the harvest. Other sayings tell of brothers reaping for an agreed sum." Fix (manifestation): "the sayings' brothers going up to reap at harvest, at Scetis and in a field seen by the priest of the Cells, and others reaping for an agreed sum of money". Add sayings 614 and 414 to the locus.

### 9. NON-BLOCKING. desert.gravity.evagrian-systematization, `description` paragraph 2
Words: "In Cassian it reaches the elders of Scetis, but as their own teaching." This follows a paragraph that names Abbot Serapion and Abbot Nesteros.
Passage: Serapion is in Conference V, one of the ten "Anchorites who dwelt in the desert of Scete" (npnf211 lines 25892-25893). Nesteros (Conference XIV) is not of Scetis: Cassian reaches him after Chaeremon, near Panephysis (Conference XI.2-3, lines 36805-36820; the editor's introduction, lines 15117-15121, places Conferences XIV-XV there).
Why: a hearer will take both named elders as elders of Scetis.
Fix: "In Cassian it reaches elders of the desert, Serapion of Scetis among them, but as their own teaching."

### 10. NON-BLOCKING. desert.gravity.evagrian-systematization, `sources` (Socrates locus)
Words: "VI.7, Theophilus against the Tall Monks and his letter condemning Origen's books (lines 17563-17690, 17836-17843)".
Passage: lines 17836-17843 ("he wrote to all the bishops of the various cities, and concealing his real motive, ostensibly condemned therein the books of Origen merely") stand in the chapter that opens at line 17785, "Dispute between Theophilus and Peter leading to an Attempt on the Part of the Former to depose John", which is VI.9, not VI.7.
Fix: "VI.7, Theophilus against the Tall Monks (lines 17563-17690); VI.9, his letter to the bishops condemning Origen's books (lines 17836-17843)".

### 11. NON-BLOCKING. desert.gravity.evagrian-systematization, consistency of the record with itself
Words: `confidence.divergence_note`: "What disqualifies this candidate from Primary is the Persistence test (no comparable systematization in Strand A or B)". The new `description`: "Yet in Cassian's telling its main lines were common ground. His Abbot Serapion says everybody agrees there are eight principal faults."
Passage: Cassian, Conference V.18, npnf211 lines 30915-30917: "Everybody is perfectly agreed that there are eight principal faults which affect a monk."
Why: the record's own unspoken reasoning now conflicts with its spoken description. The fixer rightly left the confidence field alone and flagged it. See "For the project lead".

### 12. NON-BLOCKING. Archivist wording in changed etic fields
Words: authority-tension `manifestations[0]` and elder-authority `manifestations[0]`: "the Syriac collection we read"; evagrian-systematization `description`: "We cannot show his worked system in the sayings or in the Pachomian rules."
Why: these speak of the build's reading and evidence, not of what the texts say. The records are etic, so this is not a gate failure. But the project lead's ruling of 2026-12-16 asks limits to say what is told, not what is held or can be shown.
Fix: "the Syriac collection gathers them by theme"; "The sayings and the Pachomian rules do not set out his worked system."

### 13. NON-BLOCKING. Consistency between authority-tension and elder-authority on the Ethiopic "teacher"
Words: authority-tension `manifestations[0]` lists "a brother's teacher" among "the Pachomian Rule's offices". elder-authority `description`: "In the cenobitic strand it [elder authority] was present, but set within the Rule. There a brother needed his teacher's leave."
Passage: Ethiopic rules Part II, `pachomius_rules-ethiopic_schodde1885.txt` lines 214-218: "eats without being sick or without permission of his teacher, let his penance be with bread and water for ten days".
Why: one line is read as the office pole in one record and as elder authority in the other. The two readings can live together, since a teacher set within the Rule may hold both. But as worded, a hearer meets the same figure on opposite sides of the tension.
Fix (elder-authority): "There a brother needed his teacher's leave, a teacher set over him by the Rule." Or keep as is and add "though the Rule set the teacher over him".

## Dates to restore

None. No AD year or span was removed or changed in any spoken or etic field. The years and spans that the removed bodies held (for example "the 399-400 Origenist controversy" and "the 553 pseudonymous-survival pattern" in evagrian-systematization) were in body text, which the pass had to empty. `use_note.years` and "written decades after the fact" (diakrisis) stand as before.

## Rulings on the fixers' unsettled items

- authority-tension, `use_note.years` {320, 430}: policy (dates rule). Left as it is. No ruling needed.
- authority-tension, housemaster and steward and the vendored Latin Regula ("prepositus domus"): policy, under "For the project lead". The manifestation's present wording is true: neither Palladius nor Sozomen gives those names.
- authority-tension, Rousseau entry of unvendored kind: policy (source record kind). Left as it is.
- diakrisis, "written decades after the fact": policy (dates rule). Left as it is.
- diakrisis, the removed body's claim that "mother of all virtues" was fabricated: the record's new sentence is SUPPORTED. Conference II.4, npnf211 line 27345: "For discretion is the mother of all virtues, as well as their guardian and regulator." The body's claim was wrong. `desert.term.diakrisis` already cites II.4 for those words in its locus, and I found no "fabricated" guard left in any desert record except `desert.force.melitian-rivalry`, which is on another matter.
- diakrisis, leaving the elder of saying 102 unnamed: FAIR. Saying 102, line 260, names him: "Abbâ Joseph asked Abbâ Poemen". The unnamed telling is true and loses nothing the point needs. Whether to name Poemen is policy (see below).
- economic-embeddedness, `not_for` line 3 guarding a removed manifestation: FAIR. It stays a true guard.
- economic-embeddedness, Goehring, Kellia and Nepheros entries of unvendored kind: policy. Left as they are.
- elder-authority, relation to `desert.figure.sarah`: out of scope (relations). No spoken sentence turns on it. The new manifestation's "Mother Sarah in the sayings" is SUPPORTED: Budge Syriac saying 268, line 604, and saying 525, line 2438 ("It is I who am a man, and ye who are women").
- evagrian-systematization, `classification: supporting` and the divergence note: policy. See finding 11 and "For the project lead".
- evagrian-systematization, "the learned push at Kellia" under "As we read it": FAIR, and stronger than the notes say. Palladius lines 365, 375 and 423 and Socrates VI.7 lines 17616-17619 (see finding 3) give it ground. Adding the Palladius sentence of finding 3 roots it in a passage.

## Second read of unchanged records

None. The unchanged list for this set (`desert_R7_unchanged.txt`) is empty, so no record was assigned for a second read.

## For the project lead

1. Abba Poemen and the standing prompt guard. The removed diakrisis body said no elder named Poemen has any basis in the vendored files. Budge's Syriac sayings name him about 158 times by exact spelling (for example saying 102, line 260). Other desert records already speak his name: `desert.term.penthos` `senses.evidential` ("Abba Poemen says weeping is the path..."), and the loci of `desert.term.diakrisis`, `desert.dw.writings` and `desert.demo.center-how-we-know`. The guard and the records now disagree. The guard needs a ruling.
2. The evagrian-systematization classification. Cassian's Conferences V (Serapion, Scetis) and XIV (Nesteros, near Panephysis) give an eight-fault scheme and a climb from practical to contemplative knowledge to desert elders. The divergence note's Persistence-test reason ("no comparable systematization in Strand A or B") no longer holds as written. Whether the record stays `supporting`, and whether to add that Cassian may be reading Evagrius back into the elders (no vendored text says so), is your call.
3. The Latin Regula Pachomii is vendored (`cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt`, "prepositus domus", for example lines 4534 and 4567), but no desert source record maps it. A source record for it would let the office names stand on a vendored text instead of the Rousseau entry.
4. Unvendored-source waiver in etic fields. The economic-embeddedness fixer held the Kellia excavation and Nepheros manifestations because no vendored file supports them, and asks whether the waiver for unvendored-kind citations covers claims in etic fields. The Kellia and Nepheros entries now back only the divergence note.

## For the build thread: same fault elsewhere

- The "most sayings under an elder's name" wording of findings 1 and 2 may stand in other desert records that describe the sayings collection. I did not search records outside this set.
- No fixer in this set named another record carrying the same fault, apart from the `desert.term.diakrisis` guard, which I checked and found already corrected.

## What was searched

- Diffs: `git diff d958f510 e9c840b9` (word diff) for each of the five records; each record read whole in the working tree; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- Budge Syriac sayings (`anan-isho_paradise-v2-sayings_budge1907.txt`): header lines 30-58; sayings 18, 58, 59, 86-89, 100-103, 233, 268, 301, 376, 414, 416, 422, 525, 614 by line; a script count of all 1323 numbered sayings, sorted into named, unnamed, continuation and question-and-answer; searches for "harvest", "reap", "eight", "Evagrius", "Poemen", "Mother", "Amma".
- Palladius, Lausiac History (`palladius_lausiac-history_clarke1918.txt`): lines 225-227, 243, 257, 365, 375, 399-405, 423, 459-461, 571; searches for "Evagrius", "Cellia", "Syncletica", "Theodora", "linen-manufacture", "wine is on sale". Also `palladius_paradise-v1-syriac_budge1907.txt` for "Mother" and "Amma".
- Ethiopic rules (`pachomius_rules-ethiopic_schodde1885.txt`): lines 170-176, 194-198, 212-220; search for "eight".
- Cassian (`npnf211_sulpitius-severus-vincent-lerins-cassian.xml`): Institutes Preface lines 16515-16527 and II.3 lines 17040-17100; Conferences Preface lines 25888-25896; Conference I chapter list (lines 25981-27140) and I.1; Conference II.1-4 (lines 27133-27350) and II.17 (lines 27935-27965); Conference V.2 and V.18 (lines 30123-30136, 30912-30918); Conference XI.2 (lines 36805-36820); Conference XIV.1-2 (lines 38631-38700); editor's introduction lines 15105-15125; search for "Panephysis" and "Latin".
- Athanasius, Life of Antony (`npnf204_athanasius-select-works-letters.xml`): lines 31641-31648, 31796-31801, 32180-32185, 32308-32313.
- Socrates and Sozomen (`npnf202_socrates-sozomen-ecclesiastical-histories.xml`): IV.23 lines 13538-13546; VI.7 lines 17563-17690; chapter starts from 17560 to 17845, to fix which chapter lines 17836-17843 fall in; Sozomen III.14 lines 31675-31690.
- Gennadius on Cassian (`npnf203`, lines 43243-43275): no word on the language Cassian wrote in, so the removal of "in Latin" (diakrisis) was warranted.
- Evagrius, Praktikos (`evagrius_praktikos_dysinger.txt`): lines 160-161, 170-171, 185-196.
- Source records in `records/desert/source/` for the `kind` of every entry added in this set.
- Desert records: searches for "fabricat", "Poemen", "mother of all virtues", "fixed syllabus", "Antony's path", "larger scale".

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
