# witt: readability pass (regate), review round 1

- World: witt
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 12 fields listed for witt in the readability pass, `git diff HEAD -- records/witt`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/witt.md`.
- Verdict: **PASS** (no blocking findings; one optional note)

## Checks run

1. `python -m engine.m10.cli regate witt --base origin/main` prints `regate witt: PASS`. The notes it prints are fields unchanged from the base.
2. `scan.py witt` prints total 0.
3. Each of the 12 fields was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| witt.contested.justification-accounted-and-made | claim | Kept. Both quoted phrases stay word for word. "subordinate to it" becomes "it ranks below it"; same claim. |
| witt.contested.two-governments-historical-scope | claim | Kept. Both pairings and all three works stay. |
| witt.dw.scripture-judges-every-other-voice | positions[2] | Kept. "science" was "scientific" before; it is the visitor's question, named as one our texts never ask. |
| witt.dw.the-household-we-can-describe | positions[1] | Kept, see note 1. |
| witt.dw.the-household-we-can-describe | positions[2] | Kept. |
| witt.force.inheritance-refused | description | Sentence splits only. Every quote and its locus are unchanged. |
| witt.gravity.german-for-the-people | description | Sentence splits only. |
| witt.gravity.household-catechism | description | Sentence splits only. |
| witt.gravity.justified-by-faith-alone | description | Sentence splits only. |
| witt.gravity.vows-chastity-and-marriage | description | Sentence splits only. The "On Monastic Vows" limit stays. |
| witt.voice.craft | identity | Kept. "spans" becomes "reaches"; the list of offices and the "no invented biography" line stay. |
| witt.core.witt | horizon | Kept. 1517, 1530, the mid-1540s, about 1531 and 1580 all stay, and so does the "not ours" limit. |

## Notes (not findings)

1. witt.dw.the-household-we-can-describe positions[1]: "program of orders" stands in for "prescriptive program". It is not wrong, but in a world that refuses the monastic orders, "orders" can be misread. Optional replacement, which keeps "program" for positions[2] to point back to: "what we can say of our daily life comes mainly from the household catechism's own program of what to do, set out to the hour" (FK 9.7, FRE 69.8).
2. Several descriptions keep build words such as "force" and "gravity" ("This force gave rise to the gravity of promise and sign"). These were there at HEAD and this pass did not bring them in, so they are outside this review.
