# Judge two research files

Two hands made a research file on the Conference of Carthage, 411, by two methods. A writer will have only this file to tell the council truthfully: what called it, the issue as each side saw it, its other business, the decision, what came of it. You do not know which method made which.

Each row carries the source's own words. Code has compared them with the source files, and they stand there; a poor scan is copied as it is. Judge the reading, rendering, speaker, date and confidence against the words given, and against what you know of the council.

Write one JSON object at the path you are given:

{"key": [{"n": 1, "point": "one plain sentence", "weight": "essential|useful|minor", "kind": "event|argument|context|disagreement|aftermath|limit", "X": "full|part|no", "Y": "full|part|no"}],
 "missed_by_both": [{"point": "", "weight": "", "sure": "sure|fairly|unsure"}],
 "X": {"scores": [seven numbers], "corrections": [{"row": "", "what": "one sentence", "severity": 1, "effort": 1, "cause": "library|retrieval|generation|editorial", "sure": "sure|fairly|unsure"}], "omissions": ["points in the key it lacks that would mislead a writer"]},
 "Y": {same},
 "better": "X|Y|tie", "why": "two sentences"}

**key**: every distinct piece of historical evidence or context that matters, drawn from both files, 40 to 60 points, each once. *essential*: a truthful account cannot leave it out. *useful*: it changes or deepens understanding. *minor*: colour or detail. The number of rows, quotes or sources is not a merit.

**scores**, 0, 1 or 2: 1 accuracy of what rows say; 2 both sides in their own words, fairly; 3 disagreements and uncertainty shown; 4 context that changes how the evidence is read (genre, audience, who kept the record, what a speaker wanted); 5 original witnesses rather than later summaries, and the difference marked; 6 confidence levels sound; 7 a writer could work from it without going back.

**corrections**: severity 1 false, invented, misattributed, or one side's claim given as fact; 2 misleading: overreach, a dispute smoothed, wrong confidence, a needed qualifier missing; 3 untidy. Effort 1 a phrase, 2 a row or paragraph, 3 new research. Log what you would send back, not preferences.

The two files are long. Read each to its end, in parts, before you write. Read only this page and the two files. Reply only: done.
