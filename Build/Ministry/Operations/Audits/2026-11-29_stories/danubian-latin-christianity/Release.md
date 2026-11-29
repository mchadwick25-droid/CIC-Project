# Release: Danubian Latin Christianity

Mark: "release these four" (chat, 2026-11-29).

## What changed

- **Census** (`movements` entry `danubian-latin-christianity`, a tradition with no `card`): `longDescription` (the brief, final newline removed, 684 words); the card file's keys `shortDescription`, `briefSources`, `timeline`, `legacy` and `uncertain` in place or added, and the new `quotationOriginals` (3), `briefReferences` (23), `sources` and `modernWorks`. Entry fields as `Card_Edits.md` section 4 worded them and the final check passed: `why`, `relationsSummary`, `teaser`, `floorNote`, `sourcing`, `voices` (all four), `dates`. `secondReading`: -01 same, -02 minor, -03 same. No other field moved. The story is a tradition, not a person or council, so no link was added.
- **Final check, applied:** FIX 1 (Sulpicius, Sacred History, in `briefSources`) is in the card file. FIX 2 (McLynn note, "An account of how the council was arranged.") is already worded so in `Card_Edits.md` section 4; it belongs to the documented story, which was not edited, so it is not in the census. The brief needed no change (Brief: PASS, 13 of 13 changed sentences held).
- **Quotes against the card:** each of the three `modern` spans equals its sentence in the brief, word for word. No mismatch.
- **Rebuild:** `atlas-sync`, `generate_tree_pages.mjs`, `corpus_coverage.py`. Changed for this story: `cft-website/index.html` and `cft-website/tree/danubian-latin-christianity.html` (the page loses its old audio brief, which read the replaced text). `corpus-coverage.json` did not change. The tree rebuild also rewrote 28 other tree pages, adding audio players for narration that arrived with main; unrelated, put back.
- **Ledger:** the story is not listed in `Earlier-Approved.yaml`, so nothing to remove; `python tools/list_story_status.py --write` run, no file changed.

## Judgment calls

- **`tools/quote_renderings.json`: no listings.** `validate-census.mjs` reads that file only for entries with a `card` or `council`; a tradition has neither, and a listing with nothing to match would itself fail ("no longer stands"). The three spans are recorded in `quotationOriginals` with their `secondReading` (the Anatolian release did the same).
- **Length.** The brief is 684 words by the scorer, nine over the approved 675, after Mark's two naming orders ("Victorinus", "Anemius") on top of the trim (`Cuts.md`). Grade 10.0, pass. For Mark.
- **Open-Gaps:** no entry written here. Four stories release at once on separate branches and each would take the next number; the items below are for Mark to rule on first.

## For Mark (not applied)

1. **Palladius documented story** (`documentedStories[0]`): not edited. The brief now tells Aquileia once, and the story still tells it with "last Homoian bishops", "thirty-two bishops ... stenographers", "hours", "trap" and "architect", and its judgment close. Keep it (with the changes `Card_Edits.md` section 4 lists, including the McLynn `modernWorks` move and its note) or retire it.
2. **`livingEvidence.basis`** ("follows one commentator, Victorinus of Pettau") no longer describes the entry; **`region`** ("Noricum, Dalmatia, Moesia"): no held line names Noricum or Dalmatia; **`people`** years (Victorinus 300, Valens and Ursacius 347 are modern dates). Flagged in `Card_Edits.md`, no edit proposed.
3. **Final check's optional notes, not taken:** (1) brief "as proof of how the Latins ..." to "as some idea of how the Latins ..." (the card already says "some idea"; the brief and card now differ); (3) persecution timeline headline "A bishop, a presbyter ..." to "Two bishops, a presbyter ..." (Irenaeus and Quirinus). Note 2 needs nothing.
4. The relation "Latin pastoral Christianity at Carthage, with the same language but not the same region" in `relationsSummary` has no held line (left, as the tree's placement).
5. Open-Gaps 188 ("last Homoian bishops" framing) stays open until item 1 is ruled. Census links proposed "after the hearts" in the batch README (Aquileia 381 edges, the "gave rise to" sentence, Niceta) are not applied.

## Mark's rulings for this story

- "release these four" (2026-11-29): this story only.
- "i am not an expert and cant answer these knowbledly, follow the sources" (2026-11-26, Decision-Log "Danubian Latin: the two open questions settled by the sources"; Open-Gaps 437, 439): this story only. Lives in the brief (both sides, neither carried forward; Niceta told at the end), the card and `floorNote`.
- "start batch 15's slate" and "a to all" (2026-11-29): this story only (slate, sibling jobs: both sides, neither carried forward; Ulfila stays his; Aquileia 381 told once).
- "Cut the lengths to approved word counts" (2026-11-29): this story only (`Cuts.md`).
- "i dont care about the cap, if you are being efficiant and careful, sometimes it takes more. the cap is crap." (2026-11-29): the batch's cost cap; this story only.
- Naming orders, "name Victorinus" and "name them" (Anemius), logged in `Cuts.md` and `Card_Edits.md` "After the length trim": this story only.
- "we are only upgrading things that are d and below this pass" (2026-11-28): scope of the batch.

## The reviews' counts

- Outline check: FIX, 7 blocking findings (`Outline_Check.md`), applied (`Fixes.md`).
- Brief review 1 (777 words): READY WITH FIXES, blocking findings B1 to B8 applied word for word (`Review.md` history in `review2_pre-trim/`, `Revision.md`).
- Brief review 2, after the trim to 675: READY WITH FIXES, 2 blocking (bars 15 and 20), applied (`Cuts.md`); 33 sentences, HELD 33, NOT HELD 0.
- Final check: Brief PASS; quotes 3, SAME 2, MINOR 1, MEANING 0; changed sentences HELD 13, NOT HELD 0; card FIX, 2 blocking changes, both applied or carried; `Final_Check_Findings.json` has no findings.

## Cost

See the batch README (`Build/Ministry/Operations/Audits/2026-11-29_stories/README.md`). No per-story or per-hand figure is given here.

## Checks

See the pull request body; each output line is recorded there.

## Not done

- No grade or blind comparison here. No audio recording; the tree page's old audio brief is gone and the narration is to be recorded again. Promotion to `live` is Mark's.
