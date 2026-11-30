# Church Family Tree: project manager status, 2026-11-30

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Now

- Everything is paused except Kit 3 (Mark, 2026-11-30: "we are pausing everything"). Kit 3 is at `Kit-3/` (Decision-Log, "Kit 3: the era 1 redo, one brief at a time", 2026-11-30). It redoes the era 1 briefs Mark picks, one brief at a time, a new thread for each, Sonnet coordinating and Opus researching, writing and reviewing.
- First brief: the Scattered Households (`post-apostolic-house-church`). Its check: https://claude.ai/artifact/SjGVVtFGXUWUZrMWoKAmrc. Kit 3 drafts: https://claude.ai/artifact/QExPFcZ7NSajHP7HMPuQn7; independent review: https://claude.ai/artifact/7pFnrTWSWDnjav2PyjaM6e.
- Open for Mark: Open-Gaps 481.
- Paused: the six river briefs (Africa drafted, unreleased, branch `claude/cft-river-briefs`); the recording run; the rest of era 1. PR #1882 (river cards) and #1884 (era player) are merged.

## Earlier status (2026-11-29)


For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## How the work runs now

- Each batch runs one stage per session, ending at each of Mark's stops (Decision-Log, "A fresh batch session at each of Mark's stops; no dollar caps; the tree leaves Church in Conversation alone", 2026-11-29). There are no dollar caps on batch sessions. Recording runs keep their credit caps.
- The project manager watches a session by its numbers alone: `get_session` gives its cost (`usage.cost_usd`) and context (`context_usage.used_tokens`). It never reads a session's transcript. It reports a session past 200,000 tokens to Mark and stops nothing.
- Mark works directly with each batch session. The project manager sends it nothing unless he asks.
- The tree goes live when a pull request merges into `main` and the Cloudflare deploy succeeds. Church in Conversation and its `live` branch are not touched.
- The container cannot fetch churchfamilytree.com. Mark checks the site by eye.

## Running now

- **Batch 14: Methodius of Olympus, the Antiochene church, the Anatolian church.** Session `session_01JMNsSC6umpgjx8kHgeLS8B` (started before the stage rule). All three are in one pull request, [#1867](https://github.com/mchadwick25-droid/CIC-Project/pull/1867), on `claude/cft-release-methodius`, with CI running; the session merges it when green. Cost on its record: $64.40 ($40.11 Opus, $24.28 Sonnet); context about 340,000 tokens. Still owed after the merge: a recording run (Methodius in Alice, the two traditions in Daniel), on Mark's approval with a credit cap and a sample first. Pages: finished briefs https://claude.ai/artifact/1Aks88ykiTAc13SwF7oHRJ.
- The last two managers, `session_01JMNsS9zv4G8YR31NgfZ6Xf` (told by Mark to archive itself when batch 14 finishes) and `session_01JMNsSAwnKosjtX7cBNkw6s` (this hand-over), do no further work.

## The era 1 finish plan

On one page for Mark: https://claude.ai/artifact/VTgkTRdEJ2LZFXxcmcqqib. Its question, "Is this the plan, in this order?" (A as laid out, B fold the eight cards into the batches, C regroup), has no answer yet. Its cost section still shows the dollar caps that were dropped later; bring the page up to date when it next goes to Mark.

What "done" means (Decision-Log, 2026-11-26 and 2026-11-28): every era 1 tradition, person and council at C or better (new work at B or with Mark's sign-off), the era 1 brief, and every era 1 card in the new layout with its timeline. Only D and below are upgraded this pass.

What is left after batch 14:

1. **Card session.** Eight cards into the new layout, timeline included, for texts that already pass: Irenaeus of Lyon, Hermas, Pliny the Younger, Marcion of Pontus, Polycrates of Ephesus, Dionysius of Alexandria, Novatian, and the Roman church (third century). The briefs are settled and are not touched.
2. **Batch 15:** Valentinian and other Gnostic Christianities (D, 206 words), the Palestinian church (D, 196), Danubian Latin Christianity (D, 235), with the Palestinian and Danubian cards.
3. **Batch 16:** Modalist Monarchianism (F, 155), the Bardaisanite current (F, 147), with their cards, and the era 1 brief (`kinds/era.md`). Their sources were vendored on 2026-11-26 (Open-Gaps 437). The 28 November handover says the era brief is "revised to option b"; no entry in `Decision-Log.md` or `Open-Gaps.md` says what option b is. Ask Mark before the era brief starts.
4. **Era recording player.** Nothing on the site can play an era recording yet, because the narration manifest is keyed by entry. A small code session, done before the era brief is recorded.
5. **Recording runs** after batches 15 and 16, in Daniel, each under 25,000 credits in Mark's words, sample first.
6. **Close-out.** Era 1 checked against the definition; Mark looks at the site; this page updated; hand-over.

Left out by Mark's rulings: the nine already at C or better (Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius); the Ebionites ("leave it"); Novatianism (B).

## Usage dashboard

"Church Family Tree use", https://claude.ai/artifact/DGSeJPe9pGmkCvoZ1zLj8P. To refresh it: run `python3 tools/cft_usage_report.py <outdir> 60` (the Cloudflare host is connected in the container), upload `cft_usage.json` to the dashboard as an asset, and point every dataset's `source.url` at the new upload with `updated` set. On 2026-11-29 at 01:49 UTC the figures had not moved since the last upload (154 visits in 60 days, almost none since 27 November).

## Open items

| Item | Branch @ commit | Where it stands |
|---|---|---|
| Clement rework | `claude/cft-rework-clement` @ `cc2431088` | Set aside: C or better is not upgraded this pass. |
| `praat-parselmouth` | none | Every recording session must have it installed (`pip install praat-parselmouth`) for `Build/tools/check_narration_chunk.py`. |
