# Desert full-read fix pass: targeted recheck, round 2, part 6

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.

VERDICT: PASS (0 blocking, 0 non-blocking; 8 round 1 findings fixed, 0 dates to restore)

## Records rechecked

| Record | Changed this round | Result |
|---|---|---|
| desert.force.martyrdom-unavailable | yes | Pass |
| desert.force.melitian-rivalry | yes | Pass |
| desert.force.oral-to-written-shift | yes | Pass |
| desert.force.origenist-controversy | yes | Pass |
| desert.force.scriptural-address | license line only | Pass |
| desert.force.village-ascetic-culture | no | Pass |

All six are etic. None has a `use_note`. Every body is empty.

## Round 1 findings, faulty rulings and dates

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | martyrdom-unavailable | manifestations[1], "same words" for tombs and fort (blocking) | yes | npnf204 line 31584 (Life 13, the fort): "nor was he wearied with the contest"; Life 46, lines 32370, 32374: "contend", "in their contest" |
| 2 | martyrdom-unavailable | description, "He grieved" (non-blocking) | yes | Life 46, lines 32385-32386: "he seemed as one grieved that he had not borne his witness"; Life 47, lines 32396-32400: "when at last the persecution ceased ... was there daily a martyr to his conscience" |
| 3 | melitian-rivalry | description, "The reason is Athanasius" reached the sayings (blocking) | yes | Life 68 and 89 only (lines 32909, 33452); "melit/meleti" 0 times in anan-isho_paradise-v2-sayings_budge1907.txt. The cause now speaks only of "the Life's silence" |
| 4 | melitian-rivalry | Socrates I.27 outside the source record's scope (non-blocking) | yes, in other words | Socrates entry removed; the sentence now rests on Bell, whose source record scope is Part II, "The Meletian Schism". See below |
| 5 | oral-to-written-shift | description, universal "A saying was given" (non-blocking) | yes | Budge sayings lines 170, 468 (requests); lines 604, 926 ("Mother Sarah used to say") |
| 6 | oral-to-written-shift | manifestations[1], "surviving thin", "male-authored" (non-blocking) | yes, in other words | "the ammas' sayings, few beside the many sayings of the fathers"; Sarah at Budge lines 604, 620, 926, 1210, 1524, 2438 |
| 7 | origenist-controversy | description, link to Evagrius's circle removed (blocking, over-removal) | yes, in other words | Palladius X line 241, XI line 251, XII line 257, XXIV line 365; Sozomen VI.30 lines 39609-39652 |
| 8 | origenist-controversy | description, "We have no first-hand account" (non-blocking) | yes | Cassian X.2, npnf211 lines 35995-36001 |
| R | melitian-rivalry | ruling: `name` "doctrinally distinct" is a stretch | not a finding | `name` is left for the lead by rule |
| D | all | Dates to restore | none listed | Round 1 listed none. The years 303-311/313, c. 311-313, 399, 400, January 399 and "up to a century or more" stand as at `d958f510` |

## Checks of each new or changed sentence

1. martyrdom-unavailable, manifestations[1]: "At the fort he is not 'wearied with the contest'. Athanasius uses the same word, contest, for the martyrs." Line 31584 sits in Life 13 (the fort; section 13 opens at line 31572), and the span matches. Life 46, line 32374, has "in their contest". True. The tomb scene is no longer said to use the word.
2. martyrdom-unavailable, description: "He seemed grieved that he had not borne his witness. When the persecution ended, he became daily a martyr to his conscience." Both match Life 46-47 (lines 32385-32386, 32396-32400). The new Vita locus (Life 47, lines 32396-32400) is right. "Athanasius links this to martyrdom once, for Antony alone" still stands, so OG-51 is kept. The absence of Piamun's "living martyrs" is the lead's matter (part 1, line 78), not a finding.
3. melitian-rivalry, description: "Our Life of Antony says almost nothing of Melitian monks as a live, named rival. The sayings we tell do not name them at all. We read the Life's silence as maybe meaningful, not neutral. The reason is Athanasius." The limit is true (counts above) and said in the community's words, not an archivist's. The cause now rests only on the Life, which Athanasius wrote.
4. melitian-rivalry, "He fought the Melitians hard, and they brought charges against him" (unchanged words, new anchor). Bell, bell_jews-christians-egypt-meletian-papyri_1924.txt, lines 3617-3618: "the Meletians brought forward an accusation"; lines 3629-3630: "The Meletians and their allies the Eusebians soon brought two charges against him"; lines 3681-3683: "these charges were not baseless, and we are probably justified in assuming that after each frustrated offensive of his enemies Athanasius allowed himself the luxury of reprisals". Callistus's letter, lines 4691-4704: "the adherents of Athanasius ... they beat them and made them all bloody"; "For what reason did you admit the monks of the Meletian party into the hostel?". The sentence is fair synthesis. Naming Bell in an etic record's locus is allowed.
5. melitian-rivalry, new Bell locus spans: "brought forward an accusation" region (3615-3631), reprisals (3676-3692) and Callistus (4686-4740) all exist and say what the locus says. "confine their bishops" fits lines 4727-4731 ("he carried off a Bishop of the Lower Country and shut him in the Meat Market"; "Heraiscus too has been confined in the Camp").
6. oral-to-written-shift, description: "Many sayings were given to those who asked for a word, at one moment of their own need." True to Budge lines 170, 178, 344, 372, 468.
7. oral-to-written-shift, manifestations[1]: "the ammas' sayings, few beside the many sayings of the fathers". True. No archivist wording is left. It agrees with the world's shape that Sarah has more than one saying.
8. origenist-controversy, description: "No monk of the semi-anchoritic strand tells first-hand how they lived through the expulsion." True on the round 1 search (Lausiac History, Budge sayings, Cassian X.2).
9. origenist-controversy, description: "So he never saw the fight that later scattered the Tall Brothers. Two of them, Ammonius and Dioscorus, had been his companions in the desert." Palladius X, line 241, names Dioscorus and Ammonius among "the (Tall) Brethren". XI, line 251: "To him the blessed Evagrius ... gave testimony". XII, line 257: "Dioscorus the Bishop, at that time a priest of Mount Nitria, took us----the blessed Evagrius, that is, and me". XXIV, line 365: "the holy Ammonius and Evagrius and their companions". Sozomen VI.30, line 39652: "the wise Evagrius formed an intimacy with him" (Ammon). "companions" is fair. Dropping "close" is right, since only Ammon is called an intimate. This agrees with the world's shape that "his circle" may stand.
10. origenist-controversy, new sources: Palladius entry (chapters X, XI, XII, XXIV at lines 241, 251, 257, 365, checked against the chapter heads at lines 239, 247, 255, 363) and Sozomen entry (VI.30, lines 39609-39652, inside the source record's stated scope "VI.28-31"). Both are vendored, public-domain, with source_id, locus and license.

## License lines

- apophthegmata-patrum entries in martyrdom-unavailable, melitian-rivalry, oral-to-written-shift and scriptural-address now carry `license: public-domain`. The source record is vendored, Budge 1907, public domain.
- evagrius-praktikos entry in oral-to-written-shift carries `license: cc-by-4.0`. Right.
- Bell entry in melitian-rivalry carries `license: public-domain`, as its source record gives for the United States.
- nepheros-archive and brakke-athanasius entries in melitian-rivalry carry no license line, as at the base. Not malformed.
- No duplicate entry and no entry missing `source_id` or `locus` in any of the six. No new entry cites an unvendored-kind source record (Socrates is vendored kind; its entry was added in the first pass and taken out this round, so the record matches the base on that count).

## Findings

None.

## For the build thread (not findings)

- The notes file for melitian-rivalry says the fixer "added 'license: in-copyright-consultation'" to the nepheros-archive and brakke-athanasius entries. The record at `2cec904c` has no license line on either. The record is right by this world's rule. The notes line is out of step with the record.
- The notes file for martyrdom-unavailable calls line 31584 "Life 9, the fort scene". It is Life 13. The record's own locus says SS12-13, which is right.
- The fixer of melitian-rivalry asks the lead whether the Socrates source record's scope line should be widened to I.27. That stays with the lead.

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for all six records; each changed record read whole; each notes file's "Round 1 review fixes" section.
- Round 1 part 6 review in full; mentions of these six records in round 1 parts 1 and 7 (part 1 line 78, the lead's Piamun question; part 7 line 109, "fabricate" wording, now gone with the Socrates locus).
- Life of Antony, npnf204 lines 31560-31590 (Life 13), 32362-32402 (Life 46-47); every "contest" and "contend" from line 30980 to 33600.
- Bell, lines 3612-3634, 3672-3695, 4684-4765.
- Palladius, Lausiac History, lines 239-257, 363-365, and the chapter heads from line 235 to 367.
- Sozomen VI.30, npnf202 lines 39607-39655.
- Source records for apophthegmata-patrum, evagrius-praktikos, bell-jews-christians-egypt, palladius-lausiac-history, sozomen-historia-ecclesiastica, socrates-historia-ecclesiastica, athanasius-vita-antonii and cassian-conferences (kind, scope, rights).
- Year counts in each record at `d958f510` against `2cec904c`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
