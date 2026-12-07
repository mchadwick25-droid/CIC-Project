# Release: the Antiochene Church in the Third Century

Released 2026-12-07 under `Engine/steps/release.md`, on Mark's word ("yes, include Antioch and the flood").

## What changed

- **Census entry `antiochene-church-third-century`:** `longDescription` is the brief, 4 parts joined (10,615 characters); `briefParts` 8, 11, 4 and 10 paragraphs. From the card: `shortDescription`, `briefSources`, `timeline` (13 periods), `uncertain`, `quotationOriginals` (7), `modernWorks` (10).
- **Entry-field changes the card check passed** (`Card_Edits.md`): `teaser`, `sourcing`, `voices[2]` to `voices[4]`, `legacy` paragraph 3, `people[0].year` (190), `floorNote`, and `documentedStories[0]` (title, when, text, caveat, verification, the Williams note).
- **Brief text** (card check, American spelling): "Savior", "favor" twice, "quarreling".
- **Not on the census:** the card's Told elsewhere connections, which have no census field (as for Alexandria); `tools/quote_renderings.json` unchanged, as for every tradition entry.
- **Rebuilds:** `atlas-sync`, `generate_tree_pages.mjs` (this entry's page and the map), `corpus_coverage.py` (unchanged). No notes page: it would fail the live-site check as the first five did (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07). No recording; the old one stays hidden under the new text.

## Checks (step 5), each with its output line

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (short names of other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: all pass (exit 0), including the new tests for a tradition story's quotes and its verification line.
- `python -m engine.m6.cli atlas-check` and `--edges-only`: pass, "changes": [].
- `python -m engine.m6.cli check`: "pass": true.
- `node tools/build_tree_site.mjs`: "tree site: 1783 own files (...), 175 shared files, 0 mismatched".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: all pass.
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s)" after "cancelled" in the flood story was made American.
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."
- `python -m pytest engine/m6/tests engine/m2/tests/test_card_back_audio.py`: "60 passed", with the Syriac summary kept as live.
- Engine: `checks/check_lock.py` "122 locked files match Lock.md"; `checks/replay.py` "2 standards replay exactly as locked"; `checks/check_rulings.py` "127/127 rulings hold their line"; `checks/test_checks.py` pass.

## Mark's rulings for this brief

- Card and release: "yes, include Antioch and the flood"; the briefs go out as text: "release now as text" (Decision-Log, "Antioch and the Edessa flood go to card and release, and the five go out as text", 2026-12-07).
- Aurelian's year dropped, keeping only what the record holds: "take all three recommendations" (Decision-Log, "Antioch and the flood: three calls the card checks left", 2026-12-07); now in `voices[4]`.
