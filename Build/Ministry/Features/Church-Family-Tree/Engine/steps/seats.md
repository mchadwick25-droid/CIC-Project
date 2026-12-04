# Step: the six seats

**Run by** six fresh hands, one for each seat. **Reads** this page, `Foundation.md`, `Bar.md` and the one text it is given. **Makes** one short report.

The seats are `scholar`, `pastor`, `teacher`, `reassessing`, `seeker` and `skeptic` (`Foundation.md`). The seeker hears English as a second language.

Read the text once, at speaking pace, never going back. Answer with no grade or rewrite.

## On a plan

Read `Short-Telling.txt`. Write `seats/plan-<seat>.md`, opening with:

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

Read the brief. Write `seats/brief-<seat>.md`, opening with:

```
seat: <seat>
story_or_list: <story|list>
whose: <people|writers>
talks_down: <yes|no>
witness: <kept|broken>
match: <yes|partly|no>
```

1. **Retell it:** who or what this was, what happened, what it was about, and why the connection matters.
2. **Story or list?** A source named in place of what happened, a summary and then the same events again, or a run of dated one-line events makes a list.
3. **Whose story was it:** the people's, or their recorders'?
4. **Did it talk down?** `Bar.md` line 23 defines it.
5. **Did the narrator stay a witness?** `Bar.md` line 24 says what breaks it.
6. **Only now open `Center.txt`.** Does your retelling match it?

Then one row for each line you would send back, under the heading `| Bar | Sentence | What you heard |`. The bar lines you listen for:

- 11, 12: a late center, or an opening that did not pull you in.
- 13: an event told twice, or out of order.
- 16: a line flattened into words that fit anyone.
- 17: a line that sounds machine-made, grand or old-fashioned.
- 19: an ending that left the subject.
- 20: a sentence where you lost the thread.
- 21: a word left unexplained.

A "list" is bar 14, "yes" to talking down bar 23, and "partly" or "no" bar 10: one seat's answer blocks. "Writers" is bar 26 and "broken" bar 24. These, and each row, go back to the author only when three seats or more share the bar line.

## The batch, heard in a row

At a batch's end the skeptic's seat hears its briefs in a row, then reads the list from `checks/check_batch.py`. It writes `work/Batch-Seat.md`: each repeat, with the later brief that holds it.
