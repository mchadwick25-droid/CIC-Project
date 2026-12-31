# Record-talk sweep, hal: detector widening, R1 review
Reviewer: Opus
Date: 2026-12-16
Cycle reset: Mark's ruling A widened the detector after clearance (significant new material, Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
Scope: the edits logged under "## Detector widening, new cycle (Mark's ruling A, 2026-12-16)" in sweep/record-talk/ hal.md. Text read on disk and in `git diff -- records/hal`. The diff also holds the Cap-ruling lines in hal.dw.record and hal.story.translating-a-book; those were reviewed separately (hal_recordtalk_CapRuling_review.md) and are outside this scope.

## Per-edit verdicts

**hal.contested.ep46-authorship, claim. REVISE (finding F1).**
On disk: "Epistula 46, which goes as 'Paula and Eustochium to Marcella,' is the authentic composition of the two women whose names it carries."

**hal.quote.fabiola-hospital, use_note.not_for. Sound.**
"a sure historical first; the priority claim is Jerome's alone and no other teller backs it". The single-teller limit is kept at full strength. "teller" is the form the fleet already uses.

**hal.quote.rome-resounded, use_note.not_for. Sound.**
"a sure fact that Jerome was a candidate to become bishop of Rome". Same guard.

**hal.quote.she-put-on-sackcloth, use_note.not_for. Sound.**
"...the passage tells of her restoration". Same guard.

**hal.term.epistula, use_note.not_for. Sound.**
"treating the mere fact that we hold the letters as showing that letters organized formation". The guard against reading the letters' presence as proof still stands. Changing "proof" to "showing" widens what it forbids rather than narrowing it, so no limit is softened. 16 words.

Quote `text` and `modern_rendering` fields untouched (checked in the diff).

## Findings

**F1. hal.contested.ep46-authorship, claim: "which goes as" is not plain English.**
"goes as" is not a standard way to say that a letter bears a heading or address. A B2 reader, or a non-native one, will stall on it, and it can be misread as "which passes for", a judgment on authorship that belongs to the held_against side, not to the claim. The claim must state the letter's heading neutrally.
Replacement (whole field):
"Epistula 46, which is headed 'Paula and Eustochium to Marcella,' is the authentic composition of the two women whose names it carries."

## Gate results
- `rt_hits.py hal`: TOTAL 0.
- `python3 -m engine.m10.cli records hal`: PASS.
- The replacement adds no record_talk form.

Verdict: REVISE
