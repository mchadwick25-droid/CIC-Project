# Witt full-read fix pass: independent recheck, round 2, part 4 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base `538bd05a`. Read-only; this file is the only write.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking)

Records: witt.force.papal-force-ongoing, parishes-state-as-reported, popular-insurrectionary-force, print-as-medium, print-turned-inward, reformed-rival-by-absence, territorial-princely-force, the-turk, transmission-at-the-windows-edge, transmission-within-the-worlds-life. Round 1 review: `witt_full_read_review_round1_part4_2026-12-20.md`.

## Round 1 findings, faulty rulings, cross-set items and dates

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | Spoken denial "It does not show that our congregations were ignorant, cold, or negligent" | parishes-state-as-reported | yes (description; no other field held it) | LC 50-51 "very negligent in this"; TT 3150-3151 "ice cold therein, and negligent" |
| F2 (blocking) | Marburg letter cut drops "although admitting Christ's spiritual presence" | reformed-rival-by-absence | yes (description and manifestations[1]) | Currie 12748-12752 "although admitting Christ's spiritual presence in the elements". The `sources` locus still reads "agreed on nearly all points but the bread and wine"; it names the topic and says nothing of what the other side held, so no fault stands there |
| F3 (blocking) | "one English book" | transmission-at-the-windows-edge | yes | SC file 5-6, 39-41 ("From the German text ... Triglot Concordia") |
| F4 (blocking) | Editor's name "Lambert" in manifestations | territorial-princely-force | yes | v3 7, 20863 (Lambert as introducer); v3 20800-20803 (the letter quoted, "the Gospel hastens to Prussia") |
| F5 | "would have made sure that a change came" | territorial-princely-force | yes (description and manifestations[0]) | v2 14763-14766 "one could be certain that it had come from God" |
| F6 | "inspecting arm" in quotation marks | territorial-princely-force | yes | no vendored hit (round 1 and fixer's grep); now unquoted |
| F7 | household claim cited to LC 87-89 | print-as-medium | yes; SC 51 cited and source entry added | SC file line 51 "The Simple Way a Father Should Present Them to His Household"; witt.source.luther-small-catechism names that file (its line 20) |
| F8 | Rome phrase listed as a name for the force | papal-force-ongoing | yes; see finding 1 for a grammar slip the fix left | AC 631-633 "nothing that varies ... from the Church of Rome as known from its writers" |
| F9 | "He" after the hymn sentence | the-turk | yes | Hy 480-481; AC 49-53 (Diet summoned "concerning measures against the Turk") |
| F10 | added link from the signed article | reformed-rival-by-absence | yes ("Yet both sides signed") | WA 30/3 12475-12479 |
| F11 | "an unnamed riot" | popular-insurrectionary-force | yes, in other words; see finding 2 | LC 3191-3194 "murder, and riot of our enemies ... except that the prayer of a few godly men intervened" |
| F12 | "his 1543 treatise" | transmission-at-the-windows-edge | yes | no text of the treatise in any witt-mapped file (round 1 search; my grep of "Jews and their lies", "von den Juden und", "Vom Schem" hits only files no witt source record names) |
| Ruling: "across two decades" | span | parishes-state-as-reported | left for the lead (dates rule) | not a finding |
| Cross-set: women's words | "one question" | parishes-state-as-reported | yes (description and `sources` locus) | TT 3146-3151 "At that time my wife said unto me ... I answered her"; told by Luther, not placed at table; no "one question" left |
| Cross-set: visitation | "their reports are not told here" | transmission-within-the-worlds-life | yes ("We do not tell here the visitors' written protocols from the parishes.") | matches the fixed shape; parishes-state and territorial-princely also say only that we do not tell what the visitors found |
| Cross-set: Marburg | false limit "no text tells it" | reformed-rival-by-absence | no such limit stands | "We tell the Reformed side no further than these signed words and our founder's letters" limits our telling of the other side; it does not say only the letters tell Marburg |
| Dates to restore | none listed in round 1 | all ten | n/a | `git diff 7cca0c00 c577aba2` for these ten removes no year |

## Findings

1. **NON-BLOCKING. witt.force.papal-force-ongoing, `description`, changed words:** 'The sermons call it "the pope... the Antichrist," the catechism calls it "the old way under the Pope" (LC 4327).'
   The fix for round 1 finding 8 cut the list's last item and its "and". Two full clauses are now joined by a comma alone. The facts are right: LC line 4327 reads "also my scruple, especially from the old way under the Pope". The sentence just reads as a run-on.
   Minimal fix: 'The sermons call it "the pope... the Antichrist," and the catechism calls it "the old way under the Pope" (LC 4327).'

2. **NON-BLOCKING. witt.force.popular-insurrectionary-force, `description`, changed words:** 'By 1529 the catechism remembers the "murder, and riot of our enemies," and how prayer checked it:'
   The words are true to `cic/texts/luther_large-catechism_bente-dau1921.txt` lines 3191-3194: "has checked or quelled the counsels, purposes, murder, and riot of our enemies ... except that the prayer of a few godly men intervened like a wall of iron on our side". But the first paragraph of the same field already says: 'The Large Catechism speaks of an unnamed "murder, and riot of our enemies" quelled by prayer (LC 3190-3196)'. Read whole, the record now gives the same quotation and the same point twice.
   Minimal fix: 'By 1529 the catechism remembers how prayer checked our enemies:'

## Checks on every new or changed sentence (no further finding)

- parishes-state: "It is not a count of each parish, and we do not use it to judge any one congregation." No denial of the founder's words remains. "Our founder tells that his wife, Katharina von Bora, once asked him why we are so cold in prayer (TT 3145-3150)" matches TT 3146-3148 ("we are very cold and careless in praying"). The new locus "TT 3145-3151" covers the telling and the answer; its quoted span "At that time my wife said unto me" matches TT 3146-3147 exactly.
- reformed-rival: "though they granted that Christ is present in spirit" and "while granting Christ's spiritual presence" match Currie 12750-12752. The Landgrave sentence stays within Currie 12752-12756.
- territorial-princely: '"the aid of the authorities,"' matches v2 14764-14765. "Luther's letter as later editors quote it" is true to v3 20800-20803 ("In 1525 he wrote to the Bishop of Samland").
- print-as-medium: the new `sources` entry has exactly `source_id`, `locus`, `license`; the source record exists; line 51 holds the quoted heading word for word. No duplicate entry.
- the-turk, transmission-at-the-windows-edge, transmission-within: new sentences checked above; no new ranking, universal, link or false limit.
- No new quoted span of 8 or more words in any of the ten.
- Spoken fields of all ten grepped for "modern", "Lambert", "Strauss", other editor names, years 1600-1999 and record talk ("attested", "library", "record", "evidence", "survives"): no hit in a spoken sentence. "Currie" and "TT" appear only inside citation parentheses, as before this round.
- print-turned-inward: unchanged this round (round 1 Pass); not re-reviewed.

## What was searched

- The round 1 part 4 review file, whole.
- `git diff 7cca0c00 c577aba2` (word diff) for the ten records; `git diff --stat` for `records/witt/force`.
- Each of the ten records read whole at HEAD.
- The "Round 1 review fixes" section of each record's notes file in `records_full_read_2026-12-20/witt/`.
- Lines opened: TT 3143-3152; LC 3188-3196, 4327 (grep); SC file 45-53; Currie 12744-12756; v2 14760-14767; v3 20798-20804; AC 45-56, 629-634; `records/witt/source/witt.source.luther-small-catechism.md`.
- Greps: the 1543 treatise titles over `cic/texts`; record talk, modern names and post-window years over the ten records' spoken fields.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
