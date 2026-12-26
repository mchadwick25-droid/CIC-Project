# Handoff — Library-Context — updated 2026-12-26

From session: https://claude.ai/code/session_01JMNsSCujbkD4aqd4jx8H1p · Workstream: Library-Context · Branch: `claude/youthful-mayer-jg9b8z`, no pull request. It builds on `claude/funny-gauss-mntbck`, https://github.com/mchadwick25-droid/CIC-Project/pull/2059 (draft). Nothing is merged, live or published.

Read first: this page, then `Build/Ministry/Features/Library-Context/Open-Gaps.md`. The folder's `README.md` lists the rest.

## 1. Done, and how it was checked

| What was done | How it was checked | Commit |
|---|---|---|
| 1,992 context records, 518 audited; 882 section maps; multilingual search | Earlier session. `Report.md`, `Audit/ledger.json`, `search/Report.md` | pull request 2059 |
| Conflict check, and why it misses | Held-back tests. `Conflict-Check.md`, `Conflict-Diagnosis.md` | `41efe206` |
| Library release: one relational file built from what is held, with links | Permanent ids unchanged; loads in PostgreSQL 16. `Phase-1/` | `59157e1b`, `7fb8a1f7` |
| Production comparison, Donatist world | Blind judges, planted errors 20 of 20. `Production-Comparison/Results-World.md` | `d8a98105` |
| Research comparison, Carthage 411 | Blind judges, planted errors 11 of 12. `Results-Research-411.md` | `cb8c0e2f` |
| Lookup by founding question and sub-question | Every held link returned, none added. `Subject-Lookup/README.md` | `43f5c1e0` |
| Seventeen works by Augustine shelved as an outside view on the Donatist shelf | 427 of 427 links kept; engine access check clean before and after. `Subject-Lookup/Shelving.md` | `f9a7d4c5` |

Tests, 2026-12-26: 64 pass (`cd Sandbox && python3 -m pytest library-release/tests library-context`). 99 pass, in five minutes (`python3 -m pytest cic/engine/passage_finding/tests engine/m9/tests`). `python3 -m engine.m9.cli check` is clean. `python3 cic/engine/tests_corpus_map.py` passes. No failure is outstanding. No worker is running.

**Results that did not succeed, kept as found**

| Test | Result |
|---|---|
| Conflict check, first method | 12 of 34 serious disputes made plain |
| Phase 1, sealed test | right passage 47 to 49 of 88; the mark was 12 points: missed |
| Phase 1, corrected test | 35 to 32 of 90: missed. The card step was removed |
| Library in world production | no threshold met; inside the noise. Extra tools pointed to 6 of 88 passages |
| Library in research | two extra finds, both by multilingual search; judges split |

## 2. Approved, proposed, unresolved

**Approved by Mark, 2026-12-25 and 26**
- Phase 2 of the connected Library is paused as designed. Conflict detection stays an unresolved engineering problem.
- The Donatist correction stands. All other shelving corrections are paused.
- The architectural direction on evidence: `Build/worlds/_cross-world/LIBRARY-DECISION-LOG.md`, 2026-12-26, last entry.
- The passage-finding change, with two refinements: later books must not hide earlier testimony, and indirect testimony is kept as attributed evidence. Design and tests: `Open-Gaps.md`, gap 3. Approved to build in the next development window, not in the remaining allowance.
- Modern scholarship may be used for research, discovery, historical verification, identifying disagreements, evaluating confidence and locating primary evidence. It may inform scholarly apparatus and source notes, with attribution and licensing. It is never primary historical testimony and never brings later knowledge into a Representative's voice.

**Proposed, not approved**
- 144 `voice_of` values: `Subject-Lookup/voice_of-proposals.csv`.
- Links for the 20 founding questions: `Subject-Lookup/Shelving.md`.
- Not writing the two Carthage stories: the research gave no sign they would show more.

**Unresolved**
- 29 suspected shelving errors: `Subject-Lookup/suspected-shelving.csv`. One session's reading.
- Finding texts that disagree with a claim: gap 1. Thin links inside a world: gap 7.
- Whether built records, briefs or stories lean on an opponent's charge: gap 8. Not examined.
- 1,474 context records have no independent audit. About 1 in 5 should be expected to hold a serious error.

## 3. Re-check before you trust it

- The 29 and the 73 Donatist records in gap 8 — open the row and the passage. Counts come from code; the judgement does not.
- Any context record you write from — open its lines. A speaker is named as the record names them.
- The lookup's "author" and "quoted or retold" readings — rules on a phrase; about 5 in 100 doubtful.
- Not saved outside the container: the built release (`build.py`, 15 seconds), the multilingual index of the Donatist texts (`Sandbox/library-search`, about two and a half hours of machine time), the lead finder's index (`cic/engine/corpus_index.py --build`, about ten minutes), and the workers' transcripts.

## 4. Waiting on Mark

1. An allowance for the next development window. The passage-finding change needs no model run; its proof with readers needs its own approval.
2. The first tradition pair and exchange rulings. Donatists and Catholics are the natural first pair, with 95 waived findings.
3. The 29 shelf rows, starting with Pelagianism (14).
4. The founding-question links: seven by id, thirteen by choice.
5. Four pairs of answers for a blind reading, in the report "Donatist world comparison: results". Optional.

## 5. Next step, and what depends on what

1. Build gap 3 in code, on the isolated branch: `net.py`, `gate.py`, the reader's brief, and the code tests in its table. Write the tests first. No model run.
2. With approval, run the small proof with readers (last line of the table).
3. Correct the 29 rows. After step 1 nothing is hidden by a correction. Before it, each correction takes opponents' quotations out of passage-finding.
4. Fill `voice_of` from the approved proposals; rule the first pair; watch the waived count fall. The waivers end on 2027-03-15.
5. Read the Donatist records in gap 8, the twelve that rest on Augustine alone first.
6. Run passage-finding on the Donatist world.

The founding-question links depend on nothing and can be done at any time.

## 6. Spend

Experiment cap 4,800,000 allowance tokens (input, cache writes and output; cache reads apart). Used: world comparison 1,786,304; Carthage research 2,468,391, of which 344,559 is a first run set aside; lookup, shelving and this handoff about 420,000. Total about 4,670,000. Left: about 130,000. Metered: none. Any increase needs Mark's authorization.
