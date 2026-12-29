# Witt full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

VERDICT: REVISE (2 blocking, 6 non-blocking; 1 date to restore)

Branch `claude/records-full-read-witt`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`, head `7cca0c00df0539b6450ec254e977fdf3efa2886a`. Set: seven changed records, no unchanged records.

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.dw.one-holy-church-forever | 7 | Pass with one non-blocking (finding 4) |
| witt.dw.scripture-judges-every-other-voice | 6 | Pass |
| witt.dw.the-household-we-can-describe | 8 | Pass with one non-blocking (finding 7) |
| witt.dw.the-poor-man-at-the-door | 8 | Pass with one non-blocking (finding 5) |
| witt.dw.true-priests-of-gods-own-making | 10 | Revise (finding 1 blocking; findings 6 and 8 non-blocking) |
| witt.dw.truly-god-and-truly-man | 4 | Pass with one non-blocking (finding 3) |
| witt.dw.what-we-have-never-settled | 9 | Revise (finding 2 blocking) |

Front matter, all seven: no confidence mark changed (diff shows no change to `citation_specificity`, `verification_state`, `evidentiary_weight` or `formation_confidence`); `use_note.status` is provisional in each; each body is empty; each `means` is one sentence; each `not_for` has four lines or fewer. No record-talk word, "modern", scholar's name or late year is in `text`, `positions` or `tensions` of any of the seven (searched for source, record, surviv, reach us, evidence, attested, documented, preserved, modern, scholar, editor).

## Findings

### 1. BLOCKING. witt.dw.true-priests-of-gods-own-making, `text` (also `use_note.years`, consistency)

Words now: "Two young monks, John and Henry, were burned at Brussels ... The song's own heading sets it in the year 1522. Our founder wrote a ballad about it within the year".

Old words (diff): "On the first of July, 1523, two young monks, John and Henry, were burned at Brussels".

Source: `cic/texts/luther_hymns_bacon-allen.txt`, lines 149-151: "A Song of the Two Christian Martyrs, burnt at Brussels by the Sophists of Louvain. Which took place in the year 1522." [The real date of the event was July 1, 1523". Lines 1744-1745: "in the year MDXXII [July 1, 1523]". Currie's letter to the Christians in Holland is headed "July 1523" (`cic/texts/luther_letters-of-martin-luther_currie1908.txt`, line 8299).

Why: The heading's 1522 is quoted rightly and is the song's own word. But the record now voices only 1522 and drops 1523 with no word that it is in doubt. A hearer will take 1522 as the year. Every other record in this world that tells the event voices 1 July 1523: witt.story.brussels-martyrs (`text` line 76, "On the first of July, 1523"; `telling` line 98), witt.demo.true-priests-by-no-ordination (line 51), witt.figure.brussels-martyrs-john-and-henry (line 50, "burned at Brussels in 1523"). The record's own `use_note.years` reads from 1523, and its `divergence_note` keeps "1 July 1523". So the same event is now told two ways in this world, and "within the year" is unclear. The day "first of July" rests only on editors and is contradicted by nothing; under the dates rule it stays (see Dates to restore).

Fix: "On the first of July, 1523, as later editors date it, two young monks, John and Henry, were burned at Brussels after theologians from Louvain pressed them to take back a teaching they had come to hold, and they refused. The song's own heading gives the year as 1522." Keep the rest.

### 2. BLOCKING. witt.dw.what-we-have-never-settled, `text` paragraph 2 and `positions[0]`

Words: "The first is the household program we prescribed: the catechism said morning, table, and night, with the father's weekly question. Our own voices say it bore fruit. Our Apology says pastors among us must teach and hear the youth, and that this brings the best fruits." `positions[0]`: "Our own voices say it bore fruit".

Source: `cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 6896-6900: "With the adversaries there is no catechization of the children whatever ... With us the pastors and ministers of the churches are compelled publicly [and privately] to instruct and hear the youth; and this ceremony produces the best fruits." The Currie letter (lines 13716-13719) speaks of "The young people" of the Elector's land being "well instructed in Scripture and Catechism".

Why: "it" is the household program (father, morning, table, night). The Apology's "best fruits" is said of pastors catechizing the young, not of households keeping the program. The 1530 letter speaks of the young people of a land, not of households. The rewrite adds a link the texts do not make. That is a Stretch added in this pass.

Fix, `text`: "Our own voices say the teaching of the young bore fruit. Our Apology says pastors among us must teach and hear the youth, and that this brings the best fruits." `positions[0]`: "Our own voices say the teaching of the young bore fruit, and our founder also complained that people held the Gospel too lightly."

### 3. NON-BLOCKING. witt.dw.truly-god-and-truly-man, `text` (over-removal)

Old words: "-- no saint and no priest of ours beside him." New: "-- no saint beside him." The notes call "no priest" an added stretch, citing only AC Art. XXI.

Source with a source record in this world (witt.source.melanchthon-apology-of-the-augsburg-confession): `cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 9064-9074: "instead of Christ makes for us other mediators and propitiators out of the priests and sacrificers ... if any one would thus infer that in the New Testament a priest is needed to make offering for sins, this must be conceded only of Christ ... this would be nothing more than to make other mediators in addition to Christ."

Why: The removed claim is supported. Not blocking, since "Christ alone is named our one Mediator" and `positions[2]` "no other stands beside him on our behalf" still carry the sense.

Fix: "-- no saint and no priest beside him." Add the Apology locus (lines 9064-9074) to `sources`.

### 4. NON-BLOCKING. witt.dw.one-holy-church-forever, `text`

Words: "When you say "Catholic," you likely mean the church seated at Rome. We were not Catholic in that sense." Then later: "Our confession at Augsburg said our teaching varies in nothing from Scripture or from the universal Church, nor even from the Church of Rome as its own writers show it."

Source: `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt`, lines 631-633: "there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers." Apology lines 4264-4268: "not ... an outward government of certain nations [... as the Pope of Rome will say]".

Why: Each sentence is supported. Heard together, "not Catholic in that sense" and "varies in nothing ... from the Church of Rome" can sound like they clash. Clearer: "We were not Catholic in that sense, under Rome's rule." Nothing is wrong as it stands.

### 5. NON-BLOCKING. witt.dw.the-poor-man-at-the-door, `text`

Words: "There was a great banquet at midday."

Source: `cic/texts/luther_letters-of-martin-luther_currie1908.txt`, lines 9757-9759: "my marriage will be on Wednesday, and the great banquet at mid-day." The letter is written before the feast.

Why: A plan is told as what happened. Small, since nothing says it did not happen. Fix: "There was to be a great banquet at midday."

The other added wedding sentences check out: Marriage Booklet, `cic/texts/luther_works-v6-selected_various1932.txt`, lines 11014-11017 ("Some lead the bride to the church twice, both evening and morning. Some only once. Some announce it formally and publish the banns from the pulpit two or three weeks in advance") and lines 11062-11064 ("was not invented or instituted by men, as was the estate of the monks and nuns"). "Our founder's letters" in the plural holds: lines 9790-9799 (the "home-coming" letter) also speak of it. The point on that file's source record is under For the project lead.

### 6. NON-BLOCKING. witt.dw.true-priests-of-gods-own-making, `text`

Words: "And it claims that Germans who once heard the Mass in Latin showed more devotion than those who now hear it in German."

Source: `cic/texts/corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt`, lines 9509-9513 (spelling normalized from the OCR): "experientia docet, maiorem fuisse apud Germanos Christi fidelium latinam linguam non intelligentium sub Missa devotionem quam sit hodie eorum, qui in Teutonico Missam audiunt".

Why: The Latin says the more devout were Germans "who did not understand the Latin tongue". That is the point of the claim, and the record drops it. Fix: "And it claims that Germans who did not understand the Latin Mass were once more devout than those who now hear it in German."

The other Confutation sentences are supported (spelling normalized from the OCR): lines 9371-9376, "contra totius Romanae ecclesiae consuetudinem ritus ecclesiasticos non Romana, sed Alemannica peragunt lingua"; lines 9502-9505, "iam cogeret eos totam Missam in Alemannico perficere, quod tamen ipsimet non faciunt".

### 7. NON-BLOCKING. witt.dw.the-household-we-can-describe, `text`

Words: "Later tellers who gathered his table talk say he taught the catechism to his own family at home."

Source: `cic/texts/luther_table-talk_bell1886.txt`, lines 2394-2395: "BRIEF SENTENCES OF THE CATECHISM, ACCORDING AS LUTHER USED TO TEACH AND INSTRUCT HIS FAMILY AT HOME."

Why: The claim rests on a section heading. Whether it is the 1566 compiler's or Bell's 1646 heading is not shown in the file. In this world "later tellers" means writers after the sixteenth century, and the compiler who "gathered his table talk" worked within it. The attribution is not wrong as it stands, but it is not exact. Fix: "Those who gathered his table talk headed one part with the words that he taught the catechism to his own family at home."

### 8. NON-BLOCKING. witt.dw.true-priests-of-gods-own-making, `positions[1]` against `text`

Words: `positions[1]`: "he later named others who died for the teaching, but this witness tells only this martyr story". `text` now names "Henry von Zutphen and Leonhardt Kaiser" (Currie lines 9359-9361; 11140-11173, both checked and supported).

Why: Still true, since the others are named and not told. But see the consistency note below. No change needed beyond it.

### Consistency notes (within the set and against the fixers' other changes)

- Martyr accounts: this record names Henry von Zutphen and Leonhardt Kaiser. witt.figure.brussels-martyrs-john-and-henry (line 50) says "In a later letter he told of another who died. Henry von Zutphen". The two do not contradict, but the world tells the count two ways. The build thread may want one wording.
- Brussels date: see finding 1.
- Household glimpses: witt.dw.the-household-we-can-describe and witt.dw.what-we-have-never-settled both cite the 1530 letter to the Elector and agree on its words. Finding 2 is where they part: one says "We have only a few glimpses", and the other says "Our own voices say it bore fruit".
- Marburg from our side: only witt.dw.one-holy-church-forever in the set tells it. It uses the letter to Katharina (Currie lines 12747-12768). "He would not call the other side brothers, but he wished to live at peace with them" matches "although we object to be brethren, we wish to live at peace and on good terms."
- Confutation text held: witt.dw.true-priests-of-gods-own-making treats the Latin Confutation as held (CR 27). Nothing in the set says otherwise.

## Dates to restore

1. witt.dw.true-priests-of-gods-own-making, `text`. Old words: "On the first of July, 1523, two young monks, John and Henry, were burned at Brussels". The fixer removed it as contradicted by the song's heading (1522). The day and month rest only on the editors and nothing contradicts them. The year conflicts with the heading but is the year every other record in the world voices. Restore it with the heading set beside it, as in finding 1, until the project lead rules.

No other AD year or span was removed or changed in the set. "our founder's lifetime" (one-holy-church-forever) was removed as a false limit, which it is: the Peace of Augsburg in Kidd is held. It is not a date.

## Rulings on the fixers' unsettled items

- witt.dw.scripture-judges-every-other-voice: the Table Talk saying voiced "as his table companions wrote it down". SUPPORTED. Bell, lines 443-448: "even as God made and created it, even so it was, even so it is, and even so doth it stand to this present day." The build thread's change to "so they still stand" keeps the meaning. The age-of-earth limit "None of our texts argues about the age of the earth" also holds. I searched all sixteen vendored files the world's source records name for "six thousand", "6000", "5000", "five thousand", "thousand years", "age of the world", "years old", "beginning of the world". The hits are about custom, the papacy, the Turk or idol worship (for example v3 line 16686, "more than four thousand years old", of idol worship). None argues the age of the earth.
- witt.dw.true-priests-of-gods-own-making: "within the year" next to the heading's 1522. As the text stands, it is unclear. Once 1523 is restored (finding 1), it is FAIR. Bacon, lines 694-700: "Their martyrdom took place July 1, 1523, and the "New Song" must have been inspired by the story as it was first brought to Wittenberg, although it is not found in print until the Enchiridion ... later in the same year." This is an editor's dating, so it stays under the dates rule.
- witt.dw.the-poor-man-at-the-door: `use_note.years` 1529 to 1529 while the text now cites the 1525 letters. Not a spoken field. Suggest from 1525. Non-blocking.
- Each record's "Dates: ... left as it is": policy, under For the project lead.
- witt.dw.the-poor-man-at-the-door: source record kind for vol. VI. Policy, under For the project lead.
- witt.dw.the-household-we-can-describe and witt.dw.one-holy-church-forever: thinness statements in records outside the set. Listed under same fault elsewhere.
- witt.dw.what-we-have-never-settled: witt.contested.household-catechism-reception's claim field. Outside the set. Listed under same fault elsewhere.

## Second read of unchanged records

The unchanged list for this set is empty. No second read was possible.

## For the project lead

- Dates rule: the AD years voiced in this set (1529 Marburg, 1530 letters, 1525, 1543, 1580, 1529 Marriage Booklet, 1522 heading, and 1523 once restored) rest on editors or standard chronology. They stand until you rule.
- The Brussels year: the song's own printed heading says 1522, and the editors say 1 July 1523. Should a record voice both years, or only the one the editors give?
- witt.source.philadelphia-edition-vols-iv has `kind: unvendored`, but its edition field says vol. VI is vendored as `luther_works-v6-selected_various1932.txt`. witt.dw.the-poor-man-at-the-door now cites the Marriage Booklet from that file. Should the kind be corrected, or a source record made for the Marriage Booklet (1529)?

## For the build thread: same fault elsewhere

- witt.force.reformed-rival-by-absence and witt.core.witt: per the one-holy-church-forever notes, both say the felt experience of Marburg from our side is not held. The letter to Katharina (Currie lines 12747-12768) and the later letters (lines 13161-13168, 16130-16131) show a little of it.
- witt.core.witt, `.thinness`: "whether any household actually carried it out the way the catechism asks is not something our own record speaks to from inside" (quoted in the household record's sources). The 1530 letters (Currie 13716-13719, 14040-14042) and the Apology (6897-6900) speak to it a little.
- witt.contested.household-catechism-reception: per the never-settled notes, its claim may not cite the inside witness of the Apology and the 1530 letter. Not read by me.

## What was searched

- Each changed record: the full diff base to head, and the full working-tree record and its notes file.
- Each cited passage, at the notes' lines: Apology 4258-4274, 6890-6902, 9064-9082; Augsburg Confession 162-180, 270-290, 315-324, 625-640, 1540-1552; Currie 8140-8148, 8292-8320, 8586-8594, 9352-9363, 9740-9768, 9785-9805, 10732-10740, 11136-11175, 11860-11870, 12282-12296, 12740-12772, 13155-13170, 13700-13722, 14020-14045, 16110-16134; Table Talk 228-242, 436-452, 2388-2398, 3115-3124; Large Catechism 76-84, 236-246, 326-336, 1688-1720, 1944-1962; Small Catechism 186-210; Philadelphia v1 255-292, 1060-1100, 1140-1152; v2 2376-2418, 13734-13746; v3 650-665, 12670-12700; v4 12774-12782; v6 10995-11072; Bondage of the Will 970-988, 14745-14762; Bacon hymns 140-156, 690-702, 1738-1810; Corpus Reformatorum 27 Confutatio 9355-9378, 9495-9516.
- The limit on the age of the earth: grep across all sixteen vendored files named by this world's source records (terms listed under Rulings).
- Priest as mediator (finding 3): grep of the Apology, the Augsburg Confession, Philadelphia v2 and the Large Catechism for "only/sole/one (high) priest", "priest ... mediator", "only mediator", "one mediator".
- The "kingdom" pairs: grep of v2, v3, v4 and the Large Catechism for "kingdom of the devil/Satan". No single writing in those files pairs the two kingdoms of rule with Christ against Satan, so "spoke of in separate writings" holds as far as searched.
- Wedding passages in Currie: grep for "wedding", "marriage feast", "my marriage".
- Brussels date across the world: grep of all witt records for 1522, 1523 and "July" near Brussels, martyr, ballad or song.
- The source records' file paths: every record under records/witt/source.
- Not checked: witt.contested.household-catechism-reception, witt.force.reformed-rival-by-absence and witt.core.witt in full (outside the set). Whether the Table Talk heading at Bell 2394 is the 1566 compiler's or Bell's (the file does not show it).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
