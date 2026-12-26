# Subject lookup

Ask the Library by question. It returns what is already linked: passages, world records and unreviewed hits, with whose words they are, their limits, and what the data cannot say. No model, no new records, no new index. Built 2026-12-26; approved by the project lead.

```
python Sandbox/library-release/build.py library.sqlite
python Sandbox/library-release/ask.py library.sqlite C9.S3 --tradition donatism
python Sandbox/library-release/ask.py library.sqlite f1-i-04 --era 7 --role tradition --json
python Sandbox/library-release/ask.py library.sqlite C6.S5 --speaker Petilian
python Sandbox/library-release/ask.py library.sqlite --list
```

A program imports `Subjects` from `ask.py` and calls `ask()`; the answer is plain data. World builds, stories, briefs, conversations and public exploration can all read it. None is connected to it yet.

| It returns | From |
|---|---|
| 98 founding questions, 28 cells, 149 sub-questions, and how they meet | Question Canon; question bank |
| Passages: lines, speaker, what they show, limit, every question they bear on, the work's cautions, how far checked | Context records |
| Shelf: tradition, era, role | Corpus map; the census |
| World records: confidence, what not to use them for, lines or the work named | `records/` |
| How a world was last found to stand on a question; unreviewed hits | Coverage maps, October 2026 |

## Rules for using it

- An answer is a signpost. The cited lines are the evidence, and they are read before use.
- "Says" is our own description of a passage, never its words.
- Finding nothing never means nothing is held.
- C14.S9 is reserved for the Facilitator and is not looked up. C14, C17 and C8.S8 hold other Facilitator ground: a product keeps its own rule there.

## Whose words

The speaker is shown exactly as the record names them. Beside it stands a reading by rule: the document's author, the author reporting others, someone else, unnamed, or not settled. The coordinator read about 100 sampled lines against the rule and found about five doubtful, so treat the reading as a guide.

**What the data cannot say.** The speaker's own tradition is recorded nowhere. `voice_of`, the shelf field for it, is empty on all 5,850 assignments. The lookup says so and does not guess.

## Data faults found, not changed

1. Seventeen of Augustine's works against the Donatists are on the Donatist shelf as the tradition's own (`cic/corpus-map/donatism.yaml`, role `tradition`). The map's own README calls a contemporary opponent `context`. The lookup warns when another shelf also claims a work; 313 described works are claimed so by two or more, many rightly.
2. The coverage note for the Donatists on the Jews (C11.S1) says the Library holds nothing of their own. Petilian speaks of it plainly (`npnf104_augustine-anti-manichaean-anti-donatist.xml` 17638).
3. 20 of the 98 founding questions have no sub-question in the same words, and 83 of 148 sub-questions name no founding cell. Those questions reach world records, not passages.

## Coverage

`Coverage.md`, `by-tradition.csv`, `by-question.csv`, made by `coverage.py`.

- 137 of 148 sub-questions have a linked passage. The eleven without are about today or about the program itself, except C5.S2f (favourite Bible story).
- 80 of 360 traditions have no linked passage, 41 of them in era 10.
- Among built worlds Donatism is weakest: 38 questions reached, a count that includes Augustine's books. Latin Pastoral is strongest: 112.

## Replay of existing cases

- 80 earlier relationship lookups give the same result as before, to the byte.
- The 16 Donatist questions: the lookup reaches 9 of the 130 passages the two sides used. Within the 12 drawn as gaps it reaches 1 of 94.
- The two Carthage finds of multilingual search are not linked to any question.

So the links serve questions across the Library. They do not deepen a thin world.

## What could deepen it later, all existing

| Tool | What it adds | What stands in the way |
|---|---|---|
| Passage-finding (`cic/engine/passage_finding/`) | Searches a world's shelf by sub-question. Its gate already makes a blind reader say who speaks, and accepts a person the passage quotes | It searches and accepts only `tradition` rows (`net.py`, `gate.py`). Optatus, the 411 acts and the dossier are `context`, so they are left out. For Augustine's seventeen, only the reader stands between his words and the Donatists' |
| Its 95% proof | Guards a world's gate | It draws from the world's own reviewed quotes. The Donatists have 5; Latin Pastoral had 81 to draw from |
| Signposts | Finds the passages scholars cite | Set up for Cyprian's works only |
| Multilingual search | Found both Carthage passages | Two hours of machine time for a shelf of Latin |
| `--speaker` here | 642 linked passages on `context` shelves already name someone quoted or reported; 31 on the Donatist shelf | Their tradition must be read, not assumed |
| `voice_of` | The field to record a preserved voice | Never filled. A person decides it, work by work |
