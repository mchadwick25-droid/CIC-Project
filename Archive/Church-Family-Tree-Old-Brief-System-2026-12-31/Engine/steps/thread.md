# Step: the thread

How the coordinator runs its thread.

## What a hand is sent

Every hand is fresh, except the author, who plans, writes and mends. Send each its step page and its header:

- the subject, its kind and its folder;
- any ruling Mark made for this brief alone, quoted.

Send nothing more. A hand whose step only reads and writes files runs as an agent that can only read and write files.

## Keeping the thread small

Keep each hand's short reply and each script's printed lines, and nothing else. At 200,000 tokens of context, hand over to a fresh thread: bring each brief's `Open-Questions.md` up to date, and start the new thread from `steps/coordinator.md` and the brief folders (below).

## What you record

- After each hand, `python checks/tally.py <folder> usage <hand> <tokens>`, from the hand's own usage line. For a hand that runs on, as the author does, add `--continued`: the tally then counts only the rise since its last report.
- At the end, `python checks/tally.py <folder> outcome <released|exception|pulled-back>`.
- Mark's rulings go in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, quoted.
- Each open item goes in `Build/Ministry/Features/Church-Family-Tree/Open-Gaps.md` at the next free number.

## The brief's folder

Every brief is made in its own folder, written `<folder>` in the steps, in `../` and then its library:

- A tradition: `Tradition-Briefs/<tradition>/`, holding its parts and its card. Its people and stories sit inside it, in `people/` and `stories/`, one folder each. A person in more than one tradition sits in the tradition the census gives them.
- A council, an era or a river belongs to no one tradition: `Council-Briefs/`, `Era-Briefs/` or `River-Briefs/`, one folder each.
- A story that belongs to no one tradition: `Gap-Stories/`, one folder each.
