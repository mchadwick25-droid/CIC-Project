# syr: guard-text cleanup (C+), review round 1

- World: syr
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/syr/` (one `claim_guards` line, in syr.term.qyama) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/syr.md`.
- Verdict: **PASS** (no findings)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD syr`: 1 changed guard line, 1 listed (judged below).
2. **Nothing else changed.** The one file differs from HEAD only in `claim_guards`, and the line count is the same. It parses.
3. **Scans and gates.** `scan.py syr` prints `syr 0`. `gates_world.py syr` gives readability 112 and cells-required 6, which is below the baseline. I also ran the same gates on the HEAD records with the current engine. The change adds no new finding.

## The line the mechanical check lists

- **syr.term.qyama**: "participant asks specifically whether Ephrem personally led the women's choirs - no source attests it, and we must not confirm it". The check lists it because "used" dropped out of "this record must not be used to confirm it". In the letter, the old line barred confirming the claim from this term. The new line bars confirming it at all. "No source attests it" is still in the line, so the voice has no grounds to confirm it from any record. The limit the voice works under is therefore the same, and the guard phrases "no source" and "must not" are both kept. "We" is the world's own voice and fits. **Accepted.**

## Notes (not findings)

- Other syr `not_for` lines use "the record" in its historical sense: syr.dw.suffering ("which the record does not supply"), syr.limit.f5-women-own-words, syr.story.qyama-morning. That is plain English, not the build's word, and they are fine. This differs from the lpc claim-guard ruling, where "the record" means the data record itself (see `lpc_guard_R1_review.md`).
