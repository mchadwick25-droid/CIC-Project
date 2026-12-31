# cappadocian: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of findings C1 to C6 in `cappadocian_n1merge_R1_review.md` and the change log ("Merge, round 2"), read in the committed merge 86c80e20.

## Findings

| finding | records | verdict |
|---|---|---|
| C1 | figure.emmelia `bridge_line`; story.thaumaturgus-legend `absent_detail`, `not_for`; story.valens-caesarea `absent_detail` | FIXED, as written. The valens line is now three short sentences. `m1:absence-voiced` reports nothing for cappadocian. |
| C2 | story.julian-schools `absent_detail`, `confidence.divergence_note`, `not_for` | FIXED. Socrates is no longer voiced; Socrates and Sozomen sit in the unvoiced `divergence_note`. No false "only". |
| C3 | contested.homoian-nicene-reversal `means`, `not_for` | FIXED, as written. |
| C4 | gravity.triune-confession `not_for`; contested.agennetos-transmission `means` | FIXED, as written. |
| C5 | dw.where-record-thinnest `positions` | FIXED, as written. |
| C6 | figure.eustathius; contested.eustathian-radicals; story.athens-friendship (2 fields); story.sasima-wound (2 fields); quote.basil-against-delaying-baptism | FIXED, all seven lines as written. |

None of the changes adds record-talk, denies a held work, names a post-window source as the voice's source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py cappadocian`: TOTAL 0.
- `python3 -m engine.m10.cli records cappadocian`: PASS.
- `engine.m9.enforce` (whole tree): no cappadocian absence-voiced finding (round 1 had 3).

## Outside the scope (not counted)

- `cappadocian.story.brotherhood-day` `use_note.not_for`: "one person's recorded day or any named house, since we have none". This is the same "we have none" form as C1/C6. It was not a round-1 finding, so it goes to the follow-up ruling-3 sweep.

Verdict: PASS
