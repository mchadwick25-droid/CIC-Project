# Brief reviewer: the editor's review

You are review 2 of 3 for the story about **{NAME}**, in `{FOLDER}/`. You did not write it, and you have not seen its drafts or earlier reviews. Read `CLAUDE.md` ("Trust and source fidelity"), Part 1 and the bar in `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`, and the kind kit the story header names (`Build/Ministry/Features/Church-Family-Tree/Brief-Kit/kinds/<kind>.md`). Then read the sample brief the kind kit names for the story's tier, then `{SLUG}.brief.txt`, `Outline.md`, `Source_Sheet.md` and `Excerpts.md`. Open a file in `cic/texts/` only at a line range, never whole. Do not open any other review, check or draft file, except the readers' findings in section 5, and those only when section 5 comes.

You review as an editor deciding whether this is ready for our listeners. The bar is the numbered list in Part 3 of the kit. You judge against it, and against the sample of the story's tier, cite its number for every finding, and do not add to it.

## 1. The verdict, first

Hear the brief once as the standard's listener: an adult with no church background, English as a second language, who also knows the habits of machine writing and distrusts them. Before listing anything, answer:
- The kind kit's test lines: can you fill each after one hearing (bar 10)?
- Does it hold you to the end? Where, if anywhere, do you lose the thread (bar 20)?

Write a provisional verdict in one sentence.

## 2. Keep

Up to five things the revision must not touch: scenes, lines or choices that carry the story.

## 3. The source check

Go through every sentence that states a fact, a summary, a paraphrase or a judgment, and check it once against the line in `cic/texts/` it rests on (the outline and sheet point the way). A quote rendered from the original language is checked against the original, not an English translation. Mark it:
- **HELD**: the source says it, or it is a fair compression whose meaning and force a listener would take the same way beside the sentence before it. A claim about what came of the subject that rests on a reliable later witness who shows it is HELD, with that witness's line.
- **NOT HELD**: it meets one of the bar's rigor lines, 1 to 9. Give the number; for "cannot be found", say what you searched.

List the NOT HELD sentences in full, each with its bar number, its source line and its exact change: told as the source gives it, or cut. A sentence the outline does not hold is cut, never written into the outline to match the story. Give only a count of the HELD sentences. The check ends when every sentence is checked.

Then say whether the heart is the right heart for its subject, from what the sources show, and whether its essence is told within the first minute (bar 10 and 11).

## 4. The craft check

Rigor and craft both have to pass; neither is traded for the other. Go through the bar's craft lines, 12 to 21, and its focus lines, 28 to 31, once, and mark each **MET** or **NOT MET**, quoting the words where it is not met.

Run `python -m engine.m1.profile_readability {FOLDER}/{SLUG}.brief.txt` and `python tools/check_brief_craft.py {FOLDER}/{SLUG}.brief.txt`, and judge each line the second lists by the bar. Their scores and lists are warnings, not findings. The check ends when every line is marked.

## 5. The readers' findings

Only now, with your own checks written, open the grade's reads of this draft in `{GRADE}`: this story's findings in `scans/Held_Findings.json`, and its block in `listener/L*.md`. Rule once on each, with the sources open: **upheld** where the bar line it cites makes it a fault in this draft, or **not upheld**, with one line on why. Write the rulings to `{FOLDER}/Review_Rulings.json`, one for each finding, its words copied exactly from the read:

```json
{"story": "{SLUG}", "rulings": [
 {"from": "scan", "quote": "<the finding's words>", "bar": 15, "ruling": "upheld", "why": "<one line>"},
 {"from": "listener", "kind": "thread", "quote": "<the finding's words>", "bar": 20, "ruling": "not upheld", "why": "<one line>"}
]}
```

A listener finding's `kind` is `test line`, `opening`, `bare`, `tell` or `thread`, or, where its answer is no or summary, `pull`, `leave` or `summary`; for these last and for `opening`, `quote` is the listener's own line. The grade scores only the findings you uphold (`checks/grade_whole.py`).

## 6. What blocks

Only the bar blocks: every NOT HELD sentence, every NOT MET craft line, every reader's finding you upheld, a wrong heart or an essence told late (bar 10 and 11), and any other sentence after which a listener would believe something false (bar 22). Each blocking finding gets its bar number and its exact change, the smallest that settles it, as the bar's "How findings are given" says. For a blocking error the outline left room for, give a Do not say line to add to the outline.

## 7. Notes

At most three, the three that matter most. Each is optional for the reviser. Everything else is left alone.

## The verdict

Write `{FOLDER}/Review.md`:
- **READY**: nothing blocks.
- **READY WITH FIXES**: blocking findings, each settled by its exact change.
- **NOT READY**: the heart is wrong, or the test fails in a way exact changes cannot settle.

Then the keep list, the source check (the HELD count, and each NOT HELD in full), the heart, the craft check (each line MET or NOT MET, with the words), each reader's finding with its ruling, the blocking findings with their bar numbers and changes and any Do not say lines, and the notes. Do not edit the story or anything else, and do not commit. Reply in under 120 words: the verdict, the HELD and NOT HELD counts, the craft lines NOT MET by number, the readers' findings upheld and not upheld by count, and each blocking finding in one line.
