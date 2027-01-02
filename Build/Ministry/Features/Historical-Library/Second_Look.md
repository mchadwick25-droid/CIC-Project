# A second look in the Library

For two stories only, as a trial Mark approved. Do your research the usual way first, and save `research.md`. Then use this search to look for what is still missing. It reads inside all 3,376 texts at once. It changes nothing in the Library or in how you write.

If it will not start, or gets in the way, go on without it and say so.

## What you can ask

```bash
python3 ~/second-look/ask.py find "the question" "the same in an old writer's words" "the same in Latin, Greek or another language of the sources"
```

```bash
python3 ~/second-look/ask.py show ADDRESS
```

```bash
python3 ~/second-look/ask.py book ADDRESS
```

`find` lists passages with their addresses. `show` opens one with the text around it. `book` says what the book is, who speaks in it and when.

## How to use it

1. Write down about ten things your research has not answered well: a missing voice, a doubtful fact, a detail of daily life, the other side.
2. Ask each one. The search matches words, not meaning, so give three to six wordings, in the words an old text would use.
3. Open anything promising with `show`. The list prints only the start of each passage.
4. Check who is speaking and when. Many results come from the wrong century, or from a modern editor.
5. Copy quotations exactly, and check each one against the passage again before it goes into the story.
6. After each question, note whether it helped. The number is printed with the results:

```bash
python3 ~/second-look/ask.py helped 1 yes
```

Use `yes`, `partly` or `no`.

## What to leave behind

Save `work/<name>/second-look.md` with one line for each question: what you asked, whether it helped, and the address of anything you used. Also copy `~/second-look/library-search/questions.jsonl` to `work/<name>/second-look.jsonl`. When the story is ready, add two things at the end: what from the second look reached the story, and what reached only the Reference Brief.

Use only what serves the story. Finding nothing worth adding is a fair result. Do not add a passage to make the trial look good.
