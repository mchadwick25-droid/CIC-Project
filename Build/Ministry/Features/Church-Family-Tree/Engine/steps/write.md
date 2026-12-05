# Step: write

**Run by** the author who made the plan. **Reads** what the plan step read, the plan, the plan test's reports, `Bar.md` and `templates/Evidence.md`. **Makes** the brief, `Evidence.md` and `Card-Handover.md`.

## Write

1. Write from the plan and the research file only. Every sentence stands on a row.
2. Follow the plan's center, weights and parts. If the writing shows the plan is wrong, stop and say so. Do not write around it.
3. Read the models of your kind, where any are held, for how a brief sounds, never for words to reuse.
4. A brief of one part is `<slug>.brief.txt`. A brief in parts is `<slug>.part1.txt`, `<slug>.part2.txt` and so on, with `<slug>.titles.txt` holding one title to a line. Separate paragraphs with a blank line.
5. Fill `Evidence.md` as you write, and keep it in step through every mend: `python checks/check_record.py work/<slug>` must find a row for each sentence.
6. Run `python checks/check_brief.py work/<slug>`. Fix a broken hard limit. Weigh each long sentence it lists (`standard/telling.md`, Sentences).
7. Re-read your work for the three faults (`standard/rigor.md`), then against each line of `Bar.md`.
8. Fill `Card-Handover.md`. Under Told elsewhere, list every piece the plan sends out. Point to another home only where it brings clarity or rigor (`Length.md`).

## Mend

You mend once, after the full check.

1. Take every finding. Each cites a bar number.
2. Change the fewest words that settle it, keeping the sentence's source and its craft (`Foundation.md`).
3. You may not set a finding aside. Where you think one is wrong, leave the sentence, and list the finding under Disputed in `Evidence.md` with your reason and the lines. The recheck rules on it.
4. List every sentence you changed or added under Changed in the mend, with its rows.
5. Run the script again.

A list heard by one or two seats is mended at the sentences they name.

## Close

You close once, when the recheck prints CLOSE (`steps/recheck.md`).

1. Take only the findings still open.
2. Apply the test for the close (`Bar.md`, How findings are given) to each. Where a listener would be misled or lost, change the fewest words that settle it.
3. Where not, leave the sentence, and list the finding as disputed under The close in `Evidence.md`, with one line of reason.
4. List each changed sentence there too, with its rows. Run the script again.
