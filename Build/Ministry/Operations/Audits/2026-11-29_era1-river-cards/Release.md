# Release: era 1 river cards and the Palestinian card (2026-11-29)

Branch `claude/cft-era1-rivers-palestinian`, merged with `origin/main`. Nothing committed or pushed. Cards: six river cards (lanes 0, 1, 3, 4, 5, 80) and the Palestinian church before Constantine.

## What changed

- **Census** (`cic-website/data/world-census.json`):
  - `riverCards` holds six cards in lane order (0, 1, 3, 4, 5, 80), word for word from the checked layouts: First Churches (lane 0, from `river-early-church.new.layout.json`), Syriac East, Greek East, Africa (replaces the seed), Latin West, Non-Nicene.
  - Entry `palestinian-church-pre-constantinian`: `shortDescription`, `briefSources`, `timeline`, `uncertain` and `dates` ("Late 2nd century to about 311") from its layout, and `modernWorks` (the four editions in Card_Edits "Entry fields"), appended in the key order of the other cards. The brief (`longDescription`) is untouched.
- **`cft-website/index.html`**: `RIVER_ORIGINS` lane 4 `reason` replaced with the wording in `Check_river-africa.md` section 3, which `Check_river-africa.new.md` section "origin-record" confirms word for word (the two do not differ). No other record text changed. The rebuilt map data followed through `atlas-sync`.
- **Tree page** rebuilt: `cft-website/tree/palestinian-church-pre-constantinian.html` only.
- **Open-Gaps** entries 481 to 489: 479 the river click and `openPanelEdge` found deleted on 2026-11-23 and restored; 480 to 486 one per card (Palestinian, Africa, Syriac East, Non-Nicene, First Churches, Greek East, Latin West); 487 the Valentinian census texts.
- **`Flags_For_Mark.md`** (this folder): the consolidated list. **`release_rivers.py`**: the merge script, kept as the record of how the census was written.

## Judgment calls

1. **Lane 0 title.** Set to "The First Churches" because the validator requires the page's name; the Library's card says "Early Church" in its `shortDescription` and that text is unchanged. Flag for Mark (ruling 1).
2. **Palestinian entry fields.** Only `dates` and the entry's four `modernWorks` were applied. The story-level `modernWorks` moves proposed in Card_Edits (Barnes, Adler, Grafton and Williams) were not applied, since the instruction named entry fields only and the check left Barnes to Mark (N13).
3. **Africa origin record.** Only `reason` changed. The four `sources` objects the check gives for the new wording were not added (instruction: that one record's `reason`). The record's sources therefore still hold only the Mark line. Listed in Flags_For_Mark.md, Africa (d).
4. **Tree rebuild drift.** `generate_tree_pages.mjs` also rewrote 27 other tree pages (an audio block already on main, as in the earlier session). They were reverted; only the Palestinian page stays.
5. **Test memory.** Running every validator test with the 8 GB heap at once killed processes for lack of memory; they were rerun three at a time with a 4 GB heap.

## Checks

| Check | Result |
|---|---|
| `node --max-old-space-size=8192 tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json` | 628 movements, 736 edges, 10 eras: 0 errors, 4 warnings (the standing shortName warnings) |
| `atlas-sync` | ran; second run reports no change |
| `atlas-check`, `atlas-check --edges-only` | both exit 0, no differences |
| `node tools/build_tree_site.mjs` | pass (1781 own files, 0 mismatched) |
| `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs` | 89 of 89 |
| `check_open_gaps_numbers.py` | exit 0 (after entries 481-489) |
| `profile_readability` on each `shortDescription` | all seven pass (Palestinian grade 12.6, names out 9.1; Africa 11.5/6.4; First Churches 9.0/6.7; Greek East 12.6/8.5; Latin West 8.4/6.7; Non-Nicene 13.2/9.6; Syriac East 13.5/9.7; all under the names-out ceiling of 10) |
| `profile_readability` on First Churches P8.6 alone | FAIL: grade 10.7 names out, ease 56.1 (64 words); ruling 6 in Flags_For_Mark.md; not edited |
| `validate_census_*.test.mjs` (16 files, three at a time) | all pass (card 12, card_layout 2, council 11, kind 6, modern_works 2, online 10, outcome 7, people 14, quotation_originals 17, renderings 12, retired 4, river_cards 6, river_origins 9, search_names 6, secondary 6, story_text 6) |
| `check_spelling.py --enforce --base origin/main` | exit 0 after the mechanical fix below |
| `check_standard_lock.py --base origin/main` | pass, no locked standard file changed |
| `check_live_commentary.py --base origin/main --enforce` | **exit 1: 56 REWRITE hits (record-slug) in each of `cic-website/data/world-census.json` and `cft-website/index.html`**; not fixed (see below) |

## Fixes made to inputs and tests

- **Spelling (mechanical):** ten "labelled" to "labeled" and one "Saviour" to "Savior" in the Non-Nicene card's text in the census (lines 4761-5171 of the census file), because the enforced spelling check failed on them. The Non-Nicene layout file in this folder still has the old spellings.
- **`tools/tests/validate_census_river_cards.test.mjs`:** the test took `riverCards[0]` to be the Africa card; it is now the lane 0 card, so the test finds the lane 4 card by its lane. 6 of 6 pass.

## What is not done

- **Live-commentary check fails.** The 56 hits are the `reference` strings of influential entries that read "Census edges from <slug>: <slug>, ..." (First Churches 3, Greek East 18, Africa 6, Latin West about 36, per the card). The earlier session rewrote such references to "World census, <entry>, cic-website/data/world-census.json, ..."; that is a rewording of checked text, so it was not done here. A hand with a ruling on wording must do it before the pull request.
- No flagged text was fixed; every flag is in `Flags_For_Mark.md`.
- Rulings still owed: the lane 0 name, the Palestinian shown dates, Hefele, the Non-Nicene inside voice, edition confirmation for the archive.org scans, P8.6, the Valentinian census texts.
- The Africa record's four new `sources` objects; the Palestinian story `modernWorks`.
- No pull request, no Mark's page; recordings not touched.

## Round 2: commentary and origin sources

Applied word for word from `Check_commentary_fix.md`. Nothing committed or pushed.

**Applied**
- (a) All 56 `reference` replacements (table rows 1 to 56) in `cic-website/data/world-census.json`, each matched against the current string before replacing. Mirrored to `cft-website/index.html` by `python -m engine.m6.cli atlas-sync`; a second run reports no change. Could not place: none.
- (b) The 15-object `sources` array in section 2 set on the lane 4 record of `RIVER_ORIGINS` in `cft-website/index.html`. The record's `reason` is unchanged.
- Not applied (outside the instruction): the layout file `river-africa.layout.json` copy of the array; the two `--` link-id references on the Syriac East card (census lines 1935 and 1941).

**Results**
| Check | Result |
|---|---|
| `node --max-old-space-size=8192 tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json` | exit 0; 628 movements, 736 edges, 10 eras, 0 errors, 4 warnings |
| `atlas-check`, `atlas-check --edges-only` | both exit 0 |
| `node tools/build_tree_site.mjs` | exit 0; 1781 own files, 0 mismatched |
| `check_live_commentary.py --base origin/main --enforce` | exit 0 |
| `check_spelling.py --enforce --base origin/main` | exit 0 |
| `validate_census_river_cards.test.mjs`, `validate_census_river_origins.test.mjs` | 15 of 15 pass |
