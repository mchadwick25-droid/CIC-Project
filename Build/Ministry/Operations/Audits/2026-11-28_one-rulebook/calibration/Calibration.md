# One rulebook: calibration, 2026-11-28

Three released briefs, live census text: Justin Martyr, Ignatius of Antioch, Lactantius. Every check run once under the one bar (Kit Part 3), each by a separate fresh hand: two bare readers, one modern reader, one listener and one third read (read-and-write-only hands, about 32,000 to 37,000 tokens each); three editor's reviews with the sources open (146,000 to 205,000 tokens); three blind comparisons against the ordinary sample, Ephrem the Syrian (about 33,000 each).

## Results

| Brief | Editor's review | Grade (scored as the script stands) | Blind against Ephrem |
|---|---|---|---|
| Justin Martyr | READY WITH FIXES: bar 9 with 12 (essence repeats a word the Do not say bars; where and when late) | rigor A, craft C, overall C | the brief clearly better (B against C) |
| Ignatius of Antioch | READY WITH FIXES: bar 12 (Trajan's reign after the essence), bar 22 ("him" heard as Ignatius) | rigor B, craft C, overall C | the brief clearly better (B+ against C) |
| Lactantius | READY | rigor B, craft C, overall C | the brief slightly better (B against C) |

## Disagreements

| Sentence | What each check said | Bar | Diagnosis |
|---|---|---|---|
| Ignatius: "was at peace and whole again" | Both bare readers: a missing what. The review: not upheld, the old sources never say what broke the peace (ruling 8). The grade still counts it. | 15 | (a) The grade script scores held scan findings the review did not uphold. Fix: `checks/grade_whole.py` scores only findings the review upheld, plus the final check's. |
| Lactantius: "and whether it is Lactantius's is disputed" | Modern reader and third read: modern opinion. The review: not upheld, the doubt rests on old facts and is the outline's own wording. The grade still counts it. | 3 | (a) Same fix. |
| Ignatius: "They thought the same of his own sufferings…" | Listener: loses the thread. The review: not ruled on (the listener's findings never reach it). | 20 | (a) The listener's findings are not in the one list. Fix: the listener runs with the scan readers, and the review rules on its findings too. |
| Justin: "With it Irenaeus defended the one God…" | Listener: loses the thread. The review: not ruled on. | 20 | (a) Same fix. |
| Justin: "a Jewish man who had fled the recent war" | Listener: bare. The review: not ruled on. | 15 | (a) Same fix. |
| Lactantius: "He called his Divine, a full course on…" | Listener: loses the thread. The review: not ruled on. | 20 | (a) Same fix. |
| Ignatius and Justin openings | Listener: when, or where and when, missing. The reviews: the same (bar 12). | 12 | Agree. |
| The blind comparisons | Every brief judged better than the ordinary sample, Ephrem, which the judges graded C. | — | (b) The sample sits below the stories it is meant to set the bar for. Ephrem's live text has the source faults in Open-Gaps 458. |

## Faults in live briefs (settled work, not reopened)

Under rulings new today (ruling 5 and the bar), the reviews found: Ignatius, Trajan's reign after the essence and "him" in the harp line; Justin, the essence repeating "philosopher" and where and when late. No sentence the sources do not hold was found in Ignatius or Lactantius; Justin's one not-held sentence is the essence repetition above. Each stays as it is unless Mark names a change order.
