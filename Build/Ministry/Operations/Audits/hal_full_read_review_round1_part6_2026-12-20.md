# hal full-read fix pass: independent review, round 1, part 6

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: eight changed records (`hal_R6_changed.txt`). The unchanged list (`hal_R6_unchanged.txt`) is empty.

VERDICT: REVISE (2 blocking, 4 non-blocking; 1 date to restore)

| Record | Sentences changed | Result |
|---|---|---|
| hal.gravity.controversy-pressure | 4 (+ locus) | Pass |
| hal.gravity.epistolary-formation | 7 (+ 2 new sources) | REVISE: findings 1, 2 (blocking); 6 (non-blocking) |
| hal.gravity.hebraica-veritas | 6 (+ loci) | Pass |
| hal.gravity.marcella-authority | 6 (+ loci) | Pass; one date to restore |
| hal.gravity.patronage-authority | 9 (+ 1 new source) | Pass |
| hal.force.augustine-dispute | 4 (+ locus) | Pass; finding 3 (non-blocking) |
| hal.force.clerical-precarity | 11 (+ 2 new sources) | Pass |
| hal.force.jerome-arrival | 5 (+ loci) | Pass; findings 4, 5 (non-blocking) |

Front matter in all eight: no confidence mark changed (the diff touches no confidence line); `use_note.status` is `provisional` in the five gravity records (the three force records have no `use_note`); every body is empty; each `use_note.means` is one sentence; `not_for` has at most three lines; every `license:` line is `public-domain`, the only value any hal entry for these sources carries; no duplicate entry; every entry has `source_id` and `locus`. No record-talk word, "modern", scholar-hedge or year after 420 stands in a changed spoken field.

## Findings

### 1. hal.gravity.epistolary-formation, manifestations[2]. BLOCKING.
Words: "the commentaries from Bethlehem, written for Paula and her daughter. One of them was meant to help Marcella, far off in Rome, in her grief."
The rewrite makes every Bethlehem commentary one written for Paula and Eustochium. Jerome's own words in the registered commentary prefaces (vulgate-prefaces, div vii.iv) say otherwise. Preface to Amos, Book III, `cic/texts/npnf206_jerome-principal-works.xml` lines 48128-48140: "Nahum, Micah, Zephaniah, Haggai, I first addressed to Paula and Eustochium, her daughter, who are never weary; I next dedicated two books on Habakkuk to Chromatius, bishop of Aquileia; I then proceeded to explain, at your command, Pammachius ... I interpreted Malachi for Exsuperius, bishop of Toulouse". The second sentence is sound (Preface to Galatians, lines 47601-47611: "the saintly Marcella ... demands more than ever such solace as you can give, my dear Paula and Eustochium ... the healing virtue of Scripture").
Why: an added universal that a registered passage contradicts.
Fix: "the commentaries from Bethlehem. Many were written for Paula and her daughter. One of them was meant to help Marcella, far off in Rome, in her grief."

### 2. hal.gravity.epistolary-formation, manifestations[1]. BLOCKING.
Words: "the Marcella letters. In his Rome years Jerome wrote them to answer her questions on scripture."
The old line named a subset ("the Marcella question-and-answer series"). The new line takes in all the Marcella letters and says every one was a Rome-years answer to a scripture question. Jerome's own text in registered Marcella letters is not that. Ep. 38 (lines 7650 on) defends Blaesilla's way of life. Ep. 43 sec. 1 (lines 8477 on) sets his daily life against Origen's. The source record `hal.source.jerome-marcella-letters` itself lists Ep. 59 as "Bethlehem period". Many of the letters are answers to her questions: Ep. 42 sec. 1, lines 8399-8400, "The question you send is short and the answer is clear"; Ep. 127 sec. 7, lines 26164-26168, "she never came to see me that she did not ask me some question concerning them".
Why: an added universal that registered passages contradict.
Fix: "the Marcella letters. In his Rome years Jerome wrote many of them to answer her questions on scripture."

### 3. hal.force.augustine-dispute, description, last sentence. NON-BLOCKING.
Words: "Yet he still did not want that translation read aloud in church."
Passage: npnf101 Ep. 82 sec. 35, `cic/texts/npnf101_augustine-confessions-letters.xml` lines 35736-35742: "my only reason for objecting to the public reading of your translation from the Hebrew in our churches was, lest, bringing forward anything which was, as it were, new and opposed to the authority of the Septuagint version, we should trouble by serious cause of offence the flocks of Christ". Augustine gives the reason he objected ("was"). He does not restate the objection as standing, though he still prefers "gourd" for Latin versions (lines 35746-35751). The line is a fair reading, not wrong. It could be closer to his words.
Fix (optional): "Yet he said he had objected to reading it aloud in church, so as not to trouble the flock."

### 4. hal.force.jerome-arrival, description, fifth sentence. NON-BLOCKING.
Words: "This meeting began the bond between Jerome and the women of Marcella's circle."
Ep. 127 sec. 7 (lines 26157-26168) tells his meeting with Marcella and her questions. Sec. 5 (lines 26107-26109) makes Paula her friend and Eustochium trained in her cell. No passage says this meeting is how he came to Paula; Ep. 45 sec. 3 (lines 8636-8637) speaks of becoming "acquainted with the family of the saintly Paula" as its own step. The sentence is fair synthesis, but it leans toward an added link.
Fix (optional): "This meeting began his bond with Marcella, whose friends Paula and Eustochium were part of her circle."

### 5. hal.force.jerome-arrival, description, third sentence. NON-BLOCKING.
Words: "In Rome, Pope Damasus urged him to revise the old Latin Gospels against the Greek."
Jerome's text (lines 46631-46652) says "You urge me to revise the old Latin version" and "the command is given by you who are the supreme bishop", and ends "why not go back to the original Greek". The name Damasus in this preface stands in the editor's italic heading (lines 46626-46629, "Addressed to Pope Damasus, a.d. 383", with the endnote on his secretaryship). The source record `hal.source.vulgate-prefaces` registers this preface as the Gospels revision "dedicated to Damasus", and the record's unchanged manifestation already says "the Damasus commission", so the line stands. Jerome's own salutation "Jerome to the most holy Pope Damasus" (preface to Origen's homilies on the Song, line 46343) shows Damasus as pope while Jerome was in Rome.
Fix (optional): add to the vulgate-prefaces locus "; Preface to Origen's homilies on the Song (Jerome to the most holy Pope Damasus) (line 46343)".

### 6. hal.gravity.epistolary-formation, sources, new augustine-letters locus. NON-BLOCKING.
Locus words: "Ep. 71 secs. 1-2 (Augustine writes across the sea; ...) (lines 32450-32483)". Lines 32450-32485 have no sea. They have letters that "never reached you" and "the remote separation which prevents my mind from having access to yours" (lines 32482-32483). The range is right and begins at sec. 1 (line 32450). Only the paraphrase is loose; nothing spoken rests on "sea" from this entry (manifestations[3], unchanged, says "across the sea").
Fix: "(Augustine writes from far away; earlier letters that never reached Jerome; the distance that keeps them apart)".

No other faults found. Every new or changed locus range was printed and checked (list under "What was searched").

## Dates to restore

1. hal.gravity.marcella-authority, description. Old words: "... as the one to whom Roman clergy brought disputed questions of scripture after 385." The rewrite rightly replaced the sentence (no house, "sometimes priests"), and "after 385" went with it, replaced by "After Jerome left Rome". The fixer does not say the year was faulty, and no vendored text contradicts it. Under the dates rule it may come back: "After Jerome left Rome in 385, people there brought disputed questions of scripture to a woman, Marcella, to settle."

No other AD year or span was removed. "416", "393 to 403", "384", "December 384", "August 385", "384-385", "410" and "the exchange's quarter-century span" all stand as before. The change "two Rome years" to "Rome years" (epistolary-formation) is not a date to restore: Jerome's own Ep. 45 sec. 2 (line 8615) says "almost three years".

## Rulings on the fixers' unsettled items

- controversy-pressure, "(393 to 403)" and "416" kept: kept under the dates rule; no vendored text contradicts them. `hal.term.origenism` "the 390s" against "393 to 403" is a consistency item outside this set (build thread).
- epistolary-formation, Rome-period Marcella letters printed as headnotes only (Epp. 25, 26, 28, 29, 37, 44): agreed. A count of these letters rests on the editor. The two records outside the set that still count them are listed below.
- hebraica-veritas, entry "jerome-augustine-letters, Ep. 112 (the defense under contest)" pointing at a headnote-only letter: not a spoken sentence. The defense is npnf101 Ep. 75 (now named in the augustine-letters locus). For the build thread.
- hebraica-veritas, relation to `hal.quote.no-one-preferred-to-the-seventy` (City of God XVIII.43, c. 426): relations are left for the lead.
- marcella-authority, `name` "Independent female exegetical authority": fair limit of the fix; Ep. 127 sec. 7 (lines 26182-26184) has her answering "not as her own but as from me or some one else". For the lead (name field).
- marcella-authority, "after 385" removed: see Dates to restore.
- patronage-authority, "384-385" and use_note years: kept; fine.
- augustine-dispute, manifestations[2] "the exchange's quarter-century span": FAIR under the dates rule. It rests on the dating of the letters, not on an ancient passage; Ep. 71 sec. 2 (lines 32465-32480) shows letters lost over years, and nothing vendored contradicts the span.
- augustine-dispute, Ep. 112 entry (headnote only in npnf206): as for hebraica-veritas; build thread.
- clerical-precarity, "384", "December", "August 385": "August" is SUPPORTED as Jerome's own word (Apology against Rufinus III.22, npnf203 lines 55429-55433, "In the month of August ... I went on board ship at the port of Rome, choosing my own time"; the source record registers div vi.xii, and III.22 is vi.xii.iii.xxiii). "384", "December" and "385" are the editor's and standard dating, kept by rule. The Ep. 39 headnote's "Written at Rome in 389" (lines 7772-7773) is an editor's slip (Jerome writes Ep. 45 as he leaves Rome); it grounds nothing.
- clerical-precarity, world-file shape (c): the brief already rules it wrong. The record now tells August and "choosing his own time" as Jerome's account, and voices neither "Ostia" nor a port name beyond his own words. Correct.
- clerical-precarity, `name` "Clerical-reputational precarity": no registered passage names Roman clergy as his accusers in 385 (Sulpitius I.9's "the clerics hate him" is Bethlehem, about 404). For the lead (name field).
- clerical-precarity and jerome-arrival, Ep. 123 sec. 10 ("helping Damasus bishop of Rome with his ecclesiastical correspondence", lines 24188-24191): unregistered; possible widening for the lead. Neither record uses it. Correct.
- jerome-arrival, confidence B / verified-via-authority left as is: correct (no confidence edits by rule).

## Second read of unchanged records

The unchanged list for part 6 is empty. No record was second-read.

## Matters several records tell (this set)

1. Leaving Rome. Apology III.22 (npnf203 lines 55428-55434) bears out "August", "the port of Rome" and "choosing my own time". Ep. 45 sec. 6 (npnf206 lines 8695-8698) has "as I go on board" and "after Babylon, I may see Jerusalem once more". Ep. 45 sec. 3 (lines 8636-8640) has "all Rome resounded with my praises ... Damasus, of blessed memory, spoke no words but mine": praise and favor, no "protection", no "shelter", no "secretary". In this set clerical-precarity, patronage-authority and jerome-arrival all now tell it this way. Outside the set, see "same fault elsewhere".
2. Blaesilla. Ep. 39 sec. 6 (lines 8109-8118): "She weeps for her daughter, killed with fasting ... How long must we refrain from driving these detestable monks out of Rome?" The crowd's words. Clerical-precarity tells it as the crowd's charge, and does not say her death drove the departure. Correct.
3. The attack. Ep. 137 (lines 28468-28482): the women "have deplored to me the ravages, murders, fires"; Ep. 139 (lines 28596-28600): "As for our house, so far as fleshly wealth is concerned, it has been completely destroyed by the onslaughts of the heretics". Controversy-pressure says "heretics attacked us, and our house lost all its goods" and keeps "fire" in manifestations[2]. "House" is the ancient word; "monasteries" and "pillaged and partially burned" are the headnote's (lines 28391-28394) and are not voiced. Correct.
4. Marcella. Ep. 127 sec. 7 (lines 26157-26188) names no house; "sometimes priests"; "as from me or some one else". Marcella-authority now tells it so, with no house and no count.
6. Paula. Ep. 108 sec. 20 (lines 21697-21698): "a monastery for men, the charge of which she left to men". Patronage-authority says she "ruled the women's monasteries", which sec. 20 bears out (lines 21699-21760). The Hebrew teacher: Preface to Job (lines 47035-47036), "I paid a not inconsiderable sum for the services of a teacher". Hebraica-veritas and patronage-authority both drop "paid for by Paula". Consistent.
8. Oea. npnf101 Ep. 71 sec. 5 (lines 32540-32558): "such a tumult in the congregation". Hebraica-veritas and augustine-dispute both say "tumult". Who gave way: npnf101 Ep. 82 sec. 34 (lines 35700-35703) is Augustine speaking to Jerome: "you have now convinced me of the benefits to be secured by your proposal to translate the Scriptures from the original Hebrew". Augustine conceded that point; the fixer read the speaker right.
14. Hebrew. Daniel preface (lines 47198-47208): "in lily youth ... I entered on the vigorous study of this language" and "among Hebrews I was only a smatterer". Hebraica-veritas keeps the question of his skill "separate" with no scholars' contest. Consistent with OG-17 and OG-18.

## For the project lead

- Ep. 123 sec. 10 (unregistered), npnf206 lines 24188-24191, names Jerome's help with Damasus's correspondence. Possible widening if "secretary" is wanted (clerical-precarity, jerome-arrival notes).
- The name Damasus for the Gospels-revision commission stands in the editor's heading of that preface (lines 46626-46629), though the source record registers the preface as dedicated to Damasus (finding 5).
- Fields left by rule that now disagree with corrected fields: `hal.gravity.marcella-authority` name ("Independent"); `hal.force.clerical-precarity` name ("Clerical-reputational"); `hal.force.jerome-arrival` name ("scholarly credentials" is fine) and its relation scheme; `hal.gravity.hebraica-veritas` relation to a City of God quote of c. 426.

## For the build thread: same fault elsewhere

These records are outside part 6. Each tells a matter in this set the old way.
- `hal.dw.church-failure` (line 46): "He was driven out of Rome by slander, as he told it." Against Apology III.22, "choosing my own time".
- `hal.story.rome-crisis` `tellable_as` (line 40): "the crisis that drove the circle from Rome"; `use_note.means` (line 59): "The crisis that drove Jerome from Rome in 385".
- `hal.figure.damasus` (lines 33-34): "employed him as secretary and scriptural adviser from 382; his death removed the clerical protection".
- `hal.figure.jerome` floruit (line 38): "secretary and scriptural adviser to Damasus; the Aventine circle" (floruit is left for the lead).
- `hal.story.marcella-standing` (line 51): "more than a dozen of them were written to her"; `hal.contested.marcella-agency` (line 31): "a dozen-plus scriptural questions answered by Jerome".
- `hal.source.jerome-marcella-letters` body still says "a dozen-plus letters ... within roughly two Rome years" (source record; not voiced).

## What was searched

- Diffs `git diff 3a71d46a bbdb13a8` for all eight records; each record read whole; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/`.
- Every new or changed locus range printed: npnf206 8399-8400; 8605-8640; 8695-8698; 8109-8118; 21406-21411; 21691-21699 and 21696-21699; 26035-26041; 26084-26110; 26157-26168 and 26157-26188; 28468-28482; 28529-28533; 28596-28600; 46631-46652; 47034-47038; 47119-47125; 47203-47209; 47602-47611. npnf101 32450-32483; 32516-32561; 33905-33935; 33905-34003; 35700-35751. npnf203 55428-55434; 55456-55462. npnf211 2889-2900. Each range holds the cited words and begins inside its own letter, section or preface.
- Source record scope read for attack-letters-416, jerome-apology-rufinus, vulgate-prefaces, augustine-letters, jerome-marcella-letters, jerome-de-viris. All new entries (vulgate-prefaces and augustine-letters in epistolary-formation; vulgate-prefaces in patronage-authority; jerome-apology-rufinus and jerome-ep108 in clerical-precarity) sit inside registered divisions.
- Commentary-preface dedications: every div3 in npnf206 vii.iv (lines 47415-48210) and every line naming Paula, Eustochium, Pammachius or Eusebius there.
- Marcella letters: the opening of each registered letter (Epp. 23-29, 32, 34, 37-38, 40-44, 59) to test "wrote them to answer her questions".
- "Aventine" in npnf206, npnf203, npnf101, npnf211: only the editor's introduction (lines 1170, 7079) and unregistered Ep. 47 (line 9224).
- "Damasus" in npnf206 (salutations, Ep. 45) and npnf203.
- License values for every source cited in the set across all hal records (all `public-domain`).
- Record-talk, "modern", scholar-hedge and year words in the changed spoken fields of all eight records; and "dozen", "Aventine", "secretary", "protection", "shield", "drove", "driven" across all hal records.

Could not check: nothing in this set was out of reach. The unchanged list was empty, so no second read was possible.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
