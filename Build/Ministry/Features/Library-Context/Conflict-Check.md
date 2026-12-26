# Finding held texts that disagree with a claim

Two methods have been tested. The first is below; the second, of 2026-12-26, is at the end. Neither replaces the audit.

## First method, 2026-12-25

Step 1 of the project lead's order. Code: `conflicts.py` as it stood at `41efe206`; its work now sits in `Sandbox/library-release/check.py`. Every test item and answer: `Audit/conflict_test.json`.

## Result

On 34 serious cases kept unseen, the finished wording showed the dispute in 12. Before, it showed in none. About two in three are still missed. The check helps. It is not a gate, and it does not replace the audit.

| Held-back half | 34 serious | 36 minor |
|---|---|---|
| Dispute plain to a reader, before | 0 | 7 |
| Dispute plain to a reader, after | **12** | **17** |
| Partly shown, after | 3 | 11 |
| Still given as settled, after | 19 | 8 |

Chance range for the 12 of 34: about 21% to 52%.

| False alarms: 80 items a tougher audit had passed | |
|---|---|
| Flagged by the first reader | 9 |
| Kept by the second reader | 7 |
| Judged false by a last blind reader | 0 |

So all 7 look like real disagreements that the audit had missed. No person has read them. None of the 30 new wordings was judged wrong; 5 had small losses. Two of the 30 disagreements were called marginal.

## How it works

1. A reader (Sonnet) guesses the likely rival view and writes search words in several languages.
2. Code searches every held text and labels each place: same volume, other edition or translation, same author, same tradition, scholarship. The labels come from the corpus map; a text the map does not place is marked "other".
3. A reader (Sonnet) judges the places and may ask for one more round of searches.
4. Code drops any finding whose quote is not in the text.
5. A second reader (Opus) tries to refute each finding and rewords what stands. Old text, dated editor and dated scholar are named apart.

"None found" means only that this search met no disagreement. It is never reported as agreement.

## Where it fails

The search is the weak part. Read by hand, it put the logged proof in front of the reader for 12 of the 34 serious cases, and the reader caught 11 of them. `Conflict-Diagnosis.md` gives the causes of the misses. Of 1,976 places shown, 57 were used in a finding, so about 97% of what the reader reads is noise.

## Time and cost, held-back half (150 items)

| | |
|---|---|
| Code search | 2.5 minutes; the plain copy of the Library takes 3 minutes once and 3.4 GB |
| Tokens, all readers | 1.24 million: about 8,300 an item, or 175,000 for a record of 21 items |
| The tougher audit, for comparison | about 270,000 a record, and it looks for every kind of fault |
| Metered spend | none |

A rival design let the reader run its own searches. On the same 75 development items it caught 16 of 23 cases against 14, both 6 of 8 serious, for about twice the tokens. It was dropped.

## Read with care

- The cases are ones the audit found. Disputes nobody has found are not counted.
- The development half looked better (6 of 8 serious flagged, against 15 of 34 held back). Trust the held-back figures.
- The split was by whole text, by a fixed seed, before any design. The code was committed before the held cases were opened. One edit followed: it no longer stops when a reader leaves out a field.
- The held-back cases used here are now spent. 95 minor held-back cases and half the development set were not run.
- The kinds in the ledger were matched by words: 59 serious, as reported, and 264 minor against the 273 reported. Four had no item to test.
- Every judge was an AI reader. No person has checked the verdicts.

## Second method, 2026-12-26

A strong reader (Opus) searches as often as it needs, quotes what it finds, and code checks the quote. A second reader then tries to refute each report. Run by a session that did not know the first test existed. Every report, verdict and miss: `Audit/conflict_test_2.json`. Instructions: `Sandbox/library-release/briefs/`.

| 36 records, 788 items | |
|---|---|
| Serious logged disputes reported | 19 of 30 (chance range about 46% to 78%) |
| Minor logged disputes reported | 7 of 12 |
| Quotations found at their line | 86 of 86 |
| Reports called false by either of two judges | 3 of 86 |
| Reports called false when read by hand | 2 of a seeded 12; 8 real but small, 2 important |

**Against the first method.** On the 22 serious cases both ran, it reported 14 and the first 9, and it missed none the first found (p 0.06). The two totals, 19 of 30 and 12 of 34, are not alike: the first counts disputes made plain in finished wording, the second counts reports.

**What made the difference is not known.** Both the reader's strength and its freedom to search changed. The first session tried free searching with a weaker reader: 16 of 23 against 14, for twice the tokens, and dropped it. On nine development records the weaker reader found 4 of 8 serious cases and the stronger 7 of 8.

**What it misses.** Eight of the 11 missed turn on the wording of the text itself: a manuscript reading, a conjecture, a translator's choice. That grouping was made after the result.

**Cost.** About 71,000 tokens a record for the reader (input, cache writes and output), against about 175,000 for all readers of the first method. The stronger reader costs more for each token.

**Read with care.**
- The cases were unseen by its readers but were not new: most had been used in the first test. All logged serious cases are now spent.
- The judges are the same model as the reader, and were kinder than a reading by hand.
- One dispute, the date of Anan-Isho's Syriac version, stands in both halves under different books, and is 2 of the 19.
- It ran on its own word index, which is not kept: `check.py look` finds the same pages. The instructions now name that search and ask for the kind of testimony. In that form they have not been tested.
- The separate index, test sheets and scoring code stay on `claude/exciting-feynman-egiyd3` (`7b076762`).
