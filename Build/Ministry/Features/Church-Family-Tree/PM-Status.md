# Church Family Tree: project manager status, 2026-11-30 (hand-over 11)

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Now

- Everything is paused except Kit 3 (Mark, 2026-11-30: "we are pausing everything"). Mark and the project manager are refining Kit 3 and its build process together; Mark works with each brief thread directly.
- **Kit 3 changes today** (each a Decision-Log entry quoting Mark): the grade is read by independent hands, and the reviewer has no part in it; a listener panel of five (pastor, academic, reconstructing faith, general seeker, AI skeptic) hears each draft before the review, not scored; the final check is restored after the last revision; the story's question comes first, asked first at Stop 1, a listener's bar 14 finding cannot be overruled by another rule, and a review may ask for a recast.
- **Scattered Households, try 3, failed** (Mark: "it reads as a list of documents not a story"). Diagnosis: https://claude.ai/artifact/P2JTdaivTaFGpkxYJiyyt6. Mark chose "yes, A with that opening": try 4 restarts from a new outline on the kept gap-check packet, on the old spine (after the apostles, who leads, and how do scattered churches stay one), opening on Justin's Sunday gathering with the Didache bread prayer and its rule that only the baptized share it, each credited, baptism told as "a transition into" the church's life. Try 3 is stopped (session https://claude.ai/code/session_01JMNsSBRnZdq189htsLNsS7, about 274,000 tokens, $25.21); its branch `claude/kit3-scattered-households-4` is not merged.
- **Length change order**, https://claude.ai/code/session_01JMNsSAfYGs3ogGbGFdk1Qe: Brief Kit tradition, council and river kits and bar 25 reworded as pressure, not cap (Mark: "A, fix it at the source for the next build"). Merges its own PR; may ask Mark whether the Cut first list stays.

## Open

- Grading ruling made and written into Kit 3 (Decision-Log, "the five listeners give the grade"): five craft grades, median; rigor the lower of the source reader and the academic; overall the lower of the two. Not yet tried on a text; no script computes it. Try 4 (https://claude.ai/code/session_01JMNsSBaAbDDYjv9jihTu8c) is on hold until Mark says go.

- Start try 4 of the Scattered Households if not yet started (Mark's words above, quoted in its first message).
- Open-Gaps 490: where a charge left out goes (cards are not touched); whether release updates brief-linked card fields; recording sample-first and the person voice; whether Kit 3 is locked.
- Archive try 3's session when Mark is done with it. Tries 1 and 2 are archived.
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
