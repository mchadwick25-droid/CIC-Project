# Desert full-read fix pass: independent recheck, round 2, part 3 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 saw `e9c840b9`. Base of the pass `d958f510`.

Records (from `desert_D3.txt`): desert.term.anachoresis, desert.term.antirrhesis, desert.term.apatheia, desert.term.apophthegma, desert.term.apotage, desert.term.cheironaxia, desert.term.diakrisis, desert.term.geron-abba-amma, desert.term.hesychia. All nine were touched by the fix round.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. Every round 1 blocking finding that the brief asks to be fixed is fixed. The four "modern" findings (F2 to F5) were left by rule and are not findings in this round. There were no dates to restore.

## Table of round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | apatheia, `senses.informational` and `use_note.not_for` line 2 | Yes | Praktikos prologue 8, `evagrius_praktikos_dysinger.txt` lines 158-161: "these are the words the fathers always say to them: [when conferring it]"; prologue 9, line 165. The "at the Cells" claim and the Palladius XXXVIII.10 locus clause are both gone. |
| F2 (blocking in round 1) | anachoresis, `senses.translational` "modern" | Left by rule | Brief: "modern" in `senses.translational` is the lead's open question, not a finding. |
| F3 (blocking in round 1) | apophthegma, `senses.translational` "modern" | Left by rule | Same. |
| F4 (blocking in round 1) | apotage, `senses.translational` "modern" | Left by rule | Same. |
| F5 (blocking in round 1) | geron-abba-amma, `senses.translational` "modern" | Left by rule | Same. |
| F6 | antirrhesis, `senses.informational` "his eight headings" | Yes, and carried to `prefer_instead` and `not_for` line 2 | Conference V.18, npnf211 lines 30914-30916: "Everybody is perfectly agreed that there are eight principal faults". Socrates IV.23, npnf202 lines 13541-13544. |
| F7(a) | apotage, `senses.evidential` "the Life records" | Yes ("the Life tells of") | Archivist-wording rule. |
| F7(b) | apotage, `senses.evidential` "searched for any coin" | Yes, and carried to `senses.informational` and the cassian-institutes locus | Institutes IV.3, npnf211 lines 18584-18586: "then they enquire with the utmost care whether he is contaminated by a single coin from his former possessions clinging to him." |
| F7, extra by fixer | apotage, `senses.evidential` needle sentence | Yes | Ethiopic rules, `pachomius_rules-ethiopic_schodde1885.txt` line 208 "PART III.", line 222 "even to a needle, without his teacher knowing it"; header lines 48-50 "PART III MAY NOT BE ATTRIBUTED TO PACHOMIUS". New wording "A later teaching kept with the Ethiopic rules" no longer gives it to Pachomius. |
| F8 | cheironaxia, `sources` | Yes | Institutes X.22, npnf211 lines 24188-24191: "distribute it in the parts of Libya which suffer from famine and barrenness, and also in the cities, to those who are pining away in the squalor of prison". |
| F9 | anachoresis and cheironaxia, `use_note.not_for` rival-community guard | Declined (keep) | Round 1 offered keep or cut. The guards are true. Outcome is acceptable. |
| F10 | apophthegma, `senses.informational` | Yes ("often given orally to one disciple's need") | Budge lines 604, 926 ("used to say" sayings); line 234 (no. 89). Now agrees with `plain_meaning`, `means` and `translational`. |
| F11 | diakrisis, `senses.evidential` "eager newcomer" | Yes | Budge line 260 (Joseph asks Poemen how to fast; told to eat a little each day), line 966 (Ammon turns an old man from extreme plans), line 232 (Agathon and his disciples). No newcomer in any. |
| F12 | hesychia, `senses.evidential` "not yet a system" | Yes, with a new sources entry | Conference X.10, npnf211 lines 36334-36343: "as this was delivered to us by a few of those who were left of the oldest fathers ... 'O God, make speed to save me'". See finding 1 on the speaker. |
| F13 | geron-abba-amma, apophthegmata-patrum locus | Yes | Budge chapter headings at lines 52 to 1350 (fourteen chapters by theme). |
| Ruling: hesychia `not_for` line 2 and `claim_guards` | hesychia | No change needed; none made | Round 1 found them sound. |
| Ruling: apophthegma "After our own days" and diakrisis "writing decades later" | apophthegma, diakrisis | Fair; unchanged | Round 1 found them fair. |
| Other parts' items | part 4 (modern list), part 7 (diakrisis "mother of all virtues", Poemen), part 14 (anachoresis named in another record) | Nothing to apply in these records | Part 7's point was already correct here (Conference II.4, npnf211 line 27345). Parts 4 and 14 are the "modern" matter or another record's field. |
| Dates to restore | none listed | n/a | `git diff d958f510 2cec904c`: no `use_note.years` changed in any of the nine. |

## License lines and sources

Every added `license` line sits on the right entry. Praktikos entries carry `cc-by-4.0` (antirrhesis added it; apatheia had it). Budge, Schodde, Palladius, the Life, Socrates and Cassian entries carry `public-domain`, and their source records are `kind: vendored` with the named file. Unvendored-kind entries (kellia-excavations, nepheros-archive, goehring-ascetics, rubenson-letters, gould-desert-fathers, burton-christie-word, rousseau-pachomius) carry no license line, as at the base. No duplicate `source_id` in any record. No entry lacks `source_id` or `locus`. The two new entries (cassian-institutes in cheironaxia, cassian-conferences in hesychia) cite vendored-kind source records, and their line numbers hold.

## Findings

### 1. NON-BLOCKING. desert.term.hesychia, `senses.evidential`

Words: "Cassian does pass on a short verse the oldest fathers gave for unceasing prayer."

Passage: npnf211, line 35878, "Conference X. The Second Conference of Abbot Isaac. On Prayer."; Conference X.10, lines 36338-36341: "And as this was delivered to us by a few of those who were left of the oldest fathers, so it is only divulged by us to a very few and to those who are really keen."

Why: The sentence is true. Cassian writes the verse down, and the oldest fathers handed it on. But in the Conference the one who says the fathers delivered it "to us" is Abbot Isaac. This world's shape names the speaker inside Cassian's report (as with Abbot Pinufius and Abbot Piamun). Naming Isaac would be more exact. Nothing in the sentence is wrong.

Minimal fix: "In Cassian's Conference, Abbot Isaac passes on a short verse the oldest fathers gave for unceasing prayer."

## Checks of new and changed sentences with no finding

- apatheia, `senses.informational`: "Evagrius gives this ladder as the words the fathers say when they give a monk his habit. He set it in order in his Praktikos." This matches prologue 8 (lines 158-161) and prologue 9 (line 165, "I have compactly divided ascetical matters into a hundred chapters"). It agrees with the world shape on the faith-to-love ladder and with desert.quote.the-ladder-from-faith-to-love. The record read whole is consistent: `plain_meaning`, `means` and the first informational sentence call the flower image Evagrius's plan (Praktikos 81, line 497), and `not_for` line 2 now names the ladder as the fathers' words.
- antirrhesis: "under eight headings" and "the order of Evagrius's eight-part handbook" keep the shape (the eight faults are shared; his order and wording are his). "The handbook and its eight parts are his own" stays true of the book.
- apotage: "asked with great care whether any coin ... still clung to him" and "asked with great care whether he still kept any coin" both match IV.3. "Tabenna and Egypt" matches IV.1 (npnf211 lines 18521-18523, "the monks of Tabenna and the Egyptians"). "lay at the gate for ten days or more" matches line 18575 ("lying outside the doors for ten days or even longer").
- cheironaxia: the kept sentence "It paid for alms beyond the settlements" now has its passage in `sources`.
- diakrisis: the new pattern sentence fits all three sayings cited.
- apophthegma: "often given orally to one disciple's need" is true and now agrees with the other fields.
- hesychia: the new sentence does not clash with `not_for` line 3 ("a systematized practice in this world's own time"), since the verse is a prayer formula and not a system of stillness. The Byzantine method line stays.
- Spoken fields of all nine were searched for archivist wording ("records", "came down", "survives", "evidence", "our record", "the collection we read"), modern scholars' names and post-window years. Only the four `senses.translational` "modern" phrases (left by rule) were found.

## What was searched

- The brief `/home/claude/work/p2/REVIEW_FULL_R2_DESERT.md`, the world file `/home/claude/work/p2/WORLD_desert.md`, the round 1 review for part 3, and the "Round 1 review fixes" sections of the nine notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- `git diff e9c840b9 2cec904c` (word diff) for the nine records; `git diff d958f510 2cec904c` for years and dates; `grep` of the other round 1 parts for each id (hits in parts 4, 7 and 14 only).
- All nine records' `sources` blocks for license lines, duplicates and missing keys. Source records for pachomian-corpus, apophthegmata-patrum, evagrius-praktikos, cassian-conferences and cassian-institutes (kind and vendored file).
- Passages read at their lines: Praktikos prologue 8-9 (lines 155-166). Cassian, Conference X heading (line 35878) and X.10 (lines 36316-36345); Institutes IV.1 (18518-18531), IV.3 (18570-18592), X.22 (24150-24195), all in npnf211. Schodde's Ethiopic rules, header (lines 40-55) and Part II end to Part III (lines 200-230). Budge vol. II lines 52 to 1350 (chapter headings), 232, 260, 966, 1436.
- Not run: no model calls, no engine CLI, no network, no installs, no other agents, no repo change other than this file.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
