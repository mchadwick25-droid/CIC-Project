# Release: The night the Daisan came (the Edessa flood of about 201)

Released 2026-12-07 under `Engine/steps/release.md` and change orders M17 and M18, on Mark's word ("yes, include Antioch and the flood").

## What changed

- **Census entry `syriac-edessa-nisibis`, `documentedStories`:** new, one item, the first story brief. Its text is the brief (3,236 characters); its card is the item's fields (`edessa-flood-201.card.json`): title, when, tier 1, verification "checked against the primary text in translation", teaser, caveat, sources, five quotes, two modern works.
- **Changes to the Syriac card** (M17, `Card_Edits.md` Entry fields 1 to 8): Guidi's words for the flooded building in a timeline line and in `uncertain`; the Chronicle of Edessa's sources note; three new lines in "About 201" (after the flood, the palaces of the year 517, the chronicle's order); the reigns of Abgar and Severus in "The 100s"; the open question "A second flood".
- **Brief text** (American spelling): "canceled".
- **Rebuilds:** `atlas-sync`, `generate_tree_pages.mjs` (the Syriac page and the map), `corpus_coverage.py` (unchanged). No notes page (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07). No recording.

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

- Card and release: "yes, include Antioch and the flood" (Decision-Log, 2026-12-07).
- The story's card, modern works on the map, tier, and the Syriac tile's start: "take all the recommendations on the flood page"; M17 and M18 confirmed in the build session: "confirm both" (Decision-Log, "The first story brief ..." and "M17 and M18 ...", 2026-12-07); now in `Engine/kinds/story.md`, `Engine/steps/card-check.md`, the map and the Syriac tile.
- Africanus's Abgar off the card, and the verification value checked in translation: "take all three recommendations" (Decision-Log, "Antioch and the flood: three calls the card checks left", 2026-12-07).
