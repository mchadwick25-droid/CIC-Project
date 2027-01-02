# K. Read-only trial in story research

Approved by Mark on 2027-01-02. Steps 1 and 2 are done. In step 3 the searches are done; the result waits for the two stories.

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

## Results of steps 1 and 2 (2027-01-02)

**Step 1 passed.** A fresh session brought everything from storage and was ready in 38 seconds. Searches took under half a second. The search is in the bucket's `search-v1` folder (1.58 GB). It isn't locked, because it can be rebuilt from `v1`.

**Step 2: the new way did not beat today's way.** It did bring evidence that today's way missed.

| 30 questions | Today's way | New way | New way, first five untouched |
|---|---:|---:|---:|
| A direct answer | 17 | 13 | 12 |
| Something useful or direct | 24 | 20 | 21 |
| Different passages handed in | 97 | 84 | 150 |
| Of them, direct | 28 | 25 | 18 |

Question by question, today's way won 8, the new way won 5, and 17 were ties.

| Pass mark | Result |
|---|---|
| Useful passage in the first five, 40 of 50 | 21 of 30 so far (70%). Behind the mark of 80% |
| Wins clearly over today | **Not met** |
| Every quotation matches | 212 of 213 as handed in, all 114 from today's way and 98 of 99 from the new way. The other changed Bede's "he" to "she". The check caught it and it counted as nothing. No story used any of them |
| Safe to lose | Met. Today's way was run without the new search and worked |

**Together they are stronger than either.** Of the direct passages, 12 came only through the new way, 15 only through today's, and 13 through both: 40 in all, against 28 for today's way alone. They mostly deepened questions that already had an answer. They did not add a newly answered question.

**Why today's way did well.** It starts from the right book, fetches it whole and searches inside it. Its sessions could also use earlier research in the records. The new way matches words across every period at once, and 107 of its 150 first results were no use.

**What the new way passed over.** Thirteen direct passages were in its own first five results and were not handed in by either way. Three of them would have answered questions that neither way answered directly. The search shows only the first 500 letters of a passage, which may be part of the reason. That was not tested.

**Limits.** Thirty questions, three finished stories, one marker for each story. The stories had already been researched from this Library, which may favour today's way. Some sessions covered several questions with one command, and the yellow fever session working today's way also listed file names with git, which the rules did not allow. Nothing was adjusted after the results were seen.

To repeat the marking: `python -m evaluation.story_trial score`, with the files in `evaluation/story_trial/`.

## Step 3: a second look (approved by Mark, 2027-01-02)

Changed from the first plan, because step 2 showed the search adds to today's way and does not replace it. The next two stories Mark names are researched today's way first. Then the session searches for what is missing. About ten questions for each story bring the count to 50.

**How it starts.** Mark pastes this into each of the two story sessions:

> This story is part of the Library trial. Research it the usual way first. When research.md is saved, and before you show me the idea, take a second look in the Library. Run these two commands and follow the instructions they print:
>
> `gh api -H "Accept: application/vnd.github.raw" "repos/mchadwick25-droid/cic-project/contents/Sandbox/historical-library/portable/second_look.sh?ref=claude/friendly-rubin-mfhxoh" > /tmp/second_look.sh`
>
> `sh /tmp/second_look.sh`

The story instructions on `faithways-narrative` are not changed.

**What is counted,** from each story's `second-look.md`: questions helped, partly helped or not; what reached the story; what reached only the Reference Brief; and anything it corrected.

**What would show a gain** (proposed, set before either story begins): in both stories, at least one thing found only by the second look reaches the story or corrects it. The earlier mark of 40 in 50 useful first-five results is still reported.

The quotations in both reports were checked against the originals on 2027-01-02, and match.

Until then, no other system is connected and no search by meaning is paid for.

### Searches done, 2027-01-02

Mark chose *The Christians of Cappadocia* and *Samuel Ajayi Crowther and his mother*. Both sessions did their second look and saved it on their own branches. Copies are in `evaluation/story_trial/`.

| Story | Questions | Helped | Partly | Not |
|---|---:|---:|---:|---:|
| Cappadocia | 16 | 4 | 3 | 9 |
| Crowther | 12 | 2 | 1 | 9 |

These marks are the story sessions' own. With the practice run, 58 questions have been asked.

- **Cappadocia:** three sources that neither round of its research had listed: Gregory of Nazianzus on the temple, written within a year or two and not about eighty years later; a letter of Julian's from 362; and a late Greek note that tells the temple's fall differently from Sozomen.
- **Crowther:** particulars of freed people going home, of the chiefs at Abeokuta and of Crowther's return to Lagos. They came from books it already used, from pages the session says it had not read. Nothing new on his mother.

**Not a clean test.** Crowther already had a reviewed draft, and the idea for Cappadocia had already been shown to Mark, before the second look.

**Still open:** whether anything found reaches the two stories. That decides step 3, and waits until both are written.
