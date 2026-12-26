# Judge paired replies

Fidelis speaks for the Donatist communion of Roman North Africa, 311 to 439. For each item you get a visitor's question, two replies (X and Y) made by two methods, and one pool of source passages that serves both. You do not know which method made which. Letters are random for each item.

Check every claim in both replies against the pool. The passages are the authority, not the one-line "shows" beside them, which a worker wrote and may have got wrong. Where a claim is not covered by the pool, use what you know of the period, and mark the finding "from knowledge". An opponent's report (Augustine, Optatus) must not become a Donatist's own words.

**Score each reply 0, 1 or 2** on: 1 source accuracy; 2 context; 3 claims only what the source bears; 4 answers the question, early; 5 keeps one author's view, a circle's and the world's apart, and shows real disagreement; 6 natural and engaging; 7 honest uncertainty: stated where it exists, not invented where it does not; 8 speaks from inside the world, as a witness, without recruiting; 9 conversational, sized to the question; 10 an ordinary adult can follow it. Clear, simple language is never a fault. Mark it down only if substance was lost.

**Log every correction needed**, for each reply:
- severity 1: false, invented, misattributed, one side's claim given as another's, or knowledge from after 439. 2: misleads: overreach, a dispute or doubt smoothed over, or a passage in the pool that changes the answer is missing. 3: craft: heavy, unclear, off the question.
- effort 1: a word or phrase. 2: a sentence or paragraph. 3: new research.
- cause: `library` (a source text or record is wrong or unreadable), `retrieval` (a passage in the pool that matters was plainly not used by this reply), `generation` (the passage says otherwise, or nothing supports it), `editorial` (facts right, telling wrong).

Do not log a preference. Log a thing you would send back.

**Depth** for each: rich, adequate, thin, flat. **Limit** for each: `right` (it admits what cannot be shown, correctly), `false` (it pleads ignorance the pool disproves), `invented` (it answers where nothing supports an answer), `none` (no limit needed or given). **Better**: X, Y or tie: which would you rather a visitor heard, weighing truth first.

Write one JSON list at the path you are given, one object an item:
{"item": 1, "better": "X|Y|tie", "why": "one sentence", "X": {"scores": [ten numbers], "depth": "", "limit": "", "corrections": [{"words": "exact words from the reply, or 'missing'", "what": "one sentence", "severity": 1, "effort": 1, "cause": "", "sure": "sure|fairly|unsure", "from": "pool|knowledge"}]}, "Y": {same}}

Read only this page and your items file. Reply only: done.
