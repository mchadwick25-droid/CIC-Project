# Review 5, second part: W4e, the people profiles

Reviewed: branch `claude/overnight-w4e` at `540e0c6a`. I checked all 18 findings, plus 12 profiles the worker had passed.

**Result.** The four serious findings are all real, and three keep their severity. **16 of the 18 replacements can be used as written. One should not be used (017 Olympias), and one belongs on another page (012 Pliny).** The profiles are strong: in 12 passed profiles I found one fault, a minor one.

## The four serious findings, all in stories

| No. | My verdict |
|---|---|
| 001 Fabiola’s Hospital | **Confirmed, blocking.** Jerome (Letter 77) says that not even a prostitute or a common slave could have put up with her husband’s faults, and that he will not recount them. “Violently abusive” is invented. |
| 002 Hermenegild | **Confirmed, major.** Gregory had it “of many which came from Spain”. |
| 003 Confessors of Tipasa | **Confirmed, major.** Procopius says that they were still going about the capital in his time, not that he met them. |
| 004 Moses the Ethiopian | **Real, but minor.** “Runaway” is wrong and 405 has no source. But Moses answers the raiders with “those who take the sword shall perish by the sword”, so the teaser’s reason for his death is a fair reading. |

## Minor findings that need care

- **017 Olympias: do not use the replacement.** It drops her exile to Nicomedia and keeps only Sozomen’s Cyzicus. The page should give both. My wording is in `W4e-verdicts.jsonl`.
- **012 Pliny.** The profile is true as it stands. The tradition text, which adds “to death” to his words, is the one to correct.
- **011 Milan.** The worker had no source. Ammianus has one: the emperor was still at Trier that winter.
- **010 Ignatius.** I found only a general reference for 1535. Open a better source before release.

## The rate I would stand behind

| | Worker | My estimate | Range |
|---|---|---|---|
| Any fault in a profile | 3% | **about 10%** | 4 to 37% |
| Serious fault | 0% | **about 2%** | 0.4 to 12% |

- **Any fault.** The worker’s own faults come to 6 of 228 once Pliny is set aside. One of the 12 passed profiles also has a fault. I applied that share to the rest.
- **Serious fault.** None in my 12. W4 found 1 in its random 30, so together that is 1 in 42.
- The earlier sample of 30 also gave 10%. **The worker’s 3% is too low; 10% is the safer figure.** The range is wide because 12 is a small sample.
- Almost every fault is one of certainty: a claim that is too absolute, or a dispute not told. I found no invented fact in a profile. **The stories need the next look, not the profiles.**

## The fault the worker missed

**Cyril and Methodius.** The page says that the Life of Clement was written “a generation or more later”. The work carries the name of Theophylact, who died in 1107, and its authorship is disputed. Mark ruled on 2026-11-15 that this dispute is to be told. The page gives one side as fact.

## Limits

- I read the main text of all 12 profiles in full, 364 sentences by the worker’s count. I matched about 60 facts in them to a source, at least two in every profile. The rest were read with judgment.
- The scan of Dorotheus is too poor to confirm two of his scenes. I did not find two details in the sources: Bonaventure’s election and Wesley’s count of 1791.
- Polycrates, Polycarp and Irenaeus were left out of the draw because of the Easter hold.
- Seed `20261225`: one profile from each of the 8 eras, then 4 from the rest (`scripts/W4e_sample.py`).
