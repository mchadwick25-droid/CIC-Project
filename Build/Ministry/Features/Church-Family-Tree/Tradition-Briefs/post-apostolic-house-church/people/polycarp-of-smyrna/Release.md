# Release: Polycarp of Smyrna

Released 2026-12-07 in one batch with four other briefs, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `polycarp-of-smyrna`:** `longDescription` is the brief, 3 parts joined (8,468 characters); `briefParts` 10, 6 and 11 paragraphs. The card is `card`, with the card check's fixes and its `secondReading` (6 minor, 12 same).
- **Entry-field changes the card check passed:** `teaser` (no modern year; "governor"), `legacy`, `sourcing`, and `dates` "died in the second century; no year is given", and `end` and `activeYear` 167; `start` stays 110 as a placement.
- **`tools/quote_renderings.json`:** 15 listings added and 8 removed, so each quoted span in our own English has one listing (record: `Final_Check.md`).
- **Rebuilds** (step 4): `atlas-sync`, run again after the last census fix; `generate_tree_pages.mjs`, which changed this brief's tree page and `cft-website/index.html`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged. No other census entry changed.
- **Notes page:** built with `checks/build_notes.py`, then left out of the release. It failed the live-site commentary check (census ids in "Told elsewhere", research row numbers or engine notes in the handover's prose, British spellings). A tree page links its notes only when the file exists, so none is linked. Logged in `Open-Gaps.md` ("The first notes pages fail the live-site check", 2026-12-07).
- **For the batch:** `Build/tools/generate_tree_pages.test.mjs`, the "recorded brief" test now uses Ambrose of Milan. It used Polycarp, whose recording no longer matches his text, so his player is rightly hidden until a new recording replaces it. No recording was made.

## Checks (step 5), each with its output line

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (the four warnings are short names of other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: "# pass 135, # fail 4" on the first run; the four were `validate_census_search_names.test.mjs`, whose sample row quoted Montanism's old brief. The sample now uses the same legacy sentence as the real Montanist row, and that file reads "# pass 6, # fail 0".
- `python -m engine.m6.cli atlas-check`: "pass": true, "changes": [] (after a second `atlas-sync`).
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
- The tree years, `end` and `activeYear` 167 from Jerome's Chronicle, `start` 110 as a placement: Mark, "Follow all recomondaions" (Decision-Log, "Three facts the card checks left to Mark", 2026-12-07); now in the entry's `end`, `activeYear` and `dates`.
- "His letter is accepted as his own." dropped from the sourcing note: Mark, "Yes, drop it" (Decision-Log, "Polycarp's sourcing note: a scholars' judgment dropped", 2026-12-07); now in the entry's `sourcing`.
- Release without the notes page: Mark, "A, release now" (Decision-Log, "The five briefs released without their notes pages", 2026-12-07); now in this folder's `Open-Questions.md` and `Open-Gaps.md`.
