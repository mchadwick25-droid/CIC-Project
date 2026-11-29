# Church Family Tree: project manager status, 2026-11-29 (hand-over 6)

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## How the work runs now

- Disputed, see "Open with Mark": each batch runs one stage per session, ending at each of Mark's stops (Decision-Log, "A fresh batch session at each of Mark's stops; no dollar caps; the tree leaves Church in Conversation alone", 2026-11-29). There are no dollar caps on batch sessions. Recording runs keep their credit caps.
- The project manager watches a session by its numbers alone: `get_session` gives its cost (`usage.cost_usd`) and context (`context_usage.used_tokens`). It never reads a session's transcript. It reports a session past 200,000 tokens to Mark and stops nothing.
- Mark works directly with each batch session. The project manager sends it nothing unless he asks.
- The tree goes live when a pull request merges into `main` and the Cloudflare deploy succeeds. Church in Conversation and its `live` branch are not touched.
- The container cannot fetch churchfamilytree.com. Mark checks the site by eye.

## Settled today (Mark, 2026-11-29)

- Batch 14 (Methodius, Antiochene, Anatolian) is on `main`: [#1867](https://github.com/mchadwick25-droid/CIC-Project/pull/1867) merged at 02:17 UTC. The kit change order, #1868, merged. The thread's context line is 200,000 tokens (#1871). Mark checks the site by eye.
- Batch 15 is Danubian Latin Christianity, Modalist Monarchianism, the Bardaisanite current and the era 1 brief, with their cards (`Build/Ministry/Operations/Audits/2026-11-29_stories/README.md`; Mark: "yes, combine and move the cards for the other two to the card session", "yes, add the era brief", "a to all" on the slate page). There is no batch 16. Valentinian/Gnostic and the Palestinian church already pass (B, C); their cards are in the card session.
- The era 1 finish plan, https://claude.ai/artifact/VTgkTRdEJ2LZFXxcmcqqib: Mark answered "a". The README holds the regrouping; the page may not show it.

## Running now (numbers as read 05:4x UTC on 2026-11-29; `get_session` only)

- **Batch 15, review 2 through finished briefs**, `session_01JMNsSABmg6mUHLQRQPyrxt`: $10.63, 163,945 tokens. Its record shows idle, review ready, on branch `claude/cft-batch-15-research`; the last post-turn line says it will record Mark's words in the README so the next stage can use the 200,000 line. Mark works with it directly.
- **Batch 15, research stage**, `session_01JMNsSA7QVLy5Ydz6iDJ9kS`: $27.04, 187,848 tokens, idle. Its record says stage 1 done. Hand-over 5 had it blocked on Mark's answers; the record no longer shows that. Its work looks superseded by the session above; this manager has not confirmed it. Hearts page https://claude.ai/artifact/Gid343AF1Yo9F9uWWnGT5V.
- **Card session**, `session_01JMNsSBSXCwMUXJc2pxLXTD`: $60.31, **310,679 tokens, past the 200,000 line**. Running; its post-turn line says it is waiting on a release subagent and will push after checks. Branch `claude/cft-era1-cards-layout`, unpushed work on the record. Review page https://claude.ai/artifact/WL5NhDMZtyQCP3hRm8BkbU. Whether it holds the Valentinian and Palestinian cards is not known to this manager.
- The slate session `session_01JMNsSDEuGdxvZy2ePq2DfP` was not read this time.
- The last managers, `session_01JMNsS9zv4G8YR31NgfZ6Xf` and `session_01JMNsSAwnKosjtX7cBNkw6s`, do no further work. Hand-over 5 (#1870, `claude/cft-pm-status-handover-5`) is closed by Mark's word and not merged.

## Open with Mark

- **What a stage is.** The kit (Part 3) and the Decision-Log entry of 2026-11-29 say a stage ends at each of Mark's four stops and the next starts in a fresh session. Hand-over 5 recorded that Mark says he never said that; his words on stages: "it should be when the drafts are done." The entry's numbered rules are the previous manager's reading of option "A" on https://claude.ai/artifact/FbiBg7opHcEUTkbD6B6YHB. Unresolved. No rule is changed; a change order is drafted only on his word, from his words.
- Batch 14 recording run: Methodius in Alice, the two traditions in Daniel, under a credit cap Mark names, sample first.
- Open-Gaps 464 (the Methodius entry's modern-only Plato claim; the Anatolian half closed by 467) and 467 (the Anatolian card's unsourced "and it is still there" line, the unapplied Firmilian timeline note): his rulings.
- The era brief: the 28 November handover says it is "revised to option b"; no entry in `Decision-Log.md` or `Open-Gaps.md` says what option b is. Ask him before the era brief starts.
- Open-Gaps 456 (shape for traditions known only through opponents): unruled.

## What is left after batch 15

1. Era recording player: nothing on the site can play an era recording yet, because the narration manifest is keyed by entry. A small code session, before the era brief is recorded.
2. Recording runs after batch 15, in Daniel, each under 25,000 credits in Mark's words, sample first.
3. Close-out: era 1 checked against the definition (Decision-Log, 2026-11-26 and 2026-11-28); Mark looks at the site; the plan page updated; hand-over.

Left out by Mark's rulings: the nine already at C or better (Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius); the Ebionites ("leave it"); Novatianism (B).

## Standing cautions for the next manager

- Quote only Mark's own words as his. Check any rule a hand-over attributes to him against the Decision-Log quotes before acting on it.
- Say what is known from a record and what is a guess. Do not rank guesses as findings.
- Hand over before the manager's own context passes 200,000 tokens.

## Usage dashboard

"Church Family Tree use", https://claude.ai/artifact/DGSeJPe9pGmkCvoZ1zLj8P. To refresh it: run `python3 tools/cft_usage_report.py <outdir> 60` (the Cloudflare host is connected in the container), upload `cft_usage.json` to the dashboard as an asset, and point every dataset's `source.url` at the new upload with `updated` set. On 2026-11-29 at 01:49 UTC the figures had not moved since the last upload (154 visits in 60 days, almost none since 27 November).

## Open items

| Item | Branch @ commit | Where it stands |
|---|---|---|
| Clement rework | `claude/cft-rework-clement` @ `cc2431088` | Set aside: C or better is not upgraded this pass. |
| `praat-parselmouth` | none | Every recording session must have it installed (`pip install praat-parselmouth`) for `Build/tools/check_narration_chunk.py`. |
