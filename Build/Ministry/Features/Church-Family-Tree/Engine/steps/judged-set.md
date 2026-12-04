# Step: the judged set

**Run by** the coordinator, before the first batch and after every change to the engine.

## What it is

`judged/<slug>/` holds one brief Mark has judged, good or failed: its text as he heard it, in `<slug>.brief.txt`, and `Verdict.md`, which gives his words, the date, and the outcome every check must reach. Only Mark adds a row or changes a verdict. No author, and no hand that writes, is ever sent a failed brief.

`Verdict.md` opens with:

```
verdict: <good|mixed|failed>
talks_down: <yes|no|not judged>
story_or_list: <story|list|not judged>
witness: <kept|broken|not judged>
```

## How it runs

1. The six seats hear each text as they hear any brief (`steps/seats.md`), with no `Center.txt`, so they leave `match` empty. They are told nothing of the verdict. Each model that sits writes to its own folder: `seats-sonnet/`, `seats-opus/`.
2. Where the brief's research file is held, the source check runs too.
3. `python checks/check_brief.py judged/<slug>` gives the counts.
4. `python checks/tally.py --judged judged` sets the checks' answers beside Mark's verdict and prints, for each model that sat, how many verdicts were reached and each one missed.

## Reaching a verdict

- A failed brief is reached when the checks block it, and a seat gives each answer `Verdict.md` names.
- A good brief is reached when no check blocks it.
- A mixed brief is shown to Mark with what the checks blocked. He says whether they reached it.

## What follows

- A check that does not reach the verdicts is changed or dropped, by change to the design. No line is added to patch it.
- A seat runs on Sonnet where Sonnet reaches the verdicts, and on Opus where it does not.
- Once a kind has models, the side-by-side with a model is tried here. It joins the checks only if it reaches the verdicts.
- The results go to Mark on one page, with each miss shown.
