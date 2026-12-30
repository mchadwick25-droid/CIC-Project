# alx full-read fix pass: recheck, round 2, part 1 (doctrinal witness records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`, round 1 state `ef6f6dd8`, base `6a47f10f`.

Records: alx.dw.apostolic, alx.dw.church-failure, alx.dw.doubt, alx.dw.jesus, alx.dw.one-church, alx.dw.record, alx.dw.resurrection, alx.dw.suffering, alx.dw.was-jesus-god.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 6 of 6 round 1 findings fixed; 2 of 2 cross-set items fixed; 0 dates to restore)

## Round 1 items and their state

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 | alx.dw.apostolic | `text` "kept by custom" | yes | Stromata I.1, anf02 lines 27352-27356; grep of the record: "custom" now stands only in the `sources` locus, which describes I.1 truly |
| R1-2 | alx.dw.church-failure | `text` add Origen's leaving | yes (see finding 1 on the verb) | Commentary on John VI.1, anf09 lines 24726-24731; new `sources` entry for alx.source.origen-comm-john |
| R1-3 | alx.dw.record | `positions[2]` "It favors the educated" | yes | record's own `text` ("The majority who could not write left almost nothing") |
| R1-4 | alx.dw.was-jesus-god | `tensions[1]` did not parse | yes | read whole; one double-quoted YAML line, parses |
| R1-5 | alx.dw.suffering | `text` "Origen insists" | yes | Philocalia XXVII, origen_philocalia_lewis1911.txt line 436 ("And so we think") |
| R1-6 | alx.dw.doubt | `text` "his own searching as discussion" | yes | De Principiis I.6.1, anf04 lines 24234-24236 ("These subjects") |
| X-a | alx.dw.doubt | `text` three-days sentence, "not a condemnation" | yes | Eusebius VII.24.3, 6-7, npnf201 lines 41301-41303, 41343-41359; chapter heading "Nepos and his Schism." n="XXIV" at line 41227 |
| X-b | alx.dw.was-jesus-god | `text` "first and highest creature"; Contra Arianos `sources` entry | yes | Contra Arianos II.19, npnf204 lines 46729-46733; II.69, lines 49673-49675; II.70, lines 49729-49730; Discourse II div at line 45720 |
| Dates | all nine | none listed | n/a | `git diff 6a47f10f 310dbeba` on all nine files: no year or span removed or changed |

No ruling in round 1 found a spoken sentence faulty, so there are no rulings to recheck.

## Findings

1. NON-BLOCKING. alx.dw.church-failure, `text`, new sentence: "Origen wrote of a storm in Alexandria that brought him out of Egypt." Passage: Origen, Commentary on John VI.1, cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 24726-24731: "We proceeded as far as the fifth volume in spite of the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt, that God delivering us who led His people forth from there." In Origen's words the storm is what he came through, and God is the one who brought him out. The record makes the storm the agent of "brought him out." That shift is small, and the storm as the occasion of his leaving is a fair reading. But "brought out" is Origen's verb for God's act, so the sentence leans his words a little. This wording came from the round 1 reviewer's own suggested fix, so the fixer is not at fault. Minimal fix: "Origen wrote of a storm in Alexandria. He said God brought him out of Egypt."

## New and changed sentences checked

- alx.dw.apostolic `text`: removal only. The remaining sentence claims only that these were the practice. Fair.
- alx.dw.church-failure `sources`: new entry alx.source.origen-comm-john, locus VI.1, lines 24727-24731. The lines exist and hold "storm in Alexandria" (line 24727) through "we were brought out of Egypt" (line 24729). The locus's quoted words match. Entry has exactly `source_id`, `locus`, `license`. `text`: see finding 1.
- alx.dw.doubt `text`: "On some hard questions, Origen marked his searching as discussion, not fixed teaching." Matches I.6.1 ("These subjects ... in the manner rather of an investigation and discussion, than in that of fixed and certain decision"). "the bishop called their elders and teachers together. He sat with them for three days, from morning till evening, and they looked into the question in the open." Matches lines 41346-41350 ("I called together the presbyters and teachers of the brethren in the villages ... I exhorted them to make a public examination of this question") and 41353-41354 ("sitting with them from morning till evening for three successive days"). "Elders" for "presbyters" is fair. The dropped contrast "not a condemnation" was right to drop: lines 41301-41302 say "Dionysius opposes this in his books on the Promises," and line 41355 says he "endeavored to correct what was written in it." The new sentence adds no contrast and no outcome. It agrees with `positions[2]`, `use_note.means`, alx.story.arsinoite-conference and alx.contested.allegory-from-within. `sources` VII.24 locus: lines exist; its words ("schisms of entire churches", "presbyters and teachers", "public examination", "from morning till evening for three days", "books on the Promises") match the passage.
- alx.dw.record `positions[2]`: wording only; agrees with `text`.
- alx.dw.suffering `text`: "Origen says" is true to "we think." The quoted span "never inflicted to injure the sufferers" and "always to do them good" match line 436.
- alx.dw.was-jesus-god `text`: "When Arius taught that the Son was a creature, though not as one of the creatures". Lines 46729-46732: "the answers, which they returned to Alexander ... They wrote thus: 'He is a creature, but not as one of the creatures". Athanasius gives this as the Arian party's answer to Alexander, and his note points to Arius's own letter, so naming Arius is fair. The ranking "highest" is gone. `sources`: new entry alx.source.athanasius-contra-arianos (record exists at records/alx/source/). II.19 lines exist (46728 is the blank line before the paragraph; the formula is on 46731-46732). II.69 at 49673-49675: "if the Son were a creature, man had remained mortal as before, not being joined to God." II.70 at 49729-49730: "man had not been deified if joined to a creature, or unless the Son were very God." These carry the unchanged "only God can join us to God." Entry has exactly the three keys. `tensions[1]`: parses and says what it meant.
- No new modern name, the word "modern", or a year after the window entered any emic field. No new ranking, universal, staged scheme or link, apart from the small agent shift in finding 1.
- All nine records parse; every `sources` entry has exactly `source_id`, `locus`, `license`; no duplicate entries.

## Self-consistency

Each changed record (apostolic, church-failure, doubt, record, suffering, was-jesus-god) was read whole after the fixes. No field now contradicts another. Clement on who has knowledge does not come up in any of the nine records.

## What was searched

- The round 1 review file; `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` on the nine records; the "Round 1 review fixes" sections of the nine notes files.
- npnf201 lines 41227 and 41295-41385 (Eusebius VII.24); npnf204 lines 45720, 46715-46740, 49660-49680, 49711, 49715-49735 (Contra Arianos II); anf09 lines 24715-24740 (Commentary on John VI.1).
- The six changed records read whole; a grep of all doctrinal witness records for "custom", "insists", "greatest", "highest creature", "first and highest"; a grep of records/alx for "three days" and "storm" for consistency.
- A YAML parse of all nine records for the `sources` key shape and duplicates.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
