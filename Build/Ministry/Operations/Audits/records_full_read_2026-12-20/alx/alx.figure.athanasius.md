Sentences read: 7 | supported+fair: 5 | stretch: 1 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# alx.figure.athanasius

Read whole. An earlier pass had already removed this record's body and added the Festal Index locus; its current text was the starting point.

## Changes
- `bridge_line`: OLD "through some forty-five embattled years"; NEW "through some forty-six embattled years". Class: CONTRADICTED (span). Decided by Socrates, Ecclesiastical History IV.20 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13310-13322): "departed this life in the second consulate of Gratian and Probus, having governed that church amidst the greatest perils forty-six years". The record's own `dates.died` already carries this "forty-six years"; the bridge line now agrees with it. Locus already in `sources` (IV.20, npnf202 lines 13310-13322).

## Checked and left as it is
- `bridge_line` "held the line drawn at Nicaea": fair; De Decretis is a defense of the council's definition (e.g. ch. 27, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 28646-28660, citing what "the Bishops in the Council said").
- `bridge_line` "embattled": Socrates IV.20 "amidst the greatest perils" and "so many and such severe conflicts". Supported.
- `bridge_line` "wrote the treatise on the Word made flesh": De Incarnatione, in sources. Supported.
- `dates.died`: the Socrates quotation matches the vendored text (lines 13312-13321). The editor's 371 reading is named as an editor's. Left.
- `dates.floruit` "five times sent away or made to flee": stands on the Festal Index locus already added by the earlier pass.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text (already empty).

## Not settled
- Dates: `born` "c. 296-298 (traditional date)" and `floruit` "bishop 328-373" rest on the standard chronology. Left under the dates rule.
- `dates.floruit` "the dominant late-horizon voice" is a ranking (stretch). It sits in a dates field, which this assignment does not let me change. The lead may wish to soften it.

## Round 1 review fixes

Review: alx_full_read_review_round1_part9_2026-12-20.md.

- Finding 1 (non-blocking), `bridge_line`. Applied in other words. Old: "the bishop who held the line drawn at Nicaea through some forty-six embattled years, and wrote the treatise on the Word made flesh". Reviewer's wording ("through what later tellers count as forty-six embattled years") scored Flesch-Kincaid 10.5, over the grade 10 ceiling. New: "the bishop who held the line drawn at Nicaea through what later tellers count as forty-six hard years, and wrote the treatise on the Word made flesh" (FK 9.7, FRE 75.7). "Hard" stands on the same passage's "amidst the greatest perils". Passage: Socrates, Ecclesiastical History IV.20, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13310-13322: "departed this life in the second consulate ... of Gratian and Probus, having governed that church amidst the greatest perils forty-six years." Socrates writes after the window, so "later tellers" is right. The Socrates `sources` locus was given its words and full path in the record's own long-locus style.
- Ruling on `dates.floruit` "the dominant late-horizon voice" (STRETCH, ranking): a `dates` field. Not applied; left for the lead.
- Rulings on `born` and `floruit` years: dates rule; unchanged.
- Dates restored: none listed for this record.
