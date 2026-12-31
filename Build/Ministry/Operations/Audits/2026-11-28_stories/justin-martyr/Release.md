# Release: Justin Martyr

Released with Bardaisan of Edessa in one pull request into `main` (2026-11-28).

## What changed
- `cic-website/data/world-census.json`, entry `justin-martyr`: `longDescription` (the 690-word brief), `card`, `dates` ("wrote about 150; died some years later") and a `modernWorks` field, as `Card_Edits.md` and the final checks worded them. No other field.
- `tools/quote_renderings.json`: the four old Justin listings replaced by four new ones (Dialogue 8 and First Apology 46 in Greek; the two trial quotes in English from ANF1 29371-29374), each `second_reading` pointing at `Final_Check.md`. `secondReading` is "minor" on quotes 01 to 04.
- Rebuilt: `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed: `cft-website/index.html` and the tree pages for this story, `greek-apologists-second-century`, `bardaisan-of-edessa` and `bardaisanite-current`. The coverage file did not change.
- Not on `Earlier-Approved.yaml`; `list_story_status.py --write` changed nothing.

## Judgment calls
- The final check's optional notes were not taken (Eusebius, Church History IV.11, into `briefSources`; two others).
- `check_tree_overlap` flags "Flavia" against "Flavian", a false match, left as is.

## Checks
validate-census: 0 errors, 4 warnings (existing shortName length). validate_census tests: 124 pass, 0 fail. atlas-check and `--edges-only`: no differences. build_tree_site: 0 mismatched. worker and tree-page tests: 89 pass, 0 fail. check_live_commentary --enforce: exit 0. check_open_gaps_numbers: clean. check_spelling: 0 British spellings. check_standard_lock: no locked file changed. Readability: 690 words, grade 7.9 (names out 7.2), reading ease 75.0, pass.

## Rulings
All "this story only"; nothing in the kit changed. Logged in the Decision-Log, "Justin Martyr: the trial, the length and the craft pass" (2026-11-28): the trial though the kit names an ordinary tier; about 4:30 / 690 words; one craft pass; approval with the note applied. Open items: Open-Gaps 460.

## The three reviews
Outline check: FIX, 6 blocking, all applied. Brief review: READY WITH FIXES, 37 of 38 held, 1 blocking, applied. Final check: brief passes, two card fixes applied; after the craft pass, the final check on the changed sentences: PASS, 5 of 5 held, 8 craft lines met, one card fix applied. Final grade D (rigor C, craft F); blind comparison B−, "slightly better".

## Cost (`total_cost_usd`, list-rate telemetry, not a bill)
Step 1 $3.24; first session $17.49; craft-pass session $4.50 to handover (exact changes Opus 153k tokens, craft revision Opus 107k, final check Opus 115k). To handover: **$25.23**. Hand by hand for the first session: README, "Cost". This release session: $1.97 at the end of the checks, shared by both stories (a Sonnet release hand about 131k tokens; the rest this thread). Not split further.

## Not done
The eye-check on churchfamilytree.com (the container cannot fetch it): Mark's. Promotion to `live`: Mark's call.
