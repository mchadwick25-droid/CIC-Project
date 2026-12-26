# Desert full-read fix pass: recheck, round 2, part 15

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`, round 1 state `e9c840b9`, base `d958f510`. Set: the 11 quote records in `desert_D15.txt`. The fix round changed 3 of them: `desert.quote.eight-principal-faults`, `desert.quote.good-good-i-dont-mind`, `desert.quote.he-puts-into-us-the-beginnings`. No other round 1 review names any record in this set as needing a fix (part 14 names `desert.quote.he-healed-by-the-name` only as a cross-reference; the record was not changed).

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 3 of 3 round 1 findings fixed; 0 dates to restore)

## Round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | desert.quote.eight-principal-faults | `use_note.not_for` line 1, Evagrian authorship | yes | npnf211 lines 30915-30917 (Conference V ch. XVIII); evagrius_praktikos_dysinger.txt lines 187-196 (Praktikos [6]) |
| R1-2 (non-blocking) | desert.quote.good-good-i-dont-mind | `modern_lens_note`, "the source" and "this record" | yes, as worded | palladius_lausiac-history_clarke1918.txt line 355 |
| R1-3 (non-blocking) | desert.quote.he-puts-into-us-the-beginnings | `modern_lens_note` sentence 1, unwilling drawn | yes, as worded | npnf211 lines 38582-38591 (Conference XIII ch. XVIII) |
| Ruling | desert.quote.good-good-i-dont-mind | lens note archive wording | yes (same as R1-2) | as R1-2 |
| Dates | all | none listed | n/a | round 1 found none removed |

Items round 1 left for the project lead (the divergence_note of eight-principal-faults on Evagrius and "concealment"; the divergence_notes on "Augustine's followers" and "the NPNF edition's own apparatus"; the dates; Clarke's brackets in ch. XLV) are not re-raised. Both notes files say so.

## Checks on the new and changed sentences

- eight-principal-faults, `not_for` line 1, new: "the eight as Cassian's or Serapion's own scheme, when Serapion says all agree on them and Evagrius gives the same list". Serapion's agreement: npnf211 lines 30915-30916, "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk." Evagrius's list: evagrius_praktikos_dysinger.txt lines 187-196, "There are eight generic [tempting-] thoughts ... first is that of gluttony; ... eighth, pride." The Evagrian-author framing is gone from this line. It now agrees with the world's shape for the eight thoughts. See finding 1 on "the same list".
- eight-principal-faults, Cassian locus extended with ch. XVIII, lines 30914-30916: the words "eight principal faults" stand on line 30916; true. New `desert.source.evagrius-praktikos` entry: the source record is `kind: vendored`; `license: cc-by-4.0` is right for it; locus lines 187-197 hold [6] (line 187) through "eighth, pride." (line 196). No duplicate entry, no malformed entry.
- eight-principal-faults, whole record: `means`, the other two `not_for` lines and the lens note do not call Evagrius the author. Only the divergence_note does, and that is for the lead.
- good-good-i-dont-mind, lens note, new: "Palladius does not say whether that is holiness, shock, or a story shaped for its ending. We leave it open too." Clarke line 355 gives "Providence thus guiding Paul to what was best for himself" and "laughing discreetly" and no further judgment. True. The limit is said in the community's own words, not an archivist's. Record reads consistent with its `not_for` line "the laugh as settled proof of holiness".
- he-puts-into-us-the-beginnings, lens note, new: "Not a system of irresistible grace, though Chaeremon says God sometimes draws the unwilling and forces them to a good will." npnf211 lines 38589-38591: "assists some who are already willing and running, while He draws others who are unwilling and resisting, and forces them to a good will." "Sometimes" fairly renders the "now ... now" run of the sentence. Attribution to Chaeremon matches `speaker_or_author`. No new quoted span. The note now agrees with the quotation's own "even against their will" (line 38585) and with `means`. Cassian locus extended; see finding 2 on its line range.
- No new "modern" word, no modern scholar, no year after the window, no new ranking, universal, causal link or scheme in any changed sentence. No new citation of an unvendored-kind source record.

## Findings

1. NON-BLOCKING. desert.quote.eight-principal-faults, `use_note.not_for` line 1: "Evagrius gives the same list". Evagrius gives the same eight but not in the same order. Cassian, npnf211 lines 30134-30135: "fourthly anger, fifthly dejection". Evagrius, evagrius_praktikos_dysinger.txt lines 192-193: "fourth, sadness; fifth, anger;". The world's shape says what is Evagrius's own is "his wording and order", and the record's own new locus says "in Evagrius's order". "The same list" can be heard as the same order. Minimal fix: "the eight as Cassian's or Serapion's own scheme, when Serapion says all agree on them and Evagrius names the same eight".

2. NON-BLOCKING. desert.quote.he-puts-into-us-the-beginnings, `sources[0].locus`, added clause: "forces them to a good will (same file, lines 38588-38590)". The words run onto line 38591: line 38590 ends "and forces them to a good" and line 38591 begins "will." The words "draws others who are unwilling" start on line 38590, so 38588 is two lines early but within the sentence. Minimal fix: change "lines 38588-38590" to "lines 38589-38591".

## What was searched

- `git diff --name-only e9c840b9 2cec904c -- records/desert` filtered to the 11 ids; `git diff e9c840b9 2cec904c` for the 3 changed records; each changed record read whole after the fix.
- The "Round 1 review fixes" section of the notes file for each changed record.
- `grep` of all round 1 part files for each of the 11 ids (only part 15, and part 14 for a cross-reference).
- npnf211: lines 30128-30138 (Conference V ch. II), 30910-30918 (ch. XVIII), 38568-38595 (Conference XIII ch. XVIII); `grep -n` for the exact line of each claimed phrase.
- evagrius_praktikos_dysinger.txt lines 185-199 and `grep -n` for [6], "first is that of gluttony", "eighth, pride".
- palladius_lausiac-history_clarke1918.txt line 355.
- Source records `desert.source.evagrius-praktikos` and `desert.source.cassian-conferences` (kind, edition).
- No dates were listed to restore for this part; none of the 3 diffs touches a year, span or `use_note.years`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
