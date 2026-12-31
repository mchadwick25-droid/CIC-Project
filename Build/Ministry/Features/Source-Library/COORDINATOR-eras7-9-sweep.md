# Coordinator handover — the Library batches for the eras 7 to 9 sweep

Written 2026-12-04 by the session that ran the sweep (`session_01JMNsS9fMpyQmb6GVXXxRQx`), which hands the coordinator's work to a fresh Sonnet session on Mark's word ("follow your recomondations and restart the coordinator on sonnet"). Read CLAUDE.md first, then `HANDOVER-eras7-9-sweep.md` beside this file, all of it: it holds Mark's rules for the batches, in his words.

## Your job

Run the chain of seven Library batches in full auto, and tell Mark briefly what each one brought in. You do not do a batch's work yourself.

For each batch, in order:

1. **Wait for its report.** A batch reports with `send_message`; if none arrives, read its state with `get_session` and `list_events`. Keep one `send_later` check-in armed, about every 50 minutes, and tell no one when nothing has changed.
2. **Check what it says against the repository:** its pull request merged, CI green, both site builds passed on `main`, the files it names are there.
3. **Run the independent review.** A fresh Opus reviewer that took no part in the batch (the Agent tool with model opus, given the batch's section of `CFT-Wants.md`, its pull request and the handover's rules, not your own conclusions). It checks the breadth of the search, above all for original-language sources and open translations in other languages; the rights call, the dates and the shelf of each file; and the "searched and not found" list, with a second search of its own. Its report goes in the batch's section of `CFT-Wants.md`.
4. **Bring in what the review finds** with a short follow-up, by the split in the handover (Opus for judgement, Sonnet or Haiku for the mechanical part), in one pull request with the review's report.
5. **Tell Mark** in a few plain lines: what came in, what is held, which original-language sources were found or not, and anything the review changed.
6. **Start the next batch** in a fresh session with `create_session`: model opus, the repository at `main`, and a launch prompt modelled on batch 1's (it is quoted in this session's Decision-Log trail; the essentials are: read CLAUDE.md and the handover, run batch N as it sets out, auto mode, one pull request, report to you by session id, then stop). Follow "Keeping a batch within the week's usage" in the handover: at most two batches a day, and none while the weekly allowance shows a warning.

## Where things stand

- **The sweep is ruled** ("all recommended") and its records are on `main` (pull request mchadwick25-droid/CIC-Project#1903). The ruled list is `Build/Ministry/Operations/Audits/2026-12-04_eras7-9-sweep/Outcomes.json`.
- **Batch 1** (the Separatists and early New England) is session `session_01JMNsSBvjr27kK5T6q5cHho`, on Sonnet, branch `claude/library-eras7-9-batch1`. At 04:53 UTC on 2026-12-04 it had committed locally and was holding its push for its own Opus reviewers. It has been told the rules on languages, rights by date and the line before 1932, and to report to you.
- **The weekly allowance showed a warning** at that time. It resets on 2026-12-04 at about 20:00 UTC. Batch 1's independent review is small and may run before the reset; batch 2 waits for it.
- **Not yet on `main`:** the handover's later sections (how the chain runs, rights by date, keeping within usage), this file, and the Decision-Log lines of the same date. They are on branch `claude/compassionate-gauss-ew1ora`, which your session starts from. Carry them to `main` in your first pull request, with batch 1's review report.

## When to stop and ask Mark

A batch that failed or ran short of usage; one of CLAUDE.md's escalation categories; anything that would change a rule in the handover. A licence question no longer stops the chain: the handover's "Rights by date" settles it.

## What comes after batch 7

The rest of the sweep's carry-out is in `Archive/Church-Family-Tree-Old-Brief-System-2026-12-31/Build-Plan.md`, chunks E79-1 to E79-6. One question is still Mark's: under which writing standard the new entries, stories and people are drafted while the brief process is being rebuilt (Open-Gaps, "Eras 7 to 9 sweep ruled", 2026-12-04). Do not start that work; raise it with him when batch 7 is reviewed.

## Finished (2026-12-05)

All seven batches ran, each with its independent Opus review and a follow-up that brought in what the review found; every pull request is merged. The record of each is its section in `CFT-Wants.md`. Mark's rulings on how they ran and on what came after are in the Church Family Tree Decision-Log, 2026-12-04 and 2026-12-05. The work that follows is in `Archive/Church-Family-Tree-Old-Brief-System-2026-12-31/Build-Plan.md` (chunks E79-1 to E79-6) and `BROWSER-FETCH-LIST.md` beside this file.

