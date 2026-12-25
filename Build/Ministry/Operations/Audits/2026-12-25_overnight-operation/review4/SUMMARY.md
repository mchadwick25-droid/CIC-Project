# Fourth review: W1e (rzg, witt) and W1d (ijc, hal, pahc)

Proposed work for Mark. Nothing here is approved. Reviewed: W1e at `6ec22d4e` and W1d at `725d5d2b`. Details: `verdicts.jsonl`, `controls.jsonl`, `counts.json`, `sample.md`.

## The answer
**About one record in five has a serious fault. About two in five have some fault.** The workers' faults are real: I found no false alarm among the 77 serious findings. But 22 of the 77 are minor, not serious.

| | Records | Worker: serious | I confirm: serious | New mistakes | Repeats | Any fault |
|---|---|---|---|---|---|---|
| rzg | 31 | 13 (42%) | 10 (32%) | 8 | 2 | 21 (68%) |
| witt | 102 | 23 (23%) | 18 (18%) | 9 | 9 | 36 (35%) |
| **W1e** | **133** | **36 (27%)** | **28 (21%)** | **17** | **11** | **57 (43%)** |
| ijc | 32 | 10 (31%) | 5 (16%) | 2 | 3 | 14 (44%) |
| hal | 53 | 16 (30%) | 12 (23%) | 8 | 4 | 19 (36%) |
| pahc | 37 | 15 (41%) | 10 (27%) | 6 | 4 | 18 (49%) |
| **W1d** | **122** | **41 (34%)** | **27 (22%)** | **16** | **11** | **51 (42%)** |

- "Repeats" are records with a mistake already found in another record. Counting each mistake once, 33 are new in 255 records (13%).
- **Any fault is a floor.** I checked 12 of the 31 minor findings: 11 hold, and one rests on W1c work that I did not reopen. In 24 records passed as sound I found two faults, one serious (below). That is too few to work out how many more were missed.

## Is W1d's 34% real, stricter grading, or repeats?
**Mostly stricter grading, then repeats.** Grading takes it from 34% to 22%. Leaving out repeats takes it to 13%.

**Compared with W1c's random sample (9 of 60, 15%, likely range 8 to 26%): no real difference.** Both 21% and 22% sit inside that range. The sample and these two batches together make up all 315 records that W1c had left unopened. The combined rate is **64 of 315, about 20%**.

## Severity
| | Checked | Confirmed | With changes | Severity lowered | Not a defect |
|---|---|---|---|---|---|
| W1e blocking | 1 of 1 | 1 | 0 | 0 | 0 |
| W1e major | 35 of 35 | 22 | 5 | 8 | 0 |
| W1d blocking | 3 of 3 | 1 | 0 | 2 (to major) | 0 |
| W1d major | 38 of 38 | 21 | 3 | 14 | 0 |

I used the second reviewer's scale. A stale note about the Library, a true sentence that leaves out a witness, or a passing plural is minor.

## Correct these first
1. **`witt.demo.someone-like-me`** (W1e-022, blocking) and `witt.core.witt`. "We did not drive anyone toward it by force" is false. In 1529 Luther wrote that people who refused to learn should get no food or drink from parents and employers, and be told that the government would banish them. Both candidates are sound.
2. **`hal.force.pagan-backlash`** (W1d-001, blocking). Jerome says that the attackers were Christians. Sound.
3. **`witt.term.images`, which the worker passed as correct.** It forbids "a claim that Wittenberg smashed images". The volume it cites says that in 1522 a crowd "tore images and pictures from the walls and burned them up". I grade it major. It has no candidate.
4. **`pahc.demo.center-coming-to-belief`** (W1d-037). A visitor who cannot believe can hear of Theophilus, who once could not either. Sound, with a good guard.
5. **`rzg.limit.marburg-bolsec-perrinist-narrative`** and `rzg.force.bolsec-controversy` (W1e-002, 003). Bolsec's own requests from prison survive.

## Candidates to hold back
| Candidate | Why |
|---|---|
| W1d-006 `hal.dw.sin-grace` | Turns a rebuke into a welcome. Jerome's "examine himself" is aimed at married people who come to communion the day after sex. |
| W1d-024, 025, 026 (Damasus) | They remove true history. The Library's Book of the Popes says that he marked the saints' graves "with verses". Mend the citation instead. |
| W1d-038 `pahc.demo.becoming-one-of-us` | Hermas's people draw back from chastity, not from fear. It does not fit a frightened visitor. |
| W1e-038 confession | "No one came" is too strong. The source says "not usual". |
| W1e-039 conscience | The short meaning still says "not a guide", and one line leans on the Worms answer that the core bars. |
| W1e-041 martyr, 043 prayer | The old false claim is still in another field. |

Six more need one small change: W1e-011, 027 and 035, and W1d-021, 029 and 041. The exact change is in `verdicts.jsonl`. The other 60 I checked are sound.

## Guards
- **None is dropped.** Of W1e's six reworded guards, all six are sound: Melanchthon, conscience, free will, martyr, the pope, and the radicals. The one on the pope is better than the old one.
- W1d's three reworded guards are sound.
- W1e-027 cites a letter in which Luther blames the Jews for his illness. Narrow the citation.

## Do the sources belong to these worlds?
Yes, with three notes. The map row for Calvin's volume 8 covers Servetus, not Bolsec's trial, so it needs a new row. The Homoian texts belong to other worlds, and the candidate rightly does not voice them. Augustine is an outside witness for ijc, so W1d-021 must not say "not yet one of us".

## What the workers get wrong
- **Omission graded as falsehood.** This is behind most of the 22 I lowered.
- **Half-finished corrections** (W1e-035, 041, 043), the same habit W1c had.
- **A quotation taken without its setting** (W1d-006, 038).
- **W1d's minor findings** repeat the problem where the record's own words should stand.

## Limits
- W1d-027 and 028 rest on the second review; I did not reopen those sources.
- I read passages in context, not whole works. The Homoian Latin I saw only at its headings, as the worker did.
- I saw each finding's title and line numbers before its source, and sometimes had the worker's reasoning for one record open while reading the next.
- Not checked: 20 minor findings (one of them, W1e-058, is outside the rates), the W1c-sample wording that both workers carried over (except two guards), and the 123 other records passed as sound. I did not rerun the gates.

## W1b: the last pieces (`ea788c49`)
Ten findings, four final texts and three restored guards. Details: `verdicts-w1b.jsonl`.

- **`gallic.story.paesius-and-john` (161) is confirmed as major.** In the Latin the abbot John asks, so the hermit Paesius says the sun never saw him eating, and John says it never saw him angry. The record swaps them. The draft is sound; three notes in it still describe the old quotation.
- **156 is confirmed as major, 157 is lowered to minor.** Public penance went on in Augustine's church. Record 157 already carries a guard that says so.
- **158 to 160 and 162 to 165** are all real and minor. In 159 the old claim is still in one line.
- **Final texts:** 092, 093 and 106 are done. 104 needs one guard, against saying that the emperor's policy drove the reception.
- **The three guards** are back and sound. `don.dw.not-a-death-wish` is rightly held for Mark.
- **Slip to fix:** the draft for 156 has `license: public-domain []`.

With these, W1b's serious faults come to 15 of 103 for lpc (15%) and 16 of 156 for gallic (10%). Don stays at 73 of 153 (48%), from the first review.
