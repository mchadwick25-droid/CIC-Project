# Step: write

**Run by** the author who made the plan; for a story, a fresh Fable hand. **Reads** what the plan step read, the plan, the plan test's reports, `Bar.md` and `templates/Evidence.md`. **Makes** the brief, `Evidence.md` and `Card-Handover.md`.

## Write

1. Write from the plan and the research file only. Every sentence stands on a row.
2. Follow the plan's center, weights, parts and length, weighing each objection the plan test kept. If the writing shows the plan is wrong, stop and say so. Do not write around it.
3. Read the models of your kind, where any are held, for how a brief sounds, never for words to reuse.
4. A brief of one part is `<slug>.brief.txt`. A brief in parts is `<slug>.part1.txt`, `<slug>.part2.txt` and so on, with `<slug>.titles.txt` holding one title to a line. Separate paragraphs with a blank line.
5. Fill `Evidence.md` as you write, and keep it in step through every mend: `python checks/check_record.py <folder>` must find a row for each sentence.
6. Run `python checks/check_brief.py <folder>`. Fix a broken hard limit. Weigh each long sentence it lists (`standard/telling.md`, Sentences), and each tell (`standard/craft.md`, Nothing machine-made).
7. Re-read your work for the three faults (`standard/rigor.md`), then against each line of `Bar.md`.
8. **Tighten,** for any kind but a tradition. Cut only wandering and repetition. Never cut the center, a main thing its kind page names, or a row the plan lists under a part. Nothing is cut to fit (`Length.md`). Keep `Evidence.md` in step, and run both scripts again.
9. Fill `Card-Handover.md`. Under Told elsewhere, list every piece the plan sends out.

## Mend

You mend once, after the full check: every finding (`steps/story-edit.md`).

1. Take every finding. Each cites a bar number. Rigor and a false belief must be settled; the rest guide you (`Bar.md`, How findings are given).
2. Change what settles it, smoothly in its place, keeping the sentence's source and its craft (`Foundation.md`). A structural finding changes the plan where it touches, then the text.
3. Where you keep a sentence as it stands, list the finding under Disputed in `Evidence.md` with your reason and the lines. The recheck rules on one that stops.
4. List every sentence you changed or added under Changed in the mend, with its rows.
5. Run the script again.

A list heard by one or two seats is mended at the sentences they name.
