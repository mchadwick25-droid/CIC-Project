# Release: Bardaisan and the Bardaisanites

Released 2026-12-08 in one batch with four other era 1 briefs (Valentinian and other Gnostic Christianities, the Church of Roman Palestine before Constantine, Modalist Monarchianism, Novatianism), under `Engine/steps/release.md`.

## What changed

- **Card check (step 1):** the 13 FIX items of `Final_Check.md` and its one fix after the batch review (νόσῳ with its iota subscript) are in the card (`Card_Edits.md`, "Final_Check.md, applied now" and "Final check after the batch review, applied"). None was applied twice. All six quotations carry their `secondReading`.
- **Census entry `bardaisanite-current`:** `longDescription` is the brief, 3 parts joined (9,473 characters); `briefParts` "At Shemashgram's house" 10, "A harp another plays" 10 and "O Teshri, mother of the year" 10 paragraphs. From the card: `shortDescription`, `briefSources` (27), `timeline` (14 periods, 114 lines), `uncertain` (22), `quotationOriginals` (6), `modernWorks` (27). The card's `relationsSummary` is the entry's own, unchanged.
- **Entry-field changes the card check passed** (the card's `entryFields`; `Card_Edits.md`, Entry fields): `why` ("in the later 100s"), `sourcing` ("told by his pupil Philip"), `floorNote` (Valentinus named beside him; the Chronicle to 724, Eusebius and Jerome), `legacy` paragraph 2 (Rabbula without the community's end; Jacob of Edessa and Vologes), `voices[0]`, and `documentedStories[0]`: `when` "later 100s", its first scene (Avida too bashful to ask), and the Eusebius sentence (he copies the passage into his Preparation for the Gospel).
- **Not changed:** `dates`, `end` and `regions`, which the card check left to Mark (below); `documentedStories[0].verification`, which the check says to leave; `briefReferences` (below). The card's `connections` have no census field.
- **`tools/quote_renderings.json`:** unchanged, as for every tradition entry. A listing must cite a file among the entry's `card.sources`, which a tradition entry does not carry.
- **Rebuilds** (step 4): `atlas-sync` ("changed": false); `generate_tree_pages.mjs`, which changed this brief's tree page and `cft-website/index.html`; `corpus_coverage.py`, which left `cic-website/data/corpus-coverage.json` unchanged. No other census entry changed.
- **Notes page:** built with `checks/build_notes.py` into `cft-website/tree/notes/`, and released with the tree page, which now links to it. Since ruling M19 (2026-12-07) the notes page lists only what a visitor can open, and it passes the live-site commentary check, so it is not left out as the first five were.
- **No recording.** The old recording stays hidden under the new text until a new recording replaces it.

## Checks (step 5), each with its output line

Run once for the batch, after all five were in the census.

- `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: "cic-website/data/world-census.json: 628 movements, 736 edges, 10 eras — 0 errors, 4 warnings" (the four warnings are short names of other entries). The first run gave 2 errors, both mended mechanically: Palestine's second quote now opens at ὅπου, as the card check gave it, and the scan prints οἱ as "oí" at line 3855 of Schwartz's Eusebius, which the check could not read past, so the misreading is listed in `tools/quote_scan_readings.json`; and the search name "Katharoi" pointed at a Novatianism sentence the new brief no longer has, so `cic-website/data/search-names.json` now points it at the entry's `shortDescription`, "led a church that called itself the Katharoi, the pure".
- `node --test tools/tests/validate_census_*.test.mjs`: "# pass 146, # fail 0".
- `python -m engine.m6.cli atlas-check`: "pass": true, "changes": [].
- `python -m engine.m6.cli atlas-check --edges-only`: "pass": true, "edges_differ": false.
- `node tools/build_tree_site.mjs`: "tree site: 1795 own files (the map page slimmed, 628 tradition card files and 6 river card files added), 175 shared files, 0 mismatched, in .build/tree/".
- `node --test cic-worker/worker.test.mjs Build/tools/generate_tree_pages.test.mjs`: "# pass 98, # fail 0".
- `python tools/check_live_commentary.py --base origin/main --enforce`: exit 0, "REWRITE 0, ROUTE 0" in every tree, with the five notes pages in.
- `python tools/check_open_gaps_numbers.py`: exit 0.
- `python tools/check_spelling.py --enforce --base origin/main`: "0 British spelling(s) found in 0 file(s); 0 in enforced trees".
- `python tools/check_standard_lock.py --base origin/main`: "No locked standard file changed."
- `python checks/check_lock.py`: "122 locked files match Lock.md".
- `python -m pytest engine/m6/tests -q`: "58 passed".

## Mark's rulings for this brief

- Release: "Apply 19, check just those (Recommended)", then the release unless the last check found a real break (Decision-Log, "The re-listen, and closing the loop", 2026-12-08), and "All five briefs go to release" (Decision-Log, "The last check's two breaks", 2026-12-08). Now in the brief and in `Evidence.md`, "The re-listen".
- The batch review: "Targeted mends first (Recommended)" and "Checker's words, all 22 (Recommended)" (Decision-Log, "Era 1: the batch comparison, its mend, and the Palestine opening", 2026-12-08). Now in the brief; listed in `Evidence.md`, "The batch review".
- Every edit by Opus: "Let's make sure the edits are happening in line with the quality of the original engine, all edits are opus and quality" (Decision-Log, "Era 1: every edit by Opus", 2026-12-08).
- The batch seat: "Fix seams; repeats to engine (Recommended)" (Decision-Log, "Era 1: the batch seat", 2026-12-08). Now in the brief; `Evidence.md`, "The batch seat's seams".
- The whole-text listen: "Checker's words, all 33 (Recommended)" (Decision-Log, "The whole-text listen, and the 33 seams", 2026-12-08). Now in the brief; `Evidence.md`, "The whole-text listen".
- The notes page: ruling M19, "a" (Decision-Log, "M19: the notes page lists only what a visitor can open", 2026-12-07); now in `Engine/checks/build_notes.py` and this brief's notes page.
- The last check: "Checker's words, both (Recommended)" (Decision-Log, "The last check's two breaks", 2026-12-08). Now in the brief's 1.5.1, "Jerome, writing at Bethlehem in 392, agrees with Eusebius that Bardaisan first followed the teacher Valentinus, then turned against him."; `Evidence.md`, "The last check".

## For Mark

- `dates` and `end`: the card check finds the evidence supports "Later 100s to the 900s" and 999 (the Fihrist knows communities in its own day), but moving the end year moves the entry on the map, so it is his call. The entry still reads "Around 200 to the early 400s" and 400.
- `regions`: adding "Greater Asia" rests on the Fihrist alone (China and Khorasan); his call.
- `briefReferences`: the entry still carries 11 reference lines written for the old one-part brief, and the tree page shows them under "Quotations and references" beside the new brief. Neither the card nor the card check names the field, so it was not changed. Recommended: remove it, or replace it from the brief's evidence record.
- `documentedStories[0]`: its `verification` still reads "from reference summaries; primary text not yet read", and the rest of the story holds claims only modern works make; the card check sends the whole story through the story step.
