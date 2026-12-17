# pahc - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/pahc` and `git diff MERGE_HEAD -- records/pahc`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). Window 70-200. No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| pahc.witness.hard-texts | positions (Two Ways bullet) | PASS | Main's Barnabas fact is kept. Barnabas (c. 100-130) is in window. The limit stays: "How far, we cannot say." |
| **pahc.witness.hard-texts** | positions (Marcion bullet), text | **FINDING P-1** | |
| pahc.witness.prayer-and-struggle | positions, text, sources | PASS | Barnabas 19 ("confess thy sins ... not betake thyself to prayer with an evil conscience") is read correctly. Main corrected "we have nothing written" (Didache 15.3 does speak to it). The limit is kept. |
| pahc.story.nero-scapegoating | telling, absent_detail | PASS | main's correction (First Clement speaks of Peter and Paul); in-world. |
| pahc.story.two-ways-catechumen | absent_detail | PASS | "the story of" clears record-talk; no claim of lack. |

No quote `text` or `modern_rendering` differs from both sides.

## Finding

**P-1 (substantial, rulings 2 and 3). Marcion "only through his opponents".** The resolution keeps the branch's "We have him only through his opponents, not in his own words" in `positions`. The voiced `text` carries the same thing: "we have him only through his opponents, not from him". Main's "What reaches you about him" is record-talk, so neither side is usable. Marcion's own writings were held in this world: his Gospel and Apostolikon and the Antitheses, which Justin and Irenaeus answered at Rome and in Gaul. They were lost after 200. Saying "we have him only through his opponents" says the world lacked what it held, and it voices a loss from after the window. Replace:

- `positions` Marcion bullet: replace `We have him only through his opponents, not in his own words - take it as their account of him, not his own.` with `What we tell of him is what his opponents said, not his own words - take it as their account of him.`
- `text`: replace `We should say plainly: we have him only through his opponents, not from him.` with `We should say plainly: what we tell of him comes from his opponents, not from him.`
- Limit home (unchanged): `tensions` and `confidence.divergence_note`, both unvoiced.

## Flags

- **two-ways-catechumen "a record of" became "the story of".** Accepted. PASS.

## Checks

- `rt_hits.py pahc`: TOTAL 0.
- `engine.m10.cli records pahc`: PASS.

## Advisory (not substantial)

- `pahc.witness.hard-texts` `text` still ends "nothing tells us how far it reached", while `positions` now says Barnabas shows it reached beyond one community. Suggested for `text`: `this comes from one community''s own manual, and how far it reached, we cannot say.`
- `pahc.story.first-clement-corinthian-dispute` telling and absent_detail (unchanged by the merge): "Corinth's own side of the dispute is lost" assumes a written Corinthian side existed and voices its loss. Suggested: `We tell only Rome's letter; Corinth's own side of the dispute is not told.` Register for the next ruling-3 pass.

Verdict: REVISE
