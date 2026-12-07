# Release: the Antiochene Church in the Third Century

Released 2026-12-07 under `Engine/steps/release.md`, on Mark's word ("yes, include Antioch and the flood").

## What changed

- **Census entry `antiochene-church-third-century`:** `longDescription` is the brief, 4 parts joined (10,615 characters); `briefParts` 8, 11, 4 and 10 paragraphs. From the card: `shortDescription`, `briefSources`, `timeline` (13 periods), `uncertain`, `quotationOriginals` (7), `modernWorks` (10).
- **Entry-field changes the card check passed** (`Card_Edits.md`): `teaser`, `sourcing`, `voices[2]` to `voices[4]`, `legacy` paragraph 3, `people[0].year` (190), `floorNote`, and `documentedStories[0]` (title, when, text, caveat, verification, the Williams note).
- **Brief text** (card check, American spelling): "Savior", "favor" twice, "quarreling".
- **Not on the census:** the card's Told elsewhere connections, which have no census field (as for Alexandria); `tools/quote_renderings.json` unchanged, as for every tradition entry.
- **Rebuilds:** `atlas-sync`, `generate_tree_pages.mjs` (this entry's page and the map), `corpus_coverage.py` (unchanged). No notes page: it would fail the live-site check as the first five did (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07). No recording; the old one stays hidden under the new text.

CHECKS

## Mark's rulings for this brief

- Card and release: "yes, include Antioch and the flood"; the briefs go out as text: "release now as text" (Decision-Log, "Antioch and the Edessa flood go to card and release, and the five go out as text", 2026-12-07).
- Aurelian's year dropped, keeping only what the record holds: "take all three recommendations" (Decision-Log, "Antioch and the flood: three calls the card checks left", 2026-12-07); now in `voices[4]`.
