# hal full-read fix pass: independent review, round 1, part 10

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: eight changed story records (list `hal_R10_changed.txt`). The unchanged list for this part is empty.

VERDICT: REVISE. 2 blocking findings, 6 non-blocking findings. Dates to restore: 0.

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` (npnf206) unless another file is named.
npnf203 = `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; npnf101 = `cic/texts/npnf101_augustine-confessions-letters.xml`.

## Changed records

| Record | Sentences changed (fields) | Result |
|---|---|---|
| hal.story.journey-to-bethlehem | 2 in text, 2 in telling, modern_contrast rewritten, locus | Pass with one non-blocking finding (4) |
| hal.story.marcella-death | text 1, telling 1, tellable_as, absent_detail 2, modern_contrast, means, not_for[2], locus | Pass |
| hal.story.marcella-standing | text 3, telling 2, modern_contrast, two loci | Revise (finding 2; non-blocking 6) |
| hal.story.oea-gourd | absent_detail, modern_contrast, locus | Pass; non-blocking finding 8 on an unchanged sentence |
| hal.story.paula-epitaph | modern_contrast | Pass |
| hal.story.rome-crisis | text 2, telling 2, absent_detail 2, modern_contrast, not_for, two loci | Revise (finding 1; non-blocking 3) |
| hal.story.rufinus-rupture | text 2, telling 1, modern_contrast, locus, one new sources entry | Pass with one non-blocking finding (5) |
| hal.story.translating-a-book | text 4, absent_detail, modern_contrast, not_for[2], two loci | Pass with one non-blocking finding (7) |

All eight: `use_note.status` is now provisional; body is empty; `use_note.means` is one sentence; `not_for` has at most four lines (rome-crisis has four); no confidence mark changed; no record-talk word from the brief's list remains in a changed spoken sentence. Every new or changed locus with line numbers was printed and checked; ranges begin in the right letter or chapter (one section label is wrong, finding 5).

## Findings

### 1. hal.story.rome-crisis, `tellable_as` and `use_note.means`. BLOCKING
Words: tellable_as "the crisis that drove the circle from Rome: Blaesilla's death, the crowd at her funeral, the loss of Damasus, and the voyage east"; means "The crisis that drove Jerome from Rome in 385, ...".
Passages: Jerome's Apology III.22, npnf203 lines 55428-55434 (div vi.xii, registered whole by `hal.source.jerome-apology-rufinus`): "In the month of August, when the etesian winds were blowing ... I went on board ship at the port of Rome, choosing my own time". Ep. 45 sec. 6, lines 8695-8698: "I write this in haste ... as I go on board ... Pray for me that, after Babylon, I may see Jerusalem once more". Ep. 45 tells the slander (secs. 2-3) but nowhere says that anyone made him leave, and it does not name Blaesilla.
Why: "drove" adds a causal link that no passage gives, and Jerome's own account says he left at a time he chose. The story's text now (rightly) tells only the order of events; these two fields still claim the cause. The fixer edited other parts of this record but left these lines.
Minimal fix: tellable_as "the crisis before the circle left Rome: Blaesilla's death, the crowd at her funeral, the loss of Damasus, and the voyage east". means "The crisis in Rome before Jerome left in 385, told only in his own letters, which carry every voice in the story." (Year kept under the dates rule.) Note: `tellable_as` is pinned to exist by `test_cross_world`; this changes its words, not its presence.

### 2. hal.story.marcella-standing, `absent_detail`. BLOCKING
Words: "The consultations, their frequency, the clergy's deference, her role against the heretics - all rest on Ep. 127 alone".
Passage: Ep. 127 sec. 7, lines 26180-26188: "when she answered questions she gave her own opinion not as her own but as from me or some one else ... she would not seem to inflict a wrong upon the male sex many of whom (including sometimes priests) questioned her concerning obscure and doubtful points."
Why: the passage has men, "sometimes priests", bringing her questions, and Marcella deferring to men. It has no clergy deferring to her. The record's own text and telling say it rightly ("priests sometimes among them"); this line says more (matter 4 in the brief).
Minimal fix: "The consultations, their frequency, the questions men brought her (sometimes priests), her role against the heretics - all rest on Ep. 127 alone".

### 3. hal.story.rome-crisis, `text` and `telling`. NON-BLOCKING (over-thinning)
Old words: "Within the year Jerome stood on a ship at Ostia". New: "Within the year Jerome stood on a ship".
Passage: Apology III.22, npnf203 lines 55429-55434: "I went on board ship at the port of Rome, choosing my own time". "Ostia" is only the Ep. 45 headnote (lines 8591-8592), so its removal was right. But the port itself is Jerome's own word in a registered work, and the fixer dropped it with the name.
Minimal fix (if the lead wants the detail back): "Within the year Jerome stood on a ship at the port of Rome". "August" may also be told as Jerome's own account (same lines); the year 385 is the editor's endnote (line 55430).

### 4. hal.story.journey-to-bethlehem, `modern_contrast`. NON-BLOCKING
Words: "At Nitria he only asks whether he need speak of the famous fathers. He does not list them as men who met her."
Passage: Ep. 108 sec. 14, lines 21393-21396: "Need I speak of the Macarii, Arsenius, Serapion, or other pillars of Christ! Was there any cell that she did not enter? Or any man at whose feet she did not throw herself?"
Why: true as far as it goes (only Isidore and the monks "came to meet her", lines 21386-21389), but "only asks" leaves out that the next sentences have her entering every cell. A hearer may take it that she did not meet them at all.
Minimal fix: "At Nitria he names the famous fathers in passing and says she entered every cell. He does not say they came out to meet her."

### 5. hal.story.rufinus-rupture, `sources[1].locus`. NON-BLOCKING
Words: "Book I sec. 2, their earlier misunderstanding and reconciliation, lines 51076-51079".
Passage: npnf203 line 51018 opens the chapter `n="1" shorttitle="Chapter 1"`; section 2 begins at line 51100 ("2. What"). Lines 51076-51079 ("after our previous misunderstanding and our reconciliation") are right; the section label is wrong.
Minimal fix: "Book I sec. 1".

### 6. hal.story.marcella-standing, `sources[1].locus`. NON-BLOCKING
Words: "the Rome-period series (seventeen letters titled To Marcella, Epp. 23-29, 32, 34, 37-38, 40-44, 59; ...)".
Passage: the source record's own `work` line: "Epistulae 23-29, 32, 34, 37-38, 40-44 (Rome period ...), 59 (Bethlehem period ...)". The count of seventeen is right (divisions titled "To Marcella." at lines 6971 to 14174).
Minimal fix: "the letters titled To Marcella (Epp. 23-29, 32, 34, 37-38, 40-44 from Rome; Ep. 59 from Bethlehem); Ep. 42 sec. 1, ...".

### 7. hal.story.translating-a-book, `text`. NON-BLOCKING (over-thinning)
Old: "There congregations would stumble on a changed word and write angry letters, and the answers would be written too." New: "Critics would find fault with a changed word, and the answers would be written too."
Passage: npnf101 Ep. 71 sec. 5, lines 32540-32558 (registered by `hal.source.augustine-letters`): "Thereupon arose such a tumult in the congregation ... From this case we also are led to think that you may be occasionally mistaken."
Why: the old plural and "angry letters" said too much, and the fixer was right to cut them. But a congregation's tumult over one word is a supported, telling detail of this world, and "critics" makes it thinner than the passage.
Minimal fix: "Once a congregation rose in tumult over a changed word, and a bishop wrote to ask about it. The answers would be written too."

### 8. hal.story.oea-gourd, `text` (unchanged sentence). NON-BLOCKING
Words: "Neither man conceded. The letters kept crossing for years, courteous and unyielding."
Passage: npnf101 Ep. 82 sec. 34, lines 35700-35704 (Augustine speaking): "As to your translation, you have now convinced me of the benefits to be secured by your proposal to translate the Scriptures from the original Hebrew"; sec. 35, lines 35743-35751: on the shrub in Jonah, "I would prefer to call it 'gourd' in all our Latin versions".
Why: on the word in Jonah neither gave way, as the passage shows. On the wider question Augustine did grant the value of the work from the Hebrew, while still asking that it not be read in church (sec. 35, lines 35733-35742). "Neither man conceded" with "unyielding" reads as the whole argument.
Minimal fix (text only): "Neither man gave way on the word." The telling's "Neither man gave way" follows the gourd exchange and is true of it; leave the recorded telling as it is.

## Dates to restore

None. No AD year or span was removed or changed in this set. Kept as they were: marcella-death "in 410" (means) and years 410; rome-crisis "That winter", "Within the year", "in 385", years 384-385; oea-gourd "for years", years 403-405; rufinus-rupture years 393-403; translating-a-book "for more than a decade", years 386-420; journey-to-bethlehem years 385-386 and its tier justification's "composed 404"; paula-epitaph years 382-404; marcella-standing years 382-410. "Ostia" was a place name, not a date (see finding 3).

## Rulings on the fixers' unsettled items

- journey-to-bethlehem, dates: policy, for the project lead (kept).
- journey-to-bethlehem, `tellable_as` "as her community wrote it down": fair. Jerome wrote it as one of the circle, for Eustochium (Ep. 108). It could be stronger as "as Jerome wrote it for her daughter".
- marcella-death, dates: policy, for the lead. Ep. 47 "Aventine": possible widening, for the lead.
- marcella-standing, dates: policy, for the lead. `narrative_tier_justification` "modern analysis": unvoiced field, for the lead. Ep. 47: possible widening, for the lead.
- oea-gourd, "for years" and years 403-405: dates, for the lead. The Ep. 112 "headnote only" entry: no spoken sentence rests on it alone; fair to leave. Ep. 82 as support for "Neither man gave way": supported for the gourd (sec. 35, lines 35743-35751); it may be named in the existing augustine-letters locus. See finding 8 for sec. 34.
- paula-epitaph, dates: for the lead. "cave-town": fair (Ep. 108 sec. 10, the cave at Bethlehem, lines 21125-21151).
- rome-crisis, dates: for the lead. "the old pope": unsupported. No vendored passage I found gives Damasus's age (searched "Damasus" with old, aged, age, years in npnf206 and npnf203). Minimal fix: "the pope" in text, and "the pope, Damasus," in the telling. Small; the lead may judge it color.
- rufinus-rupture, dates: for the lead. "and we have both defenses": fair. Jerome's Apology answers Rufinus's books and quotes his letter (npnf203 lines 55410-55416); both were in the circle's hands. `hal.figure.rufinus` floruit: see below.
- translating-a-book, dates: for the lead. Ep. 84 night teacher: possible widening, for the lead.

## Matters several records tell (those this set touches)

1. Leaving Rome. Apology III.22 is inside `hal.source.jerome-apology-rufinus` (div vi.xii, verified at npnf203 line 50868; the chapter is lines 55426-55436). It bears out "August" and "the port of Rome" as Jerome's own account, and "choosing my own time". "Ostia" and 385 remain the editor's (Ep. 45 headnote lines 8591-8592; endnote 55430). Ep. 45 sec. 3 (8636-8641) says "Damasus, of blessed memory, spoke no words but mine" (endnote: "or 'spoke of none but me'"); no registered passage calls Damasus his shelter. rome-crisis now says this rightly. "Drove" remains in rome-crisis tellable_as and means (finding 1). No record in this set calls Jerome a secretary.
2. Blaesilla. Ep. 39 sec. 6 (8109-8118) gives "killed with fasting" as the crowd's whisper; sec. 1 (7800-7804) gives the burning fever and her last words. rome-crisis tells both rightly. No passage links her death to the departure; the story text now only tells the order of events.
4. Marcella. Ep. 127 sec. 7 has men, "sometimes priests"; marcella-standing absent_detail still says "the clergy's deference" (finding 2); its `retrieval.retrieve_when` "among the Roman clergy" is left for the lead by rule. "Aventine" stands only in the Ep. 24 headnote (line 7079), the prolegomena (1170) and unregistered Ep. 47 (9224); both Marcella records dropped it rightly. Marcella's "letters" to Jerome: Ep. 42 sec. 1 (8399) "The question you send is short" shows she wrote; "Her letters to him we cannot give you" is true.
5. The sack. "Goths" and "Alaric" stand only in editors' notes and prefaces' headnotes (26316-26322, 47963, 47974-47976) and in unregistered Epp. 60, 123, 130 (14780, 23871, 26864, 26988). Ep. 127 sec. 13 says "barbarians" (26362). Sec. 14 "After a few days" (26376); marcella-death now agrees. Neither record in this set reads the fall as judgment.
6. Who paid the Hebrew teacher: translating-a-book now follows the Job preface (47034-47038), "I paid a not inconsiderable sum". Consistent.
8. Oea. All records here say "tumult"/"erupted", never riot. On who gave way, see finding 8: the "you have now convinced me" of npnf101 Ep. 82 sec. 34 is Augustine speaking about translating from the Hebrew in general, not about the gourd.
9. Rufinus. "Student days" stands only in the npnf203 editor's introduction (line 46247-46249). Jerome calls him "an old friend" (Apology I, npnf203 50909) and Augustine speaks of fellowship "for a length of time" (npnf101 32989-32993). "A friendship of many years" is right; "the oldest" was a ranking.
11. The women's words: marcella-standing is consistent with "We cannot give you".
14. Hebrew: paula-epitaph's "learned Hebrew well enough to chant the psalms in it" stands on Ep. 108 sec. 26 (22020); no scholars' contest remains in translating-a-book.

## New sources entries in this set

- hal.story.rufinus-rupture: `hal.source.augustine-letters`, Ep. 73. Ep. LXXIII is in the source record's division list (record line 32). Lines 32947-32951 ("the breach that we deplore ... between Jerome and Rufinus") and 32989-32993 ("for a length of time ... in most close and endearing fellowship you feasted together on the honey of the Holy Scriptures") are right and lie in Ep. 73. License "public-domain" matches the ten other hal entries for this source. No duplicate entry. The sentences resting on it say what it says.
No other new entry in this set. No license line moved.

## Second read of unchanged records

None: the unchanged list for part 10 is empty.

## For the project lead

- Fields left by rule that now disagree with corrected wording: `hal.figure.jerome` floruit "secretary and scriptural adviser to Damasus; the Aventine circle"; `hal.figure.marcella` floruit "the Aventine household"; `hal.figure.rufinus` floruit "close friend from their student days"; marcella-standing `retrieval.retrieve_when` "Marcella's standing among the Roman clergy".
- Unvoiced fields with record-talk, unchanged: oea-gourd tier justification "surviving independently"; paula-epitaph tier justification "better attested"; rufinus-rupture tier justification "are lost".
- paula-epitaph telling opens "Paula's voice was not kept" and use_note.not_for names that line. It is near the "what we kept" form; it was not changed in this pass and the note pins it. Your call.
- Possible widenings named by the fixers: Ep. 47 (Aventine), Ep. 84 (night teacher).
- Finding 1 changes the words of a pinned `tellable_as`.

## For the build thread: same fault elsewhere

- `hal.figure.rufinus` dates.floruit "Jerome's close friend from their student days" (fixer's note; a dates key, left by rule).
- Found by my search: `hal.figure.jerome` floruit "the Aventine circle"; `hal.figure.marcella` floruit "the Aventine household"; `hal.contested.chronology` "the Aventine household" (lines 31, 47).

## What was searched

- `git diff 3a71d46a bbdb13a8` for each of the eight records; each record read whole; each notes file read.
- Every new or changed locus printed by line: npnf206 7778-7806, 8105-8120, 8580-8710, 8392-8401, 13305-13318, 20960-21045, 21380-21410, 25950-25962, 26155-26190, 26266-26276, 26300-26385, 47020-47075, 47112-47126, 47365-47376, 47955-48010; npnf203 51018-51100, 51445-51459, 54527-54559, 55405-55440; npnf101 32536-32560, 32945-32994, 33960-34005, 35700-35755. Section starts checked by the numbered paragraphs.
- Source records read for scope: jerome-ep108, jerome-ep39, jerome-ep45, jerome-marcella-letters, jerome-apology-rufinus, augustine-letters (division list), vulgate-prefaces.
- npnf206 searched for "Goth", "Alaric", "Aventine"; npnf206 prefaces (46380-48300) for "Rome", "Gaul", "Africa"; npnf206 and npnf203 for Damasus with age words; npnf203 46000-56448 for "old friend", "boyhood", "youth", "school"; Rufinus's Apology (46229-50868) for "Aquileia", "youth", "departure", "Paula"; Ep. 108 secs. 8-13 for "remember", "call to mind", "eyes of faith".
- License lines for `hal.source.augustine-letters` and `hal.source.jerome-apology-rufinus` across all hal records.
- All hal records searched for "Ostia", "Aventine", "student days", "oldest friend", "drove ... from Rome", "shelter".
- Not checked: the 8-word embedded-quotation pin by running the test. The two quoted spans of 8 or more words in this set ("not as her own but as from me or some one else", "be it mine to say what I have heard") stood in the same fields before this pass.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
