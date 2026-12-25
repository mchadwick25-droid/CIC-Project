# Third review: W4b, documented stories of eras 1 to 5

Reviewed at `df954cac`. Nothing here is approved, and no live text was changed.

**The findings are real. The serious rate is a little too high, and the overall fault rate is a little too low.** I checked 56 findings against their sources and found no false alarm. I graded 11 of them lower. Between the first reviewer and me, every blocking and major finding at `df954cac` has now been read.

## Do the two rates stand?

| Era | Stories read | Any fault: W4b | Any fault: now | Serious: W4b | Serious: now |
|---|---|---|---|---|---|
| 1 | 27 | 9 (33%) | 9 (33%) | 5 (19%) | 4 (15%) |
| 2 | 15 | 9 (60%) | 9 (60%) | 5 (33%) | 5 (33%) |
| 3 | 28 | 13 (46%) | 15 (54%) | 12 (43%) | 10 (36%) |
| 4 | 32 | 16 (50%) | 20 (63%) | 7 (22%) | 8 (25%) |
| 5 | 23 | 18 (78%) | 19 (83%) | 15 (65%) | 9 (39%) |
| **All** | **125** | **65 (52%)** | **72 (58%)** | **44 (35%)** | **36 (29%)** |

- **35% serious does not quite stand. It is 29% on my grading.** Nine stories drop because their one serious finding is a true but small point: a detail that was left out, two events run together, or a fact credited to the wrong source. W4b graded several slips of the same kind minor. All nine still need correcting. One story moves up. The first reviewer kept two of the nine as major (W4b-081 and 090). On those grades the figure is 38 stories, or 30%.
- **52% with any fault is a minimum.** The count is now 58%. Two reviewers have reread 40 of the 60 “faultless” stories. I found faults in seven of my 27, one of them serious. The first reviewer passed all 13 of theirs, some with small points, so we may not be equally strict. If the 20 nobody has reread are alike, about 60% have some fault and 30% a serious one.
- **The rates I would stand behind, by era:** serious, 15%, 33%, 36%, 25% and 39%. Any fault, at least 33%, 60%, 54%, 63% and 83%. Era 2 has only 15 stories, so its rate is the least certain.
- Every serious story in the last column now rests on at least one finding that a reviewer has checked.

## Blocking findings
All 13 are real. I checked 11, and the first reviewer checked all 13. Twelve stay blocking.
- **Erbil (094) becomes major.** The massacre is left out, which is grave. But the page’s clause about people who would not surrender is in the History, pages 273 to 277.
- **Saint-Victor (079, 080)** is one fault, counted twice.
- **Hugh of Lincoln (074)** cannot be patched. The title, teaser and ending all rest on the same mistake.

## Faults W4b missed
1. **Abu Qurrah and the icon of Edessa** (melkite#1), serious. The page says the people of Edessa stopped bowing to their famous image. The preface names no place. The book’s one mention of that image says it was honored with feast days and pilgrimages.
2. **Mechthild’s “I would be like a dog”**, serious. I could not find this quotation anywhere in the text. W4 had noted it only as editorial.
3. **Mar Saba’s twentieth monk.** W4b could not find him. He is there: an old man, badly wounded in the hand, who refused the surgeon and died some days later.
4. Small faults in Toledo IV, the assembly at Birka, Dionysius and the caliph, Saint-Victor, Radegund, the debate at Venice and Salimbene.

## Replacement sentences
Of the 56 checked, 36 can be used as written and 20 need a change, given in `verdicts.jsonl`. Watch these:
- **018, Armenia:** it corrects the order of events, then puts one temple in the wrong place.
- **052, Mar Saba:** it leaves out how the twentieth monk died.
- **072, Bernard:** it repeats words already in the sentence. Delete the clause instead.
- **074, Hugh:** “Some historians think” has no source.
- **092 and 102:** “richer sees” and “little better” are not in the sources.
- **039, Georgia:** the man from Khuzistan was a bishop, not only a cleric. **080, Saint-Victor:** a true and good line is cut. The first reviewer saw both, and I agree.
- **031, 044, 053 and 106** are true but too long to read aloud well. Split them.

Several replacements also leave the end of the old sentence hanging. Each needs to be read in place before use.

## What Mark can rely on most
Coroticus (033), Mar Saba (050, 051), Movses of Tsurtavi (039), the Holy Fire (099), Eleusius (026), Gildas (047), Flora and Maria (063) and the coin Stephen trampled (057). In each, the source is plain and the page says something else.

## Limits
- Many sources were read in translation or in poor scans, as W4b read them. Syriac, Armenian, Arabic, Georgian and Hebrew originals were not checked.
- The 14 majors in the completing check were chosen because they decided a story’s grade. They are not a random sample.
- Twenty “faultless” stories and most minor findings have been reread by nobody. I did not check the five findings W4b added at `e87f35a9`.
- Grading is a judgment. Both grades are kept in `verdicts.jsonl`.
