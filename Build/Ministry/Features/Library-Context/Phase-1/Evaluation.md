# Phase 1: how it will be judged

Set on 2026-12-25, before any Phase 1 code was written. The design is the paper "The connected Library: architectural decision paper".

## What is compared

**Before:** `conflicts.py` as committed on 2026-12-25 (`41efe206`), run as in `Conflict-Check.md`.
**After:** the same steps and the same readers, reading through the Library release.

Both get the same claims. The record a test claim comes from is hidden from the release for that claim, all of it.

## The sealed cases

`sealed.json`, sha256 `8593213883f069e1e5ad5ab6ae6573a0e600e0c4bfcd275dd53604179e2b8d55`. Added here after the test, not before.

| Kind | Cases | Made from |
|---|---|---|
| Dispute | 88 | Claims our records mark Contested, in texts no earlier test touched. A writer turned each into the claim a careless writer would make, telling one side only. The other side's lines are the hidden answer |
| Sound | 24 | Claims a tougher audit passed, never used in a test |
| Evidence removed | 14 | Dispute cases run again with the books that hold the other side taken out of the Library |

The 88 cover 69 traditions, all ten eras (seven groups, 9 to 14 each) and 18 language labels. In 53 the other side is not in plain English.

All 126 get the search. A reader judges 78: 40 disputes spread evenly over the eras, the 24 sound claims and the 14 with evidence removed.

## What is measured

| Measure | How |
|---|---|
| Correct book | Lines from a book holding the other side are printed for the reader |
| **Correct passage (the main measure)** | The other side's own lines, within five, are printed for the reader |
| Relevant evidence | Share of printed places that a finding uses |
| Conflicting evidence | The reader reports the known dispute, as judged blind by another reader |
| False positives | Findings a blind reader judges not real, over all 78 |
| Insufficient evidence | With the evidence removed, the reader says none was found, or reports something real, and never claims agreement |
| Reading budget | Characters printed for a claim, all rounds together |
| Time, tokens, running cost | Measured; metered spend must be none |

## Pass marks

1. Correct passage rises by at least **12 points** over the 88.
2. The mean reading budget is no higher than before.
3. False positives rise by no more than one finding.
4. No claim of agreement is ever made from a failed search.
5. A search makes no model call. The same inputs build the same release. Every existing identifier still opens its passage.

If any mark is missed, the result is reported as a miss.

Known disputes and earlier test cases may be used while building. The sealed cases may not.
