# Handoff — live corrections closed, Library next — 2026-12-25

From session: https://claude.ai/code/session_01JMNsSBXbZNJEoyywBJsnVg · Workstream: agent comparison, overnight review, live corrections · Branch: `claude/live-corrections-2026-12-25`, no pull request

Mark closed this work on 2026-12-25: hundreds of single fixes are not the way forward, the engine and agents are not working well enough yet, and the Library is the next focus.

## 1. Done, and how it was checked

| What was done | How it was checked |
|---|---|
| Overnight review of world records, Library coverage, retrieval and Church Family Tree texts | Findings and independent reviews on the `claude/overnight-*` branches; start with the `SUMMARY.md` in each |
| Correction 1, Constantine, in seven places | Commit `5bb433ae`; world gates gave the same count before and after |
| Corrections 2 to 4, Migault, Afonso and Sabas, approved as candidates | Claim-to-source tables in `Build/Ministry/Features/Church-Family-Tree/Live-Corrections_2026-12-25/` |
| Correction 5, Victor of Tunnuna, drafted, not approved | The same folder |

## 2. Not done

- **Nothing has reached `main` or the live site.** Every fault on the list of 38 is still live, the first four included. The list is `Live-Corrections.md` on `claude/overnight-2026-12-25`.
- The blind readings for Experiments 1 and 3 were never made. The sealed review and keys are in `Build/Ministry/Operations/Audits/2026-12-25_blind-review-holds/`. Read the versions before opening them.

## 3. Re-check before you trust it

- **Where the faults come from.** Of 511 documented stories in the live census, 463 are marked "from reference summaries; primary text not yet read". Count: the `verification` field in `cic-website/data/world-census.json`. That these were written before their sources were read is on record; that it causes the faults is an interpretation.
- **The overnight corrections had faults too.** All of the first four changed when the sources were read again. The Sabas draft rested on a Latin retelling that alters the facts, and the Migault draft on an English version with words that are not in the French. Treat the overnight drafts as leads.
- **A text in the Library may not be the author's own.** Both of those files say so in their headers or prefaces.

## 4. Waiting on Mark

- Whether the known false stories stay live, come down, or wait for the engine. Not yet asked.

## 5. Next step

Read `Build/Ministry/Operations/Audits/2026-12-25_engine-lessons.md` first: what this work showed about the engine, and six proposed changes for Mark to decide.

Open `W2/SUMMARY.md` on `claude/overnight-w2` (`Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W2/`). It reports that most of the gap in the twelve built worlds is indexing, not missing books: 218 rows had held text nobody had read, and passages were found for 160. Its ranked list of 26 sources to acquire is `acquisition-priorities.md`. Take the Library's next assignment from Mark.

## 6. Spend

Metered: none. The allowance share was not measured.
