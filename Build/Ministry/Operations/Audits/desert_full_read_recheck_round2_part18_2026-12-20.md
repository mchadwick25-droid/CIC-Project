# Desert full-read fix pass: recheck, round 2, part 18

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.

VERDICT: PASS (0 blocking, 0 non-blocking findings; 6 round 1 findings and 1 faulty ruling checked; 0 dates to restore; 4 records changed this round)

## Records changed this round

`git diff --name-only e9c840b9 2cec904c -- records/desert` names four records of this set:

- desert.quote.the-main-share-is-not-our-works
- desert.quote.the-nous-beholds-its-own-radiance
- desert.quote.the-word-took-a-human-body
- desert.quote.three-kinds-of-monks (left unchanged by the first pass; checked whole against `d958f510`)

The other seven records of the set were not touched by the fix round.

## Table of round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 | the-word-took-a-human-body, `modern_lens_note` s2 | yes | npnf204 lines 33023-33026 |
| F2 | the-nous-beholds-its-own-radiance, `modern_lens_note` s3 | yes | evagrius_praktikos_dysinger.txt lines 400-401 (ch. 56), 442-443 (ch. 64) |
| F3 | the-main-share-is-not-our-works, `modern_lens_note` s2 | yes | npnf211 lines 38591-38594 |
| F4 | three-hundred-acres-to-the-villagers, removed `not_for` guard | not a fix item (put to the project lead) | notes file; no diff |
| F5 | they-have-taken-away-my-god, `speaker_or_author` | not a fix item (field left for the lead by rule) | notes file; no diff |
| F6 | three-kinds-of-monks, `modern_lens_note`, `not_for` 3, body | yes | npnf211 lines 42461-42470, 42613-42629, 42646-42668 |
| Ruling | they-have-taken-away-my-god, `speaker_or_author` wording faulty | left for the lead by rule (same as F5); not a finding | notes file |
| Cross-set | part 12, line 105: the-word-took-a-human-body may repeat "no account of how his death saves" | checked: no field says it | record read whole |
| Dates | none listed for part 18 | n/a | no `years` value changed in any of the four diffs |

## Detail of the checks

1. F1. New words: "In this argument it is one purpose for which the Word took a human body." Source, npnf204 lines 33024-33026: "He took a human body for the salvation and well-being of man, that having shared in human birth He might make man partake in the divine and spiritual nature". The text gives two aims, and the sharing is one of them. Fixed as worded. `means` ("for human salvation so humans might share the divine nature") still agrees.

2. F2. New words: "Dreams as a sign of the soul's health also appear in ch. 56." Source, Praktikos line 401 (ch. [56]): "through our dreams at night And passionlessness is what we shall call the soul's health". Ch. 64 is line 443. The order slip is gone. The new locus tail "dreams as a sign of the soul's health also in ch. 56 (line 401)" is exact; the quoted line stays first. The entry keeps `license: cc-by-4.0` and the base `address` key, which is not malformed here.

3. F3. New words: "It leaves a part to us. The same sentence names that part: that we do not always resist or stay unwilling." Source, npnf211 lines 38591-38592: "But that, when we do not always resist or remain persistently unwilling, everything is granted to us by God". "Stay unwilling" is a fair short form of "remain persistently unwilling" and is not given as a quotation. Our part is now only the not resisting. The new locus start, line 38591, holds the start of the clause; the quoted `text` lies inside 38592-38594. Fixed.

4. F6. Lens note: "Cassian uses the name with contempt and means it that way." Guard: "Sarabaites as a fair description rather than Cassian's hostile account." Source, npnf211 lines 42626-42629: "are rightly named in the Egyptian language Sarabaites"; line 42613: "that disgusting and unfaithful kind of monks"; line 42470: "The third is the reprehensible one of the Sarabaites." The claim that the word itself is a slur is gone, and the contempt now sits in the account. The kept sentence "monks under no elder and no rule, living as they please" stands on lines 42646-42647 ("in no sort of way practise discipline, or are subject to the will of the Elders") and 42662-42665 ("not satisfied to be under the charge and rule of an Abbot ... and do what they like"). The other sentences were only split. The body is now one citation sentence ("Cassian, Conferences XVIII, ch. IV ... lines 42461-42470"), which is allowed, and the lines are right. The untrue body claims (colons as semicolons, "oe", Strand C "from here") are gone; the old body is saved in the notes file. `status` moved to provisional. `text`, `speaker_or_author`, `license`, `divergence_note` and `years` are as at `d958f510`.

5. Whole-record reads. All four changed records read whole agree with themselves after the fixes. No new ranking, universal, link or staged scheme. No modern scholar is named in an emic spoken field; the words "modern reader" in the-word's lens note stand in a field the brief leaves to the lead. No archivist wording in a spoken field. The main-share record's "Cassian's Latin reporting from Gaul" (`not_for`, unchanged) agrees with the brief's ruling that "in Gaul" may stand. The ladder record (unchanged this round) still gives the chain as "words the fathers always say", which agrees with the shared shape for the faith-to-love ladder.

6. Sources. No duplicate entry. No entry lacks `source_id` or `locus`. No license line on a wrong entry. No Praktikos entry marked public-domain. No new entry cites an unvendored-kind source record.

## Findings

None.

## What was searched

- `git diff e9c840b9 2cec904c` for the four changed records, and `git diff d958f510 2cec904c` for desert.quote.three-kinds-of-monks.
- The "Round 1 review fixes" sections of all eleven notes files in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/.
- `grep` of every round 1 review part for each of the eleven ids. Only part 3 (line 150, the ladder record, called correct) and part 12 (line 105, the-word) name records of this set.
- cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33018-33027.
- cic/texts/evagrius_praktikos_dysinger.txt, lines 399-402 and 441-444.
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 38588-38595, 42455-42472 and 42600-42668.
- Records read whole: the-main-share-is-not-our-works, the-nous-beholds-its-own-radiance, the-word-took-a-human-body, three-kinds-of-monks, the-ladder-from-faith-to-love.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
