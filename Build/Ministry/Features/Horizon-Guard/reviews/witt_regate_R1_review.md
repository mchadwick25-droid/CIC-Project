# witt: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: witt
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 5 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/witt/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/witt.md`.
- Verdict: **PASS**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate witt --base origin/main` prints `regate witt: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py witt` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records witt` prints `records witt: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `witt.contested.household-catechism-reception` | claim | PASS | 1529, founder and confessional voice, parish-level failure, the visitation reports, preached/printed/administered, not learned or held: all kept. "In substance" carries "substantially". |
| `witt.dw.cold-and-careless-among-us` | positions[1] | PASS | Same limit. |
| `witt.dw.how-the-promise-reached-us` | positions[3] | PASS | Same claim; the creed's "Yes, this is true" kept. |
| `witt.dw.what-we-have-never-settled` | positions[0] | PASS | Both alternatives and the founder/village limit kept. |
| `witt.dw.what-we-have-never-settled` | positions[2] | PASS | The theses, the dated letter and the private, deferential request kept. "That act is nailing his theses" is plain but grammatical. |

## Findings (blocking)

None.

Verdict: PASS
