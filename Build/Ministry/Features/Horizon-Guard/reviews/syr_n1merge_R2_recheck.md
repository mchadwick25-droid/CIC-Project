# syr: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of finding S-1 in `syr_n1merge_R1_review.md` and the change log ("Merge, round 2" and "Merge, gate residue (after round 1)"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| S-1 | syr.story.jacob-nicaea `telling`, `absent_detail`, `text` | FIXED, as written. The voiced fields no longer relay the post-window writer. Theodoret is named only in the unvoiced `text` ("Theodoret, writing after our years, calls him a champion of the faithful there."), so main's fact is kept. `text` is not among `gates.horizon_fields("story")`. The "No document from the fourth century itself confirms that he was there" limit stays voiced. |

## Gate residue

| record / field | verdict |
|---|---|
| syr.force.shapur-persecution `description` | PASS. "We do not tell the lived interior of the long vacancy, and we do not invent it." This clears the absence gate, denies no held work and keeps the limit. |

None of these changes adds record-talk, denies a held work, names a post-window source as the voice's source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py syr`: TOTAL 0.
- `python3 -m engine.m10.cli records syr`: PASS.

## Outside the scope (not counted)

`engine.m9.enforce` on the merged tree reports `m1:use-note-shape/syr: 1 unwaived`. The record is `syr.dw.failures`, where `use_note.means` is 2 sentences. That text is this branch's own: `git diff HEAD^1 HEAD` is empty for the record, so the merge resolution did not cause it. The merge cannot pass enforce with it, though. A one-sentence wording that keeps every claim:
> We admit polemical scorn that flattened rivals and a one-sided anti-Jewish argument, which we mostly did not see as failures, and we say the letter of 344 named pride, envy and quarreling among our leaders, writers included, as faults.

Enforce also reports `m9:shelf-row/syr` (16 waived, 17 found) and a stale `m9:emic-vendored-only/syr` waiver (38 waived, 37 found). Neither was traced here.

Verdict: PASS
