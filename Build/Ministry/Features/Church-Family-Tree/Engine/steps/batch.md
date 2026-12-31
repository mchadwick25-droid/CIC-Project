# Step: the batch

**Run by** the coordinator.

## Before a batch

- A kind's batch runs only when `models/<kind>/` holds two or three briefs Mark has approved, one of them from a thin record, each with its plan and evidence record. When Mark names an approved brief a model, copy its brief, `Plan.md` and `Evidence.md` to `models/<kind>/<slug>/`.
- A batch is three or four briefs of one kind.

## The two stages

- **Proving.** Mark approves each brief, on a page built from its files, with no comparison against another version. A kind leaves proving after two batches in a row in which he changes nothing.
- **Running.** A brief that passes is released on the engine's checks. Mark gets the exceptions and the trend page. He may read any brief and pull it back.
- A kind returns to proving if the judged set fails after a change, or if Mark pulls a brief back.

## When a batch ends

1. **Sameness.** Run `checks/check_batch.py` on the batch's folders, with `--earlier` naming the folders of the kind's earlier briefs.
2. The skeptic's seat hears the batch in a row (`steps/seats.md`).
3. A shape shared across the batch is no fault. A repeat goes back to the author of the later brief, as a bar 17 finding, and its changed sentences are rechecked. It reaches Mark only on the trend page. No brief of the batch is released before this.
4. **The lessons list.** `python checks/tally.py --lessons .. > ../Tradition-Briefs/Lessons.md` lists each bar line cited in more than one brief. Mark rules on each row: a change to one line in one file, or dropped.
5. **The waiting list:** `python checks/tally.py --waiting .. > ../Tradition-Briefs/Waiting-List.md` (`Length.md`). Mark rules on it.

## Mark's pages

A script builds every page Mark sees, from the files alone.

- `python checks/build_page.py <out.html> <folder> ...` builds the page for a brief or a batch.
- You add one thing: `Open-Questions.md` in the brief's folder, with each question that needs his answer, from what `tally.py` printed and what a hand flagged. Describe no source in your own words. Quote Mark where you cite him.
- `python checks/build_page.py --trend <out.html> ..` builds the trend page from every `Record.json`.

Publish each page as an Artifact. Write none into the repo.

## What a brief's folder holds

`<folder>` (`steps/thread.md`, The brief's folder): `Research.md`, `Plan.md`, `Center.txt`, `Short-Telling.txt`, the brief, `Evidence.md`, `Source-Check.md`, `Claims-Check.md`, `Recheck.md`, `Listen.md`, `Last-Check.md`, `seats/`, `checked/`, `For-Outside-Review.md`, `AI-Skeptic.md`, `Outside-Review.md`, `Outside-Check.md`, `Card-Handover.md`, `<slug>.card.json`, `Card_Edits.md`, `Final_Check.md`, `Open-Questions.md`, `Record.json` and `Release.md`.
