# W4d summary: the tradition texts of the Church Family Tree

**Result, as reviewed.** The best estimate is that **about 28% of these texts have a fault (range 20 to 48%) and about 12% have a serious one (7 to 31%)**. Both figures are rough. They come from the independent review (`review5`), which checked all my findings and 15 texts I had passed. My own check found less, 17% and 7%, because it covered only about one sentence in six.

I read all 329 published texts that W4 had not covered, and could check at least one sentence in 203. There are now **43 findings: 2 blocking, 15 major, 26 minor**. The reviewer found all 41 of mine real, lowered four grades, and found two faults I had missed. Two findings were already in the gap log. Nothing live was changed.

## The two blocking faults

| No. | Text | The page says | The evidence |
|---|---|---|---|
| 011 | Ethiopia after Aksum | Its bishops kept coming from Alexandria | The link broke for six patriarchs in the 10th century (Renaudot) |
| 033 | Kongo after 1650 | Queen Njinga’s return to the church “is not shown” | Cavazzi, the book cited, tells it at length |

**Major, on slavery and persecution:** Afonso’s law on the slave trade (015) and his own gifts of slaves (016); Nubia’s 360 slaves a year (010, 024); al-Mahdi’s torture of Christian Arabs (009); Coptic Christians forced to become Muslims around 700 (042, found by the reviewer); how Queen Shushanik died (023); a queen’s attack on Ethiopia’s churches (012).

**Other major:** 004, 007, 025, 029, 037, 038, 039.

## What changed after the review

- **Grades:** 015 and 023 went from blocking to major, 001 and 020 from major to minor. Both grades are kept.
- **Do not use my first wording for 020, 023 or 029.** It would have added new errors. `Corrections.md` gives a corrected one.
- **Wording:** the 8 replacements the reviewer wanted changed are changed, with the repeats I had missed. I also smoothed others that sounded clipped, and took two details out of 028 because its new source does not have them.
- **Sources:** 9 of the 13 findings without one now have one. Six findings are still marked `examined`: 021, 032 and 039 need a better source, 043 rests on the page itself, and 026 and 036 need none.
- **The changed wordings have not been checked a second time.**

## Faults found so far, by era

These are the least there can be, not the estimate above.

| Era | Read | Rated | Any fault | Serious fault | Sentences checked |
|---|---|---|---|---|---|
| 1 | 19 | 9 | 0 | 0 | 19 of 601 |
| 2 | 21 | 18 | 5 (28%) | 1 (6%) | 68 of 274 |
| 3 | 16 | 14 | 5 (36%) | 3 (21%) | 32 of 166 |
| 4 | 19 | 16 | 6 (38%) | 5 (31%) | 32 of 179 |
| 5 | 25 | 18 | 3 (17%) | 0 | 33 of 144 |
| 6 | 22 | 19 | 1 (5%) | 0 | 47 of 250 |
| 7 | 33 | 24 | 5 (21%) | 2 (8%) | 95 of 282 |
| 8 | 47 | 33 | 4 (12%) | 1 (3%) | 99 of 687 |
| 9 | 59 | 36 | 3 (8%) | 0 | 70 of 535 |
| 10 | 68 | 16 | 4 (25%) | 2 (12%) | 25 of 142 |
| **All** | **329** | **203** | **36 (18%)** | **14 (7%)** | **520 of 3,260** |

A text with no finding is not a clean text. 126 texts were only read, and no rate covers them. 64 texts name a source they still need (`tally.csv`). Counts of sentences checked are estimates by hand, and many checks used a translation.

## Left out, not counted as faults

- The Carolingian main text does not mention the forced baptism of the Saxons; its story does.
- Canudos does not mention the killing of prisoners, nor the Romanian Greek Catholic text its jailed bishops (both from general knowledge).
- The Cape Dutch Reformed page says openly that it does not tell of churches divided by race.

## Next step

Put 011 and 012 in together, since both use the same letter, then 033, then the slavery and persecution group. Read each aloud on its page first. A changed text that has a recording will need a new one. Wording is in `Corrections.md`, evidence in `findings.jsonl`. `scripts/build.py` rebuilds everything except this page.
