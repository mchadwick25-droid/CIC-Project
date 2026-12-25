# W4d summary: the tradition texts of the Church Family Tree

**Result.** I read all 329 published tradition texts that W4 had not already source-checked. For 203 of them I could check at least one sentence. Of those 203, **34 have a fault (17%, range 12 to 22) and 15 have a serious one (7%, range 5 to 12)**. There are 41 findings: 4 blocking, 14 major, 23 minor. Two were already in the gap log. Nothing live was changed, and no one has reviewed this work. The other 31 traditions were left out: W4 had covered 24, and 7 have no text yet.

## The four blocking faults

| No. | Text | The page says | The evidence |
|---|---|---|---|
| 011 | Ethiopia after Aksum | Its bishops kept coming from Alexandria | The link broke for six patriarchs in the 10th century (Renaudot) |
| 015 | Kongo to 1650 | We are not told what came of Afonso’s plea against the slave trade | His next letter tells us: a law to police the trade (Paiva Manso) |
| 033 | Kongo after 1650 | Queen Njinga’s return to the church “is not shown” in the text read | Cavazzi, the book cited, tells it at length |
| 023 | Georgia | Queen Shushanik was beaten to death | The tree’s own story says she died in the seventh year of prison. **No outside source was opened** |

**Major:** Nubia’s 360 slaves a year left out (010, 024); Afonso’s own gifts of slaves (016); al-Mahdi’s torture of Christian Arabs (009); a queen’s attack on Ethiopia’s churches, reported at the time (012); the Bogomils’ surviving book (025); Priscillian and Saragossa (001); Chrysostom’s sermons (004); Gregory’s Pastoral Rule (007); Döllinger and the Old Catholics (020); the Czech order of events (029); the revivals in Wales and Mukti (037, 038, already logged); the prison terms of Wang Mingdao and Watchman Nee (039, from general knowledge).

## Rates by era

| Era | Read | Rated | Any fault | Serious fault | Sentences checked |
|---|---|---|---|---|---|
| 1 | 19 | 9 | 0 | 0 | 19 of 601 |
| 2 | 21 | 18 | 5 (28%) | 2 (11%) | 68 of 274 |
| 3 | 16 | 14 | 5 (36%) | 3 (21%) | 32 of 166 |
| 4 | 19 | 16 | 5 (31%) | 4 (25%) | 32 of 179 |
| 5 | 25 | 18 | 3 (17%) | 0 | 33 of 144 |
| 6 | 22 | 19 | 0 | 0 | 47 of 250 |
| 7 | 33 | 24 | 5 (21%) | 2 (8%) | 95 of 282 |
| 8 | 47 | 33 | 4 (12%) | 1 (3%) | 99 of 687 |
| 9 | 59 | 36 | 3 (8%) | 1 (3%) | 70 of 535 |
| 10 | 68 | 16 | 4 (25%) | 2 (12%) | 25 of 142 |
| **All** | **329** | **203** | **34 (17%)** | **15 (7%)** | **520 of 3,260 (16%)** |

Texts that show no sources: 76 rated, 17 with a fault (22%), 8 serious (11%).

## How far to trust this

- **The rates are floors.** About five of every six sentences in the rated texts were not checked. A text with no finding is not a clean text; era 1 is the plainest case.
- W4’s 7 in 18 came from a random sample checked more closely, so the two rates should not be compared.
- Counts of sentences checked are my estimates by hand. Many checks used an English or French translation, not the original.
- **126 texts were only read, not rated.** 64 texts name a source they still need (`tally.csv`, `needs_source`).
- 28 corrections rest on a source opened in the Library. The other 13 are marked `examined` and need a source before release.

## Left out, not counted as faults

- The Carolingian main text does not mention the forced baptism of the Saxons; its story does.
- Canudos does not mention the killing of prisoners, and the Romanian Greek Catholic text does not mention its jailed bishops (both from general knowledge).
- The Cape Dutch Reformed page says openly that it does not tell of churches divided by race.

**Leave alone, they are strong:** the Luciferians, China’s mission-born churches, New France, English Unitarianism, the imperial-juridical church, the Kirishitan.

## Next step

Have someone independent check the four blocking corrections, opening a source for 023. Then take the major ones, starting with slavery and persecution. A changed text that has a recording will need a new one. The exact wording, and each place the same fault repeats, is in `Corrections.md`. Evidence is in `findings.jsonl` and `examined-correct.jsonl`. `scripts/build.py` rebuilds everything except this page.
