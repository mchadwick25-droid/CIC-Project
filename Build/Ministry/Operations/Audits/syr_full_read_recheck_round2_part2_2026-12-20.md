# syr full-read fix pass: independent recheck, round 2, part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `e6f81dc3`, round 1 state `db7a083a`, base `aeb86dcd`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking)

Both round 1 blocking findings are fixed in every field where the fault stood. All five round 1 non-blocking findings were applied, four in other words; each outcome is true to its passage. syr.dw.doubt now agrees with syr.demo.room-for-doubt. No dates were listed to restore, and no year or span changed in any of the eight records between `aeb86dcd` and `e6f81dc3`.

## Table of round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Blocking: "known only from a chronicler's line" said of the whole Edessa church | syr.dw.remains, `use_note.means` | yes (as worded) | Chronicle of Edessa, `chronicle-of-edessa_cowper.txt`, lines 53, 67, 75, 79, 101 |
| 2 | Blocking: "only prying scrutiny ... was warned against" | syr.dw.doubt, `text`, `positions[2]`, `use_note.means` | yes (all three fields) | Aphrahat Dem I, `npnf213`, lines 24960-24972 |
| 2 (part 11) | Blocking: syr.dw.doubt against syr.demo.room-for-doubt | syr.dw.doubt | yes; the two now agree | same lines; Pearl Hymn I.3 and IV.1-3, `npnf213`, lines 21830-21838, 21990-22014 |
| 3 | Non-blocking: songs and letters read as crossing the two empires | syr.dw.cost-distance, `text` | partly; `text` fixed, `positions[1]` keeps "shared texts ... across borders" (finding 1 below) | Sozomen III.16, `npnf202`, lines 32101-32102; Aphrahat Dem I.1, `npnf213`, lines 24590-24596 |
| 4 | Non-blocking: "Our city" for Habib | syr.dw.cost-distance, `text` | yes (as worded) | `anf08`, lines 64834-64836 |
| 5 | Non-blocking: say the founding story's "read not any others" | syr.dw.reading, `text` | yes (other words) | `addai_doctrine-of-addai.txt`, line 79 |
| 6 | Non-blocking: thin `text`; `tensions` repeated `positions[0]` | syr.dw.remains, `text`, `tensions` | yes (other words); see finding 2 for a new wording issue | Chronicle of Edessa, lines 67, 101 |
| 7 | Non-blocking: resurrection voiced as Dem XXI's answer | syr.dw.suffering, `text`, `positions[2]`, `use_note.means`, `sources` | yes (all four) | Dem XXI.8, `npnf213`, lines 27634-27637; Dem VIII.25, lines 26840-26841 |
| Ruling | Aphrahat VI.4 entry, no change needed | syr.dw.cost-distance | no change, as ruled | n/a |
| Ruling | "lighter" fair | syr.dw.cost-distance | unchanged, as ruled | n/a |
| Ruling | `positions[2]` readability, not truth | syr.dw.was-jesus-god | unchanged (record untouched this round) | n/a |
| Build-thread note | `tensions` carried "modern", "attested", "record's" | syr.dw.doubt, `tensions` | yes | n/a |
| Dates | None listed | all eight | n/a; `years` unchanged on all eight since `aeb86dcd` | `git diff aeb86dcd e6f81dc3` |

## Checks on each fix

- syr.dw.remains, `use_note.means`: now "We say the Edessa church the flood destroyed is known only from one chronicle line, and that our texts are what we can show." True. The flood entry is one line (line 53: "And they destroyed the temple of the church of the Christians").
- syr.dw.remains, `text`, new: "A later city chronicle does date some of them: the church Bishop Conon founded, and the great house of baptism." Line 67: "In the year 624, Conon the bishop laid the foundations of the Church of Edessa"; line 101: "The year 681, was built the great Beth-ma'amuditho (House of Baptizing) of Edessa." "Later" holds: the vendored file's header gives "Anonymous (Syriac, composed c. 540s CE)". See finding 2 on how it names the chronicle.
- syr.dw.doubt, `text`: "Our sage did warn against doubt. He tells how Simon began to sink when he doubted. We also distrusted the prying scrutinizer..." Lines 24963-24972: "when in respect of his faith he doubted, and began to sink"; "Doubt ye not, lest ye sink down in the midst of the world, even as Simon when he doubted began to sink in the midst of the sea." "Also" avoids a ranking. `positions[2]` "prying dissection of God was warned against, and so was doubt" and `means` "our teachers warned against doubt and against prying into God" both hold; the plural is fair because two teachers give the two warnings (Aphrahat above; Ephrem, Pearl IV.1, line 21992: "more doth that prying blind. the faith"). The Dem I locus now carries lines 24960-24972; the span "when in respect of his faith he doubted" matches line 24963 exactly.
- Agreement with syr.demo.room-for-doubt (as it stands at HEAD): the demo says "He did warn against doubt. He tells how Simon began to sink when he doubted. Our poet warned against prying into God". The doctrinal witness says the same two warnings from the same two teachers. No sentence in either now limits the warning to prying alone. They agree.
- syr.dw.doubt, reworded `positions[0]`: "faith is a building that grows over a life; being unfinished is its normal state". Same claim as before, and it matches the `text` ("A building is not finished in a day").
- syr.dw.doubt, `tensions`: "the inner experience of doubt as later readers know it is not a story our writers tell". Matches the `text` limit and `not_for[0]`; "modern", "attested" and "record's" are gone.
- syr.dw.cost-distance, `text`: "Syrians sang our poet's songs." Sozomen III.16, lines 32101-32102: "From that period the Syrians sang the odes of Ephraim". "Our sage answered a friend's letter by writing his teaching." Dem I.1, lines 24590-24596: "I have received thy letter, my beloved ... I will write to thee." "Friend" for "my beloved" is fair. "Edessa remembers its own martyrs too, like Habib the deacon in the days of Licinius." Lines 64834-64836: "in the days of Cona, bishop of Edessa, Licinius made a persecution against the Church".
- syr.dw.cost-distance, reworded `positions[1]`: "shared practice and shared texts held our people together across borders". Only "a scattered people" became "our people". See finding 1.
- syr.dw.reading, `text`, new: "Our founding story named the books to read in the churches, and said to read no others. It had the Law, the Prophets and the Gospel read every day before the people." Line 79: "But the Law, and the Prophets, and the Gospel, which ye read every day before the people, and the Epistles of Paul ... these Books read ye in the churches of Christ, and with these read not any others". True. The book is used for the community's self-understanding, as round 1 ruled.
- syr.dw.suffering, `text`: "He was with it, and it received a great reward. Our sage taught that the dead will rise." Lines 27635-27637: "I will instruct thee about the persecuted, that they have received a great reward"; line 26840: "have no doubt as to the Resurrection of the dead". The new wording no longer ties resurrection to persecution. `positions[2]` and `use_note.means` say the same. The XXI.8 and VIII.25 loci point to the right lines and the right divisions (headings at lines 27414 and 26376). The source record syr.source.aphrahat-select-demonstrations lists VIII among its demonstrations. The removed body was a non-spoken note; its removal is not a finding.

Whole-record reads: cost-distance, doubt, reading, remains and suffering read through cleanly after the fixes, apart from the two findings below. `sources` on all eight records: every entry has exactly `source_id`, `locus`, `license`; no duplicates (doubt cites the same Aphrahat source twice with different loci, which is not a duplicate). `use_note.status` is provisional on every record whose spoken fields changed. No "modern", scholar's name or post-window year in any spoken field. syr.dw.was-jesus-god, syr.dw.failures and syr.dw.jesus did not change in this round.

## Findings

### 1. NON-BLOCKING. syr.dw.cost-distance, `positions[1]`: round 1 finding 3 fixed in `text` but not here

Words: "shared practice and shared texts held our people together across borders"

Round 1 finding 3 found that songs and letters passing between the two empires "is told nowhere". The fixer rewrote the `text` so that it no longer says so ("Syrians sang our poet's songs. Our sage answered a friend's letter by writing his teaching."). This `positions` line, reworded in the same round for readability, still says shared texts held the people together across borders. The passages the record gives for texts are the same two round 1 tested: Sozomen III.16 (`npnf202`, lines 32101-32102, "From that period the Syrians sang the odes of Ephraim"), which speaks of Syrians on the Roman side, and Aphrahat Dem I.1 (`npnf213`, lines 24590-24596, "I have received thy letter, my beloved"), one letter. Neither shows texts crossing the border. What the record does show crossing is the name (Bardaisan locus "wherever we are... the one name") and practice. `use_note.means` already says it that way: "one name and one practice held us together".

Fix: "shared practice and one name held our people together across borders"

### 2. NON-BLOCKING. syr.dw.remains, `text`: one chronicle named three ways

Words: "the church the flood destroyed lives only in a chronicler's line. A later city chronicle does date some of them ... A short city chronicle was drawn out of real archives."

All three refer to the one Chronicle of Edessa (the flood entry at line 53, Conon at line 67, the house of baptism at line 101 are in the same file). Read in order, "A later city chronicle" sounds like a second, later chronicle beside the "chronicler's line", and "A short city chronicle" like a third. The `tensions` line says it rightly: "other Edessa buildings only by their dates in that chronicle". Nothing is false, but a reader can count three sources where there is one.

Fix: "That same chronicle does date some others: the church Bishop Conon founded, and the great house of baptism."

## For the build thread (outside my set; not findings here)

- syr.demo.suffering, `exchange` (lines 48-49): "God's answer was not a promise of exemption. It was presence, and resurrection after." syr.dw.suffering no longer voices resurrection as Dem XXI's answer; it now says the persecuted "received a great reward" (`npnf213`, lines 27635-27637) and, separately, that the sage taught the dead will rise. The demo still ties the two. The syr.dw.suffering fixer noted this and left it for the demo's holder.
- syr.demo.room-for-doubt, new Pearl `sources` locus: "thou art like the faith which the heretics have broken in pieces" is given as the hymn's words, but lines 22011-22012 of `npnf213` read "thou art like the faith which with the heretics perishes, seeing they have broken it in pieces". The spoken sentence ("as if a pearl could be broken to take a piece of it") is fair to line 22011 ("if a man would break thee to take a part from thee"). Only the locus wording is off.

## What was searched

- The round 1 part 2 review in full; finding 2 of the part 11 review.
- `git diff db7a083a e6f81dc3` for all eight records and syr.demo.room-for-doubt; `git diff --name-only` for the round; `git diff aeb86dcd e6f81dc3` for every `years` line and any digit change in the eight records (only line numbers in a locus changed).
- The "Round 1 review fixes" section of each record's notes file in `records_full_read_2026-12-20/syr/`.
- Passages opened: `npnf213` lines 24584-24598 (Dem I.1), 24958-24974 (Dem I, doubt), 27412-27416 and 27630-27640 (Dem XXI heading and XXI.8), 26374-26378 and 26836-26843 (Dem VIII heading and VIII.25), 21828-21840 (Pearl I.3), 21988-22016 (Pearl IV.1-3); `npnf202` lines 32096-32103 (Sozomen III.16); `anf08` lines 64832-64837 (Habib); `addai_doctrine-of-addai.txt` line 79 in full and a search for "built", "house of", "church"; `chronicle-of-edessa_cowper.txt` header (lines 1-20) and lines 45-55, 67, 75, 79, 101.
- The source record syr.source.aphrahat-select-demonstrations, `work` line, for Dem VIII.
- A parse of each record's front matter for `sources` keys, duplicates, `use_note.status` and body; a search for "modern" and "scholar" in the five changed records.
- Whole reads at HEAD of syr.dw.cost-distance, syr.dw.doubt, syr.dw.reading, syr.dw.remains, syr.dw.suffering, syr.demo.room-for-doubt, and lines 45-52 of syr.demo.suffering.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
