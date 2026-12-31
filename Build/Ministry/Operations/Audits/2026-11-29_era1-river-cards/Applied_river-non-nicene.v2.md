# Applied: river-non-nicene.v2.layout.json, 2026-11-29

Source: `Check_river-non-nicene.v2.md` section 2 (findings 1 to 35). Text changes first, then the moves (23, 28). Could not place: none.

| Finding | Result |
|---|---|
| 1 | applied |
| 2 | applied |
| 3 | applied |
| 4 | applied |
| 5 | applied |
| 6 | applied |
| 7 | applied |
| 8 | applied |
| 9 | applied |
| 10 | applied |
| 11 | applied |
| 12 | applied |
| 13 | applied |
| 14 | applied |
| 15 | applied |
| 16 | applied |
| 17 | applied |
| 18 | applied |
| 19 | no change stated (points to finding 26) |
| 20 | applied |
| 21 | applied |
| 22 | applied |
| 23 | applied |
| 24 | applied |
| 25 | applied |
| 26 | applied |
| 27 | applied |
| 28 | applied |
| 29 | applied |
| 30 | applied |
| 31 | applied |
| 32 | applied |
| 33 | applied |
| 34 | applied |
| 35 | applied |

Notes.
- 28: people: `ulfila` is placed immediately before `apollinaris-of-laodicea` (after `eunomius-of-cyzicus`); the finding says only "before apollinaris, after aetius".
- 33: the new Gregory of Nyssa entry is appended at the end of `briefSources`; no position is given. 53 entries minus 5 plus 1 = 49.
- Card_Edits_river-non-nicene.v2.md: old text replaced with the new where it occurs exactly once (findings 1, 3, 4, 5, 7 to 16, 18, 20 to 22, 25 to 27, 30, 32). Others, where the old text is absent or occurs more than once, are untouched there.
- Checks: layout parses as JSON; scratch census copy (scratchpad census-scratch.json, `riverCards` added) hand-checked: shortDescription string; timeline keys present; `uncertain` all strings; every `briefSources` file exists; all `modernWorks` years strings (entry 16 has none, as before); all 28 influential ids exist on lane 80, people are person entries. Many lines carry no `confidence` (and a few no `note`), as in the original; not changed.

## Round 2

Source: `Check_river-non-nicene.v2.r2.md`. All applied word for word to `river-non-nicene.v2.layout.json`; nothing else changed.

- R1: `timeline[7].lines[2]` text (second "if") and reference range, now "15623-15641". Applied.
- R2: 16 influential references, old period labels replaced: traditions[4] (two labels), [6], [10] to [17]; people[3], [4], [5], [6] (two labels), [7], [8]. Applied.
- R3: `influential.traditions[4].years`, "from about 216 to about 1000". Applied.
- R4: `timeline[8].lines[3].note`, "(p. 2)". Applied; the checker asks a person to confirm against the page image, and if it shows p. 3, drop it.
- R5: `ulfila` moved to just after `aetius-of-antioch`. Applied.
- Could not place: none.
- Checks: layout parses as JSON; all 28 influential ids exist on lane 80 in `cic-website/data/world-census.json`.
