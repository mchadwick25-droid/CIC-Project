# Phase 1: results, 2026-12-25

Judged by `Evaluation.md`, which was fixed first. Cases: `sealed.json`. Every answer: `answers.json`. Code: `Sandbox/library-release/`, frozen at `59157e1b` before the sealed test and not changed since.

## In short

**The main pass mark was missed.** The other side's own lines reached the reader in 49 of 88 unseen disputes, against 47 before: a gain of 2 points, where 12 were required. That difference could be chance (p 0.84).

**The foundation itself works.** Everything the Library holds now joins into one portable file, built by code in seconds. The links did their part. The new way of searching did not.

## The pass marks

| Mark | Result | |
|---|---|---|
| Correct passage up 12 points | up 2.3 | **missed** |
| Reading budget no higher | 10,112 characters a claim, against 11,304 | met |
| False positives up by one at most | 1, against 0 | met, at the limit |
| No claim of agreement from a failed search | none made | met |
| No model call in a search; same inputs, same release; every identifier opens | all hold, by test | met |

## All measures

| | Before | After |
|---|---|---|
| Correct book, of 88 | 75 | 80 |
| Correct passage, of 88 | 47 | 49 |
| Known dispute reported, of 40 | 28 | 25 |
| Printed places that a finding used | 4.6% | 7.8% |
| False positives in 24 sound claims | 0 | 0 |
| False positives in all 78 | 0 | 1 |
| Evidence removed, 14 cases: said none was found | 4 | 8 |
| Evidence removed: reported something real instead | 10 | 5 |
| Tokens a claim, all readers | about 9,000 | about 8,300 |
| Seconds a search | 0.5 | 0.5 |
| Recurring cost, metered spend | none | none |

The fall from 28 to 25 is small enough to be chance, but it is not a gain. The one false finding was among the "evidence removed" cases; the other 13 are accounted for in the two rows above. Most of those cases still had real evidence, because a dispute often stands in several books. So that part tested less than it was meant to.

By language and era, correct passages before and after: other side in English only, 26 and 23 of 35; in other languages, 21 and 26 of 53. Eras 1 and 2 rose from 9 to 16 of 27; eras 3 to 10 fell from 38 to 33 of 61. These groups are small.

## Why

**The links worked.** For 29 of the 88, a record or relationship already held pointed to the proof. The reader opened it every time. Links gave 11 of the 13 cases won.

**The new search lost what the links won.** I also replaced the old search with new search words and short cards to choose from. That lost 11 cases the old search had found: 7 never reached a card, and 4 were on a card but not chosen.

**My rehearsal misled me.** On 52 known disputes the same code rose from 12 to 19. Those were errors our audits had logged, the hard leftovers after two readers. The sealed cases were made from disputes our records already describe, and the old search already found 53% of them. A result on one kind did not carry to the other.

**The design paper's estimate was too high.** It said joining would lift evidence found from 31% to 47%. That counted a record that cites the right lines as if the reader had seen them.

## A hint, not a result

**Tested since, and not borne out:** see `Results-2.md`.

Keeping the old search as it was and simply adding the linked records would have reached 49 of the 88 in one round, against 41, for about 900 more characters. On the 127 known disputes it made almost no difference (39 before, 36 to 40 after). This was worked out after the test, on the same cases, so it proves nothing. It suggests the links are worth perhaps 5 to 10 points on some disputes and little on others.

## What now exists

`build.py` joins 3,376 editions, 57,090 named things, 45,537 statements, 84,048 line citations, 81,076 sections and 44,260 relationships into one file of about 62 MB, in about 6 seconds.

- **Relationship tables.** One table of relationships, each with its type, reason, confidence, review state and origin. Plain SQL. It was loaded into PostgreSQL 16 and read back with nothing changed.
- **Graph-style questions** run as ordinary queries: four links out from Donatism, for example.
- **Provenance.** Each statement keeps whose word it is (old text, editor, other held text, our inference) and its confidence. "Contested" and "not found, looked in" are carried over. A link suggested by code says "proposed" (876 of them).
- **Identifiers.** All 1,251 edition and 1,992 work identifiers are unchanged. The other 2,125 held texts now have one.
- **Separate parts.** Texts (`store.py`), build (`build.py`), links (`links.py`), word search (`words.py`) and reader steps (`check.py`) can each be replaced. No product code is imported.
- **No duplicates.** The file is rebuilt from the existing layers and is not stored in the repository. The older script `conflicts.py` was folded into `check.py`.
- The 19 tests of this folder pass, and the 18 of `library-context`.

## Remaining weaknesses

- Finding the right page inside the right book. The right book was shown in 80 of 88, the right page in 49.
- 27 of the 88 never reached a card at all.
- Same-work links are suggested by code from titles and are unconfirmed. Many mixed volumes are linked for only some of their contents.
- Only 882 texts have a usable section map.
- The context records are still candidates. About 1 in 5 unaudited ones may hold a serious error.
- Every case and verdict here was made by an AI reader. The sealed cases came from our own records, which may favour links.

## Tokens used

About 4.0 million in all: 1.8 for building, rehearsal and making the cases, 2.0 for the sealed test, 0.2 for checking the findings. The paper estimated about 1 million.
