# Second review: W1c, W2 and W4c (eras 7 to 9)

Proposed work for Mark. Nothing here is approved. Reviewed: W1c to `d538184f`, W2 to `203617f6`, W4c to `a53d900d`. Details: `verdicts.jsonl`, `controls.jsonl`, `licence-check.md`, `sample.md`.

| | Checked | Confirmed | With changes | Severity lowered | Not a defect | Cannot tell |
|---|---|---|---|---|---|---|
| W1c blocking | 23 of 23 | 9 | 5 | 9 | 0 | 0 |
| W1c major | 39 of 39 | 18 | 14 | 5 | 2 | 0 |
| W1c third batch, blocking | 4 of 4 | 2 | 0 | 2 | 0 | 0 |
| W1c third batch, major | 14 of 27 | 11 | 2 | 1 | 0 | 0 |
| W2 passages | 65 of 222 | 57 | 8 | 0 | 0 | 0 |
| W2 findings | 14 of 14 | 13 | 1 | 0 | 0 | 0 |
| W4c era 7, blocking | 8 of 8 | 3 | 4 | 1 | 0 | 0 |
| W4c era 7, major | 19 of 19 | 14 | 1 | 2 | 1 | 1 |
| W4c eras 8 and 9, blocking | 5 of 5 | 3 | 0 | 2 | 0 | 0 |
| W4c eras 8 and 9, major | 22 of 27 | 14 | 3 | 5 | 0 | 0 |

## Church Family Tree stories: how many have a serious fault?
| Era | Stories checked by W4c | It reported | I confirm | Not settled |
|---|---|---|---|---|
| 7 | 30 of 55 | 17 | 14 | 1 (Servetus and Castellio: neither book is held) |
| 8 | 29 of 68 | 7 | 4 | 0 |
| 9 | 36 of 103 | 16 | 15 | 0 |

"Serious" means blocking or major. I looked at every story it called serious.

**These are not rates for all the stories, and the bias runs both ways.** Too high: era 7 took sensitive stories first, and only stories whose source is held could be checked. Too low: many "correct" stories were checked only in part, 9 of 14 in era 8 and 6 of 9 in era 9. Of 16 stories it called correct that I reopened, two should have been findings (Ethiopia, Korea; both minor) and two more had small slips.

Correct these first, since they are live:
1. **Brébeuf** (006, 007): one quotation is made up and another reverses him.
2. **Margaret Clitherow** (001, 002): the court did look into her pregnancy, and her husband begged for her life.
3. **Afonso of Kongo** (023): he did ask for the slave trade to end.
4. **Jean Léger** (022): his wife and children lived.
5. **The Humiliati** (016, 017): the number of plotters, the deaths and the money are wrong.
6. **The emperor's Confession** (035, 036): its ending and its reason for the Sabbath are not in the text.
7. **Finney and Beecher** (065): it was Beecher who told of the artillery threat, and Finney who did not remember it.
8. **Herman of Alaska** (096, 097): the famous question was put to a ship's officers, not to the governor.
9. **The three priests of Manila** (092, 093): the archbishop's letter of two days later calls them accomplices, and the accounts do not agree.
10. **Yellow fever nurses** (107): a quotation given to Allen is not in his Narrative as printed here.

## Do not apply
- **W4c-039, Hermogenes.** The live words are in the chronicle the story names, at chapter 262. The worker read chapter 286.
- **W1c-008, the circus at Thessalonica.** Rufinus, about 402, has it.
- **W1c-005, Augustine's baptism.** This world is not licensed to use that chapter.

## May each world voice its new source?
Mostly yes. Exceptions: Barnabas ch. 4 is barred (063). Chrysostom's Homilies VII and X on Romans are not licensed (006, 012). Three works are not mapped to the world (013, 023, 036). Augustine's *Confessions* may be pointed to but not claimed as "one of us", so I lowered W1c-004 to major and changed my note on `ijc.dw.room-for-hesitation`.

## What the workers get wrong
- **Half-finished corrections (W1c).** The text changes, but a `use_note` or position keeps the old claim: 003, 007, 010, 011, 017, 023, 026, 044, 045, 052, 056.
- **Omission called falsehood (W1c).** This is why most of its blocking labels came down.
- **One place read, not the whole source.** This caused both false alarms about real details.
- **Small overreach in replacements (W4c).** 047 drops one of two reasons for the prison; 105 describes a speech the acts do not print; 093 says "all" where one account was read.
- **One wrong author (W4c-023).** Its "later acceptance" by Afonso is a Portuguese official's letter.
- **W2** is the most reliable. Its faults are one letter number, one conditional order told as done, and a few labels.

**Most reliable W1c findings:** 001, 016, 017, 018, 035, 042, and the fault in 040 (its candidate needs work). `rzg.witness.triple-refusal` has the same fault as 040, and W1c missed it. From the third batch: 071 (Constantine "stopped hunting" a church he never hunted) and 097 (Zurich and Geneva did meet over church discipline).

## For Mark to decide
- W1c-058: may the voice quote Luther's letters on banishing the Jews, given the ruling on the 1543 treatise?
- W1c-041, 063, 065: new records on Servetus and on the Jews.
- W1c-040: I advise keeping Servetus out of the answer about the Anabaptists.
- W1c-043: how plainly to state Calvin's teaching to someone who may be asking from dread.
- W1c-054 to 056: a rule in `witt.force.parishes-state-as-reported` must change with them.
- Whether to widen the licences named above.

## Limits
Not reviewed: 13 major and all minor findings of W1c's third batch, 7 earlier minor W1c findings, 5 major W4c findings of eras 8 and 9 (in stories already confirmed as faulty), all minor W4c findings, eras 6 and 10, and 157 W2 passages (a script matched the wording of all 222 against the cited lines). One of my own controls was wrong at first: I passed `witt.story.worms-1521`, and W1c-103 then showed a fault in its last paragraph. I saw each claim and its line numbers before opening the source. For the last 29 W1c majors, for its third batch and for W4c, I sometimes had the worker's reasoning open beside the source. I read passages in context, not whole books.
