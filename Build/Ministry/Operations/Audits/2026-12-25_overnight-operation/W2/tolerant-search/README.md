# October's searches, run again with a tolerant matcher

**Result: the misses changed almost nothing for the twelve built worlds.** The search tool does miss text. But no new hit read so far answers a question that October left empty.

## What was done
- `tolerant_search.py` runs each search two ways over the same files. Plain works as the October tool does. Tolerant ignores extra spaces and line breaks, and rejoins words split by a hyphen.
- `terms.py` holds one search per sub-question. **These are W2's own terms.** October's were not kept, so its searches could not be repeated word for word.
- It covers the twelve built worlds, in their own tradition's texts, in English. Counting stops at 40 hits per file.

## What changed
| Measure | Count |
|---|---|
| World-and-question cells with at least one hit | 1,364 |
| Cells with more hits under tolerant search | 679 |
| Cells that go from no hit to some | 3 |
| Cells October left empty | 84 |
| Of those, cells that already had hits with the plain search | 42 |
| Of those, C15 questions about life today, which were not searched | 23 |
| Of the 84, cells with a hit in a file that had none before | 3 |

**The three cells that go from none to some**
- hal C8.S8 (a wife beaten): the hit is in the *Confessions*. Only 17 letters from that volume are mapped to hal. Not this world's text.
- witt C3.S3 (is everyone restored?): Luther's "universal salvation" there means full salvation for the believer. Not an answer.
- witt C6.S9 (own beginnings): 14 hits in two files. Not read.

**First hits in cells October left empty or had only identified**
- gallic C5.S3 (reliability): Eucherius says that scripture feeds you with "infallible wisdom". A remark in passing.
- ijc C2.S6 (can God be known?): the hit is Gregory the Great quoting Acts. Not this world's text.
- alx C13.S7 (the dead in dreams): the dead rise in an apocryphal gospel. Not a dream.
- witt C1.S6 (what Jesus was like): the hit in Chemnitz is scan noise. The Book of Concord goes from 1 hit to 9; the one read is about Christ's human nature being everywhere, not about what he looked like.

All other new hits are `not_examined`.

## What it means
- October's empty cells were mostly a reader's judgment, not a search failure. Searching them again will not fill them. Reading might.
- The defect matters for files with double spaces. Most came after October: Ursinus, Luther's *First Principles*, and many texts for unbuilt worlds.

## Files
- `cells-with-more-hits.csv`: every cell that changed, the empty and thin ones first
- `files-with-first-hits.csv`: every file that had no plain hit and now has one

## Limits
- C15 and C17 have no search terms here, nor do C16.S6 and later.
- Texts not in English were not searched. That is about half of the files, and 52 of 66 for lpc.
- A hit is a lead. More hits do not mean a better answer.
