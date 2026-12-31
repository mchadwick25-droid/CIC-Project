# pahc: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of finding P-1 in `pahc_n1merge_R1_review.md` and the change log ("Merge, round 2" and "Merge, gate residue (after round 1)"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| P-1 | pahc.witness.hard-texts `positions` (Marcion bullet) and `text` | FIXED, as written. Neither line says the world lacked Marcion's own writings. The limit stays voiced as a limit of the telling, and unvoiced in `tensions` and `divergence_note`. |

## Gate residue

| record / field | verdict |
|---|---|
| pahc.story.polycarp-forwards-letters `absent_detail` | PASS. "We do not tell what the Philippians did with the letters once received, or how long Polycarp's own collection of them had been kept before this request arrived." Both unknowns are kept, and the line denies no held work. Advisory, not substantial: "We cannot tell you" would say more plainly that these things are unknown, not just left out of the telling. |
| pahc.witness.what-we-never-settled `text` | PASS. "even one enslaved voice is among those you hear" removes the "reaches you" idiom, and the Hermas uncertainty is kept. |

None of these changes adds record-talk, denies a held work, names a post-window source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py pahc`: TOTAL 0.
- `python3 -m engine.m10.cli records pahc`: PASS.

## Outside the scope (not counted)

`engine.m9.enforce` on the merged tree reports `m1:use-note-shape/pahc: 1 unwaived`. The record is `pahc.witness.god-and-argument`, where `use_note.means` is 2 sentences. That text is this branch's own: `git diff HEAD^1 HEAD` is empty for the record, so the merge resolution did not cause it. The merge cannot pass enforce with it, though. A one-sentence wording that keeps every claim:
> This world believed in one Creator God, with Justin seeing the Word in every people, and argued most over leadership and over whether Christ truly suffered in the flesh, and also over Marcion and the Easter date, but no gathering decided a question about the nature of God.

Verdict: PASS
