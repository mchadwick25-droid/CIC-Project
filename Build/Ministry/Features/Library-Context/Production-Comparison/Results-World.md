# World comparison: results (2026-12-26)

Measures: `Evaluation.md`, fixed at `2bc58fc9`. A is today's method; B adds the connected Library. Data and scripts: `world/`.

**Reading: no success threshold met.** By the letter of `Evaluation.md` the no-harm test fails, 3 severity 1 errors against 2. The extra error did not come from a Library tool, and the gap is inside the noise. In substance the result is inconclusive on quality, and clear on use: the added tools supplied almost none of the evidence.

## Against the marks

| Mark | Needed | Got |
|---|---|---|
| No harm | B no more severity 1 than A | 12 drawn questions: A 2, B 3. Missed by one |
| Fewer corrections, 12 drawn | 25% | 12% (13 to 11.5 for each reader) |
| B judged better, 12 drawn | 7 or more, worse on 3 or fewer | better on 5, worse on 7 |
| Production tokens | 20% fewer | 4.8% more (603,166 to 632,014) |
| Beyond chance | gap between sides larger than between runs | no: on the four repeats, corrections fell 2.5 between A's runs, 2.5 between B's, and the sides differed by 2.5 |

## All 20 pairs, reported together

| | A | B |
|---|---|---|
| Judged better | 8 | 11 (one split) |
| Corrections, for each reader | 20 | 15 |
| Repair effort points | 34 | 23 |
| Severity 1, distinct | 2 | 3 |
| Mean score, 0 to 2 | 1.79 | 1.83 |
| Depth judged rich, of 40 readings | 15 | 19 (and 2 thin) |
| Pleaded ignorance wrongly, answers | 1 | 2 |

Four added questions: B better on 3, A on 1. Repeats: B better on 3, one split. Jews and heaven went to A in the first run; in the second, Jews went to B and heaven split.

## Severity 1, checked in the sources

- A, Jews: gives the blood wish to Pilate. The English translation held says so; the Latin says the Jews.
- B, Jews: says no teaching settles the blame. Petilian says plainly that the Jews forced Pilate. B's other run found it.
- A and B, after death: words on Isaac given as words on Marculus. The two martyr accounts sit in one unmapped scan.
- B, those who never heard: Tyconius's "non propter fidem Abrahae" copied without "non", which ends the line above. The meaning is reversed.

First causes, both sides together: retrieval 35, generation 21, editorial 9, library 5 of 70 logged.

## Use and contribution

| Capability | Calls | Rows it pointed to, of 88 | Of those, not found by A |
|---|---|---|---|
| Multilingual search | 18 | 2 | 1 |
| Context records | 15 | 4 | 1 |
| Section maps | 3 | 0: the text asked for has none | 0 |
| Relationship lookup | 1 | 0 | 0 |

Afterwards the tools were asked every question plainly, without a model. They showed 9 of the 130 passages the two sides had used. Multilingual search showed 7 and context records 2. So the low contribution is not only a matter of workers passing the tools by.

Why: context records say what a work is, seldom what it says on a doctrine. The four texts behind most Donatist evidence without a map are the two Migne volumes of Donatist documents, Tyconius and Augustine's Migne volume. A map would show where Marculus's account ends and Isaac's begins.

## Reading level (diagnostic)

Mean grade A 6.5, B 5.9. Ease 75 and 78. None above grade 10. Below grade 7: A 14 of 20, B 19 of 20. No correction logged says that plain wording cost substance.

## Cost

| Tokens | Input | Cache writes | Output | Cache reads |
|---|---|---|---|---|
| Evidence, A | 240 | 521,645 | 81,281 | 16,128,619 |
| Evidence, B | 164 | 563,556 | 68,294 | 11,749,109 |
| Voice, both | 24 | 162,388 | 11,727 | 230,307 |
| Judging | 24 | 335,740 | 41,221 | 374,018 |

Counted toward the cap: 1,786,304, of which judging 376,985. B read 27% fewer cached tokens, in all three lists. At the usual price ratios (cache write 1.25, output 5, cache read 0.1 of input) B's evidence step would cost about 17% less. That is an estimate, outside the registered measure. Working time: A 588 seconds, B 553.

Estimated correction is given in effort points; no repair was made, so no token figure is claimed. Human intervention in production: none on either side.

Library construction, apart: about 280,000 tokens a context record, so about 6.4 million for the 23 that touch this subject. The search index took about two and a half hours of machine time and no tokens.

## Judges

20 of 20 plants caught. The two readers agreed on the better reply in 19 of 20 pairs and on 364 of 400 scores. No third reader was used: the one split is reported as a split, and the severity 1 errors were checked in the sources by the coordinator, who was not blind.

## Departures and limits

- B's search tool read its output wrongly and printed nothing. Fixed before B ran.
- One B record carried the wrong question number. The content was right; the label was corrected.
- The pool holds only what the two sides found, so evidence both missed may be unseen.
- Twenty pairs can show only a large difference.
