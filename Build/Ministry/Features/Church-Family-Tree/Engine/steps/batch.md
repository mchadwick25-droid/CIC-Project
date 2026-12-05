# Step: the batch

**Run by** the coordinator.

## Before a batch

- A kind's batch runs only when `models/<kind>/` holds two or three briefs Mark has approved, one of them from a thin record, each with its plan and evidence record.
- A batch is three or four briefs of one kind. The engine does not change while it runs.

## The two stages

- **Proving.** Mark approves each brief, on a page built from its files. A kind leaves proving after two batches in a row in which he changes nothing.
- **Running.** A brief that passes is released on the engine's checks. Mark gets the exceptions and the trend page. He may read any brief and pull it back.
- A kind returns to proving if the judged set fails after a change, or if Mark pulls a brief back.

## When a batch ends

1. **Sameness.** Run `checks/check_batch.py` on the batch's folders, with `--earlier` naming the folders of the kind's earlier briefs. It lists every first and last sentence, and each phrase that repeats.
2. The skeptic's seat hears the batch in a row (`steps/seats.md`).
3. A repeat goes back to the author of the later brief, as a bar 17 finding, and its changed sentences are rechecked. It reaches Mark only on the trend page. No brief of the batch is released before this.
4. **The lessons list.** `python checks/tally.py --lessons work > work/Lessons.md` lists each bar line cited in more than one brief. Mark rules on each row: a change to one line in one file, or dropped.
5. **The waiting list,** `work/Waiting-List.md` (`Length.md`). Mark rules on it.

## Mark's pages

A script builds every page Mark sees, from the files alone.

- `python checks/build_page.py <out.html> work/<slug> ...` builds the page for a brief or a batch.
- You add one thing: `Open-Questions.md` in the brief's folder, with each question that needs his answer, from what `tally.py` printed and what a hand flagged. Describe no source in your own words. Quote Mark where you cite him.
- `python checks/build_page.py --trend <out.html> work` builds the trend page from every `Record.json`: for each kind, how many briefs ran to one, two and three parts, their rounds, their outcomes and their usage.

Publish each page as an Artifact. Write none into the repo.

## What a brief's folder holds

`work/<slug>/`: `Research.md`, `Plan.md`, `Center.txt`, `Short-Telling.txt`, the brief, `Evidence.md`, `Source-Check.md`, `Claims-Check.md`, `Recheck.md`, `seats/`, `Card-Handover.md`, `<slug>.card.json`, `Card_Edits.md`, `Final_Check.md`, `Open-Questions.md`, `Record.json` and `Release.md`.
