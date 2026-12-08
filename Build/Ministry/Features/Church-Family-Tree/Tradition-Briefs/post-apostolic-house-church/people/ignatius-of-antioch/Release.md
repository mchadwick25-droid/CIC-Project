# Release: ignatius-of-antioch

Mark's word to release, 2026-12-08: "get it done and stop stalling" (after the card check's changes were applied and rechecked).

## What changed

- `cic-website/data/world-census.json`: the entry's `longDescription` and `briefParts` (two parts), `card`, `dates` and the timeline reference on the river card, as `Card_Edits.md` lists them. `start`, `end` and `activeYear` stay 107: no source gives a year, and the validator needs a whole one.
- `tools/quote_renderings.json`: five new listings, two stale ones removed.
- `cft-website/tree/notes/ignatius-of-antioch.html`, the tree page for this entry, its tradition's tree page and the index, rebuilt.

## The checks

- `validate-census`: 0 errors, 4 warnings.
- `validate_census_*` tests: 146 of 146.
- `atlas-check`, and with `--edges-only`: no change.
- `build_tree_site`: ok.
- worker and tree-page tests: 96 of 96.
- `check_open_gaps_numbers`: silent, exit 0.
- `check_spelling`: 0 found.
- `check_standard_lock`: exit 0.
- `check_live_commentary --enforce`: exit 0. It first failed on one line: the notes page's Told elsewhere table printed the record's slugs. The three slugs in `Card-Handover.md` now carry the entries' names, and the notes page was rebuilt.

## Rulings by Mark for this brief

- 2026-12-06, "yes use ignatius for the person test": Decision-Log, "Ignatius of Antioch is the person test".
- 2026-12-07, ceiling raised to 3,000,000 for the test, and the card check's changes allowed past it: `Open-Questions.md`, sections 2, 7 and 8.
