# Fault rate of the unverified texts

Proposed work for Mark's review. Nothing live was changed.

These are the rates after the independent review. **All are minimums.**

| Group | Rated | Texts with a fault | Rate, 95% range | Texts with a major fault | Sentences checked, about |
|---|---|---|---|---|---|
| People profiles | 30 of 250, at random | 3 | 10% (3 to 26) | 1, or 3% (1 to 17) | 420 of 840 |
| Traditions | 18 of 24 sampled, by era | 7 | 39% (20 to 61) | 3, or 17% (6 to 39) | 100 of 348 |
| Councils | all 12 | 1 | 8% (1 to 35) | 1, or 8% (1 to 35) | 108 of 380 |

No blocking fault was found. The groups are not added together.

**My own first count was too low.** I had reported 6 traditions and no council. The reviewer reread 13 of the 51 texts I had passed and found two faults I missed: Dvin, and Cyril and Methodius. The other 38 have not had a second reading, so more faults are likely.

## What was found

- **People:** Marcion's gift was probably two hundred thousand sesterces, not two hundred (W4-048, major). Columba did go back to Ireland (049). Leo sent his envoys in June, not July (050).
- **Traditions:** The Byzantine patriarch is said to sign the union of Florence nearly a month after his death (051, major). The Prussian king is said to order in 1817 a union he wrote he would not force (052, major). Alfred's order of events is reversed (053, major; 054). The Maronite union (055), the Panama delegates (056) and the voyage to Tonkin (057) have wrong dates or numbers. Cyril and Methodius did not go to Rome to argue: the pope sent for them (060, found by the reviewer).
- **Councils:** The Dvin page says Kyrion's letters are lost. Three are in the Library, in his own voice (059, major, found by the reviewer).
- **Outside the rate:** Cluny's great church is a century too early (058). It is **not settled**: it rests on general knowledge, and neither I nor the reviewer opened a source.

The reviewer confirmed 048 to 057, two of them (051, 056) with changes of wording that are now made. Replacement sentences are in `../corrections/Corrections.md`. For 051, 052, 054 and 059 the same fault stands in another field, and the entry says where.

## Not rated

Six traditions had no source here that could test them. The Romanian, Philippine and Liturgical Movement entries name books the Library does not hold. The Kollyvades, Cluny, and Zurich and Geneva entries name none.

## What the numbers can and cannot carry

- **They are floors.** Many sentences were not reached, and a fault may sit in one of them. `tally.csv` gives each text's count.
- **The sentence counts are approximate.** They were made by hand, from the source passages seen in this pass.
- **Main text only.** The card, the legacy lists, the council records and the timelines were not checked, except where a fault repeats there.
- **The traditions sample leans on purpose** toward eras 4 and 7 to 10, at three each. It is not weighted back, so 39% is the rate of the sample, not of the whole tree. Traditions that already had a finding were left out of the draw.
- **Many checks rest on a translation,** in English, Latin or French.
- Six sentences of one tradition were left out because they depend on a matter under blind review.

## Files

`draw_sample.py` draws the sample from `frame.csv` with seed 20261225. `sample.json` is the draw. `evidence.py` writes `evidence.csv`, the source lines behind the checks. `tally.py` writes `tally.csv` and `rates.json`.
