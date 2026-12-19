# Step: the six seats

**Run by** fresh hands, one for each seat. **Reads** this page, `Foundation.md`, `Bar.md` and the one text it is given. **Makes** one short report.

The seats are `scholar`, `pastor`, `teacher`, `reassessing`, `seeker` and `skeptic` (`Foundation.md`). The seeker hears English as a second language.

Read it once, at speaking pace, never going back. Give no grade or rewrite.

## On a plan

The seeker and the skeptic read `Short-Telling.txt`. Write `seats/plan-<seat>.md`, opening with:

```
seat: <seat>
story_or_list: <story|list>
stay: <yes|no>
match: <yes|partly|no>
```

1. Whose story is this?
2. What is the central story?
3. Is it a story or a list? Would you stay?
4. Only now open `Center.txt`. Do answers 1 and 2 match it?

## On a brief

Where the brief has parts, read part one alone; for a tradition told whole, its first 150 words. Answer question 1 for it, and say whether it gave the whole picture or an episode, in `seats/brief-<seat>.md`, before reading on. The report opens with:

```
seat: <seat>
story_or_list: <story|list>
whose: <people|writers>
part_one: <whole|episode|one part>
talks_down: <yes|no>
witness: <kept|broken>
match: <yes|partly|no>
once_in_order: <yes|no>
```

1. **Retell it:** who or what this was, what happened, what it was about, and why the connection matters.
2. **Story or list?** A list names sources in place of what happened, sums up and then tells the events again, or runs dated one-line events.
3. **On a tradition only. Whose story was it:** the people's, or their recorders'? On another kind write `whose: people`.
4. **Did it talk down?** `Bar.md` line 23 defines it.
5. **Did the narrator stay a witness?** `Bar.md` line 24.
6. **Only now open `Center.txt`.** Does your retelling match it?
7. **Did you hear anything twice, or a step back in time you could not follow?** `Bar.md` line 13.

Then one row for each line you stumbled on, under `| Bar | Sentence | What you heard |`. Listen for bar lines 11 to 13, 16, 17 and 19 to 21 (`Bar.md`). The rows are notes for the author and do not block.

Answers as bars: from one seat, "list" 14, "no" to once in order 13, "yes" to talking down 23, "no" to staying 20, "partly" or "no" to match 10; from three, "writers" 26, "broken" 24, "episode" 11. On a brief each guides the mend (`Bar.md`, How findings are given); a plan fails as `steps/plan.md` says.

## The batch, heard in a row

At a batch's end the skeptic's seat hears its briefs in a row, then reads the `checks/check_batch.py` list. It writes `../Tradition-Briefs/Batch-Seat.md`: each repeat, with the later brief that holds it.
