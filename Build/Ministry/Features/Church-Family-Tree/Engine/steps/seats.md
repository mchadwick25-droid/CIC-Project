# Step: the six seats

**Run by** fresh hands, one for each seat. **Reads** this page, `Foundation.md`, `Bar.md` and the one text it is given. **Makes** one short report.

The seats are `scholar`, `pastor`, `teacher`, `reassessing`, `seeker` and `skeptic` (`Foundation.md`). The seeker hears English as a second language.

Read the text once, at speaking pace, never going back. Give no grade or rewrite.

## On a plan

The seeker and the skeptic read `Short-Telling.txt`. Write `seats/plan-<seat>.md`, opening with:

```
seat: <seat>
story_or_list: <story|list>
match: <yes|partly|no>
```

1. Whose story is this?
2. What did these people care about most?
3. Is it a story or a list?
4. Only now open `Center.txt`. Do your answers to 1 and 2 match it?

## On a brief

Where the brief has parts, open `<slug>.part1.txt` alone. Answer question 1 for it, and say whether it gave you the whole picture or an episode: write both into `seats/brief-<seat>.md` before you open part two. Then read the rest. The report opens with:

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
5. **Did the narrator stay a witness?** See `Bar.md` line 24.
6. **Only now open `Center.txt`.** Does your retelling match it?
7. **Did you hear anything twice, or a step back in time you could not follow?** See `Bar.md` line 13.

Then one row for each line you stumbled on, under the heading `| Bar | Sentence | What you heard |`. Listen for bar lines 11 to 13, 16, 17 and 19 to 21 (`Bar.md`). The rows are notes for the author and do not block.

A "list" is bar 14, "no" to once in order bar 13, "yes" to talking down bar 23, and "partly" or "no" bar 10: one seat's answer blocks. "Writers" is bar 26, "broken" bar 24 and "episode" bar 10. These three block only when three seats or more give the same answer.

## The batch, heard in a row

At a batch's end the skeptic's seat hears its briefs in a row, then reads the `checks/check_batch.py` list. It writes `../Tradition-Briefs/Batch-Seat.md`: each repeat, with the later brief that holds it.
