# Release: Syriac Christianity of Edessa and Nisibis

Released 2026-12-07 in one batch with four other briefs, under `Engine/steps/release.md`, on Mark's word.

## What changed

- **Census entry `syriac-edessa-nisibis`:** `longDescription` is the brief, 4 parts joined (10,358 characters); `briefParts` 9, 9, 7 and 8 paragraphs. From the card: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `relationsSummary`, and `modernWorks` (new on the entry).
- **Entry-field changes the card check passed** (`Card_Edits.md` section 9): `why`, `sourcing`, `legacy`, `voices`, `people[1].year`, and `sources` (three modern works removed; Eusebius's work now "Church History I.13, II.1, IV.29, IV.30, V.23", and its note's parenthesis now carries the checker's words: Eusebius says he found the letters in Edessa's archive and translated them from Syriac, and that the whole city has been devoted to Christ since; the old words said the tradition's own record does not accept the letters, which R8 contradicts).
- **Brief text** (card check's fixes): American spellings; part 1's "In those years" sentence dropped.
- **`tools/quote_renderings.json`:** unchanged. The validator accepts listings only for entries with `card.sources` or `council.sources`; the tradition's quotes stand in `quotationOriginals`.
- **Not changed:** the Representative `entry` block. The card check lists where it breaks the bar; it is logged in `Open-Gaps.md` ("Syriac Christianity of Edessa and Nisibis: the Representative `entry` block is out of step with the released brief", 2026-12-07) and goes to Mark as its own job.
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
- Release without the notes page: Mark, "A, release now" (Decision-Log, "The five briefs released without their notes pages", 2026-12-07); now in this folder's `Open-Questions.md` and `Open-Gaps.md`.
