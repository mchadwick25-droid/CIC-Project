# Record-talk sweep, lpc: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 recheck findings and round-3 edits.
Verdict: REVISE

## R2 findings
1. Resolved. I parsed the escaped scalar on disk. Core `cautions` item 8 now reads "It does not show this world's ordinary pastoral and congregational life, the way Cyprian's and Augustine's own writings do."

## Round-3 edits: findings
1. `lpc.story.the-death-of-cyprian` `absent_detail`: the edit broke the sentence. The old sentence put its object first: "What the crowd said as a body, the Acta records". The edit kept that fronted object and also gave the verb a second object, "their words", so the parsed text no longer reads as a sentence. Before: "What the crowd said as a body, the Acta records: Et nos cum ipso decollemur." After: "What the crowd said as a body, the Acta gives their words: Et nos cum ipso decollemur." Fix: "The Acta gives what the crowd said as a body: Et nos cum ipso decollemur."

The other fourteen edits hold.
- "tells of" (core `cautions` 5), "beyond their main text", "no second teller gives", "who gives the command" and "without naming where it comes from" keep the same meaning and scope.
- The "a claim that any text of ours states ..." and "any text outside Pontius" guard lines keep the same strength.
- "must not be used to claim that the sermons show any of them" does not narrow the guard.
- In `story.election-of-cyprian`, "no other witness of ours backs or corrects it ... that one telling supports" keeps the single-witness limit at full strength.
- "The Acta gives their words: they asked to be beheaded with him" in `text` is sound.
- In `telling_medium`, "built around the records of his hearings" names the Acta's actual content, the court records of the proconsular hearings. It is not evidence-grading. It matches the wording the record already uses in `text` and the summary lines, and the lister passes it. I do not count it.

Every file parses, and `records lpc` passes.

## Lister
TOTAL 0. There are no false hits.
