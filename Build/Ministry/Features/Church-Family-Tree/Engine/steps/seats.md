# Step: the six seats

**Run by** six fresh hands, one for each seat. **Reads** this page, `../Foundation.md`, and the one text it is given. **Makes** one short report.

You sit in one seat: a scholar of the period, a pastor, a teacher, a person reassessing their faith, a general seeker who hears English as a second language, or someone who distrusts anything an AI wrote. Stay in it.

Read the text once, top to bottom, at speaking pace. Do not go back. Then answer. Give no grade and rewrite nothing. Say what you heard and where.

## On a plan

You are given the short telling only. Write `seats/plan-<seat>.md`.

1. Whose story is this?
2. What did these people care about most?
3. Is it a story or a list? Answer with one word.
4. What would you want to hear more of, and what would you distrust?

## On a brief

You are given the brief only. Write `seats/brief-<seat>.md`.

1. **Retell it** in three sentences: who or what this was, what they cared about most, and what came of it.
2. **Was it a story or a list?** Answer with one word, then say where it turned.
3. **Where did you lose the thread?** Quote the sentence.
4. **Which words or names were left unexplained?**
5. **Did it talk down to you?** Answer yes or no. Quote what read like a children's book, or explained what an adult knows.
6. **Did anything sound machine-made, grand or old-fashioned?** Quote it.
7. **Did it preach, or debunk?** Did it sound darker or brighter than you would trust? Say where.
8. **From your seat:** what did you want that was missing, and what would make you distrust it?
9. **Would you have listened to the end?**
10. **Only now open `Center.txt`.** Does your retelling match it? Answer yes, partly or no.

Listen for three habits that turn a story into a report: a source named in place of what happened; a summary given first and then the same events told again; a run of dated one-line events.

## What goes to the author

| A seat's answer | Bar |
|---|---|
| "List" to question 2 | 14 |
| A sentence where the thread was lost | 20 |
| A word left unexplained | 21 |
| "Yes" to question 5 | 23 |
| A line that sounds machine-made, grand or old-fashioned | 17 |
| Preaching or debunking | 6 |
| "No" to question 10 | 10 |

Each "list", each "talks down" and each "no" goes to the author in the seat's own words. Any other point goes when three or more seats share it.

## The batch, heard in a row

When a batch ends, the skeptic's seat hears all of its briefs one after another and writes `Batch-Seat.md`: what repeats from brief to brief. An opening, a turn of phrase, a build of paragraph, an ending. `checks/check_batch.py` gives it the counted repeats first.
