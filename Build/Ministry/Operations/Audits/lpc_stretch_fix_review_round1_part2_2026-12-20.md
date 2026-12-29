# lpc stretch fix review, round 1, part 2 (14 lpc records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 3 blocking, 7 non-blocking. 14 records reviewed; 9 pass clean or with non-blocking notes only, 3 carry a blocking finding (tradition-tested-by-apostolic-warrant, communion, the-flock).

Branch `claude/records-stretch-fix-2`, HEAD `a6d875b8`, diffed against `64292916`. Read-only. All line numbers below are for the files named, as they stand at HEAD.

## Records

| record | sentences changed (spoken fields and use_note) | checked against | result |
|---|---|---|---|
| lpc.witness.days-before-the-sun | 11 (tensions, text) | npnf102 20390-20440, 22560-22600; Latin CSEL40 32540-32550 | pass, 1 non-blocking (F4) |
| lpc.witness.grant-me-chastity-but-not-yet | 1 (tensions) | npnf101 12744-12763 | pass |
| lpc.witness.judged-on-the-life-lived-here | 6 (positions, text) | npnf103 22320-22340, 23545-23570 | pass |
| lpc.witness.no-salvation-outside-the-church | 2 (tensions) | anf05 38895-38920, 42310-42325, 46244-46256, 46294-46304; grep of Cyprian division | pass, 1 non-blocking (F5) |
| lpc.witness.peace-for-the-dying-penitent | 2 (means, tensions) | anf05 30050-30075, 34190-34222, 34236-34310 | pass, 1 non-blocking (F6) |
| lpc.witness.scripture-above-councils | 8 (positions, tensions, text, not_for) | npnf104 11290-11312, 12115-12118, 13130-13145; anf05 39049, 39100-39122, 39316-39332 | pass, 1 non-blocking (F7) |
| lpc.witness.the-only-son-and-the-trinity | 3 (tensions) | possidius 2935-2952, 3948-3982, 4060-4090; prosper 54385-54405 | pass, 1 non-blocking (F8) |
| lpc.witness.the-pattern-we-are-modelled-on | 3 (tensions, not_for) | npnf103 24195-24215; npnf106 760-772 | pass |
| lpc.witness.tradition-tested-by-apostolic-warrant | 8 (means, not_for, tensions, text, new loci) | anf05 39100-39122, 39271-39345; npnf104 11392-11418, 12615-12634, 13130-13145 | REVISE (F1) |
| lpc.witness.violence-commanded-not-cruel | 1 (tensions) | npnf104 8123, 8152-8154 | pass |
| lpc.term.certificates-letters-of-peace | 2 (senses.informational, not_for) | anf05 29925-29950, 30198-30208, 30529-30545, 30696-30705 | pass |
| lpc.term.communion | 7 (means, plain_meaning, senses, quick_meaning, loci) | anf05 56820-56880; npnf104 11325-11327, 11356-11359, 19543, 19596-19600; count over anf05 | REVISE (F2), 1 non-blocking (F9) |
| lpc.term.compel-them-to-come-in | 2 (senses.informational, locus) | npnf101 38240-38256; npnf104 19620-19640; grep of Cyprian division | pass, 1 non-blocking (F10) |
| lpc.term.the-flock | 5 (plain_meaning, senses, loci) | npnf101 44480-44510, 44541-44580; anf05 29001, 29040-29044, 37508-37514, 42372-42378, 43724-43728, 49088-49098; npnf106 9398-9408, 15117 | REVISE (F3, from the unsettled item) |

Every changed quoted span of 3+ words was checked character for character. All match, except the case point ruled on below (no-salvation). Every record has `use_note.status: provisional`, an empty body, one-sentence `means`, and four or fewer `not_for` lines. No confidence mark was raised in any diff.

Completeness against the earlier read (`records_stretch_reach_check_2026-12-19/lpc_part1.md`, `lpc_part2.md`): every line it graded stretch, unsupported, contradicted, false limit or uncheckable on these 14 records is now fixed or shown fair in the notes. None is left.

## Findings

### F1. BLOCKING. lpc.witness.tradition-tested-by-apostolic-warrant, `sources` (new locus added this pass)
- Record: "Book II, Chapter 7, SS10, the custom of not baptizing again those baptized among heretics, coming, he supposes, from apostolical tradition -- verified directly against ... line 11417".
- File: npnf104 line 11392 opens "Chapter 7.—</span>10."; line 11408 opens "11."; line 11417 is the paragraph that opens "12.  Cease, then, to bring forward against us the authority of Cyprian ... And this custom, coming, I suppose, from apostolical tradition".
- Why it fails: the line is right but the division is wrong. The passage is On Baptism II.7.12, not II.7.10. A record marked A / verified-direct must name the right section. (The error was carried over from the removed body, which also said "II.7.10".)
- Same record, pre-existing and not changed this pass: the first locus says "Epistle 73, SS8-9 ... lines 39108-39120 and 39325-39331". In anf05, lines 39108-39120 sit in the paragraph that opens "2. He forbade one coming from any heresy" (line 39103); SS8 opens at 39271 and SS9 at 39316. So 39108-39120 is SS2. The sibling record lpc.witness.scripture-above-councils now labels the same lines SS2 correctly, so the two records disagree.
- Minimal fix: change "SS10" to "SS12" in the new locus. Change "Epistle 73, SS8-9" to "Epistle 73, SS2 and SS9".

### F2. BLOCKING. lpc.term.communion, `senses.informational` (field edited this pass; this sentence not edited)
- Record: "It holds across more than one lifetime, too: a century on, one bishop argues at book length that the first one''s ruling was wrong".
- Sources: neither cited passage gives a date for On Baptism. The fixers held "a century and a half" in lpc.witness.scripture-above-councils and lpc.witness.tradition-tested-by-apostolic-warrant for exactly this reason ("no date in either cited passage"), and those two records now say only "Later". The only vendored year marks found are the ANF editor's header "A.D. 256" on Firmilian's letter (anf05 39424) and Prosper's chronicle placing Cyprian's martyrdom in the year block marked "a. 255" (prosper 51232-51240) and Augustine's death at 430. None dates On Baptism.
- Why it fails: an unsupported specific in a spoken field, and inconsistent with the two corrected witness records in this same set. "A century" is also shorter than the span every other lpc record states, so it is wrong on its own terms.
- Minimal fix: "It holds across more than one lifetime, too. Long after Cyprian, one bishop argues at book length that the first one's ruling was wrong".

### F3. BLOCKING. lpc.term.the-flock, `false_friend[1]`, `senses.translational`, `senses.meant_here` (the fixers' unsettled item)
- Record: "knows which of you did not come" (translational and meant_here); "knows who did not come" (false_friend).
- Sources: no cited locus says this. The nearest vendored passage is in a work this record already cites, Augustine, Sermon I 1 (npnf106 9398-9401): "the day of the public shows has dispersed many from hence ... I know and am well assured, that there are now among you those who have this day despised them". That supports a bishop who notices that many stayed away, not one who knows which persons did. Cyprian asks confessors to name "those whom you yourselves see, whom you have known" (anf05 29946-29948), which is about the confessors, not the bishop's knowledge of attendance.
- Why it fails: stretch (unsupported specific). It turns "notices that many stayed away" into knowledge of each absent person.
- Minimal fix (all three places): "he is the man who preached to you himself, and who notices when many of you stay away." In false_friend: "rather than the man who preaches to these people himself and notices when they stay away". Add Sermon I 1 (npnf106 9398-9401) to the Sermon I locus.

### F4. NON-BLOCKING. lpc.witness.days-before-the-sun, `tensions[0]` and `text`
- Record: "He also read morning and evening as figures for how creatures come to know and praise their Maker."
- File, npnf102 20429-20440: "the knowledge of the creature is, in comparison of the knowledge of the Creator, but a twilight; and so it dawns and breaks into morning when the creature is drawn to the praise and love of the Creator". Evening is the creature's knowledge of created things; morning is its turn to "the praise and love of the Creator".
- Why it could be stronger: "come to know ... their Maker" puts knowledge of the Maker where the source puts knowledge of creatures. Not wrong enough to mislead.
- Fix: "He also read evening as a figure for what creatures know of themselves, and morning as their turning to praise and love their Maker."
- Also optional: "not 6,000 years had yet passed" names no start. The vendored Latin (CSEL40 32545-32547) reckons "ab institutione hominis", from the making of man. Adding "since man was made" would answer the age-of-the-earth trigger more exactly. The English names no start, so the current wording is not false.

### F5. NON-BLOCKING. lpc.witness.no-salvation-outside-the-church, `tensions[0]`
- Record: "In these words he speaks of heretics, and of a pagan who heard and would not believe."
- File, anf05 42316-42320 (On the Unity 6): "Whoever is separated from the Church ... nor can he who forsakes the Church of Christ attain to the rewards of Christ." The record's own claim_guard says "heretics and those who split from the Church".
- Why it could be stronger: the new sentence drops those who leave the Church, whom the On the Unity quotation is about.
- Fix: "In these words he speaks of heretics, of those who leave the Church, and of a pagan who heard and would not believe."
- The narrowed limit itself ("He does not speak here of people who never heard of Christ") is true for the cited words. My grep found Cyprian's Testimonies I.21 quoting Isaiah on nations "which have not heard my name" (anf05 51209, 51218, heading "That the Gentiles should rather believe in Christ", 51099). That is about the nations coming to faith, not their fate unheard, so it does not touch the sentence. The fixer's note that "no hit speaks of people who never heard of Christ" should mention these two Testimonies hits.

### F6. NON-BLOCKING. lpc.witness.peace-for-the-dying-penitent, `tensions[0]` and `positions[1]`
- Record: "These two letters do not tell us how the two fit together." and "He gives that decision in one clause."
- File, anf05 34274-34278 (Ep. LIII 1, the synod to Cornelius): "they who ... had lapsed ... should undergo a long and full repentance; and if the risk of sickness should be urgent, should receive peace on the very point of death"; 34305-34308 (LIII 2): "help only being afforded to the sick in their departure".
- Why it could be stronger: the narrowed limit is true of Ep. XII and LII. But a vendored Cyprian letter states the council's rule more fully, so "one clause" is true only of Ep. LII, and the `not_for` "a claim that the council is ... described beyond one clause" now holds the speaker back from a passage that exists. Nothing spoken is false.
- Fix: add Ep. LIII 1-2 as a locus, and add: "A synodal letter gives the rule more fully. The lapsed were to do long penance, but if sickness pressed, they were to receive peace at the point of death." Drop or narrow the `not_for` line.

### F7. NON-BLOCKING. lpc.witness.scripture-above-councils, `positions[1]` and `text`
- Record: "Cyprian had argued the other side of this same dispute ... Yet he too would not let custom stand against truth."
- File, npnf104 12115-12118 (On Baptism IV.5.8): Augustine quotes Cyprian against custom and answers, "This is clearly true, since reason and truth are to be preferred to custom. But when truth supports custom, nothing should be more strongly maintained." And 13141 (V.23): "the custom, which is opposed to Cyprian, may be supposed to have had its origin in apostolic tradition".
- Why it could be stronger: the record is now true. But it voices Cyprian's maxim against custom without saying that Augustine accepted the maxim and held that the custom Cyprian attacked had truth on its side. Adding it would match the sibling record tradition-tested.
- Fix: "Augustine agreed that truth comes before custom. But he held that the custom Cyprian opposed had truth on its side."

### F8. NON-BLOCKING. lpc.witness.the-only-son-and-the-trinity, `tensions[0]`
- Record: "Later the Vandals besieged that same city. A chronicler tells that their king sought to overturn our faith with the Arian error. This claim itself was contested by real opponents in our own time".
- File: Prosper entry 1327 (prosper 54394-54402, OCR as vendored) stands after the year block "Aetio II et Segisvulto. a. 437" (54389-54391): "Gisiricus rex Wandalorum ... catholicam fidem Arriana impiotate subvertcre". The record's `years` end at 430. The siege is correctly tied to Possidius ch. 28 (possidius 4078-4084; the enemy is named "Vandals and Alans" at 3982).
- Why it could be stronger: the attribution is right (a later chronicler, not the community). The next sentence's "in our own time" could be read to cover the king's persecution, which the chronicle places after 430.
- Fix: "A chronicler tells that some years later their king sought to overturn our faith with the Arian error."

### F9. NON-BLOCKING. lpc.term.communion, `senses.informational`
- Record: "Communion names our belonging, so much else we hold touches it".
- Why it could be stronger: the old ranking ("nearly everything") is gone, but "so" still makes a causal link no source states. The list that follows (reconciliation, the lapsed, heresy and schism) is fair on its own.
- Fix: "Communion names our belonging. Much else we hold touches it:".
- Checked and fair: "about a hundred occurrences in Cyprian's corpus". Count of "communion" over anf05 lines 28306-57670 (epistles, treatises, council), editorial notes removed: 102 (120 with notes).

### F10. NON-BLOCKING. Record-talk in `senses` of three term records (brief item 8)
- lpc.term.compel-them-to-come-in, `senses.informational` (edited this pass): "our own record does not permit compressing it into one position" and "that is a finding rather than an omission".
- lpc.term.certificates-letters-of-peace, `senses.evidential`: "certificates survive only in one general letter", "Epistles XX-XXI do preserve", "as close as our record comes".
- lpc.term.communion and lpc.term.the-flock, `senses.evidential`: "re-verified at source", "the conduct evidence", "The dense verbal evidence".
- These sentences are pre-existing except the compel field. Nothing in them is false. If `senses` is voiced, they break the record-talk rule.
- Fix for compel: "This came in three steps, and we will not fold them into one view:" and "Nothing in our life organizes around it; the shift changes ...". Whether `senses.evidential` is voiced is a question for the lead (below).

## Rulings on the fixers' unsettled items

1. lpc.term.the-flock: "knows which of you did not come" (senses.translational, meant_here, false_friend). Ruling: STRETCH (unsupported specific). Sermon I 1 (npnf106 9398-9401) supports a bishop who notices that "the day of the public shows has dispersed many from hence"; nothing vendored that I found supports knowing which persons stayed away. Minimal true wording: "he is the man who preached to you himself, and who notices when many of you stay away." See F3.
2. lpc.witness.no-salvation-outside-the-church: "an ever-burning Gehenna will burn up the condemned." (tensions[0], text). Ruling: FAIR, the quotation stands. The file (anf05 46249-46250) reads "An / ever-burning Gehenna will burn up the condemned, and a punishment". The words match; only the first letter's case differs, because the record runs the quotation into its own sentence after "he wrote,". That is ordinary quotation practice and changes no meaning. The closing period inside the quotation marks stands where the file has a comma; that ends the record's own sentence and cuts nothing that changes the sense. If an exact match is wanted: 'On the day of judgment, he wrote: "An ever-burning Gehenna will burn up the condemned."'

All other items listed for these 14 records in `_not_settled_by_fixers.txt` read "None."

## For the project lead

- "A century and a half" still stands in at least nine lpc records outside this set: lpc.witness.answerability-as-ground (line 80), lpc.witness.communion-over-separation (75, 94), lpc.witness.apostolic-succession-of-bishops (78, 91), lpc.demo.font-twice-answered (41, 56), lpc.core.latin-pastoral-congregational-christianity (130), lpc.quote.clamour-and-tears (63), lpc.ambient.two-cities-scale (28), lpc.term.heresy (75, 88), lpc.force.illegal-to-established-shift (45). This pass held that span as having no dated vendored passage in two records. Decide whether the span is allowed (for example from Prosper's year blocks, which date Cyprian's martyrdom and Augustine's death but not On Baptism) or removed world-wide. As it stands the world is not consistent.
- "The council of 256" (lpc.term.communion, plain_meaning and senses) rests only on the ANF editor's "A.D. 256" in the header of Firmilian's letter (anf05 39424) and Prosper's editor year marks. It was not flagged and not changed. Same question as above.
- Is `senses.evidential` a voiced field? If yes, the record-talk in F10 needs a sweep across term records.

## What was searched

- Diffs: `git diff 64292916 a6d875b8` for each of the 14 records; full working-tree read of each.
- Notes: each record's file in `records_stretch_fix_2026-12-20/`; `_not_settled_by_fixers.txt`; the earlier read in `records_stretch_reach_check_2026-12-19/lpc_part1.md` and `lpc_part2.md`.
- Passages read at the lines named in the table, in `cic/texts/`: npnf101, npnf102, npnf103, npnf104, npnf106 (XML); anf05 (XML); possidius_vita-augustini_weiskotten1919.txt; prosper_chronica-minora-1-lat_mommsen1892.txt; augustine_civitate-dei-1-13-lat_hoffmann-csel40-1.txt.
- Limit tests:
  - Cyprian division of anf05 (28000-58000) for "never heard", "not heard", "have not known", "knew not God/Christ", "ignorant of God/Christ" (no-salvation).
  - anf05 for "peril of sickness", "danger of death", "at the point of death", "in sickness" (peace-for-the-dying); found Ep. LIII (F6).
  - Cyprian division of anf05 for "emperor", "proconsul", "governor", "magistrat" (compel: "Cyprian never solicits state power"); every hit is persecution, martyr acts or scripture; the fixers' limit stands.
  - npnf104 for custom and truth together (scripture-above-councils; F7).
  - npnf101, npnf106, npnf107, npnf108, anf05 for "did/do/have not come", "absent", "stay away", "so few", and for shows or theatre near "to-day" or "church" (the-flock ruling).
  - lpc records for "century and a half", "different dispute", "150 years", "a century on", "kindred" (consistency).
  - anf05 and other lpc texts for "A.D. 256" / "a. 256".
- Counts (Python, notes removed): "communion" in anf05 28306-57670 = 102; "flock/shepherd/pastor" with plurals over 27373-59723 = 102 (matches the record's stated count, which includes the ANF introductory notice and Pontius's Life).
- Division checks: paragraph numbers in npnf104 On Baptism II.7 (10 at 11392, 12 at 11417) and IV.24 (32 at 12632); anf05 Ep. LXXIII paragraphs 2 (39108), 8 (39271), 9 (39316), 10 (39344); Letter 185 chapter 6 (div at 19543) and chapter 7 (19622).
- Not checked: whether `senses` fields are voiced (a design question, not a text question); readability grade of the new sentences (no grader was run).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 421dbfb5); each record's notes file in `records_stretch_fix_2026-12-20/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in the world's Open Gaps entry. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
