# Record-talk sweep, syr: detector widening, R1 review
Reviewer: Opus
Date: 2026-12-16
Cycle reset: Mark's ruling A widened the detector after clearance (significant new material, Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
Scope: the edits logged under "## Detector widening, new cycle (Mark's ruling A, 2026-12-16)" in sweep/record-talk/ syr.md. Text read on disk and in `git diff -- records/syr`.

## Per-edit verdicts

**syr.dw.remains, use_note.not_for. Sound.**
On disk: "a claim that the full Nisibis cathedral plan is a sure structure".
- Same guard and the same limit. "sure" carries what "confirmed" carried; the means line ("our baptistery at Nisibis is dated by its own inscription") is unaffected.

**syr.story.jacob-nicaea, use_note.not_for. Sound.**
On disk: "a claim that Jacob's attendance is shown by a fourth-century document".
- Same guard, same strength. It still forbids the claim the means line rules out ("a tradition that no document from that time backs").
- "fourth-century" sits in guard text, where the dating families do not apply.

## Gate results
- `rt_hits.py syr`: TOTAL 0.
- `python3 -m engine.m10.cli records syr`: PASS.

## Findings
None.

Out of scope, logged for the near-form list: the same record's `telling` still says "No document from the fourth century itself confirms that he was there." The widened evidence-grading pattern misses it by one character: 41 characters stand between "No" and "confirms", and the pattern allows 40 (fleet near-forms file).

Verdict: PASS
