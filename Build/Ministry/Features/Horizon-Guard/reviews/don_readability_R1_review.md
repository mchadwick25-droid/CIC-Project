# don: readability pass (regate), review round 1

- World: don
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 17 fields listed for don in the readability pass, `git diff HEAD -- records/don`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/don.md`.
- Verdict: **PASS** (no findings)

## Checks run

1. `python -m engine.m10.cli regate don --base origin/main` prints `regate don: PASS`. The notes it prints are fields unchanged from the base.
2. `scan.py don` prints total 0.
3. Each of the 17 fields was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| don.dw.becoming-one-of-us | positions[4] | Kept. The laity's reluctance (now "dislike of rebaptizing"), the bishop who named fear, and the hostile channel all stay. |
| don.dw.the-word-catholic-and-no-door-today | positions[3] | Kept. |
| don.dw.written-by-our-opponents | positions[1] | Kept. "exactly four", short or occasional, and the verbatim transcript all stay. |
| don.force.conference-of-carthage-verdict | description | Kept. 411, Marcellinus, 279 against 286, Emeritus, "we cannot say", 405-406 and the Vandal end all stay. |
| don.force.sustained-purity-and-rebaptism | description | Kept. |
| don.force.sustained-purity-rebaptism-practice | description | Kept. traditio, Felix of Aptungi and Majorinus stay. |
| don.gravity.parallel-hierarchy | description | Kept. |
| don.gravity.parallel-institutional-hierarchy | description | Kept; the same text as parallel-hierarchy, as at HEAD. |
| don.gravity.principled-refusal-vs-pragmatic-recourse | description | Kept. The Latin retort, Optatus Book III, 313, 361, the 390s and the relatio stay. "No text of ours calls these acts a tension" keeps the limit. |
| don.gravity.purity-rigor-vs-institutional-reception | description | Kept. 393, Bagai 394, Cebarsussi stay. |
| don.gravity.rebaptism-boundary-marking | description | Kept. The 419 canons, Petilian, Cyprian stay. |
| don.gravity.refusal-against-recourse | description | Kept; same text as principled-refusal, as at HEAD. |
| don.gravity.rigor-against-reception | description | Kept; same text as purity-rigor, as at HEAD. |
| don.craft.fidelis-voice | flavor_notes[consistency-pressure].note | Kept. "undissolved" is cut, but "in the same breath" and "does not feel that as contradiction" still hold the exception open. |
| don.craft.fidelis-voice | identity | Kept. 311 or 312, 439, "we, our, among us" and the no-biography line stay. |
| don.core.donatism | cautions | Kept. All ten cautions keep their rule. CTh 16.5.52, the ten ranks fined in silver, agonistici, the two homonym pairs, and the three turns to imperial power all stay. |
| don.core.donatism | thinness | Kept. Optatus and Augustine, Deo laudes, the numerical-majority point, the two women and the Macarian gap all stay. |

## Notes (not findings)

- No later knowledge or modern term came in. "this world" and "outside forces" in `thinness` were there at HEAD ("this world's own external forces"), so this pass did not bring them in.
- cautions 1 says "The documents added to Optatus sit inside it too", where "it" points back to "how few hands wrote our record". It reads a little loosely, but the meaning is clear in context.
