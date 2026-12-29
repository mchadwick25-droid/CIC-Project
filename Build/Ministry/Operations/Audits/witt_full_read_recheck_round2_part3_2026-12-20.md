# Witt full-read fix pass: independent review, round 2 (targeted recheck), part 3 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 saw `7cca0c00`. Base of the pass `538bd05a`.
Round 1 file rechecked: `Build/Ministry/Operations/Audits/witt_full_read_review_round1_part3_2026-12-20.md`.
Records: the ten ids in `/home/claude/work/p2/assign/witt_W3.txt`.

VERDICT: REVISE (1 blocking, 0 non-blocking)

Every round 1 finding that could be fixed in a spoken or sources field was fixed, in every field where it stood. The one blocking finding is in a NEW sentence the fix round added to `witt.force.internal-radical-force`.

## Table of round 1 findings, rulings and dates

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking): "the world's martyrs were monks" | inheritance-refused | yes | Hymns 1789-1790 ("Their monkish garb from them they take"); Currie 9359-9361 (Zutphen), 11163-11165 (Kaiser). Now "the Brussels martyrs were monks". No other field held the old words. |
| Finding 2: "gave embattled Christendom a milder voice" | imperial-force-ongoing | yes | AC 631-633; Ap 6729-6731; v1 408-409. Now "In the Confession, embattled Christendom spoke in a milder voice." |
| Finding 3: "That later stage" pointing at 1545 | papal-force-initiating | yes | AC 631-633; v1 408-409. Sentences reordered as asked. |
| Finding 4: "asks in 1522 for 'the aid of the authorities'" | imperial-frame | yes | v2 14764-14766: "had obtained the aid of the authorities". Quoted span matches. |
| Finding 5: Currie locus for "against us" | imperial-force-ongoing, imperial-frame | yes | Currie 6272-6273 "For a terrible Edict has been issued against us". Both loci now add 6243-6273. Letter LX's heading stands at 6244, so the span starts one line early (6243 is "(Walch, 6.)" of LIX). The quoted words lie inside it; not a finding. |
| Finding 6: Christian Nobility locus for "Antichrist" | confessional-territorial-transformation, imperial-force-ongoing | yes | v2 4253-4254 "to prove the pope the true Antichrist"; 4295 "if he is not Antichrist, then let some one else tell who he can be!" Added to sources in both, and to manifestations in confessional-territorial-transformation. |
| Finding 7: Confutation laid before the Emperor | imperial-force-ongoing | yes (other words) | Ap 5866-5868 "the Confutation which they had the presumption to obtrude upon His Imperial Majesty"; Ap 4145-4146 "now, in this assembly, the authors of the _Confutation_ have in clear words condemned this". "our opponents pressed the Confutation on the Emperor" is true to "obtrude upon". Locus added. |
| Finding 8: tie Karlstadt to the changes | internal-radical-force | partly | Added sentence and Currie source exist and the quote matches (Currie 7205-7206). The placement makes the sentence untrue. See finding 1 below. |
| Finding 9: hymn source missing | inheritance-refused | yes | `witt.source.luther-ein-neues-lied-wir-heben` exists, `kind: vendored`. Hy 1789-1800 holds both quoted spans ("Their monkish garb from them they take" at 1789; "True priests of God's own making" at 1800). |
| Finding 10: LC locus for indulgences | friars-conviction | yes | LC 1316-1318 and 3806-3807. `grep -i indulgen` in the LC file gives only 1318 and 3807, so "only as a thing of the past" stays true. Both locus quotes match. |
| Finding 11: stale divergence notes | absent-inputs, imperial-frame, inheritance-refused, internal-fracture-fenced | left for the lead by rule | Not a finding (brief rule 8). |
| Ruling: the three borderline year removals (1580; the Regency edict; 1526) | confessional-territorial-transformation, imperial-force-ongoing, inheritance-refused | not restored; with the lead | Round 1 put them to the project lead. Not a finding. |
| Ruling: Book of Concord source record points to an unvendored edition | confessional-territorial-transformation | held out; with the lead | Not a finding. |
| Cross-set item: "semi-autonomous princes" | imperial-frame | yes (other words) | Kidd No. 149, file 20570-20577 (section 15): "let them enjoy their religious belief, liturgy and ceremonies as well as their estates and other rights and privileges in peace"; section 16 at 20581-20582 the same for the old religion. "many princes and cities, each with its own rights and privileges" is fair synthesis: the estates in Kidd include the princes, and AC 1557-1567 shows two city senates among the signers. The new Kidd locus quote matches. `name` still has the word; left for the lead by rule. |
| Dates to restore | (none in this set) | n/a | Round 1 listed none. Neither of the two dates restored this round (true-priests, augsburg-before-cajetan) is in my set. |

Records with no change this round: absent-inputs-1525-and-1555, internal-fracture-fenced, laitys-need-for-assurance (`git diff 7cca0c00 c577aba2` is empty for each; their notes say only finding 11 or nothing applied to them). Each matches what round 1 asked.

## Findings

### 1. BLOCKING: witt.force.internal-radical-force, description, first paragraph (new sentence)

Words: "They touched the mass, communion in both kinds, images, and monks and nuns leaving. Our founder wrote that what was done was wrong, "no matter how many Carlstadts approve of it.""

Passage of the new sentence: `cic/texts/luther_letters-of-martin-luther_currie1908.txt`, letter LXXI (heading at 7147), "Perhaps December 1521" (7152). Lines 7203-7206: "You have gone about the business in a way of which I cannot approve, using your fists and if this happen again I shall not take your part. You began without me, so carry it on without me. What you have done is wrong, no matter how many Carlstadts approve of it." Lines 7172-7174 name what he means: "attacks on the mass, pictures, and the sacrament".

Why: the fixer placed the sentence after the list so that "what was done" points to the list. That makes the founder call every listed change wrong, including monks and nuns leaving. The Eight Sermons, which this record cites, say the opposite on that item and agree with the goal on the mass:
- `cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt` 14983-14984: "whether monks and nuns shall leave the cloisters. These things are matters of choice"; 15013-15015: "Would to God all monks and nuns could forsake the cloisters".
- same file 14762-14767: "I agree, but what becomes of order? ... I, too, would have taken steps toward the same end if it had been a good thing to do".
The letter itself faults the way it was done ("using your fists"), not each change. As placed, the sentence is contradicted by a vendored text. A side point: the letter is dated by Currie perhaps December 1521, while the paragraph opens "In 1522"; the minimal fix below does not need a date.

Minimal fix: "Our founder wrote that the way they went about it was wrong, "no matter how many Carlstadts approve of it."" The quoted span and the source entry stay as they are.

## Other checks on the round's diff

- inheritance-refused: the last paragraph now agrees with the fixed shape for martyrs. It calls only the Brussels pair monks and speaks of "a martyr story in song", not "one" or "only". No other record in my set speaks of martyrs.
- imperial-force-ongoing: "In the Confession, embattled Christendom spoke in a milder voice" agrees with the fixed shape for the Augsburg Confession (no "renaming"). The record says the Confession's doctrine does not vary "from the Church of Rome" (AC 631-633). papal-force-initiating and confessional-territorial-transformation say the same.
- New `sources` entries in all seven changed records: each has exactly `source_id`, `locus`, `license`, and no `source_id` repeats within a record.
- No new quoted span of 8 or more words in a spoken field. New spoken quotes: "obtained the aid of the authorities" (v2 14765-14766, matches); "no matter how many Carlstadts approve of it" (Currie 7206, matches).
- No "modern", no scholar's name, and no year after the world's window was added to any spoken field.
- Marburg, visitation, women's words and "a father is a priest in his own house" do not appear in my ten records.
- Each changed record read whole after the fixes: self-consistent apart from finding 1.

## What was searched

- `git diff 7cca0c00 c577aba2` (plain and word diff) for all ten records; numstat to confirm which changed.
- The "Round 1 review fixes" section of each of the ten notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.
- Each changed description read whole: confessional-territorial-transformation (sources and manifestations), friars-conviction, imperial-force-ongoing, imperial-frame, inheritance-refused, internal-radical-force, papal-force-initiating.
- v2 Christian Nobility 4250-4256, 4293-4296; v2 Eight Sermons 14762-14767, and `grep` for "cowl", "nuns", "monks", "cloister" in 14600-15800 (read 14983-14984, 15013-15026).
- Currie 6200-6208, 6240-6275 (letter LX heading at 6244), 7145-7215 (letter LXXI); `grep` for "a terrible Edict", "Carlstadts", "attacks".
- Apology 4140-4149, 5860-5872, 6727-6732. AC 628-634. LC 1314-1319, 3804-3808, and `grep -i indulgen` in the LC file.
- Kidd 20565-20595 (No. 149, sections 15-17).
- Hymns 1785-1802; source record `witt.source.luther-ein-neues-lied-wir-heben`.
- A YAML parse of the `sources` list of each changed record for duplicates and malformed entries.
- `grep` across my ten records for "martyr", "Marburg", "visitation", "renam", "modern", "priest in his own", "only our", "no text", "Brussels".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
