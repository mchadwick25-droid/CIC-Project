# Desert speaker attribution recheck, round 2

Reviewer: Opus
Date: 2026-12-16

World: desert (Desert Monasticism). Scope: the round-1 findings only (`desert_speaker_R1_review.md`: S1, S2, M1, M2) and the changes made for them, read from `git diff HEAD -- records/desert Build/worlds/desert`. Four files changed, and no others in those trees.

## Findings

| # | where | round-1 fix asked | what is there now | verdict |
|---|---|---|---|---|
| S1 | `desert.quote.he-healed-by-the-name`, `confidence.divergence_note` | Replace "reported speech" with the narrator's-statement wording | "Contested for incident-level attribution, the standing bound on this Vita: the narrator's own statement inside a bishop-author's constructed exemplar, written for his own purposes. The wording is verbatim from the vendored file." This is the round-1 text word for word. It now agrees with the speaker, locus, `means`, `not_for` and body. Only that field changed; `formation_confidence` stays Contested. | RESOLVED |
| S2 | `records/desert/honest_limit/desert.limit.doubt-and-doctrine.md`, `why_sources_cannot_answer` | "in Antony's own reported words" becomes "credited to Antony (..., SS69, Athanasius's indirect report of his teaching)" | The round-1 replacement is in place word for word. The rest of the field is unchanged. The `statement` and `nearest_material` are untouched. | RESOLVED |
| M1 | `Build/worlds/desert/build/STEP4-INDEX.md`, line 31 | Speaker cell: "Athanasius, Life of Antony, reporting Antony's teaching" | Line 31 now reads that. It matches the record's speaker. Unlike the row at line 30, the cell has no quotation marks. That is a minor style difference that does not change the meaning. | RESOLVED |
| M2 | `Build/worlds/desert/Open_Gaps_Tracking.md`, new entry OG-56 | Append a new entry: the speaker half resolved for the two records, cite the review, register question stays open | OG-56 is appended after OG-55. It is the only `OG-56` in the file, and the sequence OG-49 to OG-56 has no gaps or repeats. OG-38 was not edited. It cites the 2026-10-23 entry by subject and date. The entry cites the R1 review and this recheck. It says the register (`emic`) question stays open as a fleet-wide question for the project lead. | RESOLVED |

### Truth check on OG-56

- "The second follow-up item of the ... entry (2026-10-23)": true. OG-38's follow-up list has two items. The second covers the register question and the `desert.figure.antony` speaker on narrated or indirect speech. It names these same two records.
- The bullets on §84 ("Such are the words of Antony" at §83) and §69 ("he taught the people that...") agree with round 1's reading of the vendored file. The new speaker strings match the records.
- "`desert.limit.doubt-and-doctrine` and ... `STEP4-INDEX.md` were brought into line": true (S2, M1).
- "The other seven quotes credited to Antony ... are all direct speech": true. This matches round 1's per-record table.
- "Reviews: ... R1 (REVISE: two prose fields and the index), then the R2 recheck": true once this file exists.
- "In the answering-from-sources design record (section 8), a blind Opus checker flagged the same two records. The PM session asked for them to be fixed." I could not find that design record in the repo. A search of `Build/Ministry` and the rest of the tree for the two record ids and the quote wording finds no such section. This is provenance the build thread was given. It may live outside the repo, for example in an Artifact. I have no evidence that it is false, so it is not a finding. If the design record is a repo file, the build thread may add its path.

## Engine check

`PYTHONPATH=. python3 -m engine.m10.cli records desert`: `records desert: PASS`, exit 0.

## Verdict

All four round-1 findings are resolved as worded. Nothing new was introduced.

Verdict: PASS
