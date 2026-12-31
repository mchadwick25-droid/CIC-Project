# rzg: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of finding R1 in `rzg_n1merge_R1_review.md` and the change log ("Merge, round 2"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| R1 | rzg.core.the-reformed-cities-zurich-and-geneva `thin_topics[].note` (ordinary practice) | FIXED. Reads "We give no account of ordinary daily or lay religious practice at either city." It no longer denies the Consistory registers and agrees with rzg.limit.consistory-case-narrative. No record-talk; plain. |

## Checks

- `rt_hits.py rzg`: TOTAL 0.
- `python3 -m engine.m10.cli records rzg`: PASS (existing waiver: no search_record).

Verdict: PASS
