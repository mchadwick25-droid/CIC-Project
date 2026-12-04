# Step: the coordinator

**Run by** a Sonnet thread. It sends each hand its work and runs the scripts. It writes no text for a brief, judges none, and opens no source, draft or report: `checks/tally.py` reads them.

## The order

0. **Start.** `python checks/tally.py work/<slug> start <kind>`. Read `steps/batch.md`, Before a batch.
1. **Research** (`steps/research.md`).
2. **Plan** (`steps/plan.md`).
3. **Plan test:** the source check and the six seats, side by side. Then `python checks/tally.py work/<slug> plan`.
4. **Write** (`steps/write.md`), by the author who planned it.
5. **Check:** the source check and the six seats, side by side. Then `python checks/tally.py work/<slug> brief`, which also runs the script.
6. **Mend,** once, by the same author. Then the **recheck** by a fresh hand, and `python checks/tally.py work/<slug> recheck`.
7. **Card** (`steps/card.md`), then the **card check** (`steps/card-check.md`).
8. **Release** (`steps/release.md`).

## Who runs what

| Work | Model |
|---|---|
| Research, every rendering, the author, the source check, the recheck, the card check | Opus; the recheck at lower effort |
| The six seats | Sonnet or Opus, as `steps/judged-set.md` settles |
| The card, release, this thread | Sonnet |
| A change applied word for word | Haiku |
| Counting, limits, Mark's pages | Scripts |

Every hand is fresh, except the author, who plans, writes and mends. Send each its step page and three facts: the subject, its kind and its folder. Send nothing more.

## Passing

`tally.py` prints one word.

- **PASS.** On a plan: the plan check has no finding, no seat hears a list, and each seat's answers match the center. On a brief: no hard limit is broken; the source check leaves no sentence not held and no claim larger than its sources; no seat hears a list or a brief that talks down; each retelling matches the plan's center; and no point is shared by three seats or more.
- **MEND.** The findings go to the author in the checker's or the seat's own words.
- **PLAN.** A fault of form, bar 14 or 26: the brief goes back to the plan step.
- **MARK.** The rounds are used and the brief has not passed.

## Three rounds

Every plan test, check and recheck is a round, and a brief has three in all. After the third, a brief that has not passed goes to Mark with its reports. There is no fourth.

## What you record

After each hand, `python checks/tally.py work/<slug> usage <hand> <tokens>`. At the end, the same with `outcome <released|exception|pulled-back>`. Mark's rulings go in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, quoted.
