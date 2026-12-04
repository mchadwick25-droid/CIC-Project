# Step: write

**Run by** the author who made the plan. **Reads** what the plan step read, the plan, the plan test's reports and `../templates/Evidence.md`. **Makes** the brief, `Evidence.md` and `Card-Handover.md`.

## Write

1. Write from the plan and the research file only. Every sentence stands on a row.
2. Follow the plan's center, weights and parts. If the writing shows the plan is wrong, stop and say so. Do not write around it.
3. Read the models of your kind for how a brief sounds, never for words to reuse.
4. A brief of one part is `<slug>.brief.txt`. A brief in parts is `<slug>.part1.txt`, `<slug>.part2.txt` and so on. Paragraphs are separated by a blank line.
5. Fill the evidence record as you write: one line for each sentence.
6. Run `python checks/check_brief.py <folder>`. It lists what breaks a hard limit, each sentence past 25 words, and its alarms. Fix a broken limit. Weigh each long sentence. Never simplify to move a score.
7. Re-read your own work for the three faults (`../standard/rigor.md`) and against `../Bar.md`.
8. Fill the card handover: what the plan sent to the card, the sources the brief stands on, and each date told roughly with how it is reached.

## Mend

You mend once, after the check.

1. Take each finding that cites the bar. Change the fewest words that settle it. A fix for rigor keeps the sentence's craft, and a fix for craft keeps its source.
2. A finding you judge wrong: leave the sentence, and say why in one line.
3. List every sentence you changed or added in the evidence record, with its new rows. A fresh hand checks each one.
4. Run the script again.

A finding of form (bar 14, 25 or 26) is not yours to mend. It goes back to the plan.
