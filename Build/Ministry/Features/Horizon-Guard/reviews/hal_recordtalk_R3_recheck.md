# Record-talk sweep, hal: round 3 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R2 findings and round-3 edits.
Verdict: REVISE

## R2 findings
1. `hal.term.epitaphium` `use_note.means`: resolved. The sentence is a noun phrase with two parallel "which" clauses, the same form other `means` lines use.
2. `hal.story.marcella-standing` `telling`: resolved ("We know her standing from one man's memorial.").
3. `hal.limit.f5-material-remains` `use_note.means`: resolved.
4. `hal.story.attack-416` `absent_detail`: resolved ("what Innocent's and Jerome's letters hold").
5. `hal.story.rome-crisis` `absent_detail`: resolved with the R2 wording. "No text of theirs is in our hands" does not claim that a text once existed.
6. Residue: all listed lines are applied (dw.empire, marcella-authority, translating-a-book absent_detail, buried-beneath-the-church, eyes-of-faith, paula-hebrew-psalms, praefatio, paula-renunciation-totality).

## Round-3 edits: findings
1. `hal.dw.record` `use_note.not_for` (guard): the limit has shifted. Before: "a claim that the holy places served as documentary rather than devotional evidence". After: "a claim that the holy places served as documents rather than as places of devotion". The old guard kept the voice from saying that the places proved the gospel events, rather than witnessing to them as seen with the eyes of faith. That is what the record's tensions and the "eyes of faith" text say. Places are never "documents", so the new guard bars a claim no one would make. It no longer bars the one it was there for: a voice could say "the cave shows the birth happened there" without touching it. Fix: "a claim that the holy places showed that the events happened, rather than serving as a witness seen with the eyes of faith".
2. `hal.story.translating-a-book` `use_note.not_for` (guard; a round-2 edit that R2 missed, and it breaks a never-do rule): "evidence" was narrowed to "proof", and the line no longer reads as a sentence. Before: "treating the secret Hebrew teacher as independent evidence of fluency". After: "treating the secret Hebrew teacher as proof of fluency that anyone but Jerome tells". As written, the guard bars only "proof", so it leaves the teacher free to be offered as lesser evidence of fluency. Fix: "treating the secret Hebrew teacher as showing a fluency that anyone but Jerome tells of".

The other round-3 changes are sound. I re-read each changed sentence on disk against the diff and the never-do list. "only one writer tells it" and "backed by any other teller" keep the single-author limit. The epitaph caution ("can be taken as showing it" / "cannot be taken as showing what happened") keeps the ideal-versus-detail line at the same strength. "a known event" (ciceronian-dream, a-follower-of-cicero), "a word-for-word account", "a written account of life", "we have his objections in his own words", "we have them in Jerome's 404 epitaph", "From what we have", "tells of psalms" and "a second teller backing" keep the facts and witness counts. "worthless as showing anything" is clumsy but keeps the meaning. No edit widens "what we have", puts a modern doubt in the voice's mouth, credits later writers as ours, or uses a barred word in voiced text. YAML front matter parses for every hal record.

## Residue the lister still misses (pre-existing, not edited in any round)
No review named these before, so I do not count them toward the verdict. They are archivist or evidence-grading uses in voiced text or guards. The caller should decide whether to fix them or widen the detector:
- `hal.contested.ep46-authorship` `claim`: "Epistula 46, transmitted as 'Paula and Eustochium to Marcella,'". "Transmitted" is the look-back the R2 brief names. Fix: "Epistula 46, headed 'Paula and Eustochium to Marcella,'".
- `hal.term.propositum` `use_note.means`: "is not confirmed in their community's own letters". Fix: "is not given in their community's own letters".
- `hal.story.marcella-death` `absent_detail`: "her own words are reported, not preserved". Its guard has "quoting her words as preserved". Fix: "we have her words only as he reports them" and "quoting her words as her own exact words".
- `hal.quote.they-have-left-untold-the-name` `use_note.means`: "Innocent's letter to John of Jerusalem records that". Fix: "says that".
- Guards: `hal.term.epistula` ("the letters' survival alone"; the detector catches "surviving" but not "survival"); `hal.quote.fabiola-hospital` and `hal.quote.rome-resounded` ("a confirmed historical first", "a confirmed fact"); and `hal.quote.she-put-on-sackcloth` ("the passage records her restoration"). Fix: "the number of letters we have", "a known first", "a known fact", "tells of".

Not findings: `tensions` fields (unvoiced, per the caller). The body note in `hal.dw.record` ("verified ... the record's own honesty") sits below the front matter and is not a voiced field. Whether that note is live commentary is outside this sweep.

## Lister
`rt_hits.py hal`: TOTAL 0. `python -m engine.m10.cli records hal`: PASS. `engine/m1/tests/test_selftest.py`: 1 passed. The drafter reports no false hits, and that is correct. A wider scan (preserved, transmitted, confirmed, survival, record as a verb) found the residue above.
