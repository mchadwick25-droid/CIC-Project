# witt: guard-text cleanup (C+), review round 3

- World: witt
- Round: 3 of 3 (targeted recheck against `witt_guard_R2_review.md`)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the "### Round 2 revisions" in `Build/Ministry/Features/Horizon-Guard/sweep/witt.md`; `git diff HEAD -- records/witt/`; the working-tree change to `engine/m4/evidence.py`.
- Verdict: **PASS**

## What R2 asked for

R2 had one blocking finding. Five `not_for` lines had become false about their own record once the pointer was cut. The fix was to delete those five lines and change nothing else. A round-3 recheck had to confirm only that the five lines are gone and nothing else moved.

## Checks run

1. **The five lines are gone.** `git diff HEAD` on the five records shows each line removed:
   - `witt.term.baptism`: "the claim that every Christian is a priest, which sits in witt.term.we-are-all-priests"
   - `witt.term.saints`: "Christ's unique role, which sits in witt.term.christ-alone"
   - `witt.term.conscience`: "the comfort given to a conscience, which sits in witt.term.comfort"
   - `witt.term.patience`: "bearing with the weak inside liberty, which sits in witt.term.must-and-free"
   - `witt.dw.one-holy-church-forever`: "the claim that our teaching departs from neither Scripture nor the ancient Church, which sits in witt.dw.nothing-against-scripture-or-the-church-catholic"
2. **Nothing else moved.** After the R2 review was written, only five files under `records/witt/` changed, and they are these five. Outside `records/`, only `engine/m4/evidence.py` and the sweep log changed. In each of the five records, the diff against HEAD holds the deleted line and the `prefer_instead` lines. Nothing else in them changed.
3. **The redirects still route.** Each topic still has its entry in `retrieval.prefer_instead`:
   - baptism: "the participant asks about the claim that every Christian is a priest (retrieve witt.term.we-are-all-priests)", new
   - saints: "the participant means Christ's own unique role specifically (retrieve Christ alone)", at HEAD
   - conscience: "the participant asks how the troubled are comforted (retrieve witt.term.comfort)", new
   - patience: "the participant means bearing with the weak specifically inside liberty (retrieve 'must' and 'free')", at HEAD
   - one-holy-church-forever: "the participant asks about our teaching's agreement with Scripture and the Fathers (retrieve witt.dw.nothing-against-scripture-or-the-church-catholic)", new
4. **Scan.** `scan.py witt`: `witt 0 {}`, `total 0`.
5. **Guard check.** `guard_check.py HEAD witt`: "checked 159 changed guard lines; 0 need a look".
6. **Self-demotion.** `rv/sim.py`: "own retrieve_when queries checked 98 newly demoted 1". The one is `witt.story.letter-to-albrecht-and-theses-circulation` on the theses-door question. R1 accepted that case as intended. The count is unchanged from R2.
7. **Tests.** `pytest engine/m4/tests/test_evidence.py engine/m2/tests/test_use_note_rendering.py`: 130 passed.

## The engine change in Round 2 revisions

`engine/m4/evidence.py` adds "whether" to `_PREFER_INSTEAD_CONDITION_STOPWORDS`. It also reads a note's condition with a new `prefer_instead_condition()`, which strips the "retrieve ..." pointer and any record id. This answers R2's coordinator note about "whether". It does not touch the five deletions, and the tests above pass with it. It is a fleet-level change, and the coordinator should confirm it as one. It is not a finding of this round.

## Before merge (not findings)

- **Rebuild the witt package.** R2's fix list ended with "Rebuild the witt package." The newest witt package dir in the working tree is from 00:45. That is older than both the `_record_limits` compiler change and the five deletions, so it is stale. This is a mechanical rebuild.
- **One HEAD defect is still there, by another word.** R2 noted that `witt.dw.cold-and-careless-among-us` was demoted on its only `retrieve_when` line. The "whether" stopword clears the two "whether" notes. But the record is still demoted, through "people" in its HEAD entry "participant asks what our people would have made of someone like the participant specifically". This predates the cleanup and is outside this round's scope. It should be logged in witt's `Open_Gaps_Tracking.md`.

## Verdict

**PASS.** The five lines are deleted, nothing else moved, and every redirect still stands in `prefer_instead`.
