# Horizon guard review: lpc, round 2 (targeted recheck)

World: lpc (Latin pastoral-congregational Christianity of North Africa, 246-430). Round: 2. Reviewer: Opus. Date: 2026-12-14.
Verdict: **REVISE**

Scope: each finding of `lpc_R1_review.md` against `git diff -- records/lpc/`, the "Round 2" section of `sweep/lpc.md`, and the round-2 edits for anything new that is wrong, unsupported or a breach. Read under the coordinator ruling: an event the world lived through inside its years may be told in the voice's own words even when first written down just after the close; only the later writer's own words and his name leave the voice.

Checks run:
- `scan.py lpc`: prints `lpc 0`.
- `gates_world.py lpc` against the baseline: total 59 against 74. Horizon is 0 (baseline 10), readability is 8 (baseline 12), and cells-required is 1 (baseline 2). No gate is above its baseline. The two readability findings left on edited fields (grace-pelagius claim, standing-legal-condition description) were failing in the baseline and are now better.
- Limits: there are no edits to `quote.text`, `story.text`, `modern_rendering`, `living_traditions` or `register`. No records were deleted.

## R1 findings: status

| R1 # | status |
|---|---|
| 1a | Fixed. The three Possidius quotes are `voice: analytic`. |
| 1b | Departure. See the ruling below. Two defects remain (findings 1 and 2). |
| 1c, 1d, 1e | Fixed with the given text. The acclamation force's second step now rests on Augustine's own sermons and letters. |
| 1f | Closed by the coordinator ruling. `figure.augustine`, `figure.possidius`, `ambient.church-administrative-objects` and the source-anchor entry tell in-window events without naming Possidius or quoting him. They may stay. |
| 2, 3, 4, 6, 7, 10, 11, 13, 14, 15, 16 | Fixed as given. |
| 5 | Fixed. The cautions carry no Facilitator talk, no process narration and no build words. |
| 8 | Fixed. `force.corpus-outliving-the-world` is analytic. |
| 12 | Fixed in `claim` and `means`. A related `not_for` line still carries the same false premise (finding 3). |

## Ruling on the departure: `story.the-psalms-on-the-wall`

Keeping it voiced is right under the coordinator ruling. Augustine's last illness, the psalms on the wall and his death during the siege are events the world itself lived through, inside its years. Possidius's name is gone from every voiced field. So are Prosper's paragraph, "almost fourteen months" and the Julian remark. The tellings are now a modern-English account in the world's own voice. They add nothing to the source. The `absent_detail` keeps the honest limit that only one friend who was there tells of the sickroom.

Two things still fail the ruling, and both are small to fix:

1. **The later writer's own words.** All four tellings keep `wept "freely and constantly."` in quotation marks. Those marks present the phrase as Possidius's own words, quoted, and the ruling takes exactly those words out of the voice.
2. **Hindsight.** `telling_long` says the bishops "stayed through the whole siege". `telling` says they "stayed through the siege". The siege of Hippo went on into 431, so knowing that they stayed through all of it is knowing its end. That is the same post-430 knowledge that R1 removed with "almost fourteen months".

Once these two fixes are in, the record is the world's own account of an event it lived through. It is faithful to the source and free of the later writer's words.

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | lpc.story.the-psalms-on-the-wall.telling, .telling_short, .telling_medium, .telling_long | blocking | `"freely and constantly"` is quoted as the later writer's own words. Under the ruling his words leave the voice. | telling, telling_short, telling_long: replace `and he wept "freely and constantly."` with `and he wept openly, again and again.` telling_medium: replace `Lying in bed, he read them and wept "freely and constantly."` with `Lying in bed, he read them and wept openly, again and again.` |
| 2 | lpc.story.the-psalms-on-the-wall.telling_long, .telling | blocking | "stayed through the whole siege" (and "stayed through the siege") knows the siege's end, which came after 430. In `telling`, "That friend" also has a stray capital in mid-sentence. | telling_long: replace `and they stayed through the whole siege.` with `and they stayed on inside the walls.` telling: replace `While the Vandals were besieging Hippo, That friend and other bishops took refuge in the city and stayed through the siege.` with `While the Vandals were besieging Hippo, that friend and other bishops took refuge in the city and stayed there.` |
| 3 | lpc.contested.grace-pelagius-characterization.use_note.not_for[2] | minor | "a claim that Pelagius's own words survive among our sources" is false. Augustine's anti-Pelagian writings, which we hold, quote Pelagius's own books, and his Letter to Demetrias is vendored (`cic/texts/pelagius_epistula-ad-demetriadem-lat_migne.txt`). This is the same premise that R1 findings 3 and 12 removed from the voiced text. Guards must not carry false statements either. The line predates the sweep. | `a claim that the words of Pelagius that Augustine quotes show his whole view` |

All replacement text was scored with the gate's own grader (`grade_text`). With findings 1 and 2 applied, the tellings score: telling FK 7.0 / FRE 78.6; telling_short FK 8.5 / FRE 69.8; telling_medium FK 7.2 / FRE 76.5; telling_long FK 6.6 / FRE 78.7. The finding 3 line is below the grading floor and plainly clear.

## Sampled beyond the R1 findings

I read every voiced field of `story.the-psalms-on-the-wall` in full. `text`, `events` and `modern_contrast` still name Possidius, but they are unvoiced, so they are not a breach. I also read the current voiced text of every round-2 edit: the five force descriptions and one force name, three gravities, the contested claim, `term.grace`, `voice_craft` (identity, guard, source_anchor and entries), and `world_core` (cautions 1-15, thinness, thin_topics). Last, I read the bridge lines of `figure.augustine` and `figure.possidius` and the `ambient.church-administrative-objects` detail. Apart from the above, round 2 introduced nothing wrong, unsupported or breaching.
