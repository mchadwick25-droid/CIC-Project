# syr: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: syr
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 3 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/syr/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/syr.md`.
- Verdict: **PASS**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate syr --base origin/main` prints `regate syr: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py syr` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records syr` prints `records syr: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `syr.dw.outsiders-empire` | positions[0] | PASS | Public, civic, buildings, assemblies, the city's written accounts. |
| `syr.force.raza-inheritance` | description | PASS | Glosses check against the world's own records: raza as symbol carrying hidden power, shrara as truth ("the shrara (truth) it discloses", "shrara, the truth the symbol carries"). "The hidden sign" is accurate. The raza still discloses the shrara, not the reverse. |
| `syr.force.yazdegerd-toleration` | description | PASS | 399, Yazdegerd I, decades of persecution and quiet, first formal toleration, 410, and the honest limit all kept. See optional note. |

## Findings (blocking)

None.

## Optional notes (not blocking)

1. `syr.force.yazdegerd-toleration`: the old "the hinge without which the synod of 410 could not have met" lost its image. Adding "That was the hinge." before "Without it ..." keeps it and scores FK 4.5, FRE 79.9.

Round-2 note (Opus, 2026-12-17): the optional wording "That was the hinge." was applied word for word in commit 43794b66 and checked: no claim lost, no record-talk, FK 4.5, FRE 79.9; `regate syr` and `records syr` PASS.

Verdict: PASS
