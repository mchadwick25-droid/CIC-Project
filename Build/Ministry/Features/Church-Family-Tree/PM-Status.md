# Church Family Tree: project manager status, 2026-12-04

Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Now

- **The eras 7 to 9 completeness sweep is ruled** (Mark, 2026-12-04, "all recommended"; Decision-Log, "The eras 7 to 9 sweep ruled"). 123 candidates; outcomes in `Build/Ministry/Operations/Audits/2026-12-04_eras7-9-sweep/Outcomes.json`. Carried out as chunks E79-1 to E79-6 in `Build-Plan.md`; none started. Open items: Open-Gaps 495. The records are on branch `claude/compassionate-gauss-ew1ora`, not yet on `main`.
- **The Brief Kit's focus is changed, traditions first** (Decision-Log, "Brief kit change order: the focus, traditions first", 2026-12-04). Its other parts are kept as they are. The changes are in `Brief-Kit/Kit.md` (Part 1, Part 2, bar lines 28 to 31) and `Brief-Kit/kinds/tradition.md`.
- **One brief engine is designed and converged** (Mark, 2026-12-04: "Converged, auto mode"; Decision-Log, "One brief engine, designed whole: converged"). Its pages are in `Engine/`. No brief has run on it.
- **Next: the engine's first trial,** in three steps. First the judged set: about a dozen briefs Mark has judged, with his verdicts, on one page for him to correct; the checks are then run on it. Then the Scattered Households and one thin-record tradition, each by an Opus author and a Fable author, heard blind. Then the count of usage that sets cost and pace.
- The carry-over table is signed and the judged set is corrected. **Trial step one ran and did not pass** (2026-12-05): the checks did not reach Mark's verdicts. The seats' rows are now notes (Decision-Log, "Brief engine change order: the seats' rows are notes and do not block"). Mark judged five of the six live briefs good and Nicaea in need of work (2026-12-05); Opus seats pass the five and block Nicaea (Decision-Log, "Brief engine trial step one: the measure is the six live briefs, and the seats sit on Opus"). **Next:** trial step two. Open items: Open-Gaps, "One brief engine: what is open at convergence", 2026-12-04, item (t).
- No new batch starts on the Brief Kit, the Stage Two Kit, Kit 3 or `Brief-Engine/`. They stand untouched until the trial passes. The Brief Kit still governs any fix to a live text until then.
- The hearts for a person, council, story, era and river in the Brief Kit are not changed; the engine's `Focus.md` gives each kind its row. Open-Gaps 493.

## Earlier status, 2026-12-03 (the engine's first run)

- **The brief engine's first run failed** (Mark, 2026-12-03: "stop, this attempt is a fail"; "the failure what all three rigor, craft and accessability"). See the Decision-Log entry "The brief engine's first run is a fail" and `Build/Ministry/Operations/Audits/2026-12-03_brief-engine-first-run/Lessons_Learned.md`.
- `Brief-Engine/` is in the repo and nothing uses it. Do not run a brief on it.
- Mark: "we will start over again. kit 1 and 2 did better, i want to know why". That question is open.
- The Brief Kit, the Stage Two Kit and Kit 3 are untouched and are not retired. The Brief Kit still governs any fix to a live text. Every live brief and recording stays up.
- Open items: Open-Gaps 491 and 492.

## Earlier status, 2026-12-03 (the engine at its start)

- **The brief engine is in the repo** at `Brief-Engine/` (Decision-Log, "The brief engine: one design from the ground up", 2026-12-03). It answers the open question of 2026-12-01, what "start over" means. Start with `Brief-Engine/README.md`.
- **Next:** the Scattered Households model. The existing research is sorted by home (community, person, episode) to `Brief-Engine/templates/Research.md`; a Fable author writes the one-page plan; the plan is Mark's first stop.
- The Brief Kit, the Stage Two Kit and Kit 3 are untouched and are not retired. The Brief Kit still governs any fix to a live text. Every live brief and recording stays up until replaced.
- Open items: Open-Gaps 491.

## Earlier status, 2026-12-01 (hand-over 12)


For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Now

- **Kit 3 is cancelled** (Mark, 2026-12-01: "we need to can the whole kit 3 and start over"). See the Decision-Log entry "Kit 3 is cancelled". The Kit 3 threads are archived. Nothing is running. What "start over" means is not yet decided.
- Everything else is paused (Mark, 2026-11-30: "we are pausing everything"), except that PR #1892, #1893, #1895, #1896 and #1897 are merged.
- Try 4 stopped at about 357,000 tokens and $29.59; try 3 at $51.17. The audit of try 4 is in `Build/Ministry/Operations/Audits/2026-12-01_kit3-try4-audit/`.

## Open

- Mark to say what "start over" means: which kit and process the era 1 redo runs on, and what happens to the published briefs meanwhile.
- The length change order thread (https://claude.ai/code/session_01JMNsSAfYGs3ogGbGFdk1Qe, Brief Kit length) is not a Kit 3 thread and was not archived; it waits on Mark's A, B or C on the Cut first list.
- Open-Gaps 490: where a charge left out goes; release and card fields; recording; whether Kit 3 is locked (now moot).
- Paused: the six river briefs (Africa drafted, unreleased, branch `claude/cft-river-briefs`); the recording run; the rest of era 1.

## Notes

- Sending a message to another session may be refused by the permission check unless Mark has asked for it.
- GitHub is reached with `gh api` (REST). Merge your own PR when CI is green (merge commit; squash is off).
- `tools/check_live_commentary.py` takes about two minutes; run it in the background.

## Earlier status (2026-11-29)


For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`. Hand-over 7 (branch `claude/cft-pm-status-handover-7`, not merged) holds the working rules and Mark's river-card direction; they still stand.

## Mark's words this session (2026-11-29, chat)

- "i have gone through all the river cards in the thread and approve them, but have decisided we need briefs for each of the six, we are drafting a Africa brief now from the sources used to build the card."
- "for all the others, follow your recomondations". The recommendations were: lane 0 named "The First Churches" (as stored in PR #1882); then the era recording player session; then the recording run; then close-out.
- "dont record anything that still has to change"

## Done since hand-over 7

- Era 1 brief released: [#1881](https://github.com/mchadwick25-droid/CIC-Project/pull/1881). Batch 15 rulings: [#1883](https://github.com/mchadwick25-droid/CIC-Project/pull/1883). Batch 15 is complete.
- Six river cards and the Palestinian card approved by Mark: [#1882](https://github.com/mchadwick25-droid/CIC-Project/pull/1882), owned by card session 2, https://claude.ai/code/session_01JMNsS9Yf1QaNTLCiheWr2P.

## Running

- **Africa river brief**, https://claude.ai/code/session_01JMNsSDnzpdn41LmDFKPnca (started by card session 2): research from the sources used for the card. Kind kit `Brief-Kit/kinds/river.md` (on the #1882 branch).
- **Era recording player**, https://claude.ai/code/session_01JMNsSAN53DiFrQCeyeYdeR: code only, no recording, no paid calls; merges its own PR when green.

## Remaining work, in order

1. #1882 merged (card session 2).
2. River briefs for all six rivers: Africa first, then First Churches, Syriac East, Greek East, Latin West, Non-Nicene. This is new scope from Mark's ruling above and is part of era 1 done.
3. Era recording player merged.
4. Recording run, in Daniel, sample first, credit cap in Mark's words. Only texts that will not change are recorded. Candidates once settled: Danubian, Modalist and Bardaisanite (their live recordings, dated 26 November, read the replaced texts), the era 1 brief, then the six river briefs. Before the run, confirm with Mark which texts are settled.
5. Close-out: era 1 checked against the definition; Mark looks at the site; this page updated; hand-over.

## Open with Mark

- Credit cap for the recording run (sample first).
- Open-Gaps 452, 456, 460-480 (items left open at release; Mark rules on any by named change order).
- Test for outside writers (Open-Gaps 463).
