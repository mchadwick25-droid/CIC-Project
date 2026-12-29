# witt full-read fix pass: independent review, round 1, part 18 (demonstration records)

Reviewer: independent Opus review, round 1

VERDICT: PASS WITH NON-BLOCKING (blocking 0, non-blocking 8, dates to restore 0, rulings 4)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Ten changed records; the unchanged list is empty.

## Records

| Record | Sentences changed | Result |
|---|---|---|
| witt.demo.bread-and-cup | 1 | Pass |
| witt.demo.faith-alone | 1 | Pass |
| witt.demo.record-thinnest | 7 | Pass with non-blocking (F1, F4, F7) |
| witt.demo.scripture-alone | 2 | Pass |
| witt.demo.someone-like-me | 4 | Pass with non-blocking (F5) |
| witt.demo.the-way-in | 2 | Pass with non-blocking (F2, F3) |
| witt.demo.true-priests-by-no-ordination | 3 | Pass with non-blocking (F8) |
| witt.demo.what-he-wrote-in-1525 | 4 | Pass |
| witt.demo.who-held-authority | 2 | Pass with non-blocking (F6) |
| witt.demo.women-own-words | 5 | Pass with non-blocking (F4) |

Every changed sentence was checked against the passage the notes give. All quoted spans of three or more words match the vendored text exactly. Checked and found right, among others:
- bread-and-cup, "How it takes place, we were willing not to know." `luther_works-v2-selected_jacobs-spaeth1916.txt` 7159-7162: "cling simply to the word of Christ, willing to remain in ignorance of what here takes place".
- faith-alone, "laid before the emperor". `melanchthon_augsburg-confession_anon-pg275.txt` 78-80: "in obedience to Your Imperial Majesty's wishes, we offer ... the Confession". (The old "signed" had some support too, line 66, "we, the undersigned Elector and Princes". But signing in the emperor's presence did not, so the change is sound.)
- scripture-alone. `luther_works-v1-selected_jacobs-spaeth1915.txt` 264-265 ("'Fathers,' 'Councils,' and 'Doctors'"), 283-288 ("all other writings should point to the Scriptures, as John pointed to Christ"; "Neither Fathers nor Councils nor we ourselves will do so well"). "Teachers" for "Doctors" and "his own included" are fair.
- what-he-wrote-in-1525. All four quotes now match `luther_works-v4-selected_various1931.txt` 10673 ("oppress the people so unbearably"), 10815-10816 ("you make yourselves your own judges"), 11957-11958 ("let everyone who can, smite, slay, and stab, secretly or openly") and 13455-13456 ("we ought to slay the rebels without any mercy"). The last also appears in `witt.quote.neither-court-nor-mercy` `text`.
- who-held-authority, "Our priests had married wives, to avoid open scandal". `melanchthon_augsburg-confession_anon-pg275.txt` 712-713: "our priests were desirous to avoid these open scandals, they married wives".
- someone-like-me, "Even what was needful, like faith in Christ, love never pressed by force." `luther_works-v2-selected_jacobs-spaeth1916.txt` 14844-14846: "In the things which are 'musts' ... such as believing in Christ, love nevertheless never uses force". And "no one was to turn a free thing into a must" matches line 14795: "Now do not make a 'must' out of what is 'free'".
- record-thinnest, the Marburg letter. `luther_letters-of-martin-luther_currie1908.txt` 12747-12756: "we have agreed upon nearly all points"; "although we object to be brethren, we wish to live at peace and on good terms". The 1530 letter, lines 13716-13718: "The young people, too, are so well instructed in Scripture and Catechism".
- women-own-words and record-thinnest, the Eisleben matron. `luther_table-talk_bell1886.txt` 2831-2840: "At Eisleben, said Luther, I was well acquainted with a godly matron ... had nothing more to live upon ... 'Yea, why not? for all things are possible to God'". Katharina's question, lines 3143-3149.
- true-priests, the letters. `luther_letters-of-martin-luther_currie1908.txt` 9359-9361 ("Our Henry von Zutphen ... was hanged and burned"), 11169-11170 ("offered up his body as a sacrifice"), 14665-14666 ("Leonhardt Kaiser and others, whom they made away with"). The hymn, `luther_hymns_bacon-allen.txt` 1789-1798: "Their monkish garb from them they take, And gown of ordination"; "Thus by the power of grace they were True priests of God's own making".

Front matter in all ten: no confidence mark changed; `status` unchanged; body empty. Only what-he-wrote-in-1525 has a `use_note`, and it reads `status: provisional`. The other nine had no `use_note` at base and have none now. No record-talk words appear in the spoken turns.

The held claim, "a father was a priest in his own house" (who-held-authority), was rechecked. I searched all sixteen vendored files for priest, bishop, pastor, Pfarr, Bischof or Priester within 60 characters of house, household, home, father or Hausvater, either way round. No passage gives the title. The removal was warranted.

## Findings

All are non-blocking.

**F1. witt.demo.record-thinnest, exchange. The visitation testimony leaves out the founder's own report as a visitor.**
Words: "Those reports were made, but we will not guess at what they found. We have only our founder's own testimony, given more than once. He said the common people held the Gospel too lightly and that some pastors were negligent. He also wrote to his prince that the young were well taught..."
The notes say a search found that "only Luther's letters mention" the visitation. That is not right. `kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` holds No. 96, "Melanchthon's Instructions for the Visitors, 22 March 1528", with Luther's preface (lines 12050-12135). It also holds No. 97, the Small Catechism preface, at lines 12206-12212: "the wretched and lamentable state of affairs which I discovered lately when I acted as inspector ... the common people knowing nothing at all of Christian doctrine, especially in the villages! and unfortunately many pastors are wellnigh unskilled". Nothing in the record is false, since this is still the founder's testimony. But the fixer added the hopeful 1530 letter "for balance" and left out the one testimony that speaks directly of what he found as a visitor.
Fix: after "some pastors were negligent", add: "After he served as a visitor, he wrote that in the villages many people knew nothing of Christian teaching."

**F2. witt.demo.the-way-in, exchange. The limit "No visitation report is among what we hold." needs a narrower wording.**
Luther's preface in Kidd says he would print what the visitors did and set down in writing: `kidd_...1911.txt` 12127-12131, "decrevi omnia quae visitatores egerunt et Serenissimo Electori in scriptis exhibuerunt ... typis publicare". Kidd holds extracts of that work (No. 96). It is a set of instructions, not an account of any parish. So the sentence is true only of parish findings.
Fix: "No account of what the visitors found in any one parish is among what we hold."

**F3. witt.demo.the-way-in, exchange. "Later tellers" for the Table Talk compilers clashes with two other records in this set.**
Words: "Later tellers say our founder taught his own family at home by short sayings of the catechism". The heading is at `luther_table-talk_bell1886.txt` 2394-2395. The compilers worked inside the window: Aurifaber "in the years 1545 and 1546 ... was much with and about him" (lines 138-140), and Lauterbach noted "out of the holy mouth of Luther" (lines 134-135). record-thinnest calls the same people "others" who "wrote it down", and women-own-words calls them "those who sat with him". In this world, "later tellers" means writers after the sixteenth century.
Fix: "Those who gathered his table talk say our founder taught his own family at home by short sayings of the catechism, but they do not walk us through any one day."

**F4. witt.demo.women-own-words and witt.demo.record-thinnest, exchange. The Eisleben matron is placed "among us" without support.**
Words: in women-own-words, "If you want the women among us in their own words, this is what we have to give you: two short sayings". In record-thinnest, "The second place is the women among us ... He also told of a godly matron at Eisleben". The passage (`luther_table-talk_bell1886.txt` 2831-2833) says only "a godly matron, who, in the time of the last dearth". It does not place her in the evangelical fellowship or give a time. Calling her saying a woman's words in Luther's telling is fair. Counting her among "us" is a small stretch.
Fix (women-own-words): "If you want women's own words, this is what we have to give you: two short sayings, each remembered by someone else." Fix (record-thinnest): "The second place is women's own words."

**F5. witt.demo.someone-like-me, exchange. "At that gate" now has nothing to point to.**
Words: "What any one household or pastor actually made of a stranger at that gate, we do not know." The fixer removed "the school gate", which was the only gate. "At home" is fair (Large Catechism, `luther_large-catechism_bente-dau1921.txt` 240-242, the weekly examination).
Fix: "What any one household or pastor actually made of a stranger at the door, we do not know."

**F6. witt.demo.who-held-authority, sources. A locus still names the removed claim.**
The locus for `witt.term.we-are-all-priests` still reads "the father a priest in his house". It is not spoken, but it points to a claim this pass held as unsupported.
Fix: change the locus to "'through baptism all of us are consecrated to the priesthood'; the public office fenced - 'unless he be regularly called'".

**F7. witt.demo.record-thinnest, exchange. The Marburg letter is told only in its mildest part.**
The new words, "He would not call them brothers, yet he wished to live at peace with them.", are accurate. But the same letter goes on, `luther_letters-of-martin-luther_currie1908.txt` 12765: "I consider God has blinded them, that they cannot achieve anything good." The old sentence claimed nothing was told. The new one now tells how it felt from our side, so its hardest line belongs in it too.
Fix: add "He also wrote that God had blinded them."

**F8. witt.demo.true-priests-by-no-ordination, exchange. A vendored heading gives a different year.**
Words: "On the first of July, 1523, two young monks, John and Henry, were burned at Brussels." The hymn's own title, as the vendored file gives it, has "in the year MDXXII" (`luther_hymns_bacon-allen.txt` 1741-1742), and the editor's note at lines 147-150 reads "Which took place in the year 1522. [The real date of the event was July 1, 1523". So a vendored sixteenth-century heading contradicts the voiced year, and only the editor gives 1523. The editor is very likely right, and the fixer left the year as instructed. I list it because the brief counts a year that a vendored text contradicts as a finding.
Fix, if the lead wants one: keep 1523, and after the sentence add "The song's own heading gives the year before."

## Dates to restore

None. No AD year or span was removed or changed in these ten diffs. "Starting in 1527", "In 1529", "1525", "1543" and "On the first of July, 1523" all stand as they were at base.

## Rulings on the fixers' unsettled items

1. record-thinnest, dates ("starting in 1527", "In 1529", "1525", "1543"). This is a policy question for the lead, and the years stand. No vendored text contradicts any of them. The Marburg articles in Weimar 30/3 and the Currie letter headed "October 4, 1529" (line 12740) agree.
2. true-priests, date "first of July, 1523". This is a policy question for the lead. The ruling: a vendored heading contradicts it (see F8). Fair to keep with the added clause.
3. what-he-wrote-in-1525, "in 1525". This is a policy question. It is supported by the editor's dating, and nothing vendored contradicts it.
4. The other-record items (witt.force.reformed-rival-by-absence, witt.figure.katharina-von-bora, witt.story.household-and-kate-on-prayer, witt.figure.brussels-martyrs-john-and-henry, witt.term.martyr, witt.term.we-are-all-priests, witt.term.pastor). These are not spoken sentences in my set; they are listed below for the build thread.

## Second read of unchanged records

The unchanged list for this set is empty, so there was nothing to read.

## Consistency

- Marburg from our side: only record-thinnest tells it, from Luther's letter to his wife. bread-and-cup does not narrate it. No clash within the set.
- Martyr accounts: true-priests now names the Brussels two, Henry of Zutphen and Leonhard Kaiser. No other record in the set speaks of martyrs.
- Women's words: women-own-words and record-thinnest agree (two sayings, both in Luther's telling). See F4 for the matron.
- "A father is a priest in his own house": removed from who-held-authority. No other record in the set carries it.
- The visitation: record-thinnest and the-way-in agree with each other. Both need F1 and F2 for accuracy.
- Table Talk compilers: named three ways (F3).
- The Confutation's text: not touched in this set.

## For the build thread: same fault elsewhere

- witt.term.we-are-all-priests: "A father is a priest in his own home" (no vendored passage; see the who-held-authority notes).
- witt.term.pastor: "usually married" (frequency stretch, as in who-held-authority).
- witt.force.reformed-rival-by-absence: says no text tells the church's own experience of the Marburg break. Contradicted by `luther_letters-of-martin-luther_currie1908.txt` 12747-12765 and 13161-13170.
- witt.figure.katharina-von-bora and witt.story.household-and-kate-on-prayer: may say hers is the only trace of a woman's voice. Contradicted by `luther_table-talk_bell1886.txt` 2831-2840.
- witt.figure.brussels-martyrs-john-and-henry and witt.term.martyr: say the Brussels two are the only people shown to have died for the teaching. Contradicted by Currie 9359-9361, 11169-11170 and 14665-14666.
- Every record that says no visitation finding or report is held should be checked against Kidd No. 96 and No. 97 (`kidd_...1911.txt` 12050-12212).

## For the project lead

- Dates policy, unchanged: editor-only years stand until you rule. F8 is the one case in this set where a vendored sixteenth-century heading (1522) disagrees with the editor's year (1523).
- Should demonstration records carry a `use_note`? Nine of these ten have none, and had none before this pass.

## What was searched

- The sixteen vendored files named by witt source records: Philadelphia vols. I-IV and VI, Large and Small Catechism, Augsburg Confession, Apology, Table Talk (Bell), Currie letters, Bacon hymns, Bondage of the Will, Weimar 30/3, Corpus Reformatorum 27, Kidd.
- Women's words: "she said", "said she", "she answered", "she replied", "she asked", "she wrote", "my wife", "Kate", "Katherine", "Magdalen", "Lenchen", "matron", "Cruciger", "Elisabeth", "Argula". The only women's sayings found are Katharina's question and the Eisleben matron's saying. Magdalene's words are mentioned but not given (Currie 23983-23990).
- The father-priest claim: as described above.
- "visitat", "visitor", "deplorable": found Kidd No. 96 and No. 97, and Corpus Reformatorum 27 lines 1917 and 2015 (which name the "Articulos Visitatorios").
- "Sacramentarian" in Currie: lines 10737, 11214, 11254, 11274, 14590, 15933, 15940, 16115, 16130, 17437.
- Each passage cited in the ten notes was opened and read at the given lines.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
