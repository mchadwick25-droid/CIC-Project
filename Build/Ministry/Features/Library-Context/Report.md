# Library production run, 2026-12-25: final report

## In short

The Library now has a structured context record for 1,992 works. Every one of the 275 traditions whose own writings are in the Library has at least one. There is a tested search that reaches Latin and Greek from an English question, and a reliable starting line for 81,076 sections of 882 texts. Everything is a candidate on one branch. Nothing live, approved or canonical was changed.

**The records are strong finding aids, not finished scholarship.** In the toughest audit, about 1 record in 5 still held a serious error, and those found were corrected. Open the text before relying on a record.

## What was made

| | |
|---|---|
| Context records | 1,992 works in 1,251 texts |
| Claims, each tied to a line | 29,678 |
| Passages, with speaker, what they show and how far they reach | 13,753 |
| Traditions with a record of their own writings | 275 of 275 that have writings in the Library (360 on the tree; 54 have no text at all) |
| Share of the traditions' own works now covered | about 63% (1,991 of 3,169) |
| Section maps kept | 882 texts, 81,076 sections |

Complete: the 631 own-voice works in texts the built worlds use, eras 1 to 3, two works for each tradition that had none, and the planned works of eras 4 to 6. Era 7 is partly done.

## How far it was checked

| State | What it means |
|---|---|
| Automatically validated: all 1,992 | A script found every quoted anchor at its line. |
| Fully checked: all 1,992 | An Opus reader opened every item against the text. Points that reader added were read by another. |
| Independently audited: 518 | A further Opus reader tried to refute every item. Errors found were corrected. |
| Read by a person: none | |

**Error rates, kept apart**

| Stage | Serious errors | Rate |
|---|---|---|
| First drafts, before correction | 2,165 in 41,452 items | 5.2% |
| Points the checkers added, before correction | 92 in 3,805 items | 2.4% |
| After correction, first audits (174 records) | 12 in 3,885 items | 0.3% |
| **After correction, tougher audit, era 7** (40 records) | 14 in 866 items; 10 of 40 records | **1.6%** |
| **After correction, tougher audit, other eras** (24 records) | 6 in 493 items; 5 of 24 records | **1.2%** |
| **After correction, tougher audit, works the built worlds use** (280 records) | 59 in 5,980 items; 49 of 280 records | **1.0%** |

The tougher auditors were told where errors hide. Use their figures. They sit at or above the 1% bar this run set. In the largest group, 48 of the 59 serious errors were of one kind. The commonest fault left is a disputed point given as settled when another held text disagrees. Next come a wrong speaker and a damaged scan read as sense. Every error found was sent back and mended. The 1,474 unaudited records should be expected to hold the same.

## Search

| 30 unseen questions, one tradition, graded blind | Today | New |
|---|---|---|
| First result useful | 10 | 15 |
| Useful passages in the top 10 | 70 | 87 |
| Questions with anything useful in the top 10 | 23 | 22 |

- The gain is **not proven** (won 12, lost 7, tied 11; it could be chance). An earlier version did worse than today's.
- Latin: right place in the top 20 for 8 of 16 questions. Greek: 6 of 9. Both are optimistic, since few passages have vectors yet. **Syriac does not work.**
- About half a second a search, with no generative model, so public search can be cheap.
- It has no safety handling. The Facilitator's check must come first in the app, and any public search page would need its own.

Details: `search/Report.md`. Section maps: `navigation/Report.md`.

## Ready for filters and other platforms?

`Sandbox/library-context/export.py` joins the records with the corpus maps and the census into flat files, using no AI. OpenSearch and PostgreSQL can take them as they are. S3 Vectors holds too little per item for a full record.

| | |
|---|---|
| **Filterable now** | Tradition, era, region, the tradition's years, author, visitor question, confidence, links between traditions |
| **Partly** | Language; the work's own date (only where the corpus map already had one) |
| **Text only** | The work's place, genre and source type |
| **Permanent identifiers** | Editions, works, passages and claims. People and places have none of their own. |

Next step: draw date range, place, genre and source type from the claims already checked, each value pointing to its claim. Uncertain dates stay as ranges, rival dates or "unknown". A tradition's years are never given as a work's.

## Cost

About 560 million tokens in the record lanes that reported their use (one stopped lane did not), or roughly 280,000 a work with checks. No metered spend. The tougher audit costs about 270,000 more for each record.

| Projection | Estimate |
|---|---|
| The other 1,178 own-voice works, same method | about 330 million tokens. Mostly eras 7 to 10, so likely higher |
| Tougher audit of the 1,474 unaudited records | about 400 million tokens |
| Vectors for the whole Library | 30 to 75 hours of ordinary computer time |

## Known faults and what was not done

- Up to three parts of two books were skipped because their names collided: Malech's history (chapters XXX to XXXIV) and the Morebath accounts.
- About 34 batches were checked twice through a fault in how two lanes were set up.
- 1,163 weaker section maps were left out. The kept ones are not complete, and about 1 in 10 titles or endings is wrong.
- The planned side-by-side test of plain sheets against structured records was dropped to save time. The structured form was built and the sheet is printed from it. Whether records improve stories or answers has not been tested.
- The search word list and the Latin and Greek test questions were written by the same hand.
- The header of the held Barhebraeus volume III says volumes I and II are not held; volume I is. Not changed.

## Next, in the order Mark set on 2026-12-25

1. **Improve automated detection of conflicting historical evidence.** The ledger holds 59 serious and 273 minor logged cases of a dispute missed or given as settled, each with the line that proves it. They are the test set. Hold some back, and count false alarms as well as catches.
2. **Show whether the Library improves one real story and one conversation world.** Compare work done with the records and without them, read blind. Audit the records used first.
3. **Measure quality, production time and cost** in both tests.
4. **Resume larger-scale production only if those results justify it.** Until then, no more records are produced in bulk.

Kept for later: review the search word list, then build the missing vectors.

## Where it is

Branch `claude/funny-gauss-mntbck`. Records, ledger, manifest and identities: this folder. Code: `Sandbox/library-context/`, `Sandbox/library-navigation/`, `Sandbox/library-search/`.
