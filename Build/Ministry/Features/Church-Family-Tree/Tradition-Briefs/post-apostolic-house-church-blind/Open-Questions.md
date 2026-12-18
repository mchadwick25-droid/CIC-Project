# Open questions: Scattered Households blind run (new engine, M36 and M37)

## Round 1 (settled)

The first full check printed MARK: one claims stop and three structural faults (see round1/Claims-Check.md and round1/Story-Edit.md). Mark ruled a re-plan and named Irenaeus as the one who counted Clement "the third" (relayed Dec 18, 07:11 UTC). The ruling is in Record.json.

## Round 2 (open)

The re-plan was written three times and failed its plan test each time, so no second brief was written (steps/plan.md: a third failure goes to Mark; no brief is written from a failed plan).

| Test | Seeker | Skeptic | Files |
|---|---|---|---|
| Re-plan 1 | list, match partly | story, match yes | seats/replan-test-1/ |
| Re-plan 2 | story, match yes | story, match partly (worship told only in summary) | seats/replan-test-2/ |
| Third plan, from Discovery.md | story, match yes | list, match yes | Plan.md, Short-Telling.txt, seats/plan-*.md |

1. **The plan test flips.** Each test, one of the two seats heard something different from the other, and a seat that passed one version failed the next. Two seats on one short telling decide a whole re-plan.
2. **A tally edge.** After the second re-plan test, `tally.py plan` printed "MARK: plan 4 of 4 … no brief is written from it", though steps/plan.md says the third plan is written from Discovery.md and tested. The third plan was written and tested as plan.md says, judged with tally.judge(), and logged by hand in Record.json.
