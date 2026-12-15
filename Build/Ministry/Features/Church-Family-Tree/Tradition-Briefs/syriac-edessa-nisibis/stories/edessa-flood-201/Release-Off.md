# Release off: The night the Daisan came (the Edessa flood of about 201)

Taken off the tree 2026-12-15, on Mark's ruling that the flood is a line on the Syriac card, not a story (Decision-Log, "The Edessa flood is a card line; brief engine change order M31: a story is about Christians", 2026-12-10). The unadopted draft `stories/edessa-flood-201-fix/` stays as a record. This folder stays as the brief's record; `Release.md` is the record of its release on 2026-12-07.

## What came off

- **Census entry `syriac-edessa-nisibis`, `documentedStories`:** its one item, "The night the Daisan came" (the brief as `text`, and its card: when, tier, verification, teaser, caveat, sources, five quotes, two modern works), is removed; the field is now `[]`. The item is kept in `Archive/Church-Family-Tree-Edessa-Flood-Off-Tree-2026-12-15/census-documentedStories-item.json`.
- **The census `stories` list** held no item for the flood, and `tools/quote_renderings.json` held no listing for it; nothing changed in either.
- **The tree page** `cft-website/tree/syriac-edessa-nisibis.html`, regenerated: the story section ("The night the Daisan came", `#story-1`) and its "Story · read on this page" link under Keep listening are gone.
- **Notes page:** the story had none (`Release.md`); `cft-website/tree/notes/syriac-edessa-nisibis.html` is the tradition brief's notes page and is unchanged.
- **The tree's world-narration recording of the flood** (`docstory-syr.story.edessa-flood-201`, model eleven_v4, voice onegjDE2z0mQtp1g0HK7, not on `Brief-Kit/Recording_Settings.md`): its entry and its `_pieces` key are removed from `cft-website/audio/worlds-tree/manifest.json`, so the map's listen menu no longer offers it; the mp3 and the piece's five narration files (`World-Narration/syriac-edessa-nisibis/docstory-syr.story.edessa-flood-201.{orig.txt,txt,v1.txt,sheet.md,review.md}`) are moved to `Archive/Church-Family-Tree-Edessa-Flood-Off-Tree-2026-12-15/`, with the manifest entry and a `README.md`.

## What stayed

- **The Syriac card's flood line:** timeline period "About 201", headline "A flood at Edessa breaks into the Christians' church", with its six lines, unchanged. No field it uses was removed, so nothing needed re-pointing and no new card wording is proposed.
- The card edits the story's release made (`Card_Edits.md`, Entry fields 1 to 8: Guidi's words in the timeline note and `uncertain`, the Chronicle's sources note, the three new "About 201" lines, the Elias line in "The 100s", "A second flood") stand on their own rows and stay. The tile ("had a church in Edessa by about 201, when the city's chronicle tells of a flood") stays.
- The entry, the census story list and the tree page agree: `documentedStories` is empty, the story list has no flood item, the page has no story section.

## Rebuilds (step 4)

- `python -m engine.m6.cli atlas-sync`: one change in `cft-website/index.html`, not this brief's: The Latin Apologists' map years, start 200 to 197 and end 317 to 320, which the census already held (commit 985b6c77, "Latin apologists: the map years follow the built world (197 to 320)") and the map had not been synced to. The map holds no story text, so the flood removal itself changes nothing there.
- `node Build/tools/generate_tree_pages.mjs`: "Generated 628 pages"; only `cft-website/tree/syriac-edessa-nisibis.html` changed.
- `python cic/engine/corpus_coverage.py`: "628 entries, 309 with vendored coverage, 319 at zero"; `cic-website/data/corpus-coverage.json` unchanged.

## Checks (step 5), each with its output line

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (short names of other entries).
- `node --test tools/tests/validate_census_*.test.mjs`: "# tests 146, # pass 146, # fail 0".
- `python -m engine.m6.cli atlas-check`: "pass": true, "changes": []. `atlas-check --edges-only`: "pass": true, "changes": [].
- `node tools/build_tree_site.mjs`: "tree site: 1798 own files (the map page slimmed, 628 tradition card files and 6 river card files added), 175 shared files, 0 mismatched".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# tests 99, # pass 99, # fail 0".
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees".
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."

## Not changed, for the coordinator

- `Record.json` still reads `"outcome": "released"`; `checks/tally.py` offers `pulled-back`, but whether a ruled withdrawal after release is recorded that way is the coordinator's call.
- The conversation site's own recording of the world's flood story (`cic-website/audio/worlds/syriac-edessa-nisibis/docstory-syr.story.edessa-flood-201.mp3`, eleven_v4) and the world record `syr.story.edessa-flood-201` are not the tree's and are unchanged. The map's Syriac card shows the built world's "Documented stories" from `cic-website/data/worlds/syriac-edessa-nisibis.json`, so the world record's flood story still appears there as text, now without a player.
- A future tree narration run for the Syriac world (`generate_world_narration.mjs --tree`) without `--only` will stop on the missing rewrite for `docstory-syr.story.edessa-flood-201`, since the world record still holds that story; this keeps the flood from being recorded again.
