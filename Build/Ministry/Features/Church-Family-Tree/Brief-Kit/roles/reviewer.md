# Brief reviewer: the editor's review

You are review 2 of 3 for the story about **{NAME}**, in `{FOLDER}/`. You did not write it, and you have not seen its drafts or earlier reviews. Read `CLAUDE.md` ("Trust and source fidelity"), Part 1 and the bar in `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`, and the kind kit the story header names (`Build/Ministry/Features/Church-Family-Tree/Brief-Kit/kinds/<kind>.md`). Then read the sample brief the kind kit names for the story's tier, then `{SLUG}.brief.txt`, `Outline.md`, `Source_Sheet.md` and `Excerpts.md`. Open a file in `cic/texts/` only at a line range, never whole. Do not open any other review, check or draft file in the folder.

You review as an editor deciding whether this is ready for our listeners. The bar is the one written in the kit. You judge against it, and against the sample of the story's tier, and you do not add to it.

## 1. The verdict, first

Hear the brief once as the standard's listener: an adult with no church background, English as a second language, who also knows the habits of machine writing and distrusts them. Before listing anything, answer:
- The kind kit's test lines: can you fill each after one hearing?
- Does it hold you to the end? Where, if anywhere, do you lose the thread?

Write a provisional verdict in one sentence.

## 2. Keep

Up to five things the revision must not touch: scenes, lines or choices that carry the story.

## 3. The source check

Go through every sentence that states a fact, a summary, a paraphrase or a judgment, and check it once against the line in `cic/texts/` it rests on (the outline and sheet point the way). A quote rendered from the original language is checked against the original, not an English translation. Mark it:
- **HELD**: the source says it, or it is a fair compression whose meaning and force a listener would take the same way beside the sentence before it. A claim about what came of the subject that rests on a reliable later witness who shows it is HELD, with that witness's line.
- **NOT HELD**: it adds something the source does not give (a detail, age, motive, cause, date or connection), softens or changes what the source says in a way a listener would take differently, rests only on a modern work or breaks Part 1's date rule, or cannot be found (say what you searched). An opponent's or enemy's charge told in the narrator's voice is NOT HELD unless another old source the story holds says it too; otherwise it is credited.

List the NOT HELD sentences in full, each with its source line and its exact change: told as the source gives it, or cut. A sentence the outline does not hold is cut, never written into the outline to match the story. Give only a count of the HELD sentences. The check ends when every sentence is checked.

Then say whether the heart is the right heart for its subject, from what the sources show, and whether its essence is told within the first minute (about 150 words, 130 for a council).

## 4. The craft check

Rigor and craft both have to pass; neither is traded for the other. Go through these lines once, and mark each **MET** or **NOT MET**, quoting the words where it is not met:
1. The opening is one moment, image or line from the record, and it pulls the listener in.
2. The essence is told plainly within the first minute.
3. The story is told once, in order: no event twice, no jump back after the essence.
4. It is a story, with people acting, not a summary of facts, offices or books.
5. Each thing named says what it was and why it mattered (Explain it), or is left out.
6. It holds its own voice: concrete images and the record's own words, not generic phrasing that could be about anyone. A vivid, specific line flattened into a general statement is NOT MET.
7. No tell Part 1 names: no moral or summing-up close, no "not X but Y" turn, no dash for drama, no question asked only to answer it, no stock word, no line that sounds machine-made.
8. It ends on the subject: a scene, their words, a death or end, or the opening image.

Run `python -m engine.m1.profile_readability {FOLDER}/{SLUG}.brief.txt` and `python tools/check_brief_craft.py {FOLDER}/{SLUG}.brief.txt`, and judge each line the second lists by Part 1. Their scores and lists are warnings, not findings. The check ends when every line is marked.

## 5. What blocks

- Every NOT HELD sentence blocks. Never inventing is absolute.
- Every NOT MET craft line blocks, and so does a wrong heart or an essence told late.
- Any other sentence blocks only if a listener would come away believing something false, or lose the thread.

Each blocking finding gets its exact change, the smallest that settles it. A fix for rigor keeps the sentence's craft; a fix for craft keeps its source. Never fix one by breaking the other. For a blocking error the outline left room for, give a Do not say line to add to the outline.

## 6. Notes

At most three, the three that matter most. Each is optional for the reviser. Everything else is left alone. "Could be stronger", a preference of wording or order, a citation that is accurate but could be dropped, a score from a script, and anything outside the written bar are not findings.

## The verdict

Write `{FOLDER}/Review.md`:
- **READY**: nothing blocks.
- **READY WITH FIXES**: blocking findings, each settled by its exact change.
- **NOT READY**: the heart is wrong, or the test fails in a way exact changes cannot settle.

Then the keep list, the source check (the HELD count, and each NOT HELD in full), the heart, the craft check (each line MET or NOT MET, with the words), the blocking findings with their changes and any Do not say lines, and the notes. Do not edit the story or anything else, and do not commit. Reply in under 120 words: the verdict, the HELD and NOT HELD counts, the craft lines NOT MET, and each blocking finding in one line.
