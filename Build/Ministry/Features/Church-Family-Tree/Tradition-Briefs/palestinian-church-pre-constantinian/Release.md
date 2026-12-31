# Release: The Church of Roman Palestine before Constantine

Released 2026-12-08 in one batch with four other era 1 briefs (Valentinian and other Gnostic Christianities, Bardaisan and the Bardaisanites, Modalist Monarchianism, Novatianism), under `Engine/steps/release.md`.

## What changed

- **Card check (step 1):** the 21 FIX items of `Final_Check.md` and the four `secondReading` verdicts are in the card (`Card_Edits.md`, "Final check, applied"). None was applied twice. The check's point on the brief (Agapius in 1.7.1) is in the brief by Mark's ruling.
- **Census entry `palestinian-church-pre-constantinian`:** `longDescription` is the brief, 3 parts joined (9,612 characters); `briefParts` "Pamphilus, the letter and the edicts" 9, "The school at Caesarea" 7 and "The eight years" 9 paragraphs. From the card: `shortDescription`, `briefSources` (17), `timeline` (18 periods, 144 lines), `uncertain` (24), `quotationOriginals` (4, new on the entry). `modernWorks` is the card's and unchanged.
- **Entry-field changes:** none. `Card_Edits.md` proposes none beyond the brief and the card.
- **`tools/quote_scan_readings.json`:** one reading added. The card check's fix 1 opens the second quote's printed Greek at ὅπου γοῦν εὑρίσκονται οἱ; the scan prints οἱ as "oí" at line 3855 of `eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt`, as the check notes, and the listing lets the validator read past it.
- **Not on the census:** the Told elsewhere connections, which have no census field.
- **Tree pages of other entries:** `eusebius-of-caesarea.html`, whose "Keep listening" link to this brief no longer shows the old recording's length.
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
- The opening: "Pamphilus opening (Recommended)" (Decision-Log, "Era 1: the batch comparison, its mend, and the Palestine opening", 2026-12-08). Now in part 1, its title "Pamphilus, the letter and the edicts", `Plan.md` and `Short-Telling.txt`.
- Agapius, not Theotecnus: "Fix it as worded (Recommended)" (Decision-Log, "Palestine: Agapius, not Theotecnus", 2026-12-08). Now in the brief's 1.7.1 and R106; `Evidence.md`, "The card check finds an error in the brief, and Mark's choice".
- "Opus author hears it whole (Recommended)" (Decision-Log, "Palestine: an Opus author hears it whole", 2026-12-08). Now in the brief; `Evidence.md`, "The Opus author hears it whole", and `Opus-Author-Check.md`.
- The whole-text listen: "Checker's words, all 33 (Recommended)" (Decision-Log, "The whole-text listen, and the 33 seams", 2026-12-08). Now in the brief; `Evidence.md`, "The whole-text listen".
- The notes page: ruling M19, "a" (Decision-Log, "M19: the notes page lists only what a visitor can open", 2026-12-07); now in `Engine/checks/build_notes.py` and this brief's notes page.

## For Mark

- The short description has three sentences, where the layout in `steps/card.md` asks for one or two; the third is the name sentence the census rule asks for. The card check found this no finding, and it stands.
