# gallic: record-talk sweep, reading bar for the touched fields (regate), review round 1

- World: gallic
- Reviewer: Opus
- Date: 2026-12-17
- Cycle reset: the regate rewrites are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
- Subject: the 1 field(s) rewritten in commit f8094e2d (`git show HEAD -- records/gallic/`), each compared old (HEAD^) against new (HEAD), and the table under "## Reading bar for the fields the sweep touched (regate), 2026-12-17" in `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/gallic.md`.
- Verdict: **PASS**

## Checks run

1. `PYTHONPATH=. python3 -m engine.m10.cli regate gallic --base origin/main` prints `regate gallic: PASS`. Every note it prints is a field unchanged from the base.
2. `rt_hits.py gallic` (the sweep's record-talk scan) prints `TOTAL 0`.
3. `PYTHONPATH=. python3 -m engine.m10.cli records gallic` prints `records gallic: PASS`.
4. Each rewritten field was compared with its HEAD^ text for (a) lost or changed claims, names, dates, numbers, qualifications and honest limits; (b) added material; (c) voice, fluency and flattening; (d) record-talk, false absence and out-of-window writers. Every replacement text below was scored with `engine.m7.turn_readability.score_turn`.

## Field verdicts

| record | field | verdict | note |
|---|---|---|---|
| `gallic.dw.laughed-at-and-reported` | positions[2] | PASS | All four objects of laughter kept: half cloak, mean clothes and hair, Egyptian dress in Gaul, visions. See optional note. |

## Findings (blocking)

None.

## Optional notes (not blocking)

1. "is told to us as" became "is told as". "To us" carried the record's point that we know this only from what others reported (the field sits under "laughed at and reported"). Restoring it costs nothing: "what struck others is told to us as laughter and derision. They laughed at a half cloak, at mean clothes and disgusting hair, at Egyptian dress in a Gallic climate, and at visions" scores FK 7.3, FRE 72.2.

Round-2 note (Opus, 2026-12-17): the optional wording "told to us as" was applied word for word in commit 43794b66 and checked: no claim lost, no record-talk, FK 7.3, FRE 72.2; `regate gallic` and `records gallic` PASS.

Verdict: PASS
