# Record-talk sweep, don: detector widening, R2 recheck
Reviewer: Opus
Date: 2026-12-16
Cycle reset: as round 1 (Mark's ruling A widened the detector; Library Decision Log ruling 2026-09-29); this is round 2 of that cycle.
Scope: targeted recheck of findings F1 and F2 in don_recordtalk_widening_R1_review.md only. Text read in `git show HEAD -- records/don` and logged under "Detector widening, round 2" in sweep/record-talk/don.md.

## Finding verdicts

**F1. don.figure.augustine, bridge_line. FIXED.**
On disk: "A bishop of the other communion, not one of us. He quoted more of our own arguments than anyone else did, so that he could take them apart. After the Conference went wrong for us, he wrote the defense of using the state against us."
Matches the R1 replacement word for word. "quoted" states what Augustine did inside the world's own years, so the survival-ranking frame is gone. Three sentences, longest 18 words. No new problem.

**F2. don.dw.walking-to-one-font, positions (last item). FIXED.**
On disk: "our own council received clergy it had condemned without repeating either baptism or ordination. That is the one time we know of when the door was wider than the rule sounds"
Matches the R1 replacement word for word. "we know of" can no longer be read as a doctrinal stance. Two sentences of 14 and 17 words. No new problem.

The sweep log entry agrees with the diff. No other records/don lines changed in this commit.

## Gate results
- `rt_hits.py don`: TOTAL 0.
- `python3 -m engine.m10.cli records don`: PASS.

Verdict: PASS
