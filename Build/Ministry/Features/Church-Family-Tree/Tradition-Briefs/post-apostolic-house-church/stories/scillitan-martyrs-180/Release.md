# Release: The Scillitan martyrs at Carthage

Released 2026-12-15 in batch 1, as one pull request into `main`.

## What changed

- The brief went into the `documentedStories` of `post-apostolic-house-church` in `cic-website/data/world-census.json`, word for word, with its card.
- The card check's FIXes and second readings were already applied to the card (`Final_Check.md`, Applied).
- Entry region now "Antioch, Asia Minor, Rome and Africa". The old story `scillitan-martyrs` is retired in `retiredStories` with this story as `replacedBy`.
- `atlas-sync`, `Build/tools/generate_tree_pages.mjs` and `cic/engine/corpus_coverage.py` were rebuilt. Changed: the map page, the home tradition's tree page and the census.
- No `tools/quote_renderings.json` listing: the validator reads a listing only against a card or council source, and this home has neither.
- The notes page is not part of this release; how story notes pages are named and linked waits on Mark.

## Checks (2026-12-15)

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length on other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: 153 tests, 153 pass (after the story-count test and the retired-list test base were updated for the first retirement).
- `python -m engine.m6.cli atlas-check` and `atlas-check --edges-only`: pass, no differences.
- `node tools/build_tree_site.mjs`: 1798 own files, 175 shared, 0 mismatched.
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: pass.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: 0 British spellings.
- `python tools/check_standard_lock.py --base origin/main`: no locked standard file changed.

## Mark's rulings for this brief

the Scillitan outcome leaves the opening; the echo is shown, not signposted; four small rulings after the outside review; the Pamfilus and Nicaea clauses; "All recommended". Each is in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md` under the 2026-12-14 and 2026-12-15 entries of those names.
