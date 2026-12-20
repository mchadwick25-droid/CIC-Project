# alx full-read fix pass: independent review, round 2 (targeted recheck), part 6 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE (1 blocking, 1 non-blocking)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, head `310dbeba`. Round 1 saw `ef6f6dd8`; base of the pass `6a47f10f`. Records: the thirteen ids in `alx_A6.txt`. The fix round changed eight of them: agape, didaskalos, gnosis, incarnation, katechesis, paideia, prayer, son-of-god. The other five (autexousia, hamartia, kanon-pisteos, oikonomia, pistis) did not change between `ef6f6dd8` and `310dbeba`.

## Round 1 items and what became of them

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | alx.term.agape | informational: free choice joins, habit draws closer | yes | anf02 lines 47059-47061, "to whom he is allied by free choice, and by the habit which results from training, approaches closer to Him" |
| F2 | alx.term.incarnation | evidential: "perfected in the spirit", lower case | yes | anf09 lines 20747-20751 |
| F3 | alx.term.prayer | evidential: "something close", place not whole life | yes | anf04 lines 59455-59464 |
| F4 | alx.term.son-of-god | evidential: Athanasius's caveat on Origen | yes | npnf204 lines 28651-28653, "what he has written as if inquiring and by way of exercise, that let no one take as expressive of his own sentiments"; locus updated |
| F5 | alx.term.katechesis | "long" in plain_meaning, quick_meaning, means | yes, in all three | anf04 lines 44838-44855 (stages and testing, no length) |
| F6 | alx.term.didaskalos | false_friend line 2 | yes | npnf201 lines 32796-32798 ("entrusted to him alone by Demetrius") |
| F7 | alx.term.gnosis | translational speaks from the present | yes | anf02 lines 33085-33092 |
| F8 | alx.term.son-of-god | informational "now called" | yes ("now called" gone); see finding 1 for the cross-set ruling on the rest of the sentence | npnf204 lines 43562-43565, 46730-46732 (the record's loci, 43563-43566 and 46730-46733, cover these spans) |
| F9 | alx.term.paideia | translational "first answer" | yes | origen_philocalia_lewis1911.txt line 436 |
| R1 | alx.term.didaskalos | evidential above readability ceiling | yes, reviewer's wording | anf06 lines 3179-3181, 3202-3209, 3294-3295; anf02 lines 51961-51963 |
| R2 | alx.term.oikonomia | fixer's doubt on Stromateis IV, VI locus was faulty | yes, doubt withdrawn, locus stands | anf02 lines 39072, 46522, 48283 (round 1) |
| Dates | all | none listed | n/a | `git diff 6a47f10f 310dbeba`: no `years` line changed in any of the thirteen records |

Other round 1 rulings (dates, new source records, "modern" in a label line, whether "long" may stand) went to the project lead and are not re-raised.

## Findings

1. alx.term.son-of-god, senses.informational. BLOCKING. Cross-set ruling, asked for in the task.
   Record: "One early view, held by Arius and his party, made the Son God's first and greatest creation, the highest of all creatures."
   Ruling: "first" is supported. "greatest" and "the highest of all creatures" are faulty.
   - Support for "first": Against the Arians II.24, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 47151-47156: "they say concerning Him, that 'God willing to create originate nature ... makes and creates first and alone one only, and calls Him Son and Word, that, through Him as a medium, all things might thereupon be brought to be.'"
   - The Arian formula itself: Against the Arians II.19, same file, lines 46730-46732: "He is a creature, but not as one of the creatures; a work, but not as one of the works; an offspring, but not as one of the offsprings". Arius's letter in De Synodis 16, lines 57107-57108, gives the same: "perfect creature of God, but not as one of the creatures". (De Synodis has no source record in this world; I cite it only as a check.)
   - Search: "first and greatest", "highest of all creatures", "greatest of the creatures", "first of the creatures", "highest creature", "greatest creature" and "perfect creature" across npnf204 (Athanasius), anf04 and anf09 (Origen), anf02 (Clement), npnf201 (Eusebius), npnf202 (Socrates, Sozomen), npnf203 (Theodoret) and npnf214 (councils). No hit puts the Son "first and greatest" or "highest of all creatures" in Arian mouths. The only near hits are an editor's note on Tatian (npnf204 line 45704, "to be accounted the first of the works") and, in npnf201 lines 6658-6662, the same "perfect creature of God, but not as one of the creatures" formula, quoted in the editor's prolegomena.
   - Why faulty: the sentence is voiced as what Arius's party held. Their own words, as Athanasius and Arius's letter report them, refuse to rank the Son among creatures ("not as one of the creatures"). "Greatest" and "highest of all creatures" are a ranking no vendored passage gives. The sibling records were already moved to the formula, so this record now tells the Arian view a different way from them. The `false_friend` line "the highest creature God made" and the `not_for` line "calling the Son the highest creature" are guards and are not faulted.
   - Minimal fix: "One early view, held by Arius and his party, made the Son a creature, but not as one of the creatures. They said God made him first and alone, so that all else could be made through him." Keep the next sentence ("Nicaea rejected this ...") as it is. Add to the `alx.source.athanasius-contra-arianos` locus: "God makes and creates first and alone one only, II.24 ... lines 47151-47156".

2. alx.term.hamartia, sources. NON-BLOCKING. Outside the diff.
   The `sources` list holds `alx.source.clement-paidagogos` three times (loci "I", "I.2 ...", "I.13 ...") and `alx.source.athanasius-de-incarnatione` twice (loci "3-6" and "5, 7, 9 and 20 ..."). Each entry has the three keys, but one source stands in more than one entry. The brief counts duplicate entries as a finding. This round did not touch the block (`git diff 6a47f10f 310dbeba` changes only `senses.personal` in this record).
   Minimal fix: merge each source into one entry. For Clement: locus "I, I.2, I.13 (...)" with both line sets. For On the Incarnation: locus "3-7, 9, 20 (...)" with its line set. Drop the bare "I" and "3-6" entries.

## New and changed sentences checked and found sound

- agape informational: matches anf02 lines 47059-47061. Now agrees with not_for line 2 ("apart from the habit that training builds").
- didaskalos false_friend 2: "a teaching post held by appointment alone, like a faculty position today". No longer denies appointment. Agrees with means "not on appointment or title alone".
- didaskalos evidential: "a way of seeing" stands on anf06 lines 3179-3181, "accustomed us not to throw in our testimony at one time ... but only after careful examination", and lines 3204-3208. "The rightness of his life" renders "the rectitude of his life", anf02 line 51962. New loci: "search into things within us" and "nor was it only by words, but also by deeds" match lines 3204 and 3294-3295; "makes up for the absence of the apostles" and "by the rectitude of his life" match lines 51961-51962. Line numbers are right.
- gnosis translational: no present-tense voice left; "knowledge falsely so called", anf02 lines 33085-33092, supports "rival schools". No sentence in the record says knowledge is for all or flatly denies an elite; it gives "given to those who are trained for it and show themselves worthy", which fits Stromateis IV.15 and keeps the Paedagogus I.6 equality untouched.
- incarnation evidential: "perfected in the spirit, and bear fruit in it" matches anf09 lines 20748-20749 word for word.
- katechesis: "step by step, through stages and testing" in plain_meaning, "staged, tested" in quick_meaning, "through stages and tests" in means. All three now tell one story and match Contra Celsum III.51. Informational and evidential make no length claim.
- paideia translational: "this world gave a teacher's answer" drops the ranking. Status moved to provisional; body removed (logged verbatim in the notes).
- prayer evidential: "Every place is God's temple" is a fair compression of "every place forms part of the universe, and that the whole universe is God's temple" (anf04 lines 59455-59457). "Something close" fixes the overreach.
- son-of-god evidential: "Athanasius adds that some of what Origen wrote was inquiry, not his own settled view." Matches npnf204 lines 28651-28653. New locus span "what he wrote as if inquiring and by way of exercise" fits those lines. New I.37 locus: "Eusebius ... and Arius have dared to say" matches lines 43562-43563; "full market-place" line 43565.
- No new sentence carries "modern", a modern scholar's name or a year after the window. No new sources entry is malformed. No date changed.

## Self-consistency after the fixes

Each changed record was read whole. Apart from finding 1 (son-of-god informational against its sibling records), no record tells one matter two ways. In son-of-god, plain_meaning and means still say Nicaea denied the Son was "the highest thing God made". These are statements of what Nicaea denies, not of what Arius said, and may stand once finding 1 is fixed.

## What was searched

- `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` for the thirteen records; `years` lines in both.
- The "Round 1 review fixes" section of each notes file in `records_full_read_2026-12-20/alx/`.
- Passages: anf02 lines 47056-47062, 51958-51964; anf06 lines 3175-3210, 3288-3300 and a word search of lines 3050-3800 for "opinion", "examin", "test", "attach"; anf09 lines 20744-20752; anf04 lines 59453-59467; npnf204 lines 28645-28660, 43523-43568, 46722-46736, 47084-47160, 56984-57112.
- Section checks in npnf204: I.37 opens at line 43542; II.19 at 46728; II.24 runs from line 47084 through 47156; De Synodis 15-16 at lines 56997 and 57091.
- The phrases listed in finding 1 across npnf201, npnf202, npnf203, npnf204, npnf214, anf02, anf04 and anf09; also "first and alone", "one of the creatures", "first-born of all creation" in npnf204.
- A structure check of every `sources` entry in the thirteen records for keys and repeated `source_id`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
