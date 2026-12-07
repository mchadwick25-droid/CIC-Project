# E79-3: gap stories move into the census (2026-12-05)

Ruling: Q1 (a), Decision-Log "The eras 7 to 9 sweep ruled" (2026-12-04).

## What changed
- `cic-website/data/world-census.json`: new top-level `stories` (62 items, copied from the map page's `DATA.stories` unchanged); release 59 to 60, dated 2026-12-05.
- `tools/validate-census.mjs`: `checkStories`, the page-copy equality check, and story permanence against `--base`. The old checks of the page's stories (place label, reader text) now run on the census list.
- `engine/m6`: `read_stories`, `write_stories`, `stories_out_of_sync`; `atlas-sync` writes and `atlas-check` reports the stories.
- Tests: `tools/tests/validate_census_story_text.test.mjs` (now reads the census) and the m6 tests.
- `cft-website/data.html`: the release number only (generated).

## How no story text changed
1. The stories were read from `cft-website/index.html` at origin/main and written to the census; `atlas-check` then found the page and the census equal.
2. `cft-website/index.html` has the same SHA-256 before and after (`atlas-sync` writes nothing).
3. Every story field of the census list is compared with the origin/main page, string by string and by SHA-256 of the UTF-8 bytes (see the chunk report).
