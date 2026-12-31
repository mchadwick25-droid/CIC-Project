# Record-talk sweep, ijc: detector widening, R1 review
Reviewer: Opus
Date: 2026-12-16
Cycle reset: Mark's ruling A widened the detector after clearance (significant new material, Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
Scope: the edits logged under "## Detector widening, new cycle (Mark's ruling A, 2026-12-16)" in sweep/record-talk/ ijc.md. Text read on disk and in `git diff -- records/ijc`.

## Per-edit verdicts

**ijc.story.letter-that-outranked-a-council, use_note.means. Sound.**
On disk: "Julius's letter of 341 is the earliest voice we hold of Rome's primacy claim. Athanasius kept it, and those it addressed disputed it."
- Claims kept: the letter's date, its standing as the earliest voice held, Athanasius as the one who has it, and the dispute by its addressees. Nothing added or lost.
- Own voice. "Athanasius kept it" is true inside the world's own years (to 452): he quoted the letter in his Defence against the Arians, which is the record's one source (Apol. c. Ar. 21-35). It matches the record's own `text` ("Rome did not keep it. Athanasius did") and `tellable_as` ("kept by the man it helped").
- No fabrication.
- Readability: two sentences, 15 and 9 words, better than the one long sentence it replaced. Both "it"s read naturally as the letter.

## Gate results
- `rt_hits.py ijc`: TOTAL 0.
- `python3 -m engine.m10.cli records ijc`: PASS.

## Findings
None.

Verdict: PASS
