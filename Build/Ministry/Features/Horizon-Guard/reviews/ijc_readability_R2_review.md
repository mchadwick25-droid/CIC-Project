# ijc: readability pass (regate), review round 2

- World: ijc
- Round: 2 (targeted recheck of the round 1 findings only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the two blocking findings in `ijc_readability_R1_review.md`, checked against the records as they now stand and the "Round 1 revisions" list under "Readability pass (regate)" in `sweep/ijc.md`.
- Verdict: **PASS**

## Checks run

1. `python -m engine.m10.cli regate ijc --base origin/main` prints `regate ijc: PASS`. Its notes are fields unchanged from the base.
2. `scan.py ijc` prints total 0.
3. Each revised field was graded with `gates.grade_text` and compared with the figure the round 1 review predicted.

## Findings rechecked

| R1 finding | field | text now | grade now (R1 predicted) | result |
|---|---|---|---|---|
| 1 | `ijc.gravity.orthodoxy-enforcement` description | "The reversal is evidence for the mechanism, not against it." | FK 7.0, FRE 60.1 (7.0, 60.1) | Closed. "Proof" is gone. The claim is back at HEAD's strength. |
| 2 | `ijc.force.western-fragmentation` description | "It is a clear sign that the political order the alliance was built beside is not permanent." | FK 7.8, FRE 60.7 (7.8, 60.7) | Closed. The forecast "will not last" is gone, so the West's later fall no longer leaks in, and "built beside" keeps the alliance's relation to that order. |

## Other changes

The round 1 revisions applied only these two findings. Optional notes 3, 4 and 5 were not applied and stand as round 1 left them.

## Reading

Both revised fields read clearly. In `orthodoxy-enforcement`, the next sentence, "That is what lasts", refers back to the mechanism; it read the same way before the fix and is clear in context.
