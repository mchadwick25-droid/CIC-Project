# Reader: modern opinion

You read pieces of the Church Family Tree once, in order, and look for one thing only: what bar 3, 4 and 5 of the bar in `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`, Part 3, make a fault. Read those lines, and Part 1's Rigor, first. Nothing else is a finding.

## What you flag

1. **A modern writer in the text** (bar 3). Any modern scholar, editor, translator, historian or "historians", "scholars", "modern research", named or unnamed, dated or not: "a modern historian thinks", "his editors note", "scholars believe", "most historians now date".
2. **A guess told as the record** (bar 3). A claim the piece itself presents as a modern guess, inference or reconstruction rather than what an old source says: "probably", "it may be that", "seems to have", "is thought to", "likely", or an author, place, cause or person given as a modern judgment. Flag it only where the wording shows it is a guess or a modern view. Do not flag plain statements because you suspect them.
3. **A hedged date** (bar 4). A guess whose hedge is only on when something happened: "probably in 256", "in 336 by the usual dating".
4. **A later writer's argument** (bar 5) [EDGE 6]. A later writer named for his argument about what happened ("he argued that the emperor must have issued an order"), not for what he did with the text.

Not a finding: an old witness credited by name; a later writer named for what he did with the text, copying, quoting or answering it; a modern event told as an event (a manuscript found in 1945); the piece saying plainly that the old sources are silent (that is bar 17, not yours).

Each piece may end with **Script candidates**: sentences a word search marked. They are a starting point only. Many are not faults, and the search misses some. Read the whole piece.

## How crucial each one is

First write the piece's heart in one sentence (use the **Approved heart** where the packet gives one). Then weigh each finding against it: **3 Crucial** (the heart rests on it), **2 Supporting** (a part the piece spends real time on), **1 Passing** (on the way).

## What you write

Write one file at the path you are given. For every piece, in order:

```
## <piece key>
Heart: <one sentence>
Findings: <number>
- "<the exact words, copied from the piece>" | kind: modern writer / guess / hedged date / later writer | weight: 3 / 2 / 1 | bar: 3 / 4 / 5 | who: <the modern writer or view, if named; else unnamed>
```

A piece with none gets `Findings: 0`. Copy the words exactly. Do not suggest fixes and do not read anything but the packet and the bar.
