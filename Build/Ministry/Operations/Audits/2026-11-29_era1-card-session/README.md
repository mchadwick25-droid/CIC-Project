# Era 1 card session: eight cards into the new layout (2026-11-29)

Started by the project manager on Mark's word (2026-11-29): on the era 1 finish plan, "a"; after batch 14 merged, "card session first". Plan A, step 2: "The seven people cards and the Roman church card go into the new layout, timeline included. A Sonnet hand writes each card and an Opus hand checks every timeline line against its source (Stage Two Kit, section 2). The briefs are settled and stay untouched. One pull request."

Branch: `claude/cft-era1-cards-layout` (local, nothing committed or pushed yet). Repo: `mchadwick25-droid/cic-project`.

## State

Every card is written (Sonnet), checked line by line (Opus), and the check's exact changes applied word for word (Sonnet). Nothing is in the census yet: the cards sit in this folder as `<slug>/<slug>.card.json` with `Card_Edits.md`, `Timeline_Check.md` and the starting card `Card.existing.json`.

| Card | Lines checked / held / not held | Headlines checked / held | Card findings | Changes applied |
|---|---|---|---|---|
| Irenaeus of Lyon | 56 / 53 / 3 | 8 / 7 | 2 | 8 of 8 |
| Hermas | 57 / 52 / 5 | 9 / 9 | 2 | 8 of 8 |
| Pliny the Younger | 31 / 24 / 7 | 9 / 8 | 3 | 10 of 10 |
| Marcion of Pontus | 47 / 44 / 3 | 7 / 7 | 5 | numbered 1-8 applied; one `uncertain` line change not applied (card already had the corrected wording) |
| Polycrates of Ephesus | 45 / 39 / 6 | 11 / 10 | 3 | 10 of 10 |
| Dionysius of Alexandria | 56 / 47 / 9 | 14 / 13 | 3 | 6 of 6 |
| Novatian | 54 / 45 / 9 | 9 / 9 | 5 | 14 of 14 |
| Roman church, third century | 77 / 72 / 5 | 8 / 5 | 3 | 9 applied; "That is the answer the Western church kept." held for Mark (unchanged live text); entry `dates` change belongs to the release step |

## Open for Mark (not touched: the briefs are settled)

- The settled Pliny brief credits McGiffert's reading, and the settled Dionysius brief says "about 263", a year only McGiffert's reckoning gives. The cards now leave both out. The briefs were not edited.
- Roman church legacy: "That is the answer the Western church kept." No held line supports it. Live text, so it goes to Mark by named change order (Open-Gaps entry at the next free number, 468, at release).
- Dates on entries: Roman church "c. 200-268" ends on an editor's year; Irenaeus entry `dates` carries a 190 no held source gives. Both are listed under Entry fields in each `Card_Edits.md`.

## Still to do

1. Mark's page (Artifact): the eight cards, each beside its brief's heart, with the timeline-check counts above. Mark releases on his word.
2. Release (`roles/release.md`), only after his word: census merge, `secondReading` from the final check, `quote_renderings.json`, rebuild, local checks (the full `validate-census.mjs` run was killed for memory on an earlier hand's try; run it with a larger heap), Open-Gaps entries from 468, ledger, `Release.md`.
3. Final check (role `final-check.md`) per card with the second-reading requests, as the kit's step 6 requires.
4. One draft pull request into `main`, pushed once after the local checks pass, then ready, merge on green CI, check the deploy.
5. Report the session's cost and each hand's cost from the session record.

Church in Conversation and its `live` branch are not touched.
