# Review round 2: search names with a story target (targeted recheck, 2026-12-17)

Reviewer: independent Opus, round 2. Scope: the round 1 findings against the fixes in `Draft.md` ("Review round 1 changes"), and any new bug those fixes bring. Diff: `git diff main` on the same files as round 1, plus the CFT `Open-Gaps.md` and `Decision-Log.md` entries.

## What was run

- `node --test tools/tests/validate_census_search_names.test.mjs tools/tests/build_search_index.test.mjs tools/tests/search_core.test.mjs`: 44 tests, 44 pass.
- `node tools/validate-census.mjs --skip-quotes cic-website/data/world-census.json`: 0 errors, 4 warnings (shortName length, unrelated).
- `node tools/build_tree_site.mjs`: names index 90.5 KB, 28.0 KB compressed (budget 32 KB). 1,947 name rows, 133 of them with an own spelling; 1 place row with one; 3 stories, 4 story names.
- A harness (scratch, not in the repo) that loads `search-core.js` and the built `.build/tree/data/search/names.json`, builds the row info the way `search-ui.js` does from the census movements, and runs `search-ui.js`'s own `choices()` source, cut from the file, with a stub `openStory` hook. Real queries, then synthetic story names injected into the index to force rank-0 entries, mixed ranks and tied ranks.

## Round 1 findings

1. **BLOCKING, Uniting Church (Australia): resolved.** The row is gone from `search-names.json` (no "Uniting" left in the file). The hold is in `Draft.md` ("Held") and logged as Open-Gaps 552 (b), which also points to the Alexandria row of the same shape.

2. **MINOR, story hits cut by rank: resolved.** The merge now puts rank-0 stories right after the rank-0 entries, and any other story ahead of the first entry (after the exact block) whose rank number is the same or higher. Checked:
   - "revival": 14 entries, all rank 2. The Lewis story (rank 2) is now row 1 of 15, inside the 6 shown. Before, it was row 15 and cut.
   - "Le Chambon", "André Trocmé", "andre trocme", "Karen Christians": the story alone, rank 0. "Trocme", "Trocmé", "Chambon", "Karen", "Lewis": the story alone, rank 1 or 2.
   - Synthetic: story names "methodists" (rank 0), "methodist revival" (rank 1), "wesleyan methodist church" (rank 2), query "Methodists". Order: Methodists (entry, rank 0), the rank-0 story, the rank-1 story, the rank-2 story, then Methodism 19th c. (entry, rank 2). The exact entry keeps first place; nothing of a lower rank number is pushed below a higher one.
   - "Methodist revival": the rank-0 story first, then the rank-2 entry.
   - With no `openStory` hook, "revival" gives the 14 entries and no story, as before.

3. **MINOR, own spelling: resolved.** The index carries the row's own spelling as a last element when it differs from the normalized form; `search-core` passes it as `shown`; entry, place and story rows quote it. Seen on screen: “André Trocmé”, “Karol Wojtyła”, “Medellín 1968”, “Anti-modernist oath”, “Mizo revival”, place title "Abyssinia". Matching still runs on the normalized form ("andre trocme" and "Trocmé" both find the story). Existing rows display right: "Nestorian" gives the four Church of the East entries with “Nestorian”, a name its opponents gave it; "Ethiopia" gives the country row, then the entries with “Ethiopian Orthodox Tewahedo Church”, another name. The index grows by the 134 spellings and stays at 28.0 KB compressed, under the 32 KB budget.

4. **MINOR, Karen Christians: resolved.** The basis is now in the story's `text`: "the beginning of a Karen Baptist church that grew into one of the largest Christian communities in Burma (Myanmar), still overwhelmingly Baptist today". Checked word for word in the census. The name stays "Karen Christians", which round 1 accepted.

5. **MINOR, basis outside the row's own target: registered,** Open-Gaps 552 (c). Predates the change.

6. **MINOR, no UI test: registered,** Open-Gaps 552 (d). This review exercised `choices()` by hand (above).

## New findings

7. **MINOR. Stories of the same rank come out in reverse order.** `search-core` sorts story hits by rank, then year. The UI inserts each one ahead of the first row whose rank number is the same or higher, and a story inserted just before counts as such a row. So two stories at the same rank are reversed: with synthetic names "karen revival" (1828) and "lewis revival" (1949), "revival" shows the 1949 story above the 1828 one. Not reachable with today's four names (only one story answers any query at a given rank), so not blocking. Fix at the root when a second story name can tie: insert ahead of the first *entry* of the same or higher rank (skip story rows already placed), or merge the two sorted lists in one pass.

8. **Note, not a finding: a tied story leads the entries.** At equal rank a story goes above every entry, and above the "living traditions first" order a broad word gets. For "revival" the Lewis story heads the list above "Georgian Revival" and the rest. This is what lets the story be seen at all within 6 rows, and the Draft and Open-Gaps 552 describe it ("a story ranks among entries by its match"). Acceptable as designed.

9. **No finding: row shape.** The only reader of the built `data/search/names.json` is `search-ui.js` through `search-core.js`, which destructures the new fourth (names, story names) or fifth (places) element and ignores its absence. The tree pages do not load search. `cic/engine/shelf_leads.py` reads the source `search-names.json` by `row.get("entry")`, so story rows are skipped there, correctly. `cft-website/data.html` describes the source file in words that still hold.

10. **Pre-existing, outside this change, flagged for the search owner.** `normalize` drops "ł" rather than folding it to "l": "Karol Wojtyła" is indexed as "karol wojty a", so typing "Wojtyla" finds nothing (and "Wojtyła" finds it only through "karol"). Not touched here; worth an Open-Gaps line from the search owner.

## Verdict

The blocking finding is resolved and minors 2 to 4 are fixed; 5 and 6 are registered. No new blocking finding. One new minor (7) to fix or register under Open-Gaps 552. Approved to proceed.
