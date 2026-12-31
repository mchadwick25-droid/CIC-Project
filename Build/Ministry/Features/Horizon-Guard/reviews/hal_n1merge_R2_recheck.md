# hal: N1 / record-talk merge resolution, round 2 recheck

Reviewer: Opus
Date: 2026-12-17
Cycle reset: as round 1 (the N1 merge under Mark's reconciling ruling); this is round 2 of that cycle.

Scope: a targeted recheck of findings H-1 to H-6 in `hal_n1merge_R1_review.md` and the change log ("Merge, round 2" and "Merge, gate residue (after round 1)"), read in the committed merge 86c80e20. The guard change on `hal.story.translating-a-book` has its own ordered review and is not re-reviewed here.

## Findings

| finding | records | verdict |
|---|---|---|
| H-1 | story.attack-416 `telling`, `absent_detail`, `use_note.means`, `narrative_tier_justification` | FIXED, as written. The loss sits only in the unvoiced `narrative_tier_justification`. |
| H-2 | story.rufinus-rupture `absent_detail`, `not_for`, `narrative_tier_justification` | FIXED, as written. |
| H-3 | core.hieronymian `thinness` | FIXED. "I cannot give you a text any of the women wrote." |
| H-4 | story.rome-crisis `absent_detail` | FIXED. Main's either-or is restored in the world's own terms. |
| H-5 | demo.women-own-words; demo.woman-authority; limit.f5-women-own-words `statement` (3 lines) and `means`; story.marcella-standing `telling`, `absent_detail` | FIXED, all as written. The loss stays in the unvoiced homes: f5 `why_sources_cannot_answer`, and marcella-standing `text` ("The letters she wrote him are lost"). `story` horizon fields do not include `text`. |
| H-6 | quote.innocent-ravages, quote.they-have-left-untold-the-name, term.pelagianism `not_for` | FIXED, as written. |

## Gate residue

| record / field | verdict |
|---|---|
| story.day-at-monastery `claim_guards` | PASS. "we must not supply it" keeps a guard marker. The reason ("no text of ours gives it") still stands in `absent_detail` and `use_note.means`, so no limit is lost. |
| term.monasterium `claim_guards` | PASS. The limit stays in `senses.evidential` and `not_for`. |
| gravity.epistolary-formation `description` | PASS. "We kept our letters, and that is part of why they fill our account of ourselves. They mattered, but that is not the only reason." This keeps the survival-bias point in plainer form. No record-talk. |

None of these changes adds record-talk, denies a held work, names a post-window source, invents anything or drops a limit. All read plainly.

## Ruling: the two lines left as they are

`hal.term.pelagianism` `senses.translational` ("Their own words are lost") and `hal.force.pelagian-attack` `manifestations` ("whose own letter is lost"). **Confirmed: not voiced.**
- `gates.horizon_fields("term")` = `plain_meaning`, `quick_meaning`, `use_note.means`. `gates.horizon_fields("force")` = `description`, `use_note.means`. Neither type has an evidence rider.
- I compiled hal in memory with `engine.m2.builders` (prompt, capsule, chunks, retrieval, repository). Neither phrase is in `prompt.txt`, the capsule, any chunk or `retrieval.json`. Both are only in `repository.json`, which the fallback search reads and which the voice is not given. The term chunk (`_chunk_text`) carries only `plain_meaning`, `world_word` and `quick_meaning`.
- Note, not a finding: `senses.translational` is participant-facing. `engine/m1/spoken_fields.py` marks it "card-page", and `engine/m4/term_glosses.py` sends it to the gloss card under "In this world". It is not the voice speaking, and it states a true present fact in the third person ("Their own words are lost. Only the pope's letter about their report survives."), so neither N1 nor ruling 3 applies. If the builder wants the card to read in-world, a possible wording is: "The report that reached Rome came from the women of the community, Eustochium and the younger Paula. We give it only through the pope's letter about it."

## Checks

- `rt_hits.py hal`: TOTAL 0.
- `python3 -m engine.m10.cli records hal`: PASS.

Verdict: PASS
