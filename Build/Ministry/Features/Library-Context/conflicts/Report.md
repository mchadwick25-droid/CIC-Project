# Finding conflicting evidence: result of step 1, 2026-12-26

**In short.** A new check now looks for disputes across the whole Library. On cases it had never seen, it found 19 of the 30 serious disputes that every earlier check had passed. False alarms were few by the judges' count, but the judges were too kind. It is good enough to use as an extra check. It does not replace opening the text.

## How it works

1. **A word index of all 3,376 held texts,** in every language, built by code in under three minutes. One search takes about 0.2 seconds and reaches English, Latin, Greek and German at once.
2. **A reader** (Opus) takes a finished record, picks out what another book could contradict, searches, and must quote the other book.
3. **Code** checks that the quotation stands at its line. All 86 did.
4. **A judge** (Opus) who has not seen the reader's work tries to refute each report.

## The test

The method was frozen in commit `f79ab431` before any held-back case was opened. The split is by text, with a fixed seed. It was run once: 36 records, 788 items. Transcripts were checked by script, and none shows a reader or judge opening the answers.

| | Result |
|---|---|
| Serious logged disputes found | **19 of 30** (63%; the true rate is probably between 46% and 78%) |
| Minor logged disputes found | 7 of 12 |
| Reports made | 86 |
| Called false by at least one of two judges | 3 of 86; the judges never agreed on one |
| **Called false when read by hand** | **2 of 12**, a seeded sample of reports the ledger does not list |
| Real but small, same sample | 8 of 12 |
| Real and important, same sample | 2 of 12 |
| Other items reported | 50 of the 746 with no logged dispute |

Two more serious items were reported for a different dispute from the logged one. They are counted as missed.

- **On nine development records,** Opus found 7 of 8 serious cases and Sonnet 4 of 8. Opus is the reader.
- **It found disputes the audit had missed.** Both judges called seven such reports serious. Four are one point: a 1926 study denies that Cyprian's companion Pontius wrote his Life. Another: Eastern patriarchs still called the Confession of Cyril Lucaris a forgery.

## What it misses

Eight of the 11 missed serious cases turn on the wording of the text itself: a manuscript reading, an editor's conjecture, a translator's choice. One example is whether a prophetess used the usual words at the Eucharist or did not. Searching other books by topic does not find these. They need a second check that sets each quoted passage beside the critical edition or the original. That grouping was made after the result was seen.

## Cost

| | Tokens per record |
|---|---|
| Reader | about 83,000 |
| One judge | about 14,000 |
| The full audit, for comparison | about 270,000 (it looks for every kind of fault) |

A reader took one and a half to three minutes for three records. Step 1 used about 5.5 million tokens of the plan's allowance and no metered spend. Checking the 1,474 unaudited records this way would take about 140 million tokens, an estimate.

## Limits

- The ledger holds only disputes an auditor found. Nobody knows how many remain.
- The test records were chosen because most hold a dispute. Ordinary records will give fewer catches for the same work.
- Readers and judges are the same model, and the judges called false less often than a reading by hand did.
- One dispute, the date of Anan-Isho's Syriac arrangement, stands in both halves under different books. It accounts for 2 of the 19. The reader's instructions do not mention it.
- The selection rule finds 60 serious and 250 minor cases, where the run report counted 59 and 273. Two held-back serious cases had no recoverable wording and were left out.
- The held-back half is now spent. A change to the method needs fresh cases.
- The new disputes found in today's records have not been mended. They are in `held_back_result.json`.

## Where it is

`Sandbox/library-conflicts/`: the code, `Reader.md`, `Judge.md`, tests. Here: the split, `Protocol.md`, `held_back_result.json` (every report, both verdicts, every miss).
