# Church Family Tree: project manager status, 2026-12-11

Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Now (2026-12-11)

- **Briefs run on the one brief engine** (`Engine/`), with change orders M1 to M32 on `main`. The latest: M29 portrait or story; M30 story shapes; M31 a story is about the Christians in it; M32 Fable writes the story briefs, Opus plans and mends them (PR #1973 to #1976).
- **Released and recorded on the engine:** Ignatius of Antioch (#1956); Syriac, Scattered Households, Alexandria, Montanism and Polycarp (#1945, #1950); five era 1 briefs (#1965); era 1 batch 2, writers and literature: Greek apologists, Latin apologists, Tertullian's voice, the apocrypha (#1971, recordings #1972; 17,387 credits).
- **Running: story batch 1,** branch `claude/story-batch-1` (77 commits ahead of `main`, none behind, no pull request yet, at 2026-12-11 15:23 UTC). Three story models approved by Mark: the witnesses of Lyon and Vienne, the Scillitan martyrs, the grandsons of Jude (`Engine/models/story/`). Their Decision-Log and Open-Gaps entries are on that branch, not on `main`.
- **The Edessa flood** is a line on the Syriac card, not a story brief (Decision-Log, 2026-12-10). The story coordinator takes the brief off the tree at its next pull request.
- **The Easter quarrel under Victor** is its own story brief (Decision-Log, 2026-12-10).
- **The eras 7 to 9 sweep:** E79-1, E79-3 (#1931) and E79-4 are done; E79-2, E79-5 and E79-6 are not started. Branch `claude/compassionate-gauss-ew1ora` holds 5 commits not on `main` and is 897 behind; untouched since 2026-12-05.
- **The era 1 finish plan page** of 2026-11-29 (https://claude.ai/artifact/VTgkTRdEJ2LZFXxcmcqqib) predates the engine and no longer describes the work.
- **Open with Mark** (Open-Gaps): "Syriac Christianity of Edessa and Nisibis: the mended card-back summary waits on Mark", 2026-12-07; "Engine M24 to M28: the judged set waits", 2026-12-08; "M29: watching its effect on quality", 2026-12-10; "Scattered Households: five story pieces never reached the waiting list", 2026-12-10.
- **This project manager** (https://claude.ai/code/session_01JMNsS9jTtAHdLFXN6JbHeJ) has no `get_session` tool. It follows sessions by their branches and pull requests, not by cost or context.

## Earlier status, 2026-12-04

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
- GitHub is reached with `gh api` (REST). Merge a PR on Mark's word, once CI is green (merge commit; squash is off).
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
