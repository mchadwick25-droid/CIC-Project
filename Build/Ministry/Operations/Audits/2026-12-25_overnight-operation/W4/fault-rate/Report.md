# Fault rate of the unverified texts

Proposed work for Mark's review. Nothing live was changed.

| Group | Sampled | Rated | Texts with a fault | Rate, 95% range | Texts with a major fault | Sentences confirmed or faulted |
|---|---|---|---|---|---|---|
| People profiles | 30 of 250 | 30 | 3 | 10% (3 to 26) | 1, or 3% (1 to 17) | 420 of 840, about |
| Traditions | 24, by era | 18 | 6 | 33% (16 to 56) | 3, or 17% (6 to 39) | 100 of 348, about |
| Councils | all 12 | 12 | 0 | none found | 0 | 107 of 380, about |

No blocking fault was found in any group. The three groups are not added together.

## What was found

- **People:** Marcion's gift was probably two hundred thousand sesterces, not two hundred (W4-048, major). Columba did go back to Ireland (049). Leo sent his envoys in June, not July (050).
- **Traditions:** The Byzantine patriarch is said to sign the union of Florence nearly a month after his death (051, major). The Prussian king is said to order in 1817 a union he wrote he would not force (052, major). Alfred's order of events is reversed (053, major; 054). The Maronite union (055), the Panama delegates (056) and the voyage to Tonkin (057) have wrong dates or numbers.
- **Outside the rate:** Cluny's great church is a century too early (058). That rests on general knowledge, because no held source settles it.

Replacement sentences are in `../corrections/Corrections.md`.

## Not rated

Six traditions had no source here that could test them. The Romanian, Philippine and Liturgical Movement entries name books the Library does not hold. The Kollyvades, Cluny, and Zurich and Geneva entries name none.

## What the numbers can and cannot carry

- **They are floors.** Many sentences were not reached, and a fault may sit in one of them. For the councils above all, "none found" is not "none there". `tally.csv` gives each text's count.
- **The sentence counts are approximate.** They were made by hand, from the source passages seen in this pass.
- **Main text only.** The card, the legacy lists and the timelines were not checked, except where a fault repeats there.
- **The traditions sample leans on purpose** toward eras 4 and 7 to 10, at three each. It is not weighted back, so 33% is the rate of the sample, not of the whole tree. Traditions that already had a finding were left out of the draw.
- **Many checks rest on a translation,** in English, Latin or French.
- Six sentences of one tradition were left out because they depend on a matter under blind review.

## Files

`draw_sample.py` draws the sample from `frame.csv` with seed 20261225. `sample.json` is the draw. `evidence.py` writes `evidence.csv`, the source lines behind the checks. `tally.py` writes `tally.csv` and `rates.json`.
