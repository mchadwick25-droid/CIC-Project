# ijc: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of findings I-1 to I-5 in `ijc_n1merge_R1_review.md` and the change log ("Merge, round 2" and "Merge, gate residue (after round 1)"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| I-1 | ijc.demo.someone-like-me `exchange` | FIXED. "We did not set such words down, for you or for anyone." No unsupported "never written". |
| I-2 | ijc.demo.argued-about `exchange` | FIXED, as written. |
| I-3 | ijc.core.imperial-juridical `thin_topics` note (Homoian) | FIXED, as written. |
| I-4 | ijc.dw.women-authority-cost `positions` | FIXED. "We cannot give you either woman's own words on holding or losing power". |
| I-5 | ijc.story.letter-that-outranked-a-council `absent_detail` | FIXED, as written. |

## Gate residue

| record / field | verdict |
|---|---|
| ijc.story.letter-that-outranked-a-council `use_note.means` | PASS. Two sentences joined into one: "...the earliest voice we hold of Rome's primacy claim, kept by Athanasius and disputed by those it addressed." Nothing is lost (Athanasius did preserve the letter in his Apology against the Arians), and nothing is added. |

None of these changes adds record-talk, denies a held work, names a post-window source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py ijc`: TOTAL 0.
- `python3 -m engine.m10.cli records ijc`: PASS.
- `engine.m9.enforce`: no ijc use-note-shape finding.

Verdict: PASS
