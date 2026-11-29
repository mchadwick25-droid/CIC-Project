# Release: Modalist Monarchianism

Mark: "release these four" (chat, 2026-11-29).

## What changed

- **Census** (`movements` entry `modalist-monarchianism`, a tradition with no `card`): `longDescription` (the brief, final newline removed, 452 words); the card file's keys `shortDescription`, `briefSources`, `quotationOriginals` (4), `briefReferences`, `timeline` and `uncertain`, `sources` and `modernWorks` added, and `legacy` replaced in place. Entry fields as `Card_Edits.md` section 4 worded them and the final check passed: `why`, `relationsSummary`, `teaser`, `dates`. `secondReading`: -01 minor, -02 same, -03 minor (the watchword stays "checked at card"). No other field moved. The story is a tradition, so no link was added.
- **Final check, applied:** all six card changes were already in the card file (verified: `timeline[4].lines[0].note`, `timeline[2].lines[3].note`, `uncertain[8]`, `[9]`, `[10]`, `[12]`). The brief needed no change (3 of 3 changed sentences held). The optional notes (Tertullian "most" twice, already split by Revision 1; the Athanasius `briefSources` entry) were not taken.
- **Quotes against the card:** each of the four `modern` spans equals its sentence in the brief word for word, after the length trim, the review fix and the Zephyrinus naming order. No mismatch.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed for this story: `cft-website/index.html` and `cft-website/tree/modalist-monarchianism.html` (the page loses its old audio brief, which read the replaced text). `corpus-coverage.json` did not change. The tree rebuild also rewrote 28 other tree pages, adding audio players for narration that arrived with main; unrelated, put back.
- **Ledger:** the story is not listed in `Earlier-Approved.yaml`, so nothing to remove; `python tools/list_story_status.py --write` run, no file changed.
- The card file in this folder now carries the three `secondReading` values too.

## Judgment calls

- **`tools/quote_renderings.json`: no listings.** The file has none for this story, and a tradition has no `card` or `council` for the validator to match a listing to. The spans are recorded in `quotationOriginals` with their `secondReading`, as the Danubian release did.
- **Length.** The brief is 452 words by the scorer, two over the approved 450, after Mark's naming order ("name them", adding Zephyrinus) on top of the trim (`Cuts.md`). Grade 7.1, pass. For Mark.

## For Mark (not applied)

1. **`modernCountries`:** Libya is missing (country "Libya", countryId "Q1016", place "Libya", placeId "Q1016"). The two-place `placeLabel` rule ("Smyrna · Rome and beyond", Turkey and Italy) does not allow a third place, so it needs a ruling on the label.
2. **`documentedStories[0]`** ("What Evil Am I Doing in Glorifying Christ?"): not edited. The brief now tells the two hearings as its one scene. Retire it to `Archive/` (the Heine `modernWorks` item goes with it) or keep it with the changes `Card_Edits.md` section 4 lists.
3. **`voices`** (five lines), **`sourcing`**, **`floorNote`**, **`livingEvidence.basis`:** flagged in `Card_Edits.md` section 4; the final check did not pass any wording for them, so none was applied.
4. **Not found / optional:** "a teacher at Rome" for Hippolytus has support (HIP 1127-1131, 13300-13308) per the final check. `briefSources` has no Athanasius entry (optional note 3).
5. Census links proposed "after the hearts" in the batch README (Modalist and Montanism, and the others) are not applied. Alexandria argued against Modalist is not applied either; the final check did not pass it.

## Mark's rulings for this story

- "release these four" (2026-11-29): this story only.
- "start batch 15's slate" and "a to all" (2026-11-29): this story only (one scene, the two hearings at Smyrna; sibling jobs: Hippolytus credited once as the only witness, the Roman church keeps Callistus, Tertullian keeps his answer, Dionysius's Libyan side in one beat).
- "Cut the lengths to approved word counts" (2026-11-29): this story only (`Cuts.md`).
- "i dont care about the cap, if you are being efficiant and careful, sometimes it takes more. the cap is crap." (2026-11-29): the batch's cost cap; this story only.
- Naming order "name them" (Zephyrinus), logged in `Cuts.md` and `Card_Edits.md` "After the length trim": this story only.
- "we are only upgrading things that are d and below this pass" (2026-11-28): scope of the batch.

## The reviews' counts

- Outline check: FIX, 5 blocking findings (`Outline_Check.md`), applied (`Fixes.md`).
- Brief review 1 (pre-trim; its file stays on the batch branch): READY WITH FIXES, 21 sentences HELD, 1 NOT HELD (bar 2, the Augustine sentence), applied (`Revision.md`).
- Brief review 2, after the trim to 450: READY WITH FIXES, 1 blocking (bar 15), applied (`Cuts.md`); 22 sentences HELD, 0 NOT HELD.
- Final check: Brief PASS; quotes 4, SAME 2, MINOR 2, MEANING 0; changed sentences HELD 3, NOT HELD 0; card FIX, 6 blocking changes, all applied; `Final_Check_Findings.json` has no findings.

## Cost

See the batch README (`Build/Ministry/Operations/Audits/2026-11-29_stories/README.md`). No per-story or per-hand figure is given here.

## Checks

See the pull request body; each output line is recorded there.

## Not done

- No grade or blind comparison here. No audio recording; the tree page's old audio brief is gone and the narration is to be recorded again. Promotion to `live` is Mark's.
