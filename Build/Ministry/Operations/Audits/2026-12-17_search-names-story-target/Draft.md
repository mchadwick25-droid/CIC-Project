# Search names: a story target (Open-Gaps 550 (a), 2026-12-17)

## Code change

A sourced search name can now target a gap story (`stories[]` in the census) as well as an entry, a country or a region. A row has exactly one of `entry`, `country`, `region`, `story`.

- `tools/validate-census.mjs`: accepts `story`, checks the story exists; a `{source: "story", story, field, text}` basis must name a real story, a text field (dotted path allowed), and text word for word in it.
- `tools/build_search_index.mjs`: the names index gains `stories` (`[id, title, year]`, only the stories a name points at) and `storyNames` (`[normalized name, story index, kind letter]`).
- `cft-website/search-core.js`: `search()` returns a new `stories` list (id, title, year, rank, matched, note), ranked like the other names. Kind "told here" reads "told in this story" (new `STORY_NOTE`); other kinds keep `NAME_NOTE`. `NAME_NOTE.t` is unchanged ("told in this entry").
- `cft-website/search-ui.js`: story hits are their own rows (title = story title; desc = `"<name>", told in this story · <year>`); selecting one calls `hooks.openStory(id)`. With no `openStory` hook, story hits are left out.
- `cft-website/index.html`: `openSearch` passes `openStory`, which opens the story with `openPanelStory`.
- The tree pages do not use `search-ui.js` (only `cft-website/index.html` does), so no tree-page change was needed.

## Rows added (kind "told here")

| Name | Story | Field | Basis text |
|---|---|---|---|
| Lewis Revival | `hebrides-revival-1949` | caveat | That a sustained revival happened on Lewis in 1949–52 is beyond doubt |
| Le Chambon | `le-chambon-sur-lignon` | text | The high plateau around Le Chambon-sur-Lignon had been Protestant since the Reformation |
| André Trocmé | `le-chambon-sur-lignon` | text | Its Reformed pastors, André Trocmé and Édouard Theis, both pacifists |
| Karen Christians | `ko-tha-byu-karen-apostle` | text | the beginning of a Karen Baptist church that grew into one of the largest Christian communities in Burma (Myanmar), still overwhelmingly Baptist today |

## Held

- **Hebrides Revival** (story `hebrides-revival-1949`): no field of the story carries the name. The only "Hebrides" is in `region` ("Barvas and the west side of the Isle of Lewis, Outer Hebrides, Scotland"), a place with no word of revival in it; the id `hebrides-revival-1949` is not a story field. The story's revival is shown on Lewis, which the "Lewis Revival" row covers. Needs a decision: accept the region line as a basis, or leave it held.
- **Uniting Church (Australia)** (`elcho-island-revival`): the story mentions the church (Gondarra ordained in it, its ministers and synod records) but does not tell it. Held until an entry or story tells the Uniting Church (Review round 1, finding 1). To log under Open-Gaps 550.

## Review round 1 changes (2026-12-17)

- Search hits now keep each sourced name's own spelling: the index stores it beside the normalized form (fourth element, only when the two differ), and entry, place and story rows quote it ("André Trocmé", not "Andre Trocme"). Matching still uses the normalized form.
- In `search-ui.js`, story hits merge into the entry hits by rank: exact stories after exact entries, then a story goes ahead of the first entry of the same or a higher rank number, so a rank 1 to 3 story can show within the 6 rows.
- "Karen Christians" now rests on a line in the story's `text`.
- No UI test harness exists in `tools/tests/` (no jsdom, no search-ui test), so none was built; the UI merge and the `openStory` hook are untested by code (only `search-core` is).
- Left as is (predates this change): a "told here" basis need not lie in the row's own target (review minor 5), for entries as well as stories.
