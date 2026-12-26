---
workstream: Library-Context
status: current
branch: claude/library-integration
replaces:
  - 7b076762
approved:
  - "Evidence is found wherever it survives; finding it, assessing it and letting a Representative use it are three separate steps (2026-12-26)"
  - "Later books and indirect testimony are kept, dated and attributed; an opponent's charge is never the tradition's own testimony"
  - "Modern scholarship serves research and source notes; it is never testimony and never reaches a Representative's voice"
  - "The Donatist shelving correction stands; every other shelving correction is paused"
  - "The production comparisons are done and are not repeated; Phase 2 of the connected Library is paused"
unfinished:
  - "Passage-finding is built and locked: a new proof with readers, with three new kinds of plant, comes first"
  - "It still cannot read Latin, or files whose shelf rows name no divisions (Open-Gaps 10)"
  - "Whether outside books crowd out a tradition's own passages is not measured (Open-Gaps 9)"
  - "Finding texts that disagree with a claim: about a third of serious cases still missed (Open-Gaps 1)"
waiting:
  - "Approval and allowance for the proof with readers"
  - "Whether passage-finding should read Latin, by joining the multilingual search"
  - "The first tradition pair and exchange rulings; Donatists and Catholics first"
  - "The 29 suspected shelf rows, the 144 voice_of proposals and the founding-question links"
  - "Whether the session-start check goes to main on its own; until then only sessions on this branch run it"
allowance: "About 540,000 left of the 1,000,000 approved on 2026-12-26 for this consolidation. It covers no proof run and no production run."
---
# Handoff — Library-Context — updated 2026-12-26

From session: https://claude.ai/code/session_01JMNsSAJfQpsUZT4EJtcJDw · Branch: `claude/library-integration`, no pull request. It grew from `claude/youthful-mayer-jg9b8z` (`494f24fa`), which grew from `claude/funny-gauss-mntbck`, https://github.com/mchadwick25-droid/CIC-Project/pull/2059 (draft). Nothing is merged, live or published. Those branches and `claude/exciting-feynman-egiyd3` are kept as they were.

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

| Second conflict check | Held-back test, 86 of 86 quotations found, 12 reports read by hand. `Conflict-Check.md`, "Second method" | this branch |
| Passage-finding searches every shelf row; assessment and permission are steps of their own | Tests written first; the 19 passages the Latin Pastoral run accepted still pass on dates and permission; one independent review. `Open-Gaps.md`, gap 3 | this branch |
| Session-start check for the current handoff | Tests, and run on the real branches. `tools/continuity.py` | this branch |

Tests on this branch, 2026-12-26: 72 pass (`python3 -m pytest cic/engine/passage_finding/tests`), 74 (`engine/m9/tests`, five minutes), 64 (`cd Sandbox && python3 -m pytest library-release/tests library-context`), 473 (`tools/tests`). `python3 -m engine.m9.cli check` is clean with every waiver count unchanged. The independent review found six blocking faults, all mended with a test for each; nobody has reviewed the mends.

Before this branch: 64 pass (`cd Sandbox && python3 -m pytest library-release/tests library-context`). 99 pass, in five minutes (`python3 -m pytest cic/engine/passage_finding/tests engine/m9/tests`). `python3 -m engine.m9.cli check` is clean. `python3 cic/engine/tests_corpus_map.py` passes. No failure is outstanding. No worker is running.

**Results that did not succeed, kept as found**

| Test | Result |
|---|---|
| Conflict check, first method | 12 of 34 serious disputes made plain |
| Conflict check, second method | 19 of 30 serious disputes reported; its cases were not new |
| Phase 1, sealed test | right passage 47 to 49 of 88; the mark was 12 points: missed |
| Phase 1, corrected test | 35 to 32 of 90: missed. The card step was removed |
| Library in world production | no threshold met; inside the noise. Extra tools pointed to 6 of 88 passages |
| Library in research | two extra finds, both by multilingual search; judges split |

## 2. Approved, proposed, unresolved

**Approved by Mark, 2026-12-25 and 26**
- Phase 2 of the connected Library is paused as designed. Conflict detection stays an unresolved engineering problem.
- The Donatist correction stands. All other shelving corrections are paused.
- The architectural direction on evidence: `Build/worlds/_cross-world/LIBRARY-DECISION-LOG.md`, 2026-12-26, last entry.
- The passage-finding change, with two refinements: later books must not hide earlier testimony, and indirect testimony is kept as attributed evidence. Built: `Open-Gaps.md`, gap 3.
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

1. Approval and an allowance for the proof with readers. Passage-finding stays locked without it.
2. Whether passage-finding should read Latin. Most of the Donatists' own documents are in Latin (gap 10).
3. The first tradition pair and exchange rulings. Donatists and Catholics are the natural first pair, with 95 waived findings.
4. The 29 shelf rows, starting with Pelagianism (14); the 144 `voice_of` proposals; the founding-question links, seven by id and thirteen by choice.
5. Whether the session-start check goes to `main` by itself. Until it does, only sessions that start from this branch run it.
6. Four pairs of answers for a blind reading, in the report "Donatist world comparison: results". Optional.

The six proposed changes from the closed corrections work wait in their own place: `2026-12-25_corrections-closed_library-next.md`, in this folder on `claude/live-corrections-2026-12-25`.

## 5. Next step, and what depends on what

1. In code, no readers: measure whether the wider net crowds out a tradition's own passages on the Latin Pastoral world (gap 9), and add the three missing plants to the proof: a charge, a paraphrase and an editor's note passed off as testimony.
2. With approval, run the proof with readers.
3. Correct the 29 rows, when Mark lifts the pause. A correction no longer hides anything from passage-finding.
4. Fill `voice_of` from the approved proposals; rule the first pair; watch the waived count fall. The waivers end on 2027-03-15.
5. Read the Donatist records in gap 8, the twelve that rest on Augustine alone first.
6. Run passage-finding on the Donatist world. It has never been run there, and half of the faults logged in the comparison were passages held and not used.

The founding-question links depend on nothing and can be done at any time.

## 6. Spend

Counted as input, cache writes and output; cache reads apart. Metered: none.

- **This consolidation, cap 1,000,000 (Mark, 2026-12-26):** about 460,000 used, about 205,000 of it the independent review.
- **Second conflict test, 2026-12-26:** about 4,900,000, by a session that did not know of the cap below.
- **Experiment cap, 4,800,000:** about 4,670,000 used overnight on 2026-12-25 and 26. Any increase needs Mark's authorization.
