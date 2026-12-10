# Release: Post-Apostolic Household-Church Christianity

Released 2026-12-07 in one batch with four other briefs, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `post-apostolic-house-church`:** `longDescription` is the brief, 4 parts joined (10,661 characters); `briefParts` 8, 8, 8 and 5 paragraphs. From the card: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`.
- **Entry-field changes the card check passed:** `legacy`, `sources`, `sourcing`, `voices`, and the `entry` block's `intro` ("The old sources name their leaders in different ways"), which is synced from the world's registry row, so it changed in `records/worlds/pahc.yaml` (`card.intro`) too. The passed `entry.summary` is held back until its card-back clip is recorded (Open-Gaps, "Scattered Households: the passed card-back summary waits for its recording", 2026-12-07).
- **Mark's words, applied:** the Rome voice ends "…written through Clement of Rome."; the legacy paragraph drops "The apostolic texts themselves gained authority in much the same way." and reads "Carried by travelers from city to city, letters bound…"; `sourcing` reads "…but its most vivid material leans on the seven letters of Ignatius of Antioch."
- **Brief text** (card check's fixes): "defence" to "defense", and American spellings.
- **`tools/quote_renderings.json`:** unchanged, as for every tradition entry.
- **Rebuilds** (step 4): `atlas-sync`, run again after the last census fix; `generate_tree_pages.mjs`, which changed this brief's tree page and `cft-website/index.html`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged. No other census entry changed.
- **Notes page:** built with `checks/build_notes.py`, then left out of the release. It failed the live-site commentary check (census ids in "Told elsewhere", research row numbers or engine notes in the handover's prose, British spellings). A tree page links its notes only when the file exists, so none is linked. Logged in `Open-Gaps.md` ("The first notes pages fail the live-site check", 2026-12-07).
- **For the batch:** `Build/tools/generate_tree_pages.test.mjs`, the "recorded brief" test now uses Ambrose of Milan. It used Polycarp, whose recording no longer matches his text, so his player is rightly hidden until a new recording replaces it. No recording was made.

## Checks (step 5), each with its output line

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (the four warnings are short names of other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: "# pass 135, # fail 4" on the first run; the four were `validate_census_search_names.test.mjs`, whose sample row quoted Montanism's old brief. The sample now uses the same legacy sentence as the real Montanist row, and that file reads "# pass 6, # fail 0".
- `python -m engine.m6.cli atlas-check`: "pass": true, "changes": [] (after a second `atlas-sync`).
- `python -m pytest engine/m2/tests/test_card_back_audio.py` (CI's engine suite): "2 passed", with the live summary kept.
- `python -m pytest engine/m6/tests engine/m1/tests engine/m2/tests/test_card_back_audio.py` (from CI's engine suite, less one file that needs a model client): "481 passed".
- `python -m engine.m6.cli atlas-check --edges-only`: "edges_differ": false, "changes": [].
- `node tools/build_tree_site.mjs`: "tree site: 1781 own files (the map page slimmed, 628 tradition card files and 6 river card files added), 175 shared files, 0 mismatched, in .build/tree/".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 95, # fail 0".
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0, no REWRITE or ROUTE line (with the notes pages left out).
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees".
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."
- `python checks/check_lock.py`: "122 locked files match Lock.md".

## Mark's rulings for this brief

- Release of the batch: Mark, "Yes" (Decision-Log, "Card, card check and release for the five finished briefs, as one batch", 2026-12-07).
- The sourcing note's modern judgment dropped: Mark, "Follow all recomondaions" (Decision-Log, "Three facts the card checks left to Mark", 2026-12-07); now in the entry's `sourcing`.
- The Clement voice and the legacy paragraph: Mark, "Yes, both" (Decision-Log, "Scattered Households: two census sentences", 2026-12-07); now in the entry's `voices` and `legacy`.
- Release without the notes page: Mark, "A, release now" (Decision-Log, "The five briefs released without their notes pages", 2026-12-07); now in this folder's `Open-Questions.md` and `Open-Gaps.md`.
- The card-back summary held back: Mark, "a" (Decision-Log, "Scattered Households: the card-back summary waits for its recording", 2026-12-07); now in this folder's `Open-Questions.md` and `Open-Gaps.md`.

## The fix to R161 (2026-12-08)

A fix to a live text, under `Engine/steps/changes.md`, on Mark's ruling "a" (Decision-Log, "Scattered Households: R161 moves to Ignatius's shorter recension", 2026-12-08).

- **What changed:** research row R161 now quotes the shorter form of Philadelphians 8 (`anf01_apostolic-fathers-justin-irenaeus.xml` 7763-7770), with the two readings of the disputed word noted and rated Contested. The card's one timeline line that stood on it is reworded, with a new reference and note (`Card_Edits.md`, The fix to R161). The census entry's matching `timeline` line is replaced with the card's. No other field changed. The brief text does not use R161, so it, its recording and `tools/quote_renderings.json` are unchanged.
- **Card check:** `R161-Card-Check.md`, PASS, no FIX. Its one non-blocking note, a plainer wording for "this was the question", is not applied.
- **Rebuilds:** `atlas-sync`; `generate_tree_pages.mjs`, which changed this brief's tree page and `cft-website/index.html`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged. The notes page does not carry the line and was not rebuilt.
- **Outcome:** `Record.json` already reads `released`; `tally.py outcome` was not run again.

Checks, each with its output line:
- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "628 movements, 736 edges, 10 eras — 0 errors, 4 warnings".
- `python -m engine.m6.cli atlas-check` and `--edges-only`: "changes": [] for each.
- `node tools/build_tree_site.mjs`: "tree site: 1795 own files (the map page slimmed, 628 tradition card files and 6 river card files added), 175 shared files, 0 mismatched, in .build/tree/".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 99, # fail 0".
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees".
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."
- `python checks/check_lock.py`: "122 locked files match Lock.md".
- `node --test tools/tests/validate_census_*.test.mjs`: 59 "ok", 0 "not ok" before a 15-minute local cap (each test re-reads the whole census); the full suite runs in CI on this pull request.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0, no REWRITE or ROUTE line.
- `python tools/check_open_gaps_numbers.py`: exit 0.

## Mark's wording on the R161 line (2026-12-09)

Mark's own change under `Engine/steps/changes.md`: "apply the plainer wording". A Haiku hand replaced "they answered that this was the question." with "they answered that this had yet to be proved." in the card and in the census `timeline` line, and nothing else. A fresh source checker found the sentence held (`R161-Wording-Check.md`: sentences 1, not_held 0, findings 0). The tree page and map page were rebuilt.
