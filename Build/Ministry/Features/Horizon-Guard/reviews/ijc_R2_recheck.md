# Horizon guard review: ijc, round 2 (targeted recheck)

World: ijc (Church and Empire, Rome, Constantinople and Milan, c. 312-451). Round: 2. Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Scope: each finding of `ijc_R1_review.md` against `git diff -- records/ijc/`, and the round-2 edits listed in the "Round 2" section of `sweep/ijc.md`. The Leo Ep. 104 (452) records (`quote.leo-things-secular`, `demo.never-settled`, `force.leo-rejects-canon-28`) are held for the project lead and are not a finding.

## Checks run

- `scan.py ijc` printed `ijc 0`.
- `gates_world.py ijc` against the baseline: readability went from 113 to 108, cells-required from 4 to 3, horizon from 13 to 0. use-note-present stays at 1 (`quote.leo-things-secular`, held). No gate is above baseline. Every field still failing readability was already failing at baseline; no newly failing field. `dw.collections-discipline` positions[2] and `dw.record-under-question` positions[2] now pass.

## R1 findings

| # | record | status |
|---|---|---|
| 1 | figure.theodosius bridge_line | Fixed. "writing decades on, say" restores the time gap and reports a claim. Splitting the earlier sentence changes no content. |
| 2 | demo.bread-and-cup exchange[1] | Fixed with the given text. |
| 3 | dw.bread-made-body, quote.ambrose-blessing-changes-nature not_for[0] | Fixed. The guard is narrow again and true. |
| 4 | dw.baptism-threshold text, not_for[1] | Fixed. No frame on the visitor's age. The guard is now true. |
| 5 | dw.women-authority-cost | Fixed. I checked npnf101 lines 13748-13756: "Justina, the mother of the boy-Emperor Valentinian, persecuted Thy servant Ambrose". `ijc.source.augustine-confessions` exists. The divergence_note now names both grounds. The not_for line on Ambrose's letter still holds. |
| 6 | story.vigil-in-basilica absent_detail | Fixed. "We do not hold the law's own text". |
| 7 | story.emperor-penance absent_detail | Fixed. |
| 8 | story.vision-and-alliance locus | Fixed. The doubt sits in the unvoiced locus. |
| 9 | story.eutropius-at-the-altar not_for[1] | Fixed. |
| 10 | chalcedon-failed-consensus, sacramental-institutional-tension, core formation_logic | Fixed. The `means` of sacramental-institutional-tension was aligned too ("in all our years"). That is true to the description. |
| 11 | dw.collections-discipline positions[2] | Fixed. The field now passes readability. |
| 12 | core cautions | Fixed. The labels are plain, and "our juridical self-presentation" is in place. |
| 13 | core thinness | Fixed ("mostly"). |
| 14 | force.western-fragmentation | Fixed ("early 5th"). |
| 15 | gravity.precision-seeking not_for[0] | Fixed. |
| 16 | dw.record-under-question positions[2] | Fixed. |

Round 2 introduced no new wrong, unsupported or breaching text. No limit was crossed: no quote.text, story.text, modern_rendering or living_traditions edit, no notes added, no records deleted.

## Findings

None blocking. None minor within scope.

## Outside this round's scope, for the coordinator

`core.imperial-juridical` cautions item 6 has said since HEAD that only Confessions 9.7 is drawn on from Augustine. Two voiced quotes cite other works of his: `quote.happy-christian-emperors` (City of God V.24) and `quote.compelled-to-come-in` (Correction of the Donatists). The voice now reads cautions word for word, so it could disown quotes it holds. Round 2 reworded this item but did not cause the error, and R1 did not flag it. So I do not count it against this round. Suggested replacement for item 6 (scored alone: FK 8.3, FRE 69.0):

"6) WHAT WE DRAW ON IS NARROW: Athanasius wrote a great deal of his own; we draw only on Julius I's letter, which he quotes in his Apologia. Augustine also wrote a great deal. We draw on only a few of his passages: what he saw in Ambrose's Milan, told in the Confessions, and short passages from the City of God and from his letter on the correction of the Donatists. We do not draw on the Cappadocian fathers at all. None of this limits what happened in our years - only what we draw on."
