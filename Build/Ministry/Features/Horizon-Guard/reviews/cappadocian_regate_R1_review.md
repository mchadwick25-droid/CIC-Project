# cappadocian: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: cappadocian
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 5 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/cappadocian/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/cappadocian.md`.
- Verdict: **REVISE**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate cappadocian --base origin/main` prints `regate cappadocian: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py cappadocian` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records cappadocian` prints `records cappadocian: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `cappadocian.contested.homoian-nicene-reversal` | claim | REVISE | Finding 1. The last two sentences turn the account's framing into a general law. |
| `cappadocian.dw.authority-and-spread` | positions[0] | REVISE | Finding 2. "Its discipline came straight" is unidiomatic and unclear. |
| `cappadocian.dw.cost-and-the-letters-that-held-us` | positions[0] | PASS | Friendships, family peace, named cases and the "not only in general" limit all kept. |
| `cappadocian.dw.holy-spirit-honored` | positions[1] | PASS | Same claim; "words of praise, not a treatise" kept. |
| `cappadocian.dw.macrina-and-its-cost` | positions[0] | PASS | "Well known" and "founding resolve" kept. "We treat it" reads as her leadership; acceptable. |

## Findings (blocking)

**Finding 1. `cappadocian.contested.homoian-nicene-reversal` claim.** (a) The old claim said the Nicene account fairly tells the reversal *as* persecution and exile under a hostile establishment and vindication under a friendly one. The new text ends "A hostile establishment brings persecution and exile. A friendly one brings vindication." In the present tense and cut loose from the account, these read as a general maxim the world asserts, not as the shape the Nicene account gives the story. A contested_claim's proposition must keep its exact meaning, and this sharpens it into something the record does not claim. Keep the drafter's opening and tie the frame back to the account:

> The Nicene minority endured. It lived under the Homoian court church. That was the church of Constantius and Valens. It held on, reign by reign. Then, all at once, Theodosius made it the established church. We hold the Nicene account of this reversal. It tells the story fairly. In it, a hostile establishment meant persecution and exile. A friendly one meant vindication.

Score: FK 5.9, FRE 64.8.

**Finding 2. `cappadocian.dw.authority-and-spread` positions[0].** (c) The drafter flagged this. "Its discipline came straight, in letters we hold" is not idiomatic English. "Came straight" can be read as "came directly to us" or "was honest", and it hides the old meaning: the two-level office is disciplined directly in letters we hold (Basil's letters to the chorepiscopi). "One was ... One was ..." also needs "The other". Replacement:

> authority ran through named sees. It came in two levels. One was the metropolitan bishop. The other was the village chorepiscopos. We hold the very letters that keep it in line

Score: FK 5.5, FRE 66.8. "The very letters" keeps the force of "directly": the discipline is in the letters themselves, not reported about them.

Verdict: REVISE
