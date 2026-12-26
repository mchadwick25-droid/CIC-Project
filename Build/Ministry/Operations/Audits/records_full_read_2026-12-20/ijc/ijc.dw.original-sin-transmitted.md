Sentences read: 19 | supported+fair: 18 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# ijc.dw.original-sin-transmitted

## Changes
1. `positions[2]`. OLD: "this is stated in passing. It is the settled premise of an argument about Christ against Eutyches. It is not a treatise on sin in its own right. Our engagement with it is real but occasional". NEW: "this is stated in passing. It is the settled premise of an argument about Christ against Eutyches. It is not a treatise on sin in its own right". Class: stretch (frequency "occasional" said of the whole world). Augustine's City of God, which has an ijc source record, treats inherited sin at length: XIII.14 (cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 24330-24345), "man, being of his own will corrupted, and justly condemned, begot corrupted and condemned children. For we all were in that one man"; XVI.27 (lines 31218-31237), infants "born in sin, not actual but original". The sentence was cut; the rest of the line, about this letter, stands.
2. `use_note.status` reviewed to provisional.
3. `sources`: Leo Ep. LIX.4 locus given exact lines; added `ijc.source.augustine-city-of-god` (XIII.14, XVI.27; `kind: vendored`; license `public-domain` copied from existing entries), which also carries `positions[0]` ("prior to and apart from any individual's own act"), a point Leo's letter does not itself state.

## Checked and left as it is
- `text`, every sentence: Leo, Ep. LIX.4 (cic/texts/npnf212_leo-great-gregory-great.xml, lines 7396-7410): "such was the state of all mortals resulting from our first ancestors that, after the transmission of original sin to their descendants, no one would have escaped the punishment of condemnation, had not the Word become flesh and dwelt in us"; then Romans 5 and 1 Corinthians 15 ("as by one man's disobedience many were made sinners ... as in Adam all die, so also in Christ shall all be made alive"). "twice over" fits the two Pauline passages. "a second Adam" is fair synthesis of the Adam and Christ pairing Leo quotes.
- "against Eutyches": Letter LIX itself does not name Eutyches; it writes against those at the Ephesus council who "deny that the only-begotten Son of God took our nature's true Manhood" (lines 7262-7275). Leo's Tome (Ep. XXVIII, same source) names Eutyches as holding that denial, so I graded it fair and left it.
- `positions[0]`: City of God XVI.27 as above. `positions[1]`, `tensions[0]` (the letter states the premise, not the full system; "transmission of original sin" matches line 7399), `use_note.means`, `not_for`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Leo's anti-Eutychian correspondence states the doctrine of inherited
guilt explicitly, in Pauline terms, as a premise the wider Christological
argument depends on (file line 7398). ijc.limit.later-questions covers
the one question this record does not reach: sola fide as a
Reformation-era formulation.
```

## Not settled
- Dates: `use_note.means` "Leo's 449 letter" and `use_note.years` 449 (year from the standard chronology; the letter's text refers to the recent council at Ephesus but gives no year). Left as they are.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part1_2026-12-20.md`.

- Finding 5 (blocking), applied as worded.
  - Removed `sources` entry: `ijc.source.augustine-city-of-god`, locus "City of God XIII.14 (we all were in that one man; condemned man begot condemned children; npnf102 lines 24330-24345); XVI.27 (infants born in sin, not actual but original; npnf102 lines 31218-31237)", license public-domain. Why: the source record (line 17) limits it to Book V.24-26 and XIX.17; its body: "NOT DRAWN ON HERE. The other twenty books".
  - No spoken field changed. `positions[0]` ("prior to and apart from any individual's own act") rests as fair synthesis on Leo, Ep. LIX.4, `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7397-7400: "such was the state of all mortals resulting from our first ancestors that, after the transmission of original sin to their descendants, no one would have escaped the punishment of condemnation, had not the Word become flesh". The earlier cut of "Our engagement with it is real but occasional" stands.
- `retrieval.retrieve_when` (infant baptism lines): the review gives no fix; left.
- R15 (dates "Leo's 449 letter", years 449): for the lead; left.
- Dates restored: none listed.

### Possible widening for the project lead
- `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml` lines 24330-24345 (City of God XIII.14) and lines 31218-31237 (XVI.27): inherited sin from Adam; infants born in original sin.
