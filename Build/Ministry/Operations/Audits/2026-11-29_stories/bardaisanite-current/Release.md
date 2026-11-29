# Release: Bardaisan and the Bardaisanites (`bardaisanite-current`)

Date: 2026-11-29. Branch `claude/cft-release-bardaisanite-current`, pull request into `main`. Mark's word: "release these four" (chat, 2026-11-29).

## What changed

- `cic-website/data/world-census.json`, entry `bardaisanite-current` only (old flat layout, no `card` block, as the Danubian release):
  - From the brief: `longDescription` (final newline removed).
  - From the card file: `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `briefReferences`. Plus the 14 `modernWorks` from Card_Edits section 2.
  - Entry-field changes from Card_Edits section 2, word for word: `dates`, `sourcing`, `floorNote` (three parts), `relationsSummary`, `why`, `teaser`, `voices[2]`, `people[2].name`, `legacy`.
  - "Ephraim" to "Ephrem" on the entry (`floorNote`, `voices[2]`, `people[2].name`) and on the two edges `syriac-edessa-nisibis--bardaisanite-current` and `bardaisanite-current--syriac-edessa-nisibis` (note and `sources[0].work`). Source quotes keep their printed spelling.
  - Not touched: `documentedStories[0]` (Avida), `start`, `end`, `atlasId`, every other entry and edge.
- `bardaisanite-current.card.json`: the blocking change from the final check (Epiphanius, Panarion 56, in `briefSources`) was already in place; both `quotationOriginals[].secondReading` set to "same" (final check, SAME 2 of 2).
- `cft-website/index.html` (atlas sync) and the pages `cft-website/tree/bardaisanite-current.html` and `cft-website/tree/syriac-edessa-nisibis.html` (the two edge lines only).

## Judgment calls

- `tools/quote_renderings.json`: no listing added. The entry is in the old flat layout, whose quotations carry their own `secondReading` in `quotationOriginals`, as every other flat-layout entry does; the validator rejects a listing for an entry with no `card` block. The story has no earlier listing to remove.
- `generate_tree_pages` also regenerated 27 unrelated pages (an Audio Brief block added to pages that main has not regenerated). They were reverted. `syriac-edessa-nisibis.html` kept only its two regenerated edge lines. The old Audio Brief block on the `bardaisanite-current` page is gone because the text changed; no new audio was recorded.
- The ledger `Earlier-Approved.yaml` does not list this story, so there was nothing to remove.
- Brief against card: both quoted spans in the brief equal the card `modern` word for word after the length trim.

## Checks

- `validate-census` (atlas, tree): 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings (standing shortName warnings).
- `validate_census_*.test.mjs`, all 15 files: every test passes (card 12, card_layout 2, council 11, kind 6, modern_works 2, online 10, outcome 7, people 14, quotation_originals 17, renderings 12, retired 4, river_origins 9, search_names 6, secondary 6, story_text 6; run one file at a time, the machine was short of memory).
- `atlas-check` and `atlas-check --edges-only`: `edges_differ` false, no changes.
- `build_tree_site.mjs`: 0 mismatched.
- `worker.test.mjs` and `generate_tree_pages.test.mjs`: 89 tests, 89 pass.
- `slim_map_data.test.mjs` (64 KB per-card budget): 10 tests, 10 pass.
- `check_live_commentary --enforce`: exit 0. `check_open_gaps_numbers`: no output. `check_spelling --enforce`: 0 British spellings. `check_standard_lock`: no locked file changed.
- `profile_readability` on the brief: 456 words, grade 8.3 (names out 6.6), reading ease names out 80.3, pass.
- `corpus_coverage.py` ran; no change to the coverage file.

## Rulings by Mark for this story

- "Cut the lengths to approved word counts" (chat, 2026-11-29): this story only (Cuts.md).
- Slate page version 2, "a to all" (chat, 2026-11-29): one scene, the songs Ephrem answered; the "Ephraim" to "Ephrem" spelling on the entry and two edges: applied here.
- "i dont care about the cap ... the cap is crap." (2026-11-29): see the batch README.

## The three reviews

Outline check; brief review (READY WITH FIXES, 23 HELD, 0 NOT HELD, two blocking findings fixed); final check (FIX, one blocking card change, applied; 4 changed sentences HELD, 0 NOT HELD; quotes SAME 2, MINOR 0, MEANING 0).

## Cost

See the batch README.

## Not done / for Mark

- Final-check optional notes, not applied (not findings): "another hymn" wording; `timeline[2].lines[5].note` grammar; `quotationOriginals[0].uncertain` note on Burkitt's Greek letters; `shortDescription` date.
- The Bardaisanite and Valentinian link (a "now" change on the slate) is not worded in Card_Edits or passed by the final check; not applied.
- Avida documented story `documentedStories[0]`: keep, swap or remove is Mark's call (Card_Edits).
- Audio for the new brief not recorded.
- The brief runs about 456 words against the approved 450 (profile_readability).
