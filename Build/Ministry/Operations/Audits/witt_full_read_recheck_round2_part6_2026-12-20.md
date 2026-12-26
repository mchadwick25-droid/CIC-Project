# Witt full-read recheck, round 2, part 6 (term records: contrition to grace)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base `538bd05a`. Round 1 file rechecked: `witt_full_read_review_round1_part6_2026-12-20.md`. Set: the 12 term records in `witt_W6.txt`.

VERDICT: PASS. 0 blocking, 0 non-blocking. All 16 round 1 findings fixed; the one faulty ruling (R1) is carried out by F1 to F11; 0 dates to restore.

Every fix stands in each field where the fault stood. Where the fixer used other words than round 1, the new words keep the old claim and add nothing the passages do not bear. No record in this set speaks of any of the matters told across sets (Marburg, the martyrs, women's words, the father as priest, the visitation, the Augsburg Confession and Antichrist, the Brussels date).

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 | witt.term.contrition, `senses.evidential` | yes (other words) | Record's own quoted spans in `senses.informational` (Theses, Babylonian Captivity, AC XII, Apology XII). The new line keeps the four works and drops "Attested". |
| F2 | witt.term.daily, `senses.evidential` | yes (as worded) | Record cites only the Large and Small Catechism; both are the founder's. |
| F3 | witt.term.death, `senses.evidential` | yes (other words: "our Apology" for "our confession") | melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 8577-8578, "the terrors of sin and death must be overcome by faith"; luther_hymns_bacon-allen.txt, lines 957-959, "should exercise and wont ourselves in faith to despise death", and lines 991-992, "that dreadful enemy, death"; luther_works-v2-selected_jacobs-spaeth1916.txt, the Eight Sermons' "battle with death" (record's own quote). "Our Apology" is the more exact name, since the record's confessional line is the Apology's. |
| F4 | witt.term.doctrines-of-men, `senses.evidential` | yes (other words) | Treatise title and Apology XV as quoted in `senses.informational`. |
| F5 | witt.term.fasting, `senses.evidential` | yes (other words) | luther_small-catechism_smith1994.txt, line 536, "fasting and other physical preparations are excellent"; luther_large-catechism_bente-dau1921.txt, lines 4221-4222, "Fasting and prayer, etc., may indeed be an external preparation and discipline"; AC XXVI and the Apology as quoted in the record. |
| F6 | witt.term.fear-and-love-god, `senses.evidential` | yes (as worded) | luther_small-catechism_smith1994.txt, lines 67, 77, 88, 98, 107, 116, 127, 138, 149: nine lines "We must fear and love God, so that"; line 59 for the First Commandment, "We must fear, love, and trust God more than anything else." |
| F7 | witt.term.free-will, `senses.evidential` | yes (as worded) | melanchthon_augsburg-confession_anon-pg275.txt, lines 450-454, "Article XVIII: Of Free Will ... no power, without the Holy Ghost, to work the righteousness of God"; luther_bondage-of-the-will_cole1823.txt names Erasmus 59 times. Ranking "The one sustained argument" and "cleaner witness" gone. |
| F8 | witt.term.given-for-you, `senses.evidential` | yes (other words) | Apology lines 5161 and 9182, "This is My body, which is given for you"; Large Catechism lines 4136, 4207, 4372-4377 (round 1 ruling R2). |
| F9 | witt.term.good-works, `senses.evidential` | yes (as worded) | melanchthon_augsburg-confession_anon-pg275.txt, lines 494-495, "Article XX: Of Good Works. Our teachers are falsely accused of forbidding good Works". |
| F10 | witt.term.gospel, `senses.evidential` | yes (as worded); `use_note.status` set to provisional | Thesis 62 and AC VII as quoted in `senses.informational`. |
| F11 | witt.term.grace, `senses.evidential` | yes (as worded) | Catechism and Eighth Sermon quotes in `senses.informational`; luther_hymns_bacon-allen.txt, line 1291, "God saw, in his eternal grace,". |
| F12 | witt.term.doctrines-of-men, `quick_meaning` | yes (as worded) | luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15979-15982 (round 1 quote). Now agrees with `plain_meaning`, `world_word` and `use_note.means`. |
| F13 | witt.term.fear-and-love-god, `world_word`, `quick_meaning` (and the Small Catechism `sources` locus) | yes | Same Small Catechism lines as F6. `senses.personal` and `senses.translational` kept, as round 1 allowed (Large Catechism lines 2492-2494). |
| F14 | witt.term.fasting, `senses.personal` | yes (round 1's optional wording, split in two); note class corrected | melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 6950-6952, "in order to curb the flesh, lest satiety may overpower us, and render us secure and indifferent". |
| F15 | witt.term.faith, `senses.informational` (and the Eight Sermons `sources` locus) | yes (as worded) | luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14790-14792, "as, for instance, the faith". |
| F16 | witt.term.doctrines-of-men, `senses.personal` | yes (as worded) | Same file, lines 14796-14797, "Now do not make a "must" out of what is "free," as you have done"; lines 15067-15071, "both were wrong ... They wished to make a "must" out of that which is free". The first sermon rebukes those who pressed changes on the weak; "force changes on others" is fair. |
| R1 (faulty ruling: evidential gate) | all 12 | yes | Carried out by F1 to F11; faith's line was already clean and is unchanged. |
| R2, R3, R5 | given-for-you, free-will, good-works | no fault found in round 1 | Nothing to fix. |
| R4 (`use_note.years`) | all 12 | with the project lead | Not a finding. |
| Dates to restore | none listed | n/a | `git diff 538bd05a c577aba2` on all 12 records shows no line with a year added or removed. |

## Findings

None.

## Notes on the new sentences (no finding)

- Every new or changed sentence in the diff was opened against its passage. No new quoted span appears in any of them; the only quote-like words added are "a 'must'" and "a must", which the record and the sermon already use.
- No new ranking, universal, staged scheme, causal or contrast link, or false limit. Free-will lost one ranking ("The one sustained argument"); doctrines-of-men lost one false limit (F12).
- No "modern", modern scholar's name or year after the window appears in any spoken field of the 12 records.
- `sources`: every entry in all 12 records has exactly `source_id`, `locus`, `license`; no duplicates. The two changed loci (faith, fear-and-love-god) are true to their passages.
- Each changed record read whole after the fixes: self-consistent. Fear-and-love-god now says "after the first" in `plain_meaning`, `world_word`, `senses.informational`, `senses.evidential`, `quick_meaning` and `use_note.means`, and "every commandment" only in `senses.personal` and `senses.translational`, which round 1 allowed on the Large Catechism's "run through all the commandments".
- Evidential talk left in this set: none in any spoken field. "read this pass", "disclosed", "register" and "OCR-degraded" remain only in `divergence_note` lines and one `sources` locus (free-will), which are left for the lead or not spoken.

## What was searched

- Read the round 1 review file and each record's notes file section "Round 1 review fixes" in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/.
- `git diff 7cca0c00 c577aba2` and `git diff 538bd05a c577aba2` for the 12 records; grep of the latter for four-digit years.
- Read each of the 12 records whole at HEAD.
- Opened: luther_small-catechism_smith1994.txt (59-149, every "We must fear" line, 536); luther_large-catechism_bente-dau1921.txt (4218-4224); melanchthon_apology-augsburg-confession_bente-dau1921.txt (5159-5162, 8572-8582, 9180-9183); luther_hymns_bacon-allen.txt (950-995, 1288-1294); luther_works-v2-selected_jacobs-spaeth1916.txt (14785-14800, 15060-15072); melanchthon_augsburg-confession_anon-pg275.txt (448-456, 492-498); count of "Erasmus" in luther_bondage-of-the-will_cole1823.txt.
- Grepped all 12 records for attest, this pass, library, OCR, register, witness, disclos, voices, record, surviv, modern, evidence, preserved, documented, and translator names; checked hits fell only in `divergence_note`, `sources` or schema keys.
- Parsed the front matter of all 12 records to check `sources` entry shape, duplicates and `use_note.status`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
