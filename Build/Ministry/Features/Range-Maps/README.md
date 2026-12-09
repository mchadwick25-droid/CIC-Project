# Range Maps

A pilot test on one world, the Scattered Households (`pahc`, Chloe). Converged with Mark on 2026-12-08 (Decision-Log, entries 1–9).

## The idea

A conversation must carry the whole range of what a tradition held, not the few passages a search happens to pull. So the range is prepared ahead of time, topic by topic. For each topic, a research pass maps every position the tradition held, with its witness, its source lines, a confidence level, and what it must not be stretched to say. In the conversation, the engine only has to find the topic. The answer then gets the topic's whole map.

This moves the hard work from conversation time to build time. That is the lesson of the Church Family Tree's engine, whose research step this pilot borrows (`../Church-Family-Tree/Engine/steps/research.md`).

## Scope

- **World:** `pahc`. Window 70–200 (`records/pahc/world_core/`).
- **Topics:** the sub-questions of seven Question Repository clusters (`../Question-Coverage/Coverage-Maps/`): C1 Jesus, C2 God, Trinity and Spirit, C3 hell and after death, C4 salvation, C7 worship, baptism and prayer, C8 women, the enslaved and marriage, C14 suffering, doubt and leaving. Eight sub-questions each, 56 topics.
- **Not in scope:** live, the registry, the Tree's links, any world's records. Maps stay here until the result is known.

## Steps

1. **Map** (`steps/map.md`, Opus): one map per cluster, in `maps/pahc/`.
2. **Check** (`steps/check.md`): `Build/Ministry/Features/Range-Maps/tools/check_map.py` sets every quoted line beside its source file; a fresh Opus reader then re-verifies the quotes and runs a claims check for skew.
3. **Calibrate:** Mark judges a small set of maps. The checks must agree with his verdicts before they are trusted on the rest. The first set is C1 and C8.
4. **Converse:** Chloe answers real visitor questions from these clusters twice, with today's context and with the map. In-session first, with the test runner standing in for the model; a live run only if the result is too close to call, under a named, capped approval.
5. **Judge:** Mark reads the paired answers blind. His verdict is the pass bar.

## Status

| Step | State |
|---|---|
| 1 Map | All seven done: C1, C2, C3, C4, C7, C8, C14 |
| 2 Check | All seven cleared 2026-12-09: C3, C4, C14 at round 2; C1, C2, C7 at round 3; C8 under a cap ruling (System Hub Decision Log, 2026-12-09) |
| 3 Calibrate | Done 2026-12-09: Mark judged C1 and C8 good (Decision-Log 13) |
| 4 Converse | Done 2026-12-09: 14 questions, both arms drafted in-session (`steps/converse.md`; Decision-Log 16, 17) |
| 5 Judge | With Mark: blind pairs sent 2026-12-09 |
