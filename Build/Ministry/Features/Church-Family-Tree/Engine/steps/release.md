# Step: release

**Run by** the coordinator. It puts one finished brief into the census and the tree, and writes no text of its own. A Haiku hand applies each word-for-word change.

It runs when `steps/batch.md` allows: in proving on Mark's word for that brief, in running when the brief has passed and its batch's sameness check is done.

1. **Apply the card check.** Each FIX in `Final_Check.md`, word for word, and each `secondReading`. A change the checker did not word goes to Mark.
2. **The census** (`cic-website/data/world-census.json`). The brief goes to its home, final newline removed: a tradition, person or council brief to the entry's `longDescription`, a story to its `documentedStories` text. A brief of more than one part goes in whole, its part files joined by a blank line, with `briefParts`: each part in order as `{"title", "paragraphs"}`, the title its line of `<slug>.titles.txt`, the count its part file's blank-line paragraphs. The card becomes `card`. Apply each entry-field change the card check passed. Change no other field.
3. **`tools/quote_renderings.json`.** One listing for each quoted span that is our own English. Remove any listing for a span no longer quoted.
4. **Rebuild:** the notes page, `python checks/build_notes.py ../../../../../cft-website/tree/notes/<id>.html work/<slug>`, `python -m engine.m6.cli atlas-sync`, `node Build/tools/generate_tree_pages.mjs`, `python cic/engine/corpus_coverage.py`. Only this brief's pages, the index and the coverage file should change.
5. **Checks,** each with its output line. Fix a failure only where the fix is mechanical. A failure in the content of a brief or card stops the release.
   - `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`
   - `node --test tools/tests/validate_census_*.test.mjs`
   - `python -m engine.m6.cli atlas-check` and `atlas-check --edges-only`
   - `node tools/build_tree_site.mjs`
   - `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`
   - `python tools/check_live_commentary.py --base origin/main --enforce`
   - `python tools/check_open_gaps_numbers.py`
   - `python tools/check_spelling.py --enforce --base origin/main`
   - `python tools/check_standard_lock.py`
6. **`Release.md`:** what changed, each check's output line, and each ruling Mark made for this brief with where it now lives.
7. `python checks/tally.py work/<slug> outcome released`.
8. One pull request into `main` for the batch, merged when CI is green. Then check the brief at churchfamilytree.com.

## Recording

A recording is made only from the final text: after the outside review, the card check's fixes to the brief, and Mark's reading. It is a paid run. It follows `CLAUDE.md`, Paid bulk runs: a sample for Mark's ear first, a cap in his words, every setting passed on the command and printed. The settings are in `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Recording_Settings.md`. After a run, `python Build/tools/align_tree_narration.py --only <ids>` remakes the paragraph times. A recording whose text later changes comes down until it is recorded again.
