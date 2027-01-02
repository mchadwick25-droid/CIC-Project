# K. Read-only trial in story research

Approved by Mark on 2027-01-02 for steps 1 and 2. Step 3 waits until Mark names two stories.

## What it is

A story session can ask the Library a question and get back passages, each with its exact place in the original. It cannot change the Library. Stories, the story instructions and everything visitors see stay as they are.

| Step | What happens | Done when |
|---|---|---|
| 1. Get it ready | A ready-made search is stored beside the private copy | A fresh session can search within five minutes |
| 2. Practise | 30 questions from three finished stories, asked the present way and the new way | We can see where it helps and where it doesn't |
| 3. Use it for real | The next two stories Mark chooses use it. Every question is marked as helped or not | Both stories' research is finished |
| 4. Decide | One short report | Mark keeps it, changes it or stops it |

## Pass marks, set before any question was asked

| Measure | Pass mark |
|---|---|
| Useful passages | At least 40 of 50 questions have one in the first five results |
| Better than today | Wins clearly on the 30 practice questions |
| True to the source | Every quotation used matches its original |
| Safe to lose | With it switched off, research still works the present way |

## How the practice run works, fixed before it began

- **Stories.** One from each period, drawn by chance from the finished ones: third-century Rome, Cædmon, and the yellow fever in Philadelphia.
- **Questions.** Ten for each story, written by a separate agent that saw the stories and not the Library.
- **Present way.** The story branch's own `library.sh` and `source_usage.py`, the records and pages they bring, and any text they fetch, searched inside once it is fetched.
- **New way.** `portable/ask.py` only.
- **Same effort.** The same model does both, with up to six commands for a question, and hands in up to five passages. Neither may use the web.
- **Two results for the new way.** The first five the search returned to the first asking, untouched; and the five the session chose after looking further. The 40-of-50 mark uses the first. The comparison with today uses the second.
- **Marking.** Passages from both ways are mixed and marked by a separate reader who is not told where each came from. Every passage is cut from the original file by a program, so a misquoted one counts as nothing.
- **Marks.** Direct (it answers the question, from someone in a position to know), useful (it helps the story but does not answer), or no. A question is won by the way with the better best passage; then by the way with more direct passages; otherwise it is a tie.
