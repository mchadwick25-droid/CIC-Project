# alx: guard-text cleanup (C+), review round 1

- World: alx
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/alx/` (21 `use_note.not_for` lines across 18 records, 18 new `retrieval.prefer_instead` entries, one voiced `absent_detail`) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/alx.md`.
- Verdict: **PASS** (no findings)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD alx`: 21 changed guard lines, 1 listed (judged below). I read all 21 changed lines against the lines they replaced.
2. **Nothing else changed.** Each of the 19 files was compared key by key against HEAD. Only `use_note.not_for` and `retrieval.prefer_instead` changed (only `absent_detail` in alx.story.john-young-robber). The body is unchanged. Every `not_for` list has the same length as before. Every file parses.
3. **Redirect targets.** All 18 new `prefer_instead` entries name an alx record that exists, has status ready and is voiced. None uses a guard phrase.
4. **Scans and gates.** `scan.py alx` prints `alx 0`. `gates_world.py alx` gives readability 9 and cells-required 1 (baseline: 18, 4, horizon 15). I also ran the same gates on the HEAD records with the current engine. The cleanup adds no new finding of any kind.

## The line the mechanical check lists

- **alx.quote.athanasius-made-god** ("the full sentence, whose clauses on the unseen Father and inheriting immortality our excerpt leaves out"). The line still bars giving the excerpt as the whole sentence and names the same two missing clauses. "Our excerpt" is plain English for what "the record's ellipsis" meant. **Accepted.**

## The changes the coordinator asked me to look at

- **alx.story.john-young-robber `absent_detail`.** Checked against the vendored ANF text (`anf02_...clement-alexandria.xml`, p142): "Having come to one of the cities not far off (the name of which some give...)". The footnote "Said to be Smyrna" is the 19th-century editor's note, not Clement's. The new text says that Clement names no city, that he notes some give its name, and that he gives none himself. That is exact. Dropping Smyrna removes a later editor's guess; it does not remove anything Clement says. Nothing is invented. The old text put "a true account... handed down" in quotation marks, though the ANF reads "not a tale but a narrative, handed down and committed to the custody of memory". The new text drops the quotation marks, so it is now a fair paraphrase (λόγος set against μῦθος), not a misquote. The rewrite is truer to the source than what it replaced. **Accepted.**
- **alx.dw.suffering** ("settled universalism drawn from Origen's remedial-punishment line, which stays contested"). The limit is the same: no settled universalism. The quote record's own guard uses the same words ("which stays contested"), and alx.contested.origen-positions supports them. The pointer went to `prefer_instead`. **Accepted.**
- "what we hold says/puts" in alx.dw.church-failure and alx.dw.suffering keeps each limit exactly as it was. **Accepted.**

## Notes (not findings)

- Two pointers were limits as well as redirects (alx.dw.apostolic, alx.dw.suffering). Both keep the limit in `not_for` and carry the pointer in `prefer_instead`, as the brief asks.
- The log's counts (21 lines, 18 records, 18 pointers) match the diff.
