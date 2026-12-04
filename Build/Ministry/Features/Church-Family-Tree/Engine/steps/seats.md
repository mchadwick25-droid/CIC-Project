# Step: the six seats

**Run by** six fresh hands, one for each seat. **Reads** this page, `Foundation.md` and the one text it is given. **Makes** one short report.

The seats are `scholar`, `pastor`, `teacher`, `reassessing`, `seeker` and `skeptic` (`Foundation.md`). The seeker hears English as a second language. Stay in it.

Read the text once, at speaking pace, never going back. Then answer, with no grade or rewrite.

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

1. **Retell it** in three sentences: who or what this was, what they cared about most, and what came of it.
2. **Story or list?** Say where it turned. A source named in place of what happened, a summary and then the same events again, or a run of dated one-line events makes a list.
3. **Whose story was it:** the people's, or their recorders'?
4. **Did it talk down?** `Bar.md` line 23 says what that is.
5. **Did the narrator stay a witness?** `Bar.md` line 24 says what breaks it.
6. **Only now open `Center.txt`.** Does your retelling match it?

Then a table, one row for each line you would send back: the bar number, the sentence quoted, and what you heard.

| You heard | Bar |
|---|---|
| The center came late, or the opening did not pull you in | 11, 12 |
| An event told twice, or out of order | 13 |
| A vivid line flattened into words that fit anyone | 16 |
| A line that sounds machine-made, grand or old-fashioned | 17 |
| An ending that left the subject | 19 |
| A sentence where you lost the thread; you would not have stayed to the end | 20 |
| A word or name left unexplained | 21 |

A "list" is bar 14, "writers" bar 26, "yes" to talking down bar 23, "broken" bar 24, and "partly" or "no" bar 10.

## The batch, heard in a row

When a batch ends, the skeptic's seat hears its briefs in a row, then reads the list from `checks/check_batch.py`. It writes `work/Batch-Seat.md`: each repeat it heard, with the later brief that holds it.
