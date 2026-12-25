# Finding held texts that disagree with a claim: test of 2026-12-25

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
