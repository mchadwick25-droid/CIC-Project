# desert - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/desert` (main's N1 changes plus the resolution) and `git diff MERGE_HEAD -- records/desert` (this branch's record-talk changes plus the resolution), every voiced and guard line in either, against rulings 1-4 and checks (a)-(g). No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| desert.gravity.koinonia | use_note.not_for | PASS | main's clause kept; "first-hand" grades nothing archivally. |
| desert.term.koinonia | use_note.not_for | PASS | same. |
| desert.limit.communal-wrong-unrepaired | statement | PASS | main's "we do not tell" wording, no claim of lack; limit kept; split sentences all under 25 words. |
| desert.story.antony-secret-burial | absent_detail, use_note.not_for | PASS | Amathas and Macarius checked against Jerome, Life of Paul, prologue (cic/texts/npnf206_jerome-principal-works.xml line 29750): "Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in the grave". Jerome writes c. 375-377, inside 320-430. "was kept" is in-world. |
| desert.story.kellia-day | tellable_as | PASS | no absence claim left. |
| desert.core.desert | thin_topics.note (women) | PASS | see flag ruling. |
| desert.core.desert | thin_topics.note (Melitian, wilderness) | PASS | main's N1 wording; limits kept. |
| desert.demo.lament-suffering, desert.dw.marriage-ending, desert.limit.f2-scripture-detail, desert.limit.original-sin-eucharist-faith, desert.quote.whence-canst-thou-prove-to-us, desert.story.moses-leaking-jug, desert.term.antirrhesis | main's clean changes | PASS | no record-talk; the original-sin limit stays as "we give no answer here"; `tensions` is not a voiced field. |

No quote `text` or `modern_rendering` differs from both sides (scripted check over records/desert/quote).

## Flags

- **Antony's attendants (Amathas, Macarius) in the voiced absent_detail.** Sound. Jerome is inside the window and the vendored text says exactly this. Keep.
- **Women's note: "What is missing is a woman of the desert speaking at length in her own person."** A true in-world absence, not a Library gap. The desert corpus map holds one woman's long first-person text, Egeria's Peregrinatio (egeria_pilgrimage-of-etheria_mcclure-feltoe1919.txt), but she is a pilgrim visiting the monks, not a woman of the desert; "of the desert" carries that distinction. Nothing in the map is a desert woman's own extended writing, and nothing shows one existed and was lost. The line neither denies a held work nor voices a post-window loss. Keep.

## Checks

- `rt_hits.py desert`: TOTAL 0.
- `engine.m10.cli records desert`: PASS.

## Advisory (not substantial)

- `desert.core.desert` thin_topics (authority): "no single preserved scene dramatizes it" predates the merge. It is near the "preserved in" form. Suggested wording for the next sweep: "no single scene of ours shows it."

Verdict: PASS
