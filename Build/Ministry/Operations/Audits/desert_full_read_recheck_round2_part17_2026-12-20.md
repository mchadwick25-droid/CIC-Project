# Desert full-read fix pass: recheck, round 2, part 17

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.

VERDICT: PASS (0 blocking, 0 non-blocking; 3 of 3 round 1 findings fixed; 0 dates to restore)

## Scope

Records in this part (11): desert.quote.pachomius-angel-tablet, desert.quote.piamon-judge-of-the-earth, desert.quote.rule-for-the-weak, desert.quote.sarah-man-among-you, desert.quote.sin-and-grace-in-one-soul, desert.quote.so-perfectly-silent, desert.quote.talida-key-never-taken, desert.quote.taor-not-compelled-to-market, desert.quote.the-coming-of-christ-made-thee-weak, desert.quote.the-deeds-of-christ-prove-him, desert.quote.the-eight-generic-thoughts.

`git diff e9c840b9 2cec904c` touches three of them: taor-not-compelled-to-market, the-coming-of-christ-made-thee-weak and the-eight-generic-thoughts. The other eight are byte-identical to the state round 1 passed. Among the other round 1 review parts, only part 11 names one of these ids (line 127, desert.demo.quiet-head citing desert.quote.the-eight-generic-thoughts as a source). That item is about another record, so nothing here needed a fix for it.

## Round 1 findings, rulings and dates

| # | Record | Field | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | desert.quote.the-eight-generic-thoughts | `use_note.not_for` line 2 | yes | Cassian, npnf211 lines 30132-30137 (Conference V.2) and 30915-30916 (V.18); Dysinger lines 192-193 |
| R1-2 (non-blocking) | desert.quote.the-eight-generic-thoughts | `modern_lens_note` | yes | Dysinger line 194, "sixth acedia;" |
| R1-3 (non-blocking) | desert.quote.taor-not-compelled-to-market | `modern_lens_note` | yes | Budge Paradise line 1133; Clarke ch. LIX [2], line 573 |
| Rulings | (all) | non-spoken fields | none faulted a spoken sentence | Every ruling went to the project lead (divergence notes, a Bible source record, the "modern" gate). Not re-raised. |
| Dates | (none) | | none listed | `git diff d958f510 2cec904c` on the three changed records adds or drops no year or span |

## Checks of each change

### desert.quote.the-eight-generic-thoughts

- `use_note.not_for` line 2 now reads "what all desert monks taught, when this is Evagrius's own wording and order of the eight". This is the round 1 fix word for word. It matches the shape the brief sets: the eight are not Evagrius's alone, and what is his own is his wording and order. Cassian has "There are eight principal faults which attack mankind; viz., first gastrimargia, ... fourthly anger, fifthly dejection, sixthly acedia" (npnf211 lines 30132-30136). He also has "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk" (lines 30915-30916). Evagrius has "fourth, sadness; fifth, anger;" (Dysinger lines 192-193). So the order really does differ. "Learned teacher" and "scheme of one" are gone from every spoken field. The faulty wording stood only in this line.
- `modern_lens_note` now reads "'acedia' is left untranslated here." True on Dysinger line 194, "sixth acedia;". Nothing else in the note changed.
- New `sources` entry: `desert.source.cassian-conferences`, `kind: vendored`, `license: public-domain`. The 1894 Gibson translation is the vendored file, so public-domain is right. The locus says "anger fourth and dejection fifth", which matches lines 30135-30136. It says "everybody is agreed there are eight" at line 30916. That line holds "perfectly agreed that there are eight principal faults", and the speaker's name stands on line 30915. The locus is close enough to find. Its paraphrase quotes no span of 3+ words as a quotation. There is no duplicate entry, and each entry has `source_id` and `locus`. The Praktikos entry keeps `cc-by-4.0` and its `address` line, which the brief allows.
- Read whole: `means`, `not_for`, `modern_rendering` and `prefer_instead` (desert.quote.eight-principal-faults, which exists) agree with each other. The `divergence_note` still says "the most systematic thing this world produced and the least representative of it". That field is left for the lead by rule, and round 1 put it to the lead. Not a finding.

### desert.quote.taor-not-compelled-to-market

- `modern_lens_note`: the old sentence "That makes the refusal a consequence of enclosure ..." is gone. In its place: "Her reason makes the refusal part of staying in, not a hardship chosen for its own sake. In another telling of Palladius she says she refuses them so she will not be forced to go out." The first is true on Budge line 1133 ("I do not require [them], for I am not compelled to go down into the market"). The second is true on Clarke line 573 ("I do not need them, lest I be forced also to go out"). "Her reason" now points back to her own words, so the loose "That" is fixed. The note's later line, "the other women of the house DID go down to the church each week", stands on Budge line 1133 ("Every First Day of the Week the other women used to go down to the church") and on Clarke line 573 ("all the others go out on Sunday to church").
- New `sources` entry: `desert.source.palladius-lausiac-history`, `kind: vendored`, `license: public-domain`, line 573. The locus says "Taor refuses a new habit, hood and shoes, lest she be forced also to go out". That matches line 573 ("she would never accept a new habit or hood or shoes"). The only verbatim span is "be forced also to go out", which matches exactly. The Budge entry stays first, so the first locus is still the quoted line.
- Read whole: `use_note.not_for` line 1 ("self-denial chosen for its own sake, when she ties the refusal to not going out") fits both tellings. No new "modern" wording outside `modern_lens_note`. No new archivist wording in a spoken field. The `divergence_note` words "evidence" and "preserved" are in a field left for the lead.

### desert.quote.the-coming-of-christ-made-thee-weak

- The only change is "Saviour" to "Savior" in one `sources` locus and in `modern_lens_note`. Neither instance is set as a quotation; each paraphrases npnf204 lines 32105-32106 ("in it the Saviour stripped them, and made an example of them"). So this is American spelling in our own words, which the house style asks for. It is not a misquotation. Nothing else changed.
- Note on the notes file (not a record finding): the record's notes say "No change made". That misses this spelling change. The build thread may want to log it.

## Findings

None.

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for all eleven records, and the three changed records read whole at HEAD.
- The "Round 1 review fixes" section of the notes file for the three changed records. A check that the other eight notes files carry that section.
- `grep` of every round 1 review part for the eleven ids (only part 11, line 127, beyond part 17).
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml lines 30130-30138, 30914-30917.
- cic/texts/evagrius_praktikos_dysinger.txt lines 186-198.
- cic/texts/palladius_lausiac-history_clarke1918.txt line 573.
- cic/texts/palladius_paradise-v1-syriac_budge1907.txt line 1133.
- cic/texts/npnf204_athanasius-select-works-letters.xml lines 32099-32106.
- records/desert/source/desert.source.cassian-conferences.md and desert.source.palladius-lausiac-history.md (`kind: vendored` in both); records/desert/quote/desert.quote.eight-principal-faults.md (exists).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
