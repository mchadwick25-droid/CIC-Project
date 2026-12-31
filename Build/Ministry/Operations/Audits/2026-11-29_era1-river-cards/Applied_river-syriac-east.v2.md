# Applied: river Syriac East v2 (`river-syriac-east.v2.layout.json`)

Source: `Check_river-syriac-east.v2.md`, findings 1 to 62. Every old text was found exactly once in its stated field before it was replaced. Text changes went first, then the moves and deletions (findings 9, 24, 45, 28). Nothing was committed; the checker's file, the census and live files were not touched.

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
| 19 | applied |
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
| 36 | applied |
| 37 | applied |
| 38 | applied |
| 39 | applied |
| 40 | applied |
| 41 | applied |
| 42 | applied |
| 43 | applied |
| 44 | applied |
| 45 | applied |
| 46 | applied |
| 47 | applied |
| 48 | applied |
| 49 | applied |
| 50 | applied |
| 51 | applied |
| 52 | applied |
| 53 | applied |
| 54 | applied |
| 55 | applied |
| 56 | applied |
| 57 | applied |
| 58 | applied |
| 59 | applied |
| 60 | applied |
| 61 | applied |
| 62 | applied |

## Notes

- Findings 41, 43 and 44 were applied to their entries, and finding 45 then deleted those entries (aphrahat, michael-the-syrian, bar-hebraeus, yahballaha-iii, aleixo-de-menezes, yohannan-hormizd, mar-shimun-xxi) as stated.
- Finding 9: the new line was inserted as the first line of `timeline[8].lines`, after the other edits to that period. Finding 24: the Verapoly line was moved to sit before the 1665 line. Finding 28: `timeline[19]` deleted.
- Finding 56(a) to (e): titles changed, four entries added, and the Wigram 1910, Wigram 1929 and Labourt entries removed from `briefSources`. All listed files exist.
- Findings 63 to 65 are optional notes, not findings, and were not applied.

## Card_Edits_river-syriac-east.v2.md

Where the old text of a finding occurred exactly once in the writer's edits file, it was replaced by the new text (findings 1 to 7, 10, 12 to 15, 17, 18, 20 to 22, 24 to 27, 29 to 31, 33, 34, 36 to 41, 43, 44, 48 to 50, 58, 61, 62). Not mirrored there, because the old text is absent or occurs more than once or the check gives no exact flag wording: the note, reference and years edits of findings 8, 9, 11, 16 (when), 19, 23, 28, 32, 35, 42, 45-47, 51-57, 59, 60, and the writer's flags and Not-found lines on the years 1653, 1516, 1886 and 1778 (lines near 394 to 396 and 453), which the check corrects (C1, C2, C4) without giving replacement wording.

## Checks

- The layout parses as JSON.
- A scratch census copy with the card as `riverCards` was run through `tools/validate-census.mjs` (atlas `cft-website/index.html`, `--skip-quotes`): 0 errors (4 warnings, all on other movements).
- All `briefSources` files exist.

## Round 2

Applied word for word from `Check_river-syriac-east.v2.r2.md`:

- R1: `timeline[8].when` now "Date unknown, then from about 488".
- R2: `influential.traditions[18].years` now "the tree's entry gives 1912 to today".
- R3: `timeline[8].lines[0].reference` now "lines 20487, 20547-20551".
- R4: `influential.traditions[8].reference` now "Mansi 32, lines 63557-63558, 63569-63571 and 63581-63582".
- F1 to F4: flag lines 394 to 397 of `Card_Edits_river-syriac-east.v2.md` replaced whole (1653, 1516, 1886, 1778).
- F5: the sentence on 1933 to 1995 in line 452 replaced.
- F6: line 453 replaced.

Could not place: none. The layout parses as JSON. The checker's files, the census and live files were not touched; nothing committed.
