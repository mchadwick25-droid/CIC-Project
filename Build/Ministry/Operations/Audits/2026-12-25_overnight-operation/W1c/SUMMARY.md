# W1c summary: ijc, hal, pahc, rzg, witt

Proposed work for Mark's review. Nothing here is approved. This is the second pass, after both reviews. Details: `findings.jsonl` (each finding carries the reviewers' verdicts and what changed), `candidates/`, `random-sample-results.jsonl`, `validation.md`.

**Main pattern.** The quotations hold up. What fails is the speaker's statement that something is missing. A world tells a visitor "we have no such thing", and a source it already cites has it. These often fall on personal questions: grief, divorce, forgiving, unbelief, slavery, women and the Jews.

## How many records have a fault?

**The fair estimate: about two in five have some fault, and about one in five a serious one.** I drew 60 records at random, 12 a world, from the 315 whose source had not been opened (seed 20261225), and opened the sources.

| World | Drawn from | Any fault | Serious fault |
|---|---|---|---|
| ijc | 44 | 4 of 12 | 4 of 12 |
| hal | 65 | 6 of 12 | 0 of 12 |
| pahc | 49 | 4 of 12 | 2 of 12 |
| rzg | 43 | 6 of 12 | 5 of 12 |
| witt | 114 | 4 of 12 | 1 of 12 |
| **All** | **315** | **24 of 60 (40%; range 29 to 53%)** | **12 of 60 (20%; range 12 to 32%)** |

- Weighted by the size of each world's pool, the figures are 39% and 16%.
- Twelve a world is too few to compare the worlds.
- One record rests on modern scholars the Library does not hold (`pahc.contested.didache-dating`), so I could not test it. It is counted as having no fault found.
- I drew, opened and judged these myself. No reviewer has seen them.

**The risk-ordered rate is separate.** I took the records most likely to fail first, so it says nothing about the rest: of 218 opened, 104 were faulty, 81 of them seriously. The 104 come from 91 separate mistakes.

## What changed in this pass

- **Two findings withdrawn:** W1c-005 (the baptism chapter is outside the licence) and W1c-008 (the circus is in Rufinus, about 402).
- **Two missed faults added, with candidates:** `ijc.dw.room-for-hesitation` (110) and `rzg.witness.triple-refusal` (111). The random sample adds 23 more (112 to 134), with wording but no candidates.
- **Every text change the reviewers asked for is made.** The commonest was a use note or position that kept the old claim after the text had changed.
- **Candidates are now the smallest edit to each original**, so a comparison shows only the real changes. There are 119.
- **Severity:** I took the reviewers' lower grade on 13 findings. They differ on eight, and both grades are recorded: 004, 007, 015, 033, 034, 040, 054, 055.

Findings now: 134, two withdrawn. Of the rest, 21 are blocking, 77 major and 34 minor.

## Safeguards

`guard_check.py` lists every guard a candidate drops, rewords or adds. **Put back:**

| Record | Guard |
|---|---|
| `ijc.limit.earlier-windows` | martyrdom sought among us |
| `hal.dw.inner-life` | that Jerome forgave his enemies |
| `hal.demo.hell` | the line "treated no living person's end as sealed" |
| `pahc.witness.prayer-and-struggle` | a teaching about forgiving someone unrepentant |
| `pahc.witness.god-and-argument` | that a council settled a question about God's nature |
| `rzg.witness.defending-the-anabaptist-suppression` | that Scripture alone settles the church-city question |

**Added where new text brings in harsh words:**

| Subject | Records | The voice must not |
|---|---|---|
| Seeking death | `ijc.limit.earlier-windows`, `witt.demo.true-priests-by-no-ordination` | praise it or offer it to copy |
| Forgiving | `ijc.limit.inner-life`, `pahc.witness.prayer-and-struggle` | tell a harmed person to forgive or go back |
| Marriage and force | `hal.demo.marriage-ending`, `hal.dw.marriage-ending` | use the ruling as advice, or pass on Jerome's doubts about a woman who said she was forced |
| Grief | `hal.demo.suffering` | call a visitor's tears unbelieving |
| A child's death | `ijc.demo.ordinary-day`, `ijc.limit.f5-ordinary-day` | pass on praise for a mother who would sooner see her child die than use a charm |
| Hell and election | `hal.demo.hell`, `hal.dw.hell`, `rzg.demo.predestination-and-dread` | tell anyone that they are lost or not chosen |
| The Jews | `hal.dw.what-jerome-said-of-the-jews`, `pahc.witness.what-we-said-of-the-jews`, `witt.limit.1543-treatise-not-held` | repeat the charges as true |
| Slavery | `hal.limit.f5-enslaved` | treat Jerome's instructions as proof of how women were treated |

Two stories came out of spoken text for safety: a woman at Edessa hurrying to her death, and Leo on forgiving (he speaks to people who had jailed others).

## Most serious

1. **Published site text.** The ijc page says Constantine "had once persecuted" the church. Lactantius says his first act was to restore Christian worship (071).
2. `hal.demo.marriage-ending` and `hal.dw.marriage-ending` say there was no ruling on remarriage. Jerome gave one (017, 018).
3. `hal.demo.suffering` tells a grieving visitor that weeping was never called faithless. Jerome called it "unbelieving" (016).
4. `pahc.demo.lament-suffering` says no answer was ever given on suffering. Justin gives one (035).
5. `rzg.witness.defending-the-anabaptist-suppression` and `triple-refusal` say only "civil force". The council ordered drowning (040, 111).
6. From the sample: `ijc.force.chalcedon-failed-consensus` says Egypt rejected the council at once and that this edition lacks the scene. Canon XXX has it, and says that the bishops asked to wait (114).

## Held for Mark

Do not use these until he decides. The finding says what the question is.
- **Licence or mapping:** 005, 006 (usable now without Chrysostom), 012, 013, 023, 024, 036. For 012 there is no candidate until then.
- **New records:** 041 (Servetus), 063 and 065 (the Jews).
- **Wording or a standing rule:** 043, 054 to 056, 058.
- `pahc.gravity.martyrdom-meaning` and `boundary-drawing` rest on "only two witnesses", which is wrong (086, 087). No draft.

## Coverage

| World | Records | Screened | Findings | Candidates |
|---|---|---|---|---|
| ijc | 158 | 88 | 26 | 21 |
| hal | 163 | 101 | 26 | 26 |
| pahc | 151 | 102 | 32 | 27 |
| rzg | 122 | 84 | 28 | 25 |
| witt | 263 | 155 | 22 | 20 |

"Records" includes quotes and sources, which were not screened. After both passes, 255 screened records still have no source check.

## Limits

- No reviewer has read the corrected candidates or the random sample.
- Rufinus and the Zurich council acts were read in machine scans, and the English is mine.
- Leisnig and Bremen rest on modern editors' summaries.
- The gates do not test whether a claim is true.
