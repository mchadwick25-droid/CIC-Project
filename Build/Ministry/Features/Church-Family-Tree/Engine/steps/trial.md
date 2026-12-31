# Step: the trial

**Run by** the coordinator, once Mark starts it. It tests the engine on real waiting subjects before the engine runs at scale.

## The subjects

First twelve: four traditions, four stories, two people and two subjects whose records are thin. They come from the subjects waiting on the tree: the era 10 stories and people, and the era 7 to 9 traditions once the Scattered Households brief is their model. If the twelve hold, a run of thirty follows.

Each brief runs every step in `steps/coordinator.md`, as any brief does.

## The outside review

Mark runs the outside review on each of the first twelve, then on a sample he names.

## The rule freeze

While the trial runs, no sentence-level rule is added or changed: no new tell, count or wording rule in `Bar.md` or `standard/`. A lesson is listed in `Trial.md` as it comes. At the trial's end, `python checks/tally.py --lessons <the Church Family Tree folder>` lists the bar lines cited in more than one brief, and Mark rules on the lessons together.

## The measures

The coordinator keeps `Build/Ministry/Features/Church-Family-Tree/Trial.md`, one row for each brief:

| Measure | Read from |
|---|---|
| Faults found after the engine's checks | Points that stand in `Outside-Check.md`, and any fault Mark or a listener finds after release |
| Rounds | The rounds in `Record.json`, re-plans included |
| Reached Mark | Any MARK in `Record.json` |
| Rewritten by Mark | His own changes (`steps/changes.md`) |
| Tokens | The tally's total |
| The central story named | The seats whose retelling matches `Center.txt`, and the story editor's first answer |

At the end of each stage the coordinator gives Mark the table, with what held and what did not.
