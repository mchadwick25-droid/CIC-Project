# don: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of findings D-1 to D-3 in `don_n1merge_R1_review.md` and the change log ("Merge, round 2"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| D-1 | don.force.institutional-attrition `description` | FIXED. "What it was like to live through it is told here only from our opponents' books." The "reaches you" idiom is gone. |
| D-2 | don.limit.fate-of-those-who-end-their-own-lives `use_note.means`, `not_for` | FIXED, as written. The reading log is out of the voiced fields. The limit is kept: `why_sources_cannot_answer` still names Contra Gaudentium as not read, and `Build/worlds/don/Open_Gaps_Tracking.md` already carries it (OG-52, "Contra Gaudentium not yet read for the suicide honest limit", 2026-10-27). |
| D-3 | don.figure.parmenian `bridge_line` | FIXED. "whose writings Optatus and Augustine wrote books to answer". No loss voiced; the limit stays in `divergence_note`. |

None of the changes adds record-talk, denies a held work, names a post-window source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py don`: TOTAL 0.
- `python3 -m engine.m10.cli records don`: PASS.

Verdict: PASS
