# Desert full-read fix pass: independent review, round 2 (targeted recheck), part 5

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`; base `d958f510`. Read-only review. Set (`desert_D5.txt`): six `force` records, all `register: etic`. The fix round changed four of them (authority-tension-ongoing, centralization-trend, economic-embeddedness-ongoing, evagrian-intensification). It left authority-tension-vulnerability and formation-at-scale unchanged.

VERDICT: PASS (0 blocking, 0 non-blocking; 5 round 1 items checked: 2 blocking fixed, 2 non-blocking fixed, 1 non-blocking left for the lead by rule; 1 ruling, no change needed; 0 dates to restore)

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Finding 1, blocking: Sozomen and Cassian set under "Even Pachomius" | authority-tension-ongoing (`description`, `manifestations[1]`, two loci) | yes, in other words, in every field | Sozomen III.14, npnf202 lines 31755-31763; Cassian, Institutes IV.1, npnf211 lines 18539-18545 |
| 2 | Finding 2, blocking: false limit "only in passing" | economic-embeddedness-ongoing (`description`, `manifestations[2]`, apophthegmata locus) | yes, as worded, in every field | Budge vol. 2, lines 708, 902, 914, 1362, 1944 |
| 3 | Finding 3, non-blocking: "condemned ... as well" | centralization-trend (`description`) | yes, as worded | Socrates VI.7, npnf202 lines 17598-17612; VI.10, lines 17880-17900 |
| 4 | Finding 4, non-blocking: Praktikos chapter number in locus | evagrian-intensification (`sources[0].locus`) | yes, as worded | Praktikos, Dysinger, lines 168-175 |
| 5 | Finding 5, non-blocking: `divergence_note` points at removed content | authority-tension-vulnerability, centralization-trend, economic-embeddedness-ongoing | no; left for the lead by rule (`divergence_note`) | brief rule 8; not a finding |
| R1 | Ruling: "Bishops and their councils claimed more say ..." FAIR | centralization-trend | no change needed; sentence stands unchanged | Socrates VI.7, VI.10 (as above) |
| D | Dates to restore | all six | none listed; none missing | `git diff d958f510 2cec904c` on the six files: "c. 430", "(451)", "399-400", "c. 385" all stand |

Other reviewers' items: `grep` of every round 1 part for the six ids finds only part 4 naming economic-embeddedness-ongoing as an example of how the Kellia excavations were handled. It asks nothing of the record. Nothing to check.

## Checks of each change

### authority-tension-ongoing

New sentences: "As the houses grew, their leaders were spoken of the same way." and "Cassian says that in his own day the thousands at Tabenna obeyed one Elder." The manifestation has the same two, with "held the same way".

- Sozomen III.14 (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 31755-31763): "in process of time increased so vastly, that they reached to the number of seven thousand men ... They regarded the community established in the island of Tabenna as their mother, and the rulers of it as their fathers and their princes." This supports "as the houses grew" and "spoken of the same way" (as fathers). It does not say "after him", so the fixer was right to leave out round 1's "after him".
- Cassian, Institutes IV.1 (`cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 18539-18545), in the present tense: "there are in it more than five thousand brethren under the rule of one Abbot; and the obedience with which the whole number of monks is at all times subject to one Elder". "In his own day" and "thousands" are true.
- The misattachment is gone. Pachomius now has only the two sentences from the Ethiopic rules, which round 1 cleared. The later leaders are told as a separate step.
- Loci: the Cassian locus now says "in Cassian's own day, more than five thousand under one Abbot and subject to one Elder". The Sozomen locus says "as in process of time it grew to seven thousand men". Both match the lines. Line ranges are unchanged and still right.
- Read whole: the record is self-consistent. The first paragraph's offices (prior, superiors, deans, steward) agree with `manifestations[2]`. No "housemaster", no house counts, no "brother John" in any spoken field.

### centralization-trend

New wording: "promised to condemn Origen's books when monks pressed him. They say he then had synods of bishops condemn the books."

- Socrates VI.7, lines 17605-17609: "'I will readily do what you require: and be ye not angry with me, for I myself also disapprove of Origen's works ...' Thus he succeeded in appeasing and sending away the monks at that time". So "promised" is true.
- Socrates VI.10, lines 17883-17898: Theophilus "managed it so that Epiphanius by letter should convene a Synod of the bishops in Cyprus, in order to condemn the writings of Origen", and then "himself also assembled a great number of bishops ... he caused a like sentence of condemnation to be pronounced on the writings of Origen". Two gatherings, both of Theophilus's making, so "synods" in the plural stands.
- This matches the world's shared shape (promise in VI.7, condemnation by bishops he called together in VI.10). The ruled sentence and the dates stand unchanged.

### economic-embeddedness-ongoing

New wording: "But they mostly tell it in passing, as the setting of some other lesson. A few sayings turn on buying and selling itself." Manifestation: "the sayings' own notices of brothers selling handiwork in the city and reaping for hire, mostly in passing, set inside a literary voice that stresses withdrawal".

- Budge vol. 2 (`cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`), line 708, saying 320, under "Chapter VIII" (line 562): Abba Or "would never give any pledge whatsoever, but whensoever he required leaves he would send the price of them". He makes his disciple return leaves taken on another man's deposit. Line 1944, saying 280, after the heading "Questions And Answers On The Rule Of Life Of The Holy Men" (line 1362): "We work day by day with our hands, and we sell [what we make], and buy food for ourselves in the market"; the answer is "My market is my cell". Both sayings turn on buying and selling, so "a few" is true.
- Lines 902 (saying 416, reaping "for a certain sum of money") and 914 (saying 422, Agathon coming "to the city to sell his handiwork") use trade as the setting, so "mostly in passing" is true. The fixer was right to put no. 280 under "Questions and Answers", not "Chapter XIV" as round 1 said: Chapter XIV's heading is line 1350, and the Questions and Answers heading at line 1362 comes after it.
- The new locus numbers and words (saying 320, Abba Or, the deposit; no. 280, the market and the cell) match the lines. No quoted span of 8 or more words was added.
- `bell-jews-christians-egypt` got `license: public-domain`. The source record is `kind: vendored` with `rights_status` "public domain in the United States by publication date (1924 ...)". Right entry, right license.
- Read whole: self-consistent. The description, the manifestation and the locus now all say "mostly in passing".

### evagrian-intensification

New locus: "ch. 1, Christianity as ascetical practice, nature and theology; ch. 2, the Kingdom of Heaven as apatheia with true knowledge". `cic/texts/evagrius_praktikos_dysinger.txt`, lines 170-174: "[1] Christianity is the teaching of our Savior Christ consisting of asctical practice, the [contemplation of] nature, and theology." "[2] The Kingdom of Heaven is apatheia (dispassion) of the soul together with true knowledge of beings". It matches. `license: cc-by-4.0` was added to the Praktikos entry. That is the license the source record's `rights_status` gives for Dysinger's English ("no record here may call this text public domain"). Right. No spoken field changed. The shared shapes hold: the description says the scheme "gave order to words and habits already used ... It replaced none of them" and "He said he passed on what the elders had taught him". No spoken field calls the eight thoughts his alone or his the only systematic account.

### authority-tension-vulnerability and formation-at-scale

Not touched by the fix round (`git diff --name-only e9c840b9 2cec904c` does not list them). Round 1 found no spoken fault in either. Finding 5 on the vulnerability `divergence_note` is with the lead.

## Findings

None.

## Observation for the build thread (not a finding)

The `license` line is not added the same way across the world. In this set, the vendored public-domain entries for `desert.source.apophthegmata-patrum` (authority-tension-ongoing, economic-embeddedness-ongoing, evagrian-intensification, formation-at-scale) and `desert.source.pachomian-corpus` (authority-tension-ongoing, formation-at-scale) still have no `license` line. Their fixers say they had none at the base and left them. In other records the same round added `license: public-domain` to apophthegmata entries (for example `desert.force.melitian-rivalry`, `desert.force.oral-to-written-shift`, `desert.force.scriptural-address`, `desert.force.martyrdom-unavailable`). Under this world's license rule an entry with only `source_id` and `locus` is not malformed, so this is not a finding. Both source records are `kind: vendored` with public-domain English ("Budge 1907 English ... public domain by date"; "Schodde 1885 is public domain by date"). The build thread may want one rule for all.

## What was searched

- Read in full: the brief, the world file, the assignment list, the round 1 part 5 review, the "Round 1 review fixes" section of all six notes files, the four changed records whole after the fix, and the full `e9c840b9..2cec904c` diff of `records/desert/force/`.
- `git diff --name-only e9c840b9 2cec904c -- records/desert` to see which of the six were changed. `git diff d958f510 2cec904c` on the six files, filtered for years, to check dates.
- `grep` of every round 1 part for each of the six ids.
- Opened and read: Sozomen III.14 (npnf202 lines 31750-31765); Cassian, Institutes IV.1 (npnf211 lines 18530-18546); Socrates VI.7 (npnf202 lines 17598-17612) and VI.10 (lines 17880-17900); Budge vol. 2 sayings 316-320 (lines 700-708), 416 and 422 (lines 902, 914), the Chapter VIII, IX, XII, XIII, XIV and Questions and Answers headings (lines 562, 854, 1280, 1314, 1350, 1362), and nos. 278-281 (lines 1940-1946); Praktikos, Dysinger (lines 168-175).
- Read the `kind` and `rights_status` of the source records for evagrius-praktikos, bell-jews-christians-egypt, apophthegmata-patrum and pachomian-corpus.
- Listed every `sources` entry in the six records. Found no duplicate entry, no entry missing `source_id` or `locus`, no `license` line on the wrong entry, no Praktikos entry marked public-domain, and no new entry citing an unvendored-kind source record.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
