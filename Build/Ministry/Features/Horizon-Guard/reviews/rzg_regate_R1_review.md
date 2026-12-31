# rzg: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: rzg
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 1 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/rzg/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/rzg.md`.
- Verdict: **REVISE**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate rzg --base origin/main` prints `regate rzg: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py rzg` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records rzg` prints `records rzg: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `rzg.witness.one-conviction-two-enactments` | positions[1] | REVISE | Finding 1. "That is why" was dropped, losing the causal claim about 1549. |

## Findings (blocking)

**Finding 1. `rzg.witness.one-conviction-two-enactments` positions[1].** (a) The old text said "That is why, when we did put our names to one page together in 1549, it changed nothing ...". The reason the 1549 page changed nothing was the shared authority just described. The new text keeps the facts but drops "That is why", so the two cities' signing reads as an unrelated aside. The record's argument is lost. Replacement, the drafter's text with the link restored:

> We do not read this as two churches that happen to agree. We read it as a sign that the conviction is real. The same scriptural authority was argued for aloud in one city. In the other it was built up in fixed sequence. It produced doctrine that neither city could have dictated to the other, and neither had to. In 1549 we did put our names to one page together. That is why it changed nothing about how either city tests doctrine day to day. We did not need to become one method to already share one authority.

Score: FK 5.8, FRE 75.3.

Verdict: REVISE
