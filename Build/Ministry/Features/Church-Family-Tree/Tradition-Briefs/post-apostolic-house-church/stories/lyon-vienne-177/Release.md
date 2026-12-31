# Release: The witnesses of Vienne and Lyon

Released 2026-12-16 in batch 1b, as one pull request into `main`.

## What changed

- The brief went into the `documentedStories` of its home entry in `cic-website/data/world-census.json`, word for word, with its card.
- The card check's FIXes and second readings were already applied to the card (`Final_Check.md`, Applied).
- Entry `region` now "Antioch, Asia Minor, Rome, Africa and Gaul". The old story `blandina-and-the-martyrs-of-lyon` is retired in `retiredStories`, with this story as `replacedBy`.
- `atlas-sync`, `Build/tools/generate_tree_pages.mjs` and `cic/engine/corpus_coverage.py` were rebuilt. Changed: the map page, the home tradition's tree page and the census.
- No `tools/quote_renderings.json` listing: the validator reads a listing only against a card or council source, and this home has neither.
- The notes page is not part of this release; how story notes pages are named and linked waits on a change order (Open-Gaps 537).

## Checks (2026-12-16)

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (shortName length on other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: 153 tests, 153 pass (the gap-story count in `validate_census_story_text.test.mjs` is now 60 after the retirement of `blandina-and-the-martyrs-of-lyon`).
- `python -m engine.m6.cli atlas-check` and `atlas-check --edges-only`: pass, no differences.
- `node tools/build_tree_site.mjs`: 1800 own files, 175 shared, 0 mismatched.
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: pass.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: 0 British spellings.
- `python tools/check_standard_lock.py --base origin/main`: no locked standard file changed.
- `python tools/check_card_containment.py`: 0 hits.

## Mark's rulings for this brief

the story is about the Christians in it; the plan binds the checks; a chain blocks (M33, M34); the number of the dead, Vettius's end, Alexander's signs and Biblias's question stay on the card; the bull sentence and the Alexander clause, word for word; the re-plan stands; one outside review of the re-planned brief; the writers' judgment goes in ("Add the judgment"); the card's wording on Gregory's list (forty-eight martyrs headed, forty-five names printed; MGH 40315); "Recommend all five"; "All recommended". Each is in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md` under the 2026-12-14 to 2026-12-16 entries of those names.
