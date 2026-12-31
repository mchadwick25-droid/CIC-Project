# alx full-read fix pass: recheck, round 3 (final targeted recheck)

Reviewer: independent Opus review, round 3 (final targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `59a98735`. Diff checked: `git diff 1dc50621 59a98735 -- records/alx` (13 files, 17 insertions, 26 deletions). Repo read only; no engine run.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking; 13 of 13 round 2 findings fixed, 2 of 2 blocking among them; 0 new blocking faults in the diff)

All three findings below sit in `sources[].locus` text, which is not spoken. No spoken field in the diff is wrong, unsupported or misattributed.

## Table of round 2 findings

| Part | Record | Round 2 finding | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | alx.dw.church-failure | NB: `text`, storm made the agent of "brought out" | yes, as suggested | anf09 Comm. John VI.1, lines 24727-24731: "We emerged from the storm, we were brought out of Egypt, that God delivering us who led His people forth from there" |
| 2 | alx.force.gnostic-challenge | NB: `description`, Valentinian claim to knowledge hung on both schools; "kept" | yes, as suggested | anf02 Strom. II.3, lines 32103-32109 ("the followers of Valentinus ... will have it that knowledge springs up in their own selves (who are saved by nature)"); IV.13, lines 39094-39096 ("For he also, similarly with Basilides, supposes a class saved by nature") |
| 3 | alx.force.philonic-inheritance | NB: `description`, "above all" a wider ranking | yes, as suggested | npnf201 HE II.4, lines 10535-10541 ("philosophy and ... the liberal studies of foreign nations ... Platonic and Pythagorean philosophy, to which he particularly devoted his attention") |
| 4 | alx.term.baptism | NB: `senses.informational`, unclear "He" and "it" | yes, as suggested | anf02 Paed. I.6, lines 19337 ("have the eye of the spirit free"), 19390 ("the one grace of illumination"), 19393-19394 ("knowledge springs up with illumination, shedding its beams around the mind") |
| 5 | alx.term.catechetical-school | NB: `senses.evidential`, "the three" after a fourth name | yes, as suggested | npnf203 De viris 109, lines 41452-41464; npnf202 Socrates IV.23, IV.25 (lines 13660-13680, 13795-13840); Palladius IV, line 211. None names Didymus head of a school |
| 6 | alx.term.son-of-god | BLOCKING: `senses.informational`, "first and greatest creation, the highest of all creatures" | yes, as suggested, with locus added | npnf204 C. Ar. II.19, lines 46730-46732; II.24, lines 47151-47156 (inside section 24, which runs from line 47084 to 47163). See finding 3 on the locus gloss |
| 6 | alx.term.hamartia | NB: duplicate `sources` entries | yes; see finding 1 on one parenthesis | record before and after the diff |
| 7 | alx.term.theosis | NB: `evidential` vs `use_note.not_for` line 1 | yes, option (b) | anf09 Comm. John II.2-3, lines 22543-22545, 22550-22551, 22566-22568; anf02 Protrepticus I, lines 15350-15351; npnf204 De Inc. 54 (record locus) |
| 8 | alx.gravity.scripture-formative | NB: Life of Antony locus short | yes (numbers extended; gloss kept) | npnf204 Vita 1-3, lines 31214-31266 (line 31266: "went out and gave those things also to the poor"); Vita 72, line 32983 ("although he had not learned letters") |
| 10 | alx.story.plague-nursing | NB: locus lines 41111-41112 one line high | yes | npnf201 line 41112 "9. And they took the bodies of"; line 41113 "the saints in their open hands and in their bosoms" |
| 16 | alx.core.alexandria | BLOCKING: `thin_topics[1].note`, Didymus given as an example of one who could not read and has no words of his own | yes, example dropped as suggested | npnf203 lines 41452-41462; npnf202 lines 13806-13836; core record lines 57, 62-63, 73 now agree |
| 16 | alx.limit.marriage | NB: `use_note.means` lacks "here" | yes | `statement` "We have that book here only in a later Latin form" |
| 16 | alx.limit.marriage | NB: `sources[0].locus`, Greek words are Plato's pun in Clement's text | partly; see finding 2 | anf02 lines 35436-35441 |
| 17 | alx.quote.clement-bee | NB: `use_note.means`, "fed" for "engendered ... knowledge" | yes, as suggested | anf02 Strom. I.1, lines 27493-27495 ("gathering the spoil of the flowers of the prophetic and apostolic meadow, engendered in the souls of his hearers a deathless element of knowledge") |

Round 2 parts 9-14, 11, 12, 13 and 15 had no findings. Round 2 count matches the brief: 2 blocking, 11 non-blocking. Each of the 13 changed files maps to one or two of them; no change in the diff falls outside them.

## Findings

### 1. NON-BLOCKING. alx.term.hamartia, `sources[1].locus` (alx.source.clement-paidagogos)

Words: "I; I.2 (the Word alone is judge because he alone is sinless; the Word is the only physician of human infirmities and the holy charmer of the sick soul; cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 18744-18745, 18788-18790; I.13 (everything contrary to right reason is sin; obedience to reason, the Word, is faith; same file, lines 21135-21148)"

Why: the merge opened the I.2 parenthesis and never closed it. Two open, one close. The I.13 gloss now reads as nested inside I.2. Nothing was lost in the merge: the six old entries (Paed. "I", De Inc. "3-6", De Inc. "5, 7, 9 and 20 (...)", Paed. "I.2 (...)", C. Gent. "3-5 (...)", Paed. "I.13 (...)") are all present in the three new entries, with every gloss and line number kept. Each entry has exactly `source_id`, `locus`, `license`, and no source id repeats. The glosses still match anf02 lines 18744-18745 ("He alone is judge, because He alone is sinless") and 21135 ("Everything that is contrary to right reason is sin").

Minimal fix: "lines 18744-18745, 18788-18790); I.13 (everything ..."

### 2. NON-BLOCKING. alx.limit.marriage, `sources[0].locus`

Words: "and the Latin leaves some Greek words of Clement's text untranslated (same file, lines 35438-35441)"

Passage: anf02 lines 35438-35441: "animæ σῆμα,” <i>monumentum</i>, “quidam esse tradunt ... quia anima per corpus σημαίνει,“ <i>significat</i>, ... σῆμα jure vocari."

Why: the attribution fix is right ("Greek words of Clement's text", not Clement's own words), and the line numbers hold the Greek. But the Latin does not leave them untranslated. It keeps each in Greek and glosses it in Latin at once: σῆμα, *monumentum*; σημαίνει, *significat*. Round 2 offered "keeps ... in Greek", which is exact. The point the locus needs, that the Latin renders a Greek text, stands either way. The field is not spoken.

Minimal fix: "the Latin keeps some Greek words of Clement's text in Greek (same file, lines 35438-35441)"

### 3. NON-BLOCKING. alx.term.son-of-god, `sources[0].locus` (new II.24 gloss)

Words: "God makes and creates first and alone one only, that through him as a medium all things might be brought to be, II.24"

Passage: npnf204 lines 47151-47156: "however, they say concerning Him, that ‘God willing to create originate nature ... makes and creates first and alone one only, and calls Him Son and Word, that, through Him as a medium, all things might thereupon be brought to be". Athanasius gives this as the Arians' saying, in the middle of arguing against it (lines 47150-47151: "How void of reason! however, they say concerning Him").

Why: the neighbor gloss in the same locus is marked ("Arian formula, ... II.19"). This one is not, so a reader of the locus may take it as Athanasius's own teaching. The spoken sentence is right: "They said God made him first and alone, so that all else could be made through him." Only the unspoken gloss lacks the "they say". The wording came from round 2's own suggestion.

Minimal fix: "the Arians say God makes and creates first and alone one only, that through him as a medium all things might be brought to be, II.24"

## Checks on each changed line

- **church-failure `text`.** "Origen wrote of a storm in Alexandria. He said God brought him out of Egypt." Lines 24727-24731 as in the table. God is now the agent, as in Origen. The locus (VI.1, 24727-24731) is unchanged and right. Next sentence, "The church remembered both men", still refers to Origen and his bishop.
- **gnostic-challenge `description`.** "The followers of Valentinus claimed knowledge as their own, as a class saved by nature." True to II.3 lines 32105-32108. "Basilides too spoke of a class saved by nature." True to IV.13 lines 39094-39096, where Clement links Valentinus's view with Basilides. "Kept" is gone. The sentence after ("Valentinus made death the work of the world's Maker") matches line 39097, "the origin of death is the work of the Creator of the world". The two `sources` loci (II.3, IV.13) already cover both sentences. `manifestations[0]` ("not a gift to a class saved by nature") agrees.
- **philonic-inheritance `description`.** "Eusebius tells that among the Greek teachings, Philo gave himself most to those of Plato and Pythagoras." Lines 10538-10541. "Among the Greek teachings" fairly scopes "philosophy and ... the liberal studies of foreign nations"; "gave himself most" fairly renders "particularly devoted his attention". The ranking over Scripture is gone. Eusebius gives it as a report ("he is reported"); "Eusebius tells" does not overstate that, as round 2 held. The locus (II.4, lines 10513-10541) is unchanged and covers it.
- **baptism `senses.informational`.** "Clement says baptism sheds light around the mind and frees the eye of the spirit to see God." In Paed. I.6, Clement calls baptism "the one grace of illumination" (line 19390) and says "knowledge springs up with illumination, shedding its beams around the mind" (lines 19393-19394), and that "we who are baptized ... have the eye of the spirit free ... by which alone we contemplate the Divine" (lines 19336-19338). In the text it is knowledge, rising with illumination, that sheds the beams. Naming baptism as the subject is fair synthesis, since Clement names baptism illumination in the same chapter. The locus "I.6-7" covers it. "He" and "it" are now clear.
- **catechetical-school `senses.evidential`.** "None of them names him head of the school." Checked the four writers: Jerome De viris 109 (npnf203 lines 41452-41464) names his learning and books, no school; Socrates IV.23 (Evagrius's words, npnf202 lines 13666-13672) and IV.25 (lines 13795-13840), no school; Palladius IV (line 211) says he "had never learned to read nor gone to school". True for all four.
- **son-of-god `senses.informational`.** "made the Son a creature, but not as one of the creatures" is an exact span of II.19, lines 46731-46732 ("He is a creature, but not as one of the creatures"). "They said God made him first and alone, so that all else could be made through him" fairly renders II.24, lines 47151-47156, and keeps the attribution. No ranking is left in Arian mouths. Line 47151 sits in Discourse II, section 24 (section 24 opens at line 47084; 25 at line 47164). Locus line numbers 43563-43566, 46730-46733, 47151-47156, 49729-49731 all exist.
- **hamartia `sources`.** See finding 1.
- **theosis `use_note.not_for[0]`.** "saying that humans become gods by nature or in their own right." True to the sources and now consistent with `evidential`. Origen: "all beyond the Very God is made God by participation in His divinity, and is not to be called simply God (with the article)" (anf09 lines 22543-22545); "other beings besides the true God, who have become gods by having a share of God" (lines 22566-22568). Clement: "how man may become God" (anf02 line 15350-15351). Athanasius: "that we might be made God" (record locus). All three say man is made God by gift or sharing; none says by nature or in one's own right. So the guard bars the one reading the sources deny, and no longer bars words the record itself voices. It agrees with `use_note.means` ("as far as a creature can ... the creature stays a creature") and with `false_friend` ("becoming a god (polytheism)"). The build thread's choice of option (b) over (a) is sound.
- **scripture-formative `sources` (Vita Antonii).** "1-3, 72 ... lines 31214-31266 and 32983." Line 31266: "went out and gave those things also to the poor"; line 32983: "although he had not learned letters". The `description` sentence "Antony never learned letters, yet he heard the Gospel read in church and gave up all he had" is now fully covered. The gloss in the parenthesis was not widened as round 2 offered, but nothing in it is false.
- **plague-nursing `sources[0].locus`.** Lines 41112-41113 hold §9 as quoted in the table. Line 41111 is blank. Right.
- **alexandria `thin_topics[1].note`.** Now ends "But their own words come only as others tell them." Matches round 2's fix word for word. The Didymus example is gone. Lines 62-63 and 73 ("We do not quote Didymus from his own books") now carry the Didymus limit on its true ground. The Palladius IV locus (line 32) still attributes "never learned to read" to Palladius, which is fair to line 211.
- **marriage `use_note.means`.** "here" added. Now matches `statement`. "marriage was good" stands on III.17, line 36950, as round 2 checked.
- **marriage `sources[0].locus`.** See finding 2.
- **clement-bee `use_note.means`.** "a bee who planted knowledge in souls from the prophets and apostles". True to lines 27493-27495 ("gathering the spoil of the flowers of the prophetic and apostolic meadow, engendered in the souls of his hearers a deathless element of knowledge"). Agrees with `reading_card.contributes` ("wide learning planted in hearers"). "Eusebius thinks it was Pantaenus" agrees with the Eusebius locus (V.11.2, "it seems to Eusebius").

No changed line adds a ranking, a universal, a staged scheme, or a causal or contrast link. No dash used as punctuation was added in the diff. The new spoken sentences are short and plain.

## Whole-record reads after the fixes

Each of the 13 changed records was read once whole. All parse as YAML front matter, and every `sources` entry in all 13 has exactly `source_id`, `locus`, `license`.

- church-failure, gnostic-challenge, philonic-inheritance, scripture-formative, plague-nursing, baptism, catechetical-school, clement-bee: the changed sentence agrees with every other field of its record.
- son-of-god: `informational` (a creature, not as one of the creatures, made first and alone) agrees with `false_friend`, `plain_meaning`, `use_note.means` and `not_for`, which deny "the highest creature" as guards.
- hamartia: the merge changed only `sources`; spoken fields untouched.
- theosis: see above; no field now contradicts another.
- alexandria: `thin_topics`, the thinness paragraph and the Didymus topic agree.
- marriage: `statement` and `use_note.means` now say the same limit.

Several other changed records still list one source id in more than one `sources` entry (church-failure, gnostic-challenge, scripture-formative, marriage, clement-bee, alexandria). Round 2 raised this only for hamartia, and these entries are outside the diff, so they are not findings here.

## What was searched

- Round 2 files: all 16 `Build/Ministry/Operations/Audits/alx_full_read_recheck_round2_part*_2026-12-20.md`, their verdict lines, tables, Findings sections and "same fault elsewhere" notes.
- `git log` (HEAD `59a98735`), `git diff --stat` and full `git diff 1dc50621 59a98735 -- records/alx`.
- The 13 changed records, read whole.
- Source texts opened at the cited lines: `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml` (22540-22570, 24724-24732); `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` (15347-15352, 18744-18745, 19325-19345, 19386-19398, 21135-21137, 27488-27496, 32100-32118, 35134-35142, 35434-35442, 39090-39100); `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` (10530-10545, 41110-41114); `cic/texts/npnf204_athanasius-select-works-letters.xml` (31214-31268, 32980-32986, 46726-46734, 47084, 47097, 47140-47164); `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` (41450-41466); `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` (13660-13680, 13795-13840, searched for "school", "Didymus", "catechet"); `cic/texts/palladius_lausiac-history_clarke1918.txt` (grep "Didymus"; line 211).
- grep for section markers in npnf204 Discourse II (sections 20-29) to place line 47151; grep for Greek spans in anf02 lines 35400-35450; grep for "shedding its beams", "eye of the spirit", "grace of illumination" in anf02.
- A local YAML parse of the 13 records' front matter to check `sources` keys and repeats.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Verdict: pass, nothing blocking. Both round 2 blocking findings are confirmed fixed. The three non-blocking findings all concern `sources` locus text, which the voice does not speak; each was applied as the reviewer worded it (a closing bracket in `alx.term.hamartia`, "in Greek" in `alx.limit.marriage`, "the Arians say" in `alx.term.son-of-god`). Those three locus edits are cosmetic and went to no further review; this was the third and last round the cap allows. The records of the alx full read stand at Cleared review. Nothing here is Frozen; that is the project lead's to assign.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
