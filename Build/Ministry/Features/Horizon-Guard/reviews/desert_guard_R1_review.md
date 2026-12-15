# desert: guard-text cleanup (C+), review round 1

- World: desert
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/desert/` (22 `use_note.not_for` lines across 22 records, 20 new `retrieval.prefer_instead` entries) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/desert.md`.
- Verdict: **PASS**, with one mechanical correction to apply before commit (finding 1). It changes no guard's meaning, so it needs a mechanical check only, not another review round.

## Checks run

1. **Mechanical check.** `guard_check.py HEAD desert`: 22 changed guard lines, 0 listed. I read all 22 changed lines against the lines they replaced.
2. **Nothing else changed.** Each of the 22 files was compared key by key against HEAD. Only `use_note.not_for` and `retrieval.prefer_instead` changed. The body is unchanged. Every `not_for` list has the same length as before. Every file parses.
3. **Redirect targets.** All 20 new `prefer_instead` entries name a desert record that exists and is voiced. None uses a guard phrase. One target, desert.limit.communal-wrong-unrepaired, has status `draft`. It still compiles into the package; that is the existing status-ready finding already in the baseline, not something this cleanup added.
4. **Scans and gates.** `scan.py desert` prints `desert 0`. `gates_world.py desert` gives reciprocity 1, readability 105, status-ready 1, use-note-present 1, cells-required 4, which is below the baseline. I also ran the same gates on the HEAD records with the current engine. The cleanup adds no new finding.

## Lines read closely

- The section marks (SS8-9, SS49, SS68, SS69, SS84, "ch. XI") are gone. Each line still names the passage or scene by its content, so the limit is the same. In desert.story.antony-withdrawal, "it gives one only for the last" points back to the Vita. **Accepted.**
- desert.dw.only-true-religion ("which stays open") and desert.story.moses-leaking-jug ("which no account we hold supplies") keep the same limit. Each still says what the limit record says. **Accepted.**
- desert.quote.ethiopic-rule-eat-and-drink keeps its limit ("as if the two were one text") with the pointer moved. **Accepted.**

## Findings

### 1. Trailing spaces left inside three quoted guard lines (mechanical)

The pointer was cut but the space before it was kept. The space sits inside the YAML double quotes, so it goes into the compiled guard text.

- desert.dw.god, `not_for[2]`:
  replace `"the desert's only answer, beside the Macarian current "` with `"the desert's only answer, beside the Macarian current"`
- desert.story.angel-hands-the-tablet, `not_for[2]`:
  replace `"Merging it with Palladius's brass-tablet account "` with `"Merging it with Palladius's brass-tablet account"`
- desert.story.pachomius-founding, `not_for[3]`:
  replace `"Merging it with the iron-tablet account "` with `"Merging it with the iron-tablet account"`

## Notes (not findings)

- The log says "24 `not_for` lines rewritten across 22 records". The diff has 22 lines, one in each of 22 records. Please correct the count in the log.
