# Desert full-read fix pass: independent review, round 2 (targeted recheck), part 16

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`. Round 1 file: `desert_full_read_review_round1_part16_2026-12-20.md`. Records: the eleven quote records in assignment D16.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

The round changed six of the eleven records: ladder-from-compunction, melania-to-the-governor, monks-like-hyenas, never-kneel-saturday-to-sunday, no-one-seize-the-hand, origen-to-gregory-handmaidens. The other five (in-real-experience-and-feeling, moses-sins-run-out, never-held-communion-with-the-schismatics, origen-on-the-sinning-brother, pachomian-rule-opening-superscription) have no diff between `e9c840b9` and `2cec904c`, and round 1 asked nothing of them. Of the other round 1 parts, only part 4 (its finding 10) names one of my records, and that finding asks for a change in desert.term.penthos and desert.term.puritas-cordis, not in desert.quote.ladder-from-compunction. Neither is in my set.

## Round 1 items and whether they were fixed

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | BLOCKING, ranking "its best-remembered figure" | origen-to-gregory-handmaidens | yes | npnf204 lines 32983-32984 (Vita 72), 33570-33574 (Vita 93) |
| F2 | Non-blocking, universal "the desert did not work from that idea" | origen-to-gregory-handmaidens | yes, in other words (see new finding 1) | npnf202 lines 17670-17682 (Socrates VI.7) |
| F3 | Non-blocking, short line ranges in Conferences locus | never-kneel-saturday-to-sunday | yes | npnf211 lines 44952-44976, 45305-45318 |
| F4 | Non-blocking, "gives every man a mat" | no-one-seize-the-hand | yes | Schodde line 200 |
| F5 | Non-blocking, "calls some monks brothers" | monks-like-hyenas | yes | Schodde line 224 |
| F6 | Non-blocking, over-shrink on Melania's dress | melania-to-the-governor | yes | Budge vol. 1 lines 1149, 1151 |
| F7 | Non-blocking, Gaul dropped from not_for | ladder-from-compunction | yes, in other words | npnf211 lines 16433-16436, 16518-16523 (Institutes preface) |
| F8 | Non-blocking, consistency with desert.term.penthos | ladder-from-compunction | no change asked in this record; left for the build thread | n/a (term record outside this set) |
| D1 | Date to restore, "second-century" | never-kneel-saturday-to-sunday | yes | `git diff d958f510 2cec904c`; npnf211 endnote lines 17743-17747 |

Round 1 rulings: none found a spoken sentence faulty. The ruling on the never-kneel `divergence_note` offered an optional addition for the project lead (not a spoken field); not acted on, and not a finding. The moses-sins-run-out body item was for the build thread; the record is unchanged, so it is not checked here.

## Checks, item by item

- **F1, origen-to-gregory-handmaidens, `modern_lens_note`.** New: "Antony, whose name was known far beyond Egypt, had not learned letters." Vita 93, npnf204 lines 33572-33573: "from whence into Spain and into Gaul, how into Rome and Africa, was the man heard of who abode hidden in a mountain". Vita 72, lines 32983-32984: "although he had not learned letters". The ranking is gone. The `sources` entry for the Vita now adds "SS93 (he was heard of in Spain, Gaul, Rome and Africa; lines 33570-33574)", which matches. Fixed.
- **F2, same field.** New: "most of the desert did not work from that idea, though the more learned monks held to Origen." Socrates VI.7, npnf202 line 17670: "the greater part of whom were quite illiterate"; lines 17679-17681: "Such as had a cultivated mind indeed were not beguiled by this plausibility, and therefore still adhere to Dioscorus and Origen". The universal is narrowed and the words are true to the passage. The new `sources` entry (`desert.source.socrates-historia-ecclesiastica`, `kind: vendored`, `license: public-domain`) is well formed; the cited lines fall in the chapter titled "Dissension between Theophilus Bishop of Alexandria and the Monks of the Desert" (line 17563). The added clause raises one new point of consistency (new finding 1).
- **F3, never-kneel-saturday-to-sunday, `sources`.** Locus now "lines 44952-44976 and 45305-45318". Line 44952 opens Conference XXI.11 ("Chapter XI. An inquiry why in Egypt they do not fast"). Lines 44975-44976: "we had never seen this custom so carefully observed in the monasteries of Syria". Line 45314: "the bending of the knees is a sign of penitence and mourning". Lines 45317-45318: "out of reverence for the Lord's Resurrection". Fixed.
- **F4, no-one-seize-the-hand, `modern_lens_note`.** New: "It allows washing in sickness, and each man has his couch and his mat." Schodde line 200: "let no one sleep outside of his couch" and "let no one spread upon his couch anything except the mat alone". The clause now states what each man has, not a gift. Fixed.
- **F5, monks-like-hyenas, `modern_lens_note`.** New: "When the homily says some monks abide with their brethren only \"as far as their names are concerned\"". Schodde line 224: "those monks who abide with their brethren of the association as far as their names are concerned". The quoted span is exact and the frame is now right. Fixed.
- **F6, melania-to-the-governor, `modern_lens_note`.** New: "She had dressed as one of her servants to carry food to the exiled bishops, and he did not know she was of noble rank." Budge line 1149: "twelve holy bishops" sent "into exile to Palestine and Caesarea", and she "used to clothe herself in the garment of one of her servants, and carry unto them late in the evening the food which they needed". Line 1151: "being unaware that she was a woman of noble rank". The pluperfect keeps the order true (the dressing came before the arrest). "poor garb and estate" in the next sentence now has its ground. Fixed. Read whole, the note is consistent.
- **F7, ladder-from-compunction, `use_note.not_for`.** New: "the Egyptian elders' own words, when Cassian later wrote in Latin for Gaul what Abbot Pinufius told a new monk". Institutes preface, npnf211 lines 16433-16434: "you are anxious that the institutions of the East and especially of Egypt should be established in your province, which is at present without monasteries"; lines 16521-16522: "a new establishment in the West, in the parts of Gaul". "later" stands on IV.32 (round 1 cited lines 19711-19715: "This old man, then, we afterwards diligently sought out in Egypt ... an exhortation which he gave in our presence"), since the Institutes were written after that visit. The added preface locus is on the Institutes entry, whose source is the same file. This matches the world's shared shape ("Cassian wrote in Gaul ... may stand"). The fixer's own words in place of Gennadius are true. Fixed. Read whole, the record is consistent.
- **F8.** No change asked in this record. Not re-raised.
- **D1, never-kneel-saturday-to-sunday, `modern_lens_note`.** At `d958f510`: "it traces back to ordinary second-century Christian custom". Now: "The English editor's note also points to Tertullian and Irenaeus for the same second-century custom in the wider early church." The century stands again. No vendored ancient text contradicts it: the endnote (npnf211 lines 17743-17747) says "That this was the rule of the primitive Church is shown by Tertullian ... And even earlier, in a fragment of Irenaeus". Whether the date may be voiced is the project lead's question. Not a finding. Read whole, the record is consistent; the `not_for` ("when Abbot Theonas says earlier teachers taught it") and `prefer_instead` agree with the note.

## Findings

1. **desert.quote.origen-to-gregory-handmaidens, `modern_lens_note`. NON-BLOCKING (new link in a changed sentence; self-consistency).**
   Words: "Origen is saying that reading scripture WELL can use tools, geometry and astronomy among them. On this world's own account, most of the desert did not work from that idea, though the more learned monks held to Origen."
   Passage: Socrates VI.7, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 17671-17673: "he advised them not to give heed either to Dioscorus or to his brothers, inasmuch as they affirmed that God had not a body"; lines 17679-17681: "Such as had a cultivated mind indeed were not beguiled by this plausibility, and therefore still adhere to Dioscorus and Origen".
   Why: Read in its place, the clause suggests the learned monks worked from Origen's idea about geometry and astronomy. Socrates has them hold to Origen on whether God has a body, not on the use of learning to read Scripture. The record's own `divergence_note` says "Nothing in this world's material shows a desert ascetic reading this letter or holding this view", and its first `not_for` bars "a desert monk's view". The words are true to Socrates, so this is not blocking. Round 1 offered nearly this wording.
   Minimal fix: "On this world's own account, most of the desert did not work from that idea. The more learned monks did hold to Origen, but on whether God has a body."

## What was searched

- `git diff --name-only e9c840b9 2cec904c -- records/desert`, filtered to the eleven ids; `git diff e9c840b9 2cec904c` for the six changed records; `git diff d958f510 2cec904c` for never-kneel-saturday-to-sunday (the date).
- Each changed record read whole at HEAD. The "Round 1 review fixes" section of all eleven notes files (five have none, matching no change).
- `grep` of every round 1 review part for each of the eleven ids; only part 4 line 84 names one (ladder-from-compunction), as context for term-record findings.
- Passages opened: npnf211 lines 16428-16440, 16515-16525, 17735-17750, 44950-44978, 45303-45320; npnf204 lines 33568-33575; npnf202 lines 17563-17564 (chapter title), 17666-17684; Budge vol. 1 lines 1147-1152; Schodde lines 200 and 224.
- Source record `desert.source.socrates-historia-ecclesiastica`: `kind: vendored`, edition names the npnf202 file. Not cited in origen-to-gregory-handmaidens at `d958f510`; the new entry is of vendored kind, so it is not a finding.
- `sources` entries in the six changed records: no duplicate, none missing `source_id` or `locus`, every `license` line on a vendored public-domain source.
- I ran no engine command, quote checker or model call.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
