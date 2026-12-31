# hal: readability pass (regate), review round 1

- World: hal
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 19 fields listed for hal in the readability pass, `git diff HEAD -- records/hal`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/hal.md`.
- Verdict: **PASS** (no blocking findings; one minor finding with a replacement)

## Checks run

1. `python -m engine.m10.cli regate hal --base origin/main` prints `regate hal: PASS`. The notes it prints are fields unchanged from the base.
2. `scan.py hal` prints total 0.
3. Each of the 19 fields was read against its HEAD text.

## The coordinator's check: hal.dw.church-failure

The pass changed only `positions[1]`: "we both used power against fellow Christians and felt it from them, and our writings show both without calling them equal". It describes, and it judges nothing. "Without calling them equal" keeps the R1 intent ("without making them equal") against the old build word "symmetry-making". No later moral verdict is spoken in the world's voice. The other positions and the `text` were not touched by this pass. Their only changes since origin/main are the earlier sweep's ("in our writings", "in sharp writing"), which were reviewed in hal R1 to R3.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| hal.contested.chronology | claim | Kept. Every date stays, with "c." on 347. |
| hal.contested.origenist-substance | claim | Kept. All three of Origen's disputed teachings stay. "universal restoration" is put plainly. |
| hal.contested.paula-jerome-relationship | claim | Kept. "as Jerome's own account presents it" stays. |
| hal.dw.church-failure | positions[1] | Kept; see above. |
| hal.dw.inner-life | positions[2] | Kept. |
| hal.dw.one-church | positions[0] | Kept. "one church for all" stands for "universal". |
| hal.dw.practices | positions[0] | Kept. |
| hal.dw.was-jesus-god | positions[1] | Kept. |
| hal.dw.was-jesus-god | positions[2] | Kept. |
| hal.force.augustine-dispute | description | Kept. Oea, Jonah and the Septuagint stay. |
| hal.force.jerome-arrival | description | Kept. |
| hal.force.pagan-backlash | description | Kept. "real judgment" becomes "harsh judgment". The mockery and hostility that follow support it. |
| hal.force.pelagian-attack | description | Kept. "Deaths were reported" keeps the hedge. |
| hal.force.roman-ascetic-movement | description | Kept. |
| hal.gravity.ascetic-renunciation | description | Kept. |
| hal.gravity.hebraica-veritas | description | Kept. The question of how well Jerome knew Hebrew stays separate. |
| hal.gravity.patronage-authority | description | Kept. "We lived that twice" stays. |
| hal.voice.craft | characteristic_concerns[4] | Kept. |
| hal.core.hieronymian | horizon | Minor finding 1. |

## Findings

| # | field | severity | problem | replacement |
|---|---|---|---|---|
| 1 | hal.core.hieronymian `horizon` | minor | The pass cut the field into many short sentences, down to FK 6.9 where 10 is the ceiling. "It includes" now runs four times, and "Those lines are Eustochium's and Jerome's. They end within a few years of each other." is chopped up only to hit the score. Two words also changed for the worse. "the network of aristocratic Roman women" lost "network", and the letter network is this circle's own shape. "Fabiola's charitable foundations" became "the charity Fabiola founded", which turns several foundations into one and can read as the virtue. | "Bethlehem and Rome, c. 382-420 CE. This is the ascetic and literary life around Jerome's work on scripture. It is also the network of noble Roman women who kept that work going and were shaped by it. It takes in Marcella's household on the Aventine, the monasteries of Paula and Eustochium at Bethlehem, and the charities Fabiola founded in Rome. The circle begins when Jerome arrives in Rome and joins Marcella's ascetic circle, which was already there. It ends when the two lines of leadership at Bethlehem, Eustochium's and Jerome's, both end within a few years of each other. For most of these years there are two centers. One is Bethlehem, the double monastery and hostel for pilgrims. The other is Rome, the Aventine circle, a center of its own for counsel on scripture. Letters, dedications, and patronage across the sea held them together. In the last ten years only Bethlehem is left." (FK 8.0, FRE 60.4) |

Finding 1 is minor. Nothing in the field is false. It should be applied, but it does not hold the world.
