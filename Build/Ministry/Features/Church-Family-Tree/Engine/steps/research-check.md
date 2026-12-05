# Step: the research check

**Run by** a fresh Opus hand that has seen no plan and no report. **Runs** once, after research and before the plan. **Reads** this page, `steps/research.md`, `Focus.md`, `standard/rigor.md`, `Research.md`, the census entry and the Library (`cic/texts/`). **Makes** `Research-Check.md`.

The author's only material is the research file. A source it misses is missing from the brief, and no later step can put it back cheaply. So the record is tested whole before anyone plans from it.

1. **Sweep again, your own way.** Do not follow the research file's list of searches. Check it against the Library's map (`steps/research.md`, Sweep). Then search the Library by every form of the subject's name, its people, its places, its opponents' names for it, and its key words in each language held. Search collections that gather many short texts: acts of martyrs, councils, laws, letters, chronicles.
2. **List each held source the file misses.** A passage on the subject in a source the file already uses, but with no row, counts as missed. So does a part of one of their own sources that bears on the subject, with no core row: test each source's parts in the core table against the source's own divisions, and open each part marked as not bearing. Give the file and lines, quote the lines exactly, and say what they add: a new event, a second witness, an opposing account, the subject's own words.
3. **List each side missed.** Their own voice, their opponents', outsiders', later writers' (`Focus.md`, The record whole).
4. **Test twelve rows,** chosen across the sources, after the `look` lines of `python checks/check_record.py --research work/<slug>`. Open each at its file and lines. Is the line copied exactly? Is its confidence level right? Does the rendering keep every clause?
5. **Test each row rated Contested.** Does it say how the sources differ?

Open the report with:

```
missed_sources: <n>
row_faults: <n>
```

Then the lists. Do not edit the research file.

A fresh Opus hand, reading `steps/research.md`, `Research.md`, this report and the lines it cites, then adds each missed source as `steps/research.md` requires, and mends each row fault. It hands over only when `python checks/check_record.py --research work/<slug>` prints no line but `look`. The research check does not run twice: what a later check still finds is added the same way, and is no fault of the plan.
