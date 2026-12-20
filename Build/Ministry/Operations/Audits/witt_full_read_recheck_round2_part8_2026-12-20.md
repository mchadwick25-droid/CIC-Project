# Witt full-read fix pass: independent review, round 2 (targeted recheck), part 8

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`, round 1 state `7cca0c00`, base `538bd05a`.
Round 1 file rechecked: `Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md`.
Records: witt.term.neighbor, obedience, office, pastor, patience, perfection, pope-and-antichrist, prayer, promise-and-testament, purgatory, repentance, sacrament.

VERDICT: REVISE. 1 blocking finding, 1 non-blocking finding. All 9 round 1 findings were fixed in the spoken fields, apart from the parts left for the lead by rule. No dates were listed to restore, and none were lost.

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| 1 | witt.term.neighbor (evidential) | yes | Small Catechism lines 99, 117, 128, 144; v2 lines 14713-14714 |
| 1 | witt.term.obedience (evidential) | yes (other words, true) | Augsburg Confession lines 425-428 |
| 1 | witt.term.office (evidential) | yes | v2 lines 2163-2164, 2221-2231; Augsburg Confession line 1330 |
| 1 | witt.term.pastor (evidential) | yes | Large Catechism lines 42-68; Augsburg Confession lines 706-712 |
| 1 | witt.term.patience (evidential) | yes | Apology lines 2545-2546; Table Talk lines 3008-3015 |
| 1 | witt.term.pope-and-antichrist (evidential) | partly: "Attested" gone, but the new line is finding 1 below | Augsburg Confession lines 629-634; v2 lines 4294-4296, 15022-15024 |
| 1 | witt.term.prayer (evidential) | yes | Table Talk lines 3141-3150 |
| 1 | witt.term.promise-and-testament (evidential) | yes | Apology lines 926-936 |
| 1 | witt.term.repentance (evidential) | yes | v1 lines 1154-1160; Augsburg Confession lines 338-348 |
| 1 | witt.term.sacrament (evidential) | yes | Apology lines 6434-6443 |
| 2 | witt.term.repentance (false_friend, and the Staupitz locus) | yes | v1 lines 1674-1681 |
| 3 | witt.term.obedience (plain_meaning, quick_meaning, personal, translational, use_note.means; new source) | yes in the five named fields; world_word still says "save only" (finding 2) | v3 lines 13498-13512; Augsburg Confession lines 425-428 |
| 4 | witt.term.prayer (informational, evidential) | yes | Table Talk lines 3141-3150 |
| 5 | witt.term.sacrament (plain_meaning, locus) | yes | v2 lines 10358-10366; Apology lines 6434-6443 |
| 6 | witt.term.promise-and-testament (informational) | yes | Apology lines 926-936 |
| 7 | witt.term.prayer and witt.term.patience (divergence_note) | not changed; left for the lead by rule, not a finding | n/a |
| 8 | witt.term.repentance (informational) | yes | v2 lines 8950-8956 |
| 9 | witt.term.patience (personal) | yes | Table Talk line 3012 |
| 9 | witt.term.pastor (translational) | yes | Large Catechism lines 49-52, 73 |
| Ruling | witt.term.repentance "every register we use" (fair) | reworded "every way we speak"; true | as above |
| Ruling | case-only quoted spans (pope, sacrament) | left for the quote checker | n/a |
| Dates | none listed | no year or span lost: every year removed in the diff from `538bd05a` stands again (1517, 1519, 1520, 1522, 1530, 1539) | `git diff 538bd05a c577aba2` per record |

Other changes checked and sound:
- witt.term.pastor, cross-set item "usually married" changed to "free to marry, as our priests did" in plain_meaning, quick_meaning, use_note.means, false_friend, informational and translational. Augsburg Confession lines 706-712: "our priests were desirous to avoid these open scandals, they married wives". True; no frequency claim left.
- witt.term.perfection, new evidential: "We say it in our confession and in the Apology's twenty-seventh part. Our founder says it too, in his book on how far rulers are to be obeyed." Apology line 9561 "Article XXVII (XIII): _Of Monastic Vows._" and line 9827 "perfection is growth in the fear of God"; v3 line 11794-11797 "SECULAR AUTHORITY: TO WHAT EXTENT IT SHOULD BE OBEYED." and lines 12083-12088 "they exist in the heart, in faith and love, so that they who believe and love the most are the perfect ones". The record already cites Secular Authority. True.
- witt.term.obedience, new `sources` entry for Secular Authority, lines 13500-13510: the source record exists (`records/witt/source/witt.source.luther-secular-authority-to-what-extent-it.md`); the locus matches the lines ("if you command me to believe, and to put away books, I will not obey; for in this case you are a tyrant and overreach yourself"). "No ruler may command what we believe" is fair synthesis.
- witt.term.prayer, retrieval and not_for lines now say the exchange Luther "told of at table", which agrees with the fixed shape (Table Talk line 3141 "At that time my wife said unto me").
- All twelve `sources` blocks: every entry has exactly `source_id`, `locus`, `license`; no duplicates.
- No "Attested", "this pass", "register", "library" or "weighted" is left in any `senses.evidential` of this set. Those words remain only in `register:` and `confidence.divergence_note`, which are not in scope. No modern scholar, editor or "modern" appears in a spoken field.

## Findings

### 1. BLOCKING. witt.term.pope-and-antichrist: the confession is still told as naming the adversary "the Church of Rome"
Field `senses.evidential` (new this round): "Both our voices speak of him. Our polemics (1520-21, 1539-45) call him Antichrist. Our confession (1530) speaks instead of the Church of Rome as its writers show it."
Same fault, outside the diff but plainly contradicted by the passage open:
- `senses.informational`: "Before the Emperor the same adversary is ''the Church of Rome as known from its writers''".
- `world_word`: "the pope -- 'Antichrist' in polemic, 'the Church of Rome' in confession".
Passage: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 629-634: "This is about the Sum of our Doctrine, in which, as can be seen, there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers. This being the case, they judge harshly who insist that our teachers be regarded as heretics."
Why: in the confession, "the Church of Rome as known from its writers" is the church our doctrine claims to agree with. It is not a second name for the adversary. "Speak of him ... speaks instead of the Church of Rome" puts the phrase where "Antichrist" stood, so the voice can say the confession renamed Antichrist. The fixed shape for this world bars that. The record's own plain_meaning and use_note.means already tell it rightly ("claimed our teaching did not differ from that Church as its own writers showed it").
Minimal fix:
- evidential: "Both our voices speak of him. Our polemics (1520-21, 1539-45) call him Antichrist. Our confession (1530) does not use that name. It claims our teaching does not differ from the Church of Rome as its writers show it."
- informational, replace the sentence: "Before the Emperor our confession claims no difference from ''the Church of Rome as known from its writers''".
- world_word: "the pope -- 'Antichrist' in polemic; in the confession, no claimed difference from the Church of Rome".
(`divergence_note` carries the same framing; it is left for the lead by rule and is not part of this finding.)

### 2. NON-BLOCKING. witt.term.obedience, `world_word`: the single limit still stands in one field
Words: "obedience -- owed to parents and magistrates as to God, save only when commanded to sin".
Passage: cic/texts/luther_works-v3-selected_various1930.txt, lines 13506-13510: "But if you command me to believe, and to put away books, I will not obey; for in this case you are a tyrant and overreach yourself".
Why: finding 3 of round 1 was fixed in the five fields it named, but this field keeps the "only" limit. The fixer left it as a label field "for the lead". `world_word` is not among the fields the brief reserves for the lead. The phrase is the confession's own (Augsburg Confession lines 425-428), so it is not untrue as the confession's words, but unmarked here it reads as the record's own single limit, against the other fields.
Minimal fix: "obedience -- owed to parents and magistrates as to God, but never to a command to sin or a command over faith".

## What was searched
- The round 1 review file for part 8, whole.
- `git diff 7cca0c00 c577aba2` for all twelve records (nine changed: neighbor, obedience, office, pastor, patience, perfection, prayer, repentance, sacrament; and pope-and-antichrist and promise-and-testament, also changed; purgatory unchanged). `git diff 538bd05a c577aba2` per record for years removed and added.
- The "Round 1 review fixes" section of each record's notes file under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.
- Each changed record read for its spoken fields after the fixes; pope-and-antichrist, perfection and obedience front matter read whole.
- cic/texts/melanchthon_augsburg-confession_anon-pg275.txt: lines 622-640, 706-713.
- cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt: lines 926-936, 6434-6443; grep "Article XXVII", "growth in the fear" (lines 9561, 9827).
- cic/texts/luther_works-v3-selected_various1930.txt: lines 11794-11800, 12070-12090, 12128-12136, 13498-13512.
- cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt: lines 1672-1682.
- cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt: lines 8950-8957, 10358-10366.
- cic/texts/luther_large-catechism_bente-dau1921.txt: lines 70-75.
- `records/witt/source/` listing for the Secular Authority source record.
- grep of the twelve records for "attested", "this pass", "register", "library", "weighted", "documented", "modern", and editor names; grep of obedience for "only", "single", "one limit".
- A YAML parse of each record's `sources` for entry keys and duplicates.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
