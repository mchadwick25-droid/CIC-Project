# Horizon guard review: lpc, round 3 (targeted recheck, at the review cap)

World: lpc (Latin pastoral-congregational Christianity of North Africa, 246-430). Round: 3. Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Scope: the three findings of `lpc_R2_recheck.md` against the current `records/lpc/`, the "Round 3" section of `sweep/lpc.md`, and the drafter's one further cut in `story.the-psalms-on-the-wall.telling_medium`. At the cap, a finding blocks only if something is wrong, unsupported, misleading or a breach.

Checks run:
- `scan.py lpc`: prints `lpc 0`.
- `gates_world.py lpc` against the baseline: total 59 against 74. Readability 8 (baseline 12), cells-required 1 (baseline 2), horizon 0 (baseline 10). Reciprocity, retrieval-negatives-structured and voice-perspective are unchanged. No gate is above its baseline. No `story.the-psalms-on-the-wall` field appears in any gate.
- Readability of the four tellings, scored with `engine/m1/gates.py` `grade_text`: telling FK 7.0 / FRE 78.6; telling_short FK 8.5 / FRE 69.8; telling_medium FK 7.2 / FRE 75.8; telling_long FK 6.6 / FRE 78.7. Word counts are 244 / 100 / 163 / 499.

## R2 findings: status

| R2 # | status |
|---|---|
| 1 | Applied word for word. All four tellings read `wept openly, again and again.` and no quotation marks are left around the phrase. In `telling_medium` the sentence reads `Lying in bed, he read them and wept openly, again and again.` |
| 2 | Applied word for word. `telling_long` reads `and they stayed on inside the walls.` and `telling` reads `that friend and other bishops took refuge in the city and stayed there.` The stray capital is gone. No telling now knows how the siege ended. |
| 3 | Applied word for word. `not_for[2]` reads `a claim that the words of Pelagius that Augustine quotes show his whole view`. |

## The drafter's extra cut in `telling_medium`

The cut does two things. It removes `He left no will, because he was a poor man of God and had nothing to leave.` It also shortens the opening to `Augustine's friend of nearly forty years, a fellow bishop, took refuge there.`

- **Nothing the medium telling needs is lost.** The story's heart is that Augustine taught repentance before death, did it himself, and a friend who was present saw him weep. The three essential `events` (the friend's presence, the teaching, the psalms and the weeping) are all still told. The friend's presence also stays clear: he takes refuge in the city and stands by at the death. The will is a non-essential event. It is still told in `telling` and `telling_long`.
- **Still faithful.** Possidius says that he and other bishops "took refuge in this city" (`cic/texts/possidius_vita-augustini_weiskotten1919.txt`, line 4085). Leaving out the other bishops narrows the telling but makes no claim against the source. Leaving out "stayed" removes nothing the round-2 ruling allowed, and it adds no hindsight. "There" plainly points back to Hippo.
- **Nothing new.** The cut adds no fact, motive, date, attribution or certainty, no later writer's words, and no build or present-day language.

## Findings

None.

## For the coordinator

Nothing in the fields under review. (The unvoiced `text`, `events`, `modern_contrast` and `narrative_tier_justification` of `story.the-psalms-on-the-wall` still name Possidius and quote "freely and constantly". They are unvoiced, so this is not a breach, and it is outside the sweep's scope.)

## Sampled beyond the findings

I read every voiced field of `story.the-psalms-on-the-wall` in full (`use_note`, `tellable_as`, `heart`, `absent_detail` and the four tellings) and the whole `use_note` of `contested.grace-pelagius-characterization`. Round 3 introduced nothing wrong, unsupported or breaching.
