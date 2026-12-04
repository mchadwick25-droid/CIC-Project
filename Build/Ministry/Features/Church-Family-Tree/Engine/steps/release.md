# Step: release

**Run by** a Sonnet or Haiku hand. It puts one finished brief into the census and the tree. It writes no text of its own.

## When

In proving, on Mark's word for that brief. In running, when the brief has passed (`coordinator.md`). A brief of more than one part waits until the site can play parts.

## What it does

1. **Apply the card check.** Each FIX in `Final_Check.md`, word for word, and each second reading. A change the checker did not word goes to Mark.
2. **The census** (`cic-website/data/world-census.json`). The brief goes to its home, final newline removed: a tradition, person or council brief to the entry's `longDescription`, a story to its `documentedStories` text. The card becomes `card`. Apply each entry-field change the card check passed. Change no other field.
3. **`tools/quote_renderings.json`.** One listing for each quoted span that is our own English. Remove any listing for a span no longer quoted.
4. **Rebuild:** `python -m engine.m6.cli atlas-sync`, `node Build/tools/generate_tree_pages.mjs`, `python cic/engine/corpus_coverage.py`. Only this brief's pages, the index and the coverage file should change.
5. **Checks,** each with its output line. Fix a failure only where the fix is mechanical. A failure in the content of a brief or card stops the release.
   - `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`
   - `node --test tools/tests/validate_census_*.test.mjs`
   - `python -m engine.m6.cli atlas-check` and `atlas-check --edges-only`
   - `node tools/build_tree_site.mjs`
   - `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`
   - `python tools/check_live_commentary.py --base origin/main --enforce`
   - `python tools/check_open_gaps_numbers.py`
   - `python tools/check_spelling.py --enforce --base origin/main`
   - `python -m engine.m1.profile_readability` on the brief
6. **`Release.md`:** what changed, the checks, each ruling Mark made for this brief and where it now lives, the rounds it used, and its usage by hand.

## Recording

A recording is a paid run. It follows `CLAUDE.md`, Paid bulk runs: a sample for Mark's ear first, a cap in his words, every setting passed on the command and printed. The settings live in `../Brief-Kit/Recording_Settings.md`. After a run, `python Build/tools/align_tree_narration.py --only <ids>` remakes the paragraph times. A recording whose text later changes comes down until it is recorded again. An old recording stays until its new one replaces it.
