# Workstream 4 extension: check documented stories against their primary texts

W4 found that 463 of 511 documented stories carry "primary text not yet read", and that where the Library now holds the text, several stories invent details or reverse facts. This extension checks the rest.

- **W4b:** eras 1 to 5
- **W4c:** eras 6 to 10

## Task

1. From `W4/status.csv`, `W4/inventory.csv` and `cic-website/data/world-census.json`, list every documented story in your eras that was not source-verified by W4. A story W4 only read, or checked in part, counts as not verified.
2. Match each to the primary text it names. Mark `held` (file and work confirmed by opening it), `not_held` or `uncertain`. Save `primary-text-match.csv`. This list is a result in itself.
3. For each `held` story, read the episode in the primary text in context and check every factual sentence: who, what, why, where, when, how it ended, and every quotation or attributed thought. Take sensitive subjects and personal accusations first, then spread across the eras.
4. Record findings and examined-correct items in the shared format, with exact replacement wording. A missing vivid detail is not a fault. An invented one is.
5. Where the text exists only in a translation or a later retelling, say what that limits.

Work only in your own folder, `W4b/` or `W4c/`. Do not repeat W4's findings or edit its files. No new full drafts: replacement sentences only. Hold the Easter controversy story as a blind review.

Outputs: `primary-text-match.csv`, `findings.jsonl`, `examined-correct.jsonl`, `corrections/Corrections.md`, `progress.json`, `SUMMARY.md` on one page, with counts by era for held, verified, correct and faulty, so that a fault rate can be stated honestly.
