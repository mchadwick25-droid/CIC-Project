# Handoff — Library context records, section maps and search — 2026-12-25

From session: https://claude.ai/code/session_01JMNsSDXVv9HJYwiAYbPGiN · Workstream: Library-Context · Branch / PR: `claude/funny-gauss-mntbck`, https://github.com/mchadwick25-droid/CIC-Project/pull/2059 (draft)

Read first: `Build/Ministry/Features/Library-Context/Report.md`, then `README.md` and `Brief.md` in the same folder. This page does not repeat them.

## 1. Done, and how it was checked

| What was done | How it was checked |
|---|---|
| 1,992 context records, all candidates | `python Sandbox/library-context/sheets.py check` passes on all; `Manifest.json` gives each record's review state; `Audit/ledger.json` holds every check, second reading and audit |
| 518 of them independently audited, errors mended | `Audit/ledger.json`, `audit` entries |
| 882 section maps | 72 files read by fresh readers: `navigation/independent_check.json` |
| Multilingual search | Blind-graded: `search/Report.md` and the files beside it |
| Export for other platforms | `python Sandbox/library-context/export.py --coverage` |
| Tests | 18, 34 and 35 pass in the three Sandbox folders, run in the session. The pull request's own checks do not run them: they skip Sandbox code |

## 2. Not done

- 1,474 records have no independent audit. 289 of them are in texts the built worlds use. About 1 in 5 should be expected to hold a serious error, more in era 7.
- About 1,180 of the traditions' own works have no record, mostly eras 7 to 10. Bulk production is stopped by Mark's order below.
- Up to three parts of two books were skipped by a name collision: Malech's history and the Morebath accounts.
- Whether the records improve a story or an answer has not been tested.
- Place, genre, source type and most works' own dates are still sentences, not values.

## 3. Re-check before you trust it

- Any record you will write from — open its anchors in the text, or audit it with `audit.workflow.js`.
- The end of any section map — about 1 in 10 is wrong.
- The Latin and Greek search figures — few passages had vectors, and the question pairs were read only at their openings.
- The final checks on the pull request — two were still running when this was written.

## 4. Waiting on Mark

- Whether, and how, any of this becomes canonical. The bulk work was an isolated exception to the ruling of 2026-11-16 on finding guides and does not change it.
- Which story and which world to use for step 2.

Ruled, not waiting: today's search stays. The question C14-15 and its group C14.S9 are for testing the safety process and are never searched or linked; `sheets.py` refuses the link. The move of the source texts to S3 is to be weighed after this run; code and records stay on GitHub.

## 5. Next step

Mark's order, 2026-12-25: (1) improve automated detection of conflicting historical evidence; (2) show whether the Library improves an actual story and a conversation world; (3) measure quality, production time and cost; (4) resume larger-scale production only once those results justify it.

Start with (1). Take from `Audit/ledger.json` the audit errors whose kind speaks of a dispute: 59 serious, 273 minor. Each has the fault, the proving lines and the fix. Split them by a fixed seed before designing anything, and hold part back. The records themselves are already mended, so take the faulty wording from the ledger's `what`, or from the record's earlier version in git. Build a step that, for one claim, searches the other held texts for a differing view, and measure catches and false alarms on the held-back part. Add claims that audits found sound as the control.

Not kept outside the session's container: evidence packs (`packs.py` makes them again), the search index, vectors and models (`Sandbox/library-search`, commands in `search/Report.md`), and the agents' transcripts (`batches.py added` needs those of its own run).

Lessons that cost something: do not start two lanes on overlapping ranges of one list. Tell auditors which faults to look for; the untold ones reported 0.3% where the told ones found 1.0 to 1.6%. A point a checker adds needs its own second reader.

## 6. Spend

Allowance share used: Mark read 87% at about 19:05 UTC; about 50 million tokens followed. Record lanes used about 635 million tokens in all, as far as reported. Metered: none.
