# lpc: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of finding L-1 in `lpc_n1merge_R1_review.md` and the change log ("Merge, round 2" and "Merge, gate residue (after round 1)"), read in the committed merge 86c80e20.

## Findings

| finding | record / field | verdict |
|---|---|---|
| L-1 | lpc.term.compel-them-to-come-in `use_note.not_for` item 2 | FIXED. "a claim to give a Donatist answer to it in the Donatists' own words, beyond what Augustine quotes of Gaudentius". It no longer tells the voice to deny what the Library holds (Contra Gaudentium I.25.28). |

## Gate residue: lpc.story.the-death-of-cyprian `telling_medium`

**Ruling: acceptable.** The field is 180 words by the drafter's count (178 by a plain whitespace split). The target is 160 (`STORY_TELLING_TARGET_WORDS`), and the gate passes it under its 184 limit. The trim cut only wording:
- "built around the records" became "drawn from the records";
- "led out to" became "led to";
- "The two texts differ" became "The texts differ";
- "took off his cloak and knelt" became "took off his cloak, knelt";
- the executioner sentence was recast as "shook until power from above steadied them for Cyprian's glorious death". The sense is the same: power from above steadied the hand for the hour of the death.
- One detail went: "all his people" became "his people". Pontius says the whole people kept watch. The night watch is still told, so no claim is lost and nothing is false. It is not a finding. If the builder wants the detail back within the limit, "while all his people kept watch before the door" adds one word (181).

Nothing was added. The Acta / Pontius difference (the blindfold) is kept, and so are the 14 September date, the sentence, the field of Sextus, Zacchaeus and the twenty-five gold pieces. No record-talk; plain.

## Checks

- `rt_hits.py lpc`: TOTAL 0.
- `python3 -m engine.m10.cli records lpc`: PASS (note: state 'built'; required record types and the site JSON are checked from admitted/open or with --freeze).

Verdict: PASS
