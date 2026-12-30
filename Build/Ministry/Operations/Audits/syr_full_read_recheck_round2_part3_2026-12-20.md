# syr full-read fix pass: independent recheck, round 2, part 3 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`, base `aeb86dcd`. Read-only recheck of the records in `syr_RS3_changed.txt` (institutional-consolidation, rival-movements, transmission-ongoing, two-empires-frontier, yazdegerd-toleration) and `syr_RS3_unchanged.txt` (authority-ambiguity-condition, qyama-commitment), against the round 1 file `syr_full_read_review_round1_part3_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking; both round 1 blocking findings fixed; 0 dates to restore, 0 dates missing)

## Round 1 findings, rulings and dates

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking): sentence 4 voiced as our own memory | institutional-consolidation | yes (see finding 1 below, a pronoun point only) | Bar Hebraeus vol. III, lines 2485-2489 |
| Finding 2 (blocking): "gathered to pray and fast" | rival-movements | yes | Ephrem, Prose Refutations, lines 1205, 1538-1539, 1585 |
| Finding 3 (non-blocking): "through our years"; add loci | institutional-consolidation | yes | Synodicon lines 16405-16408, 17639-17656 (and 17655 "ravir l'autorité") |
| Finding 4 (non-blocking): Aphrahat's dating half told | two-empires-frontier | yes | npnf213 lines 28556-28561 |
| Finding 5 (non-blocking): "century of contest" vs 298 to 363 | two-empires-frontier | not applied; left for the project lead under the dates rule, as round 1 allowed ("if the lead allows") | not a finding here |
| Finding 6 (non-blocking): weak Edessa locus | two-empires-frontier | yes | Socrates IV.18, npnf202 lines 13194-13211 (Book IV heading at line 12220) |
| Finding 7 (non-blocking): locus mislabels line 1585 | rival-movements | yes | Ephrem lines 632, 1205, 1207 (end of Hypatius), 1538-1539, 1585 |
| Finding 8 (non-blocking): duplicate source entries | rival-movements; yazdegerd-toleration | yes, both | front matter at HEAD; no source_id repeats in either |
| Finding 9 (non-blocking): wrong statement in fixer's notes | institutional-consolidation (notes) | yes | notes "Held claims"; Synodicon lines 17049, 17109 |
| Finding 10 (non-blocking): limit read as "held no office" | authority-ambiguity-condition | yes | Parisot lines 36242-36244, 33098-33100 |
| Ruling: "(?)" marks at Ephrem line 1205, stretch as applied | rival-movements | yes (fasting dropped, "gathered" dropped) | Ephrem line 1205 "he who prays with the Marcionites (?) prays with Legion" |
| Dates to restore | all seven | none were listed; none missing | `git diff aeb86dcd e6f81dc3`; 410, 298, 363, 399, 344, 337, 201, "third century" all stand |

## Checks of each fix

- institutional-consolidation. "Rank among our bishops was long unsettled." No longer claims the whole window. The new loci are right: Synodicon line 16405-16406 "afin que, par leur venue et leur réunion, les disputes cessassent, les schismes et les divisions n'existassent plus"; line 17641-17642 "Le trouble et la confusion règnent dans certains pays"; line 17654-17655 "chacun d'eux s'applique à ravir l'autorité à son profit". "They also say the persecution killed our heads. After that, for a while, the bishops set no head over themselves." matches Bar Hebraeus lines 2485-2489 "Tum episcopi caput sibi constituere praetermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent". The year 410 stands in the description as at base (the base description named it twice; the one sentence now names it once, and the other 410 sat in a sentence round 1 found a false limit; the year itself is not lost). The notes' "Held claims" now cites lines 17049 ("le fils de l'alliance") and 17109 ("Aux : fils de l'alliance"), both verified.
- rival-movements. "In Ephrem's day they were still here, in scattered groups. They said they prayed more than Daniel." Line 1585: "when all the scattered groups (lit. fragments) of the followers of Marcion are gathered together they cannot keep the fast of Ezekiel" (the groups' scattered state is stated, the gathering is the hypothetical) and "But the Marcionites, because they pray more than Daniel, as they say". Line 1585 sits under "AGAINST MARCION I." (lines 1538-1539), Ephrem's own work. The new locus is split correctly, keeps the translator's "(?)" marks, and its spans check: line 632 "that Will which they say is light"; line 1205 "he who prays with the Marcionites (?) prays with Legion, and he who (prays) with the followers of Bardaisan (?)"; line 1207 "THE END OF WRITING THE FIVE DISCOURSES TO HYPATIUS". Duplicates merged; no locus content lost (the old Eusebius IV.30 and Sozomen III.16 points are inside the exact loci).
- transmission-ongoing. Not touched in this round (no diff). Round 1 PASS stands.
- two-empires-frontier. "Aphrahat wrote in Persia. He dated his last discourses both by the Greek years and by the years of the Persian king." Lines 28558-28561: "these twelve last I wrote in the six hundred and fifty-fifth year of the kingdom of the Greeks and of the Romans, which is the kingdom of Alexander, and in the thirty-fifth year of the Persian King." True. The Aphrahat locus now names both datings, and its spans match. The Socrates entry now covers IV.18: line 13202 "certain circumstances that occurred at Edessa in Mesopotamia" and the Emperor Valens inspecting the church. No new source entry was added.
- yazdegerd-toleration. The two Socrates VII.8 entries are one entry with `source_id`, `locus`, `license`. Nothing spoken changed.
- authority-ambiguity-condition. "Yet the letter speaks for those who lay hands on others." Parisot lines 36242-36244: "cum sanctam manuum impositionem homines a nobis accipiunt" (men receive the holy laying on of hands from us). Fair. It keeps the limit sentence true and stops it reading as "he held no office". The XIV.25 locus now names it, inside the same line range. Whole record reads consistently with manifestations[0].
- qyama-commitment. Not touched in this round (no diff).
- No new or changed spoken sentence uses "modern", a modern name or a year after 410. No modern editor is voiced in an emic field. All changed descriptions read whole stay self-consistent.

## Findings

### 1. NON-BLOCKING. syr.force.institutional-consolidation, description, sentence 4: "They" can be read as the bishops
Record: "Later tellers say the bishops quarreled over Papa's election as head. In time they brought charges against him. They also say the persecution killed our heads."
Source: Bar Hebraeus, Chronicon Ecclesiasticum vol. III, `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt` lines 2485-2489: "Tum episcopi caput sibi constituere praetermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent."
Why: The fix puts the claim back with later tellers, so round 1's blocking fault is fixed in substance. But the nearest "they" is in the sentence before, where "they" are the bishops who brought charges. A listener can hear "They also say" as the bishops' own word. Naming the tellers again removes the doubt.
Fix: "Later tellers also say the persecution killed our heads."

### 2. NON-BLOCKING. syr.force.authority-ambiguity-condition, sources: one source listed twice
Record: two entries with `source_id: syr.source.aphrahat-demonstrations-parisot`, one with locus "Demonstration XIV.1 (... lines 33095-33111)" and one with locus "Demonstration XIV.25 (men receive the holy laying on of hands from us; ... lines 36235-36290)". The round edited the second entry's locus.
Why: Round 1 finding 8 treated the same pattern (one source, two loci, two entries) as a duplicate in rival-movements and yazdegerd-toleration, and the brief counts duplicate entries as a finding. Nothing spoken is wrong.
Fix: Merge into one entry: "Demonstration XIV.1 and XIV.25 (...; lines 33095-33111 and 36235-36290)".

### 3. NON-BLOCKING (outside the diff). syr.force.qyama-commitment, sources: one source listed twice
Record: `syr.source.aphrahat-select-demonstrations` appears twice, with locus "VI (the order already established)" and locus "Dem. VI.2 and VI.4 (... lines 25797-25808 and 25835-25853)". Present at `db7a083a` too; this round did not touch the record.
Why: Same pattern as finding 2. Nothing spoken is wrong.
Fix: Fold "VI (the order already established)" into the exact Dem. VI.2 and VI.4 entry and drop the bare one.

## What was searched

- `git diff db7a083a e6f81dc3 -- records/syr` (file list and the force diffs), `git show` of each of the seven records at `aeb86dcd`, `db7a083a` and HEAD, and each changed record read whole at HEAD.
- The "Round 1 review fixes" sections of the seven notes files, and the "Held claims" section of institutional-consolidation's notes.
- Year and "century" counts in the spoken fields of all seven records at base and HEAD.
- Bar Hebraeus vol. III lines 2483-2490.
- Synodicon (Chabot) lines 16403-16409, 17637-17658, 17049, 17109; "ravir".
- Ephrem Prose Refutations (Mitchell) lines 632, 1203-1207, 1536-1540, 1585; "prays with the Marcionites", "Will ... light".
- Socrates/Sozomen (npnf202) lines 12215-12222, 13192-13212.
- Aphrahat (npnf213) lines 28554-28562; Parisot lines 33094-33101, 36238-36248.
- Duplicate `source_id` check across all seven records at `db7a083a` and HEAD.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
