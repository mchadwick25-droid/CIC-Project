# desert: readability pass (regate), review round 2

- World: desert
- Round: 2 (targeted recheck of the round 1 findings only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the two blocking findings in `desert_readability_R1_review.md`, checked against the records as they now stand and the "Round 1 revisions" list under "Readability pass (regate)" in `sweep/desert.md`.
- Verdict: **PASS** (one note for the coordinator, outside the round 1 findings)

## Checks run

1. `python -m engine.m10.cli regate desert --base origin/main` prints `regate desert: PASS`. Its notes are fields unchanged from the base.
2. `scan.py desert` prints total 0.
3. Each revised field was graded with `gates.grade_text` and compared with the figure the round 1 review predicted.

## Findings rechecked

| R1 finding | field | text now | grade now (R1 predicted) | result |
|---|---|---|---|---|
| 1 | `desert.contested.antony-literacy` claim | The reviewer's five sentences, word for word: "Antony was mostly the plain country man Athanasius shows in the Vita, a man who never learned his letters. ... It did not come from school." | FK 7.1, FRE 62.9 (7.1, 62.9) | Closed. The literacy point the dispute turns on is back ("never learned his letters", with Athanasius's own words quoted), and "country man" carries "rustic". The quoted words "could not endure to learn letters" are the same as at HEAD. |
| 2 | `desert.gravity.authority-tension` description | Third paragraph: "This tension is why the federation needed a written Rule. The hermits and the cell settlements already had the elder model. The tension is never settled in this world's span. Like koinonia, it grows out of one problem: how to copy Antony's path on a larger scale." | FK 7.5, FRE 61.2 (7.5, 61.2) | Closed. The subject is named twice, so neither "That" nor "It" can now point at the elder model. Paragraphs one and two are as round 1 judged them. |

## Note for the coordinator (not a round 2 finding)

The rewritten text of six desert fields is stored in a multi-line double-quoted YAML scalar with blank lines between paragraphs: `desert.force.authority-tension-ongoing`, `desert.gravity.authority-tension`, `desert.gravity.economic-embeddedness`, `desert.gravity.evagrian-systematization`, `desert.gravity.koinonia` and `desert.gravity.manual-labor` (all `description`). YAML folds a blank line inside a double-quoted scalar to a single newline. At HEAD these fields held `\n\n` between paragraphs; they now parse with `\n`, so the paragraph breaks are gone from the loaded value. The words are unchanged and the field is not misleading, so this does not block. It is an encoding fault, not a readability one, and the fix is mechanical: write the paragraph breaks as `\n\n` (or use a `|-` block scalar) so the parsed text keeps them. It came from the readability pass, not from the round 1 revisions, and round 1 did not raise it.

## Reading

Both revised fields read clearly. No new term, date or later knowledge has come in.
