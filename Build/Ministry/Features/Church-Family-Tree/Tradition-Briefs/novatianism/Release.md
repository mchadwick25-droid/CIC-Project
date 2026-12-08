# Release: Novatianism

Released 2026-12-08 in one batch with four other era 1 briefs (Valentinian and other Gnostic Christianities, Bardaisan and the Bardaisanites, the Church of Roman Palestine before Constantine, Modalist Monarchianism), under `Engine/steps/release.md`.

## What changed

- **Card check (step 1):** all twelve FIX items of `Final_Check.md` were already in the card (`Card_Edits.md`, "After the batch review", Final check), and the card is in step with the later brief changes ("elder" in three places). None was applied twice. All five quotations carry their `secondReading`.
- **Census entry `novatianism`:** `longDescription` is the brief, 3 parts joined (10,837 characters); `briefParts` "Knock at the doors" 10, "A ladder to heaven" 8 and "The council at Angarum" 7 paragraphs. From the card: `shortDescription`, `briefSources` (25), `timeline` (19 periods, 198 lines), `uncertain` (23), `quotationOriginals` (5, new on the entry), `modernWorks` (1, new on the entry).
- **Entry-field changes:** none. The card check sends its entry-field points to Mark (below).
- **`cic-website/data/search-names.json`:** the search name "Katharoi" had its basis in the old brief's "His congregations called themselves the Katharoi, the pure", which the new brief does not have. It now points at the entry's `shortDescription`, "led a church that called itself the Katharoi, the pure".
- **Not on the census:** the Told elsewhere connections, which have no census field.
- **Tree pages of other entries:** `novatian.html` and `roman-church-third-century.html`, whose "Keep listening" links to this brief no longer show the old recording's length.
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
- The last check: "Checker's words, both (Recommended)" (Decision-Log, "The last check's two breaks", 2026-12-08). Now in the brief's 2.3.1, "late in the fourth century"; `Evidence.md`, "The last check".

## For Mark

- `why` and `floorNote`, "accepted its creed": held as agreement, not a signature. The card check words `why` "...a Novatianist bishop, Acesius, was called to the Council of Nicaea in 325 and said he agreed with its creed" and `floorNote` "...and the Novatianist bishop called to Nicaea, Acesius, said he agreed with the council's creed".
- `end` 400: contradicted by Paul's death in 438 and Leo's letter; the card check gives 438, which `dates` ("c. 251 to after 438") already names.
- `why`: "however much God might" tells Socrates's account where Eusebius differs, and "spread across the empire for centuries" has no held support past the 5th century.
