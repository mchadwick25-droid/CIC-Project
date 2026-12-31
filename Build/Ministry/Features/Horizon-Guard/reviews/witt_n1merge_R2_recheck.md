# witt: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of findings W1 to W6 in `witt_n1merge_R1_review.md` and the two outside-the-resolution guard edits in the change log ("Merge, round 2"). Read in the committed merge 86c80e20 (`git diff HEAD^1 HEAD`, `git diff HEAD^2 HEAD`). Nothing else was re-reviewed.

## Findings

| finding | record / field | verdict |
|---|---|---|
| W1 | witt.demo.record-thinnest `exchange` | FIXED. Reads "One great event also falls outside what we tell." No denial of Kidd No. 149. |
| W2 | witt.core.witt `thin_topics[].note` (Marburg) | FIXED. Text matches the replacement. No Library denial; plain. |
| W3 | witt.limit.no-outsider-witness `statement` | FIXED. "Nothing we hold touches it." is gone; the limit stays in "It is not ours to answer from inside." |
| W4 | witt.voice.craft `flavor_notes` (place) | FIXED. "what we can tell of households does not reach past Wittenberg". |
| W5 | witt.story.household-and-kate-on-prayer `absent_detail` | FIXED. "we give no word of hers and no second conversation". |
| W6 | witt.contested.household-catechism-reception `use_note.means` | FIXED. Matches the resolved `not_for`. |
| (outside) | witt.figure.luther, witt.figure.melanchthon `claim_guards` | PASS. "we must not supply" keeps a guard marker; no record-talk; nothing lost. `m1:retrieval-negatives-structured` no longer reports witt. |

None of the changes adds record-talk, denies a held work, names a post-window source, invents anything or drops a limit. All read plainly.

## Checks

- `rt_hits.py witt`: TOTAL 0.
- `python3 -m engine.m10.cli records witt`: PASS.
- `engine.m9.enforce` (whole tree): no witt finding in absence-voiced or retrieval-negatives.

Verdict: PASS
