# Record-talk sweep, rzg: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 recheck findings and round-3 edits.
Verdict: REVISE

## R2 findings
1. `rzg.limit.ordinary-daily-practice` and `rzg.limit.material-culture-and-worship-space` `use_note.not_for`: resolved. The guards now read "a claim that we hold a written account of an ordinary citizen's day, or of how a service or summons felt" and "a claim that we hold a written description of the look, size or furnishing of a worship space". Both are scoped to "we hold" again. They match the `means` field and the statement, and they no longer push the voice toward "no one wrote it".

## Round-3 edits: findings
1. `rzg.quote.zwinglis-last-words` and `rzg.witness.not-a-death-he-sought`, `use_note.not_for`: the guard has been narrowed. Before: "a claim that these words were independently witnessed direct speech" / "a claim that his last words were independently witnessed direct speech". After: "a claim that Myconius heard these words himself" / "a claim that Myconius heard his last words himself". The old guard blocked any claim that someone heard the words first-hand. The new guard blocks only the claim that Myconius did. Myconius' own text gives the words as hearsay from unnamed tellers ("It was reported that ...", cic/texts/zwingli_latin-works-correspondence-vol1_jackson1912.txt, lines 1584-1592). Under the new guard, a line like "the men beside him heard him say it" would pass, though nothing in the world supports it. The witness `text` itself keeps the full limit ("we hold the words as reported, not as heard"), so the guard no longer matches it. Fix, in both records: "a claim that we hold these words from someone who heard them spoken" (witness record: "...hold his last words from someone who heard them spoken"). This keeps the old scope, uses the record's own "we hold" form, and avoids archivist words.

The other round-3 edit is sound. `rzg.witness.not-a-death-he-sought` `tensions`: "anywhere in our own record" became "anywhere among our writings". The scope is the same and the grammar holds.

## Lister
`rt_hits.py rzg` (widened detector): TOTAL 0. The `modern_lens_note` of `rzg.quote.zwinglis-last-words` still says "not an independently witnessed direct quotation". The drafter left it unchanged on purpose; the lister does not flag it, and I agree it is not part of this sweep's voiced scope.
