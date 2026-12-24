# hal full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, diff `3a71d46a..bbdb13a8`.
Set: eight doctrinal-witness records changed in this pass. The list of unchanged records for this
part is empty.

VERDICT: PASS WITH NON-BLOCKING. Blocking findings: 0. Non-blocking findings: 3. Dates to restore: 1.

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

## Changed records

| Record | Sentences changed (fields) | Result |
|---|---|---|
| hal.dw.jesus | 4 (text 1, positions[2], tensions[0], tensions[1]); 4 `sources` entries (2 new) | Pass |
| hal.dw.marriage-ending | 2 (positions[0], tensions[0]); 1 locus | Pass |
| hal.dw.one-church | 4 (text 2, positions[1], tensions[0]); 3 loci (1 new entry) | Pass |
| hal.dw.practices | 11 (text 5, positions 3, tensions[0], means, not_for[2]); 6 loci | Pass, finding 2 (non-blocking) |
| hal.dw.record | 6 (text 4, tensions 2); 1 locus | Pass, finding 3 (non-blocking) |
| hal.dw.sin-grace | 4 (text 2, positions[3], tensions[1]); 3 loci | Pass |
| hal.dw.suffering | 4 (text 2, tensions[0], not_for[1]); 2 loci | Pass |
| hal.dw.was-jesus-god | 6 (text 3, positions 2, means); 4 loci (1 new entry) | Pass, finding 1 (non-blocking), 1 date to restore |

Front matter in all eight: no confidence mark changed; `use_note.status` is provisional; the body is
empty; each `means` is one sentence; `not_for` has two or three lines; no `sources` entry lacks
`source_id` or `locus`; no source is entered twice in one record. Every license line on a new entry
is `public-domain`, the value every other hal entry for that source carries (vulgate-prefaces 21,
jerome-against-pelagians 5, augustine-letters 10, jerome-marcella-letters 10). No changed spoken
field holds "modern", a scholar's name, a year after 420, or a record-talk word ("record",
"survives", "reach us", "evidence", "attested", "documented", "preserved", "handed down", "our
pages"). "The scholar" in four records names Jerome inside the world; it is not a hedge.

Every new or changed locus with line numbers was printed and checked. All cited words stand inside
the ranges, and no range begins in the section or letter before. Checked starts: Ep. 22 sec. 25
(6222), sec. 30 (6460), sec. 39 (6841); Ep. 39 secs. 2, 3, 6 (7819, 7893, 8100); Ep. 41 sec. 3
(8318); Ep. 77 sec. 3 (17392); Ep. 107 sec. 6 (20497); Ep. 108 secs. 3, 8, 15, 24 (20869, 21036,
21414, 21921); Ep. 127 sec. 12 (26314); Epp. 137, 139 (28468, 28596); Against Jovinianus II.25
(39149); Against the Pelagians I.5 (42822), III.11 (45659), III.18 (46054), III.19 (46099);
Gospels preface (46631, div vii.ii.viii); Daniel preface (47184, div vii.iii.xiii); Ezekiel
prefaces i and iii (47968, 48009, div vii.iv.x). npnf203: Jerome's Apology I.4 (51183), II.4
(52860), II.22 (53914), III.7 (54804). npnf211: Sulpitius I.8 (2881), I.9 (2926). npnf101: Letter
LXXII sec. 1 (32613). Every new passage lies inside its source record's registered division.

## Findings

1. NON-BLOCKING. hal.dw.was-jesus-god, `positions[0]`, `use_note.means` and `text`. The fixer
   removed "fully Nicene", "settled Nicene faith" and "We were born after the great council had
   settled that". The held-claims note says Nicaea appears "only in unregistered texts ... and in
   editor's notes". That search left out De Viris Illustribus, which `hal.source.jerome-de-viris`
   registers whole (div v.iii). Jerome's chapter on Lucifer, npnf203 line 41269: "When he would
   not condemn the Nicene faith as represented by Athanasius". Jerome's Apology II.4, npnf203
   lines 52876-52882, adds that the doctrines of Arius are "wounds which are already healed" and
   "The whole world now confesses this". So the Nicene faith as the church's settled faith is
   supported. No registered passage names the council itself. The new wording is true, so nothing
   is wrong or misleading; the record is thinner than its passages, and it now tells the matter
   another way than `hal.dw.authority` ("We were born after Nicaea"). Minimal fix: positions[0]
   "Jesus is God the Son, of one substance with the Father. The Nicene faith is the church's
   settled faith." Add a `sources` entry `hal.source.jerome-de-viris`, locus "Chapter XCV, Lucifer
   (the Nicene faith as represented by Athanasius; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml,
   line 41269)", license public-domain. The text clause goes under "Dates to restore".

2. NON-BLOCKING. hal.dw.practices, `text`, held claim "the scriptures" ("Fortunes were emptied
   toward the poor, the sick, and the scriptures"). The new sentence ("the poor, the sick, and the
   monks") is true (Ep. 77 sec. 6, lines 17538-17544, 17573-17577). But the held-claims note says
   "no fortune is spent on scripture" after a search for "spending on books, copyists or
   teachers". Two registered prefaces (div vii.iii, inside `hal.source.vulgate-prefaces`) say
   otherwise. Preface to Proverbs, Ecclesiastes and the Song, lines 47123-47124: "You give me
   comfort by the supplies you send me; you support my secretaries and copyists". Preface to Job,
   lines 47034-47036: "I paid a not inconsiderable sum for the services of a teacher". "Fortunes
   emptied" toward scripture is still more than these say, so the removal of the old words stands.
   The scripture work's support is a supported claim that went out with them. Minimal fix, if
   wanted: add after the giving sentence "Gifts from friends also paid for Jerome's copyists."
   with a locus on the vulgate-prefaces entry, "Preface to Proverbs, Ecclesiastes and the Song of
   Songs (you support my secretaries and copyists; lines 47123-47124)".

3. NON-BLOCKING. hal.dw.record, `text`: "Our confidence stood on the apostles' writings, as received
   and read in the churches". The new locus for "read in the churches" is the Daniel preface, lines
   47184-47186: "The Septuagint version of Daniel the prophet is not read by the Churches of our
   Lord and Saviour. They use Theodotion's version". That is a prophet's book, not the apostles'
   writings. The sentence is fair synthesis and nothing in the texts is against it, so it stands.
   The locus would fit better with a pointer to the Gospels preface too, lines 46631-46633 ("the
   copies of the Scriptures which are now scattered throughout the whole world"). No change to the
   spoken words is needed.

Checked and found sound (selected):
- hal.dw.jesus positions[2], "the true physician sinners call on": Against the Pelagians III.11,
  lines 45699-45718. The sick body stands for the sinning soul ("Show me a body which is never sick
  ... and I will show you a soul which never sinned"), then "implore the help of the true
  physician, our Saviour". Fair. "the one who speaks to us when we read scripture": Ep. 22 sec. 25,
  lines 6223-6224, "Do you read? He speaks to you". Supported. The rewritten scholar sentence rests
  on the Gospels preface, line 46635, "The labour is one of love". Fair.
- hal.dw.marriage-ending: "cruel" is rightly out. Ep. 77 sec. 3 names faults "not even a prostitute
  or a common slave could have put up with" (lines 17396-17397) and will not recount them; no
  cruelty is named (searched lines 17329-17777 for "cruel", "beat", "violen": none).
- hal.dw.one-church: "East and West" is Apology II.22, npnf203 lines 53920-53922; "Latins in the
  East, under the bishop of Jerusalem" is Sulpitius I.8, npnf211 lines 2889-2891; "our books were
  read as far as Gaul" is the Gaul's "I read a certain book of his", lines 2902-2903; letters with
  Rome and Africa are Apology III.7, lines 54844-54845, and Letter LXXII sec. 1, npnf101 lines
  32613-32629. Removal of "holding the apostles' faith" and of letters to Gaul: warranted (see
  "For the project lead" on Ep. 125).
- hal.dw.practices: "Some of our conversions were sharp turns": Jerome speaks of Fabiola's
  "conversion" (Ep. 77 sec. 3, line 17395) and the sackcloth (sec. 4); the oath, Ep. 22 sec. 30,
  lines 6499-6502. The new tension: Ezekiel preface iii, lines 48018-48024 ("we therefore abandoned
  the exposition of Ezekiel, and almost all study ... in response to your admonition, Eustochium
  ... we resume the interrupted labour"). Supported. "We set out no scheme for the end of the
  world": I searched npnf206 for "Antichrist" and found registered hits only at 8019 (Ep. 39) and
  inside Against Jovinianus and the Apology as polemic, none a scheme; the Daniel commentary
  preface is an editor's summary only (48068-48073). Limit holds.
- hal.dw.sin-grace: Against the Pelagians III.18, lines 46068-46071 ("all men are held liable
  either on account of their ancient forefather Adam ... He that is an infant is released in
  baptism"); Against Jovinianus II.25, lines 39149-39156 ("we did not all alike partake of the body
  of Christ ... shall be guilty of the body and blood of the Lord"). The old limit "that is nearly
  all our writings say" was false; the new one is true.
- hal.dw.suffering: told as shape (a) of the world file. Ep. 137, lines 28468-28474; Ep. 139, lines
  28596-28600. Ep. 39 sec. 2, lines 7820-7821 ("this entire letter is written in tears") and
  7858-7880 ("the judgments of the Lord are a great deep ... must rejoice in all Christ's
  judgments"). Supported.

## Dates to restore

1. hal.dw.was-jesus-god, `text`. Old words: "We were born after the great council had settled that,
   and we never treated it as negotiable." The clause "born after the great council" places the
   community in time against the council's date, which only the standard chronology gives; no
   registered passage contradicts it (De Viris XCV and Apology II.4, above, bear it out). The fixer
   took it out as an unsupported specific, but the only thing unsupported is the chronology. Under
   the dates rule it stays as it was. Minimal restoration that keeps the fixer's true clause: "We
   were born after the great council. In our day the whole world confessed it, and we never treated
   it as negotiable."

No AD year was removed or changed in this set. "416" stays in hal.dw.suffering `means` and
`not_for[1]`, and every `use_note.years` is unchanged.

## Rulings on the fixers' unsettled items

- hal.dw.jesus, `use_note.years` 384-404 on the editor's dating: a lead field; left. Not a spoken
  sentence.
- hal.dw.marriage-ending, `use_note.years` 382-400: as above.
- hal.dw.one-church, `relations` to `hal.quote.a-man-truly-catholic` (Sulpitius I.7, outside scope):
  a lead field and a widening question; under "For the project lead".
- hal.dw.practices, `use_note.years` 403-412: as above. Possible widenings (Ep. 52, Ep. 60, Ep. 123):
  for the project lead.
- hal.dw.record, the pin "The gospels we spent our lives translating and correcting": the words
  stand in no hal record before or after this pass (grep of `records/hal`); "translating and
  correcting" stands in `hal.term.vulgata` plain_meaning, line 30. The fixer's own edits keep
  "corrected" in this record. Not a spoken-sentence fault. The test could not be run (below).
- hal.dw.sin-grace, `use_note.years` 403-417: as above.
- hal.dw.suffering, "the 416 attack" in `means` and `not_for[1]`: supported as kept under the dates
  rule; no vendored text contradicts it.
- hal.dw.was-jesus-god, `use_note.years` 384-403: as above.

## Matters several records tell (those this set touches)

- Matter 3, the attack. Ep. 137 (28468-28474): the women "deplored" "ravages, murders, fires and
  outrages" "in the district belonging to their church" and left the agent's name untold; "These
  ladies tell me". Ep. 139 (28596-28600): "our house ... completely destroyed by the onslaughts of
  the heretics". "monastic establishment" there is the endnote (28597-28598). npnf101 Letter CCII
  sec. 1 (54159-54166) names "the heresy of Celestius" whose followers "hated us", not the attack.
  hal.dw.suffering tells it this way. No other record in this set tells it.
- Matter 5, the sack. Ep. 127 sec. 12 and the Ezekiel prefaces i, iii and vii mourn Rome and never
  call its fall God's judgment (read lines 26314-26383 and 47956-48061). "Goths" and "Alaric" stand
  only in endnotes and headnotes (26265, 26316-26322, 47963, 47974-47975). "barbarians" is
  Jerome's (26364; 48044). hal.dw.practices and hal.dw.suffering now agree; neither voices a
  judgment on Rome.
- Matter 10, the dream. hal.dw.practices "the scholar who swore off his beloved books" fits Ep. 22
  sec. 30, lines 6499-6502 ("I made oath").
- Matter 12, Nicaea. See finding 1 and "Dates to restore". Ruling: De Viris XCV names "the Nicene
  faith"; no registered passage names the council itself. Both "born after the great council" (a
  date kept under the dates rule) and "the whole world confessed it" are true; they can stand
  together, and `hal.dw.authority` need not change.
- Matter 13, Pelagians. hal.dw.sin-grace's new "Our argument against the Pelagians" uses the
  registered work's own title (source record: "Dialogus adversus Pelagianos"); the record already
  said "having fought the Pelagians". In Jerome's text of the Dialogue the name stands only in the
  title and the editor's notes and summaries (42432-42523, 43898, 43915, 44241-44318); the Prologue
  in his words names no one. No new name was added.
- Matter 15, tithes. "We did not ask for a tenth" is true of the registered texts. I searched
  npnf206 for "tithe" and "tenth": hits in registered divisions are Jacob's vow (45542) and the
  Pharisee (45867, 45873), scripture inside an argument on grace. Ep. 52 (11331) and Ep. 69 (16026)
  are unregistered.

## Second read of unchanged records

The unchanged list for this part is empty, so there was no record to read.

## For the project lead

- Ep. 125 scope. The world file says Ep. 125 is "registered for sec. 12". The source record
  `hal.source.jerome-ep125` gives `edition` "div id v.CXXV", the whole letter. By the brief's rule
  the source record wins, so the fixer of hal.dw.one-church was wrong to call sec. 6 out of scope.
  The removal of "letters to ... Gaul" still holds: only the headnote (line 25163) says Rusticus is
  "of Toulouse", and sec. 6 (25281-25285) says only that his mother sent him from the schools of
  Gaul to Rome.
- hal.dw.sin-grace removed "last" ("Our last great argument") because only the editor and the
  source record's `work` line call the Dialogue Jerome's last work. It is not an AD year, so it is
  not on the dates list, but it rests on dating in the same way. Your dates ruling may want to say
  whether it comes back.
- hal.dw.one-church keeps `relations` to `hal.quote.a-man-truly-catholic` (Sulpitius I.7,
  unregistered); possible widening Sulpitius I.7, npnf211 lines 2859-2862.
- Possible widenings the fixers listed (none used): Ep. 52 line 11331; Ep. 60 lines 14829-14834;
  Ep. 123 lines 24471-24478; Ep. 15 lines 5088-5089; Ep. 84 line 19422.
- `use_note.years` in all eight records rests on the editor's dating; left by rule.

## For the build thread: same fault elsewhere

- The fixers' searches for Nicaea did not open De Viris Illustribus (npnf203 div v.iii). Any held
  claim elsewhere about Nicaea or "the Nicene faith" should be checked against line 41269.
- The world file's pin for `hal.dw.record` names words that stand in no record;
  "translating and correcting" stands in `hal.term.vulgata` line 30.

## What was searched

- Diffs `3a71d46a..bbdb13a8` for all eight records; each record read whole in the working tree;
  each fixer's notes file.
- Every new or changed locus printed by line and its section start found.
- Source records' `work` and `edition` lines for all 29 hal source records.
- npnf206: "tithe", "tenth", "first fruits"; "Antichrist"; "cruel", "beat", "violen" in Ep. 77;
  "money", "cost", "expense", "price", "paid", "hire", "copyist" in the prefaces (46000-48600);
  "Pelagi" with notes stripped, by division; "Goth", "Alaric", "arbarian" in Ep. 127 and the
  Ezekiel prefaces; "ignorance of Scripture".
- npnf203: "Nic", "Nicene", "homoous", "council", "synod", "Arian" in De Viris (38759-41825),
  Rufinus's Apology (46229-50868) and Jerome's Apology (50868-56448); "tithe".
- npnf101: "Pelagi", "Celesti" in the letters (div vii.1); Letter CCII.
- `records/hal`: "spent our", "our lives", "translating and correcting", "healed", "great council",
  "Nicaea", "Nicene".

Could not check: `engine/m4/tests/test_live11_retest_fixes.py` (the hal pin) fails at import because
the `anthropic` package is not installed; no install was made. No other test was run.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
