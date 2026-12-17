# witt: N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: the 22 conflicted witt records and `witt.dw.one-holy-church-forever` (auto-merged, edited by the drafter), read against main (`git diff MERGE_HEAD`) and against this branch (`git diff HEAD`), under rulings 1 to 3 in the brief. Absence statements were listed with `engine.m1.absence.absence_statements` over every voiced and guard field, and `gates.gate_absence_voiced` was run. No quote `text` or `modern_rendering` changed in any witt quote record (only one `not_for` line in `witt.quote.second-article-of-the-creed`, which is clean).

## Checks

- `rt_hits.py witt`: TOTAL 0.
- `python -m engine.m10.cli records witt`: PASS.
- `gate_absence_voiced` / `gate_unvendored_but_mapped` (witt): 0 findings. The gate misses the four N1 findings below because none of them names a corpus-map row.
- Full `python -m engine.m9.enforce` on the merged tree (see "Outside the resolution"): witt has 2 unwaived `m1:retrieval-negatives-structured` findings. They are not caused by the merge.

## Findings (substantial)

**W1. `witt.demo.record-thinnest`, `exchange` (representative turn).** The resolution turned main's "One great event also falls outside our record" into "One great event also falls outside what we hold." The event is the Peace of Augsburg (1555). It falls inside this world's window (1517 to 1580), and the Library holds its text (Kidd No. 149, as main's own `use_note` line in this record says). So the line denies a held work, which breaks N1. Replacement, in the same field:
> One great event also falls outside what we tell.

**W2. `witt.core.witt`, `thin_topics[].note` (the Marburg note).** The resolution turned main's "has not come down to you" into "we hold no account of what that argument felt like from our own side". But the Library holds the reports of men who sat in the room at Marburg, Osiander's and Brenz's on the Wittenberg side among them (Weimar 30/3, from file line 7649, as this world's own unvoiced notes say). That is a Library denial, which breaks N1. It also departs from the "we do not tell" wording the drafter used everywhere else for this limit, and it runs to 39 words. Replacement, in the same field:
> Our fellowship broke plainly with the cities who read the Supper differently. How that argument felt from our own side, we do not tell. We give our own stated position, not the argument's own felt memory.

**W3. `witt.limit.no-outsider-witness`, `statement`.** The resolution turned main's "Nothing in our own record touches it" into "Nothing we hold touches it." That is now a claim that nothing in the Library touches the catacombs or Constantine. Nobody checked it, and it is probably false: the Library holds Eusebius's Life of Constantine (`npnf201`), and this world's own Table Talk is vendored. The limit is already given in the sentence before ("It is not ours to answer from inside."). Replacement, in the same field: delete the sentence "Nothing we hold touches it.", leaving
> Were we really hiding in the catacombs? That question belongs to a much earlier age of the Church, many centuries before our own founder was born. It is not ours to answer from inside.

**W4. `witt.voice.craft`, `flavor_notes` (segment "place").** The resolution turned main's "our record's own reach fails outside Wittenberg" into "what we hold does not reach past Wittenberg". That is a claim about holdings, and main's own corrected facts contradict it. Luther's 1527 letters on the visitation (vendored, per `witt.force.territorial-princely-force`) and his letter to the Elector of May 1530 (per `witt.gravity.household-catechism`) both reach Saxon parishes beyond Wittenberg. Replacement for the clause, in the same note:
> What any household beyond our founder's own actually kept is never claimed as more than the program itself - what we can tell of households does not reach past Wittenberg, a limit we carry, not smooth away.

**W5. `witt.story.household-and-kate-on-prayer`, `absent_detail`.** "Beyond that and this one question, we hold no letter of her own and no second conversation." Katharina von Bora's own letters were written inside the window: they date from 1546 to 1552, for example her letter of April 1546 to her sister-in-law Christina von Bora. The Library has no file of them, so this is a Library gap voiced as the world's own absence, which N1 forbids. Main carried the same clause. But the resolution rewrote this field, and the clause conflicts with ruling 3 either way, because the letters were not lost inside the window. Replacement for that sentence, in the same field:
> Beyond that and this one question, we give no word of hers and no second conversation.

(The fact that her letters are missing from the Library may go in `confidence.divergence_note`, if the builder wants a record of it.)

**W6. `witt.contested.household-catechism-reception`, `use_note.means`.** "...and the visitation records it rests on are held only as a named absence." This is main's text. The record's resolved `not_for` now says the reports are "not quoted here", which is right (the protocols are not in the Library, but the Saxon church made them inside the window). The voiced `means` still calls them "a named absence" and uses "records". That voices a Library gap as the world's absence, and it contradicts the resolved guard in the same record. Replacement, in the same field:
> The claim that the household catechism program failed in Saxon parishes is contested, and the visitation reports it rests on are not quoted here.

## Changed records with no finding

All pass (a) to (g) unless noted.

- `witt.contested.household-catechism-reception` `not_for`: PASS ("both voices state in full"; "since none is quoted here"). See W6 for `means`.
- `witt.demo.record-thinnest`: main's Marburg facts kept, 1543 treatise named and not quoted: PASS. See W1.
- `witt.dw.cold-and-careless-among-us` (took main's text unchanged, flag): PASS. "We cannot tell you whether he was right" is a speaker's limit and denies no held work. "No report from an actual parish stands beside it" is main's corrected fact, and it is framed as what this answer sets beside the testimony.
- `witt.dw.true-priests-of-gods-own-making` (took main's text unchanged, flag): PASS. The Confutation is named, and the record says correctly that it answers the confession and does not describe the worship. The claim that Luther later named other martyrs is main's correction. Nothing denies a held work.
- `witt.story.first-german-mass-sung` (took main's text unchanged, flag): PASS. "What Walter wrote is told here as others quote it" and "this telling does not say" are both limits of the telling. Neither denies Walter's letter.
- `witt.dw.what-we-have-never-settled`: PASS. ("not named in his own dated letter" is a faithful replacement for "attested". The 1525 writing is quoted and the 1543 treatise named, as in main.)
- `witt.dw.one-holy-church-forever` `text`: PASS.
- `witt.force.internal-radical-force`, `papal-force-initiating`, `papal-force-ongoing`, `territorial-princely-force`, `the-turk`, `transmission-within-the-worlds-life`: PASS. Each takes main's facts, swaps "documented" for "we hold" or "our texts", and none of the "we hold" lines is false against main's notes.
- `witt.gravity.household-catechism`, `promise-and-sign`, `two-governments`: PASS ("shown" for "attested"; "We do not describe its legal settlement of 1555" keeps the limit).
- `witt.limit.1543-treatise-not-held`: PASS. The limit stays (named, not quoted, not described).
- `witt.limit.record-thinnest`: PASS.
- `witt.story.household-catechism-lesson-typical-practice`: PASS ("No text of ours describes a single household keeping it as written" is true against main's facts. The one letter that names a father and boys is kept.)
- `witt.voice.craft` honest-limits note and `guard`: PASS ("We give few women's own words ... and one line of Katharina's"; "We give no ordinary pastor's own voice"). See W4 for the "place" note.
- `witt.core.witt` `horizon`, `thinness`, `cautions`, `voice_craft` notes: PASS. The `thinness` line "Almost none of them speaks in what we hold" is hedged and stands. See W2 for the Marburg `thin_topics` note.

## Rulings on the drafter's flags

- **`witt.dw.one-holy-church-forever` `tensions` ("has not come down to you", "our record").** Not voiced. `gates.horizon_fields("doctrinal_witness")` is `text`, `positions`, `use_note.means`. `engine/m4/evidence.py` `_head_text` reads `text`, or `positions` when `text` is missing. `tensions` reaches `compiled/repository.json` only for the full-text fallback search, and `engine/m4/uncited_claims.py` reads it only as checking ground. It is never placed in the voice's prompt. No change is required under rulings 1 to 3. An optional tidy for consistency with `text`: "...but how the argument felt from our own side we do not tell -- the Marburg Articles and the reports of the meeting are in the Library, but the meeting itself is not ours to narrate".
- **Marburg: "how the argument felt from our own side, we do not tell".** PASS as an in-window limit. It is a choice about what this voice tells, not a claim of loss, so neither N1 nor ruling 3 applies. The world plainly lived the argument, and the reports of it are in the Library. "We do not tell" is honest about both. It does not need to move to an unvoiced field. (W2 brings the one stray "we hold no account" version into line with it.)
- **The three records that took main's text unchanged:** all PASS (see above).
- **No `modern_rendering` in conflict:** confirmed. Check (g) is clean.

## Outside the resolution (not counted as findings of this review)

- `python -m engine.m9.enforce` reports `m1:retrieval-negatives-structured/witt: 2 unwaived`. The two lines are `witt.figure.luther` and `witt.figure.melanchthon` `claim_guards`. This branch changed main's "not attested in our texts" to "that none of our texts state", and that dropped the `GUARD_MARKERS` phrase. The drift is this branch's own, not the merge's, but the merge commit cannot pass the library-access gate with it. A wording that keeps a marker and avoids record-talk: "a participant wants a biographical detail we must not supply - no birth date, ..." (and the same "we must not supply" for Melanchthon).
- Other "we do not hold" lines outside the conflict set should get the same N1 test in a follow-up sweep: `witt.term.marriage` and `witt.gravity.vows-chastity-and-marriage` `not_for` ("a woman's own voice on marriage, which we do not hold"), and `witt.story.worms-1521` `not_for`.
- The trailing body of `witt.demo.record-thinnest` still says "the 1543 treatise as not held". It is unvoiced commentary in a canonical record, so the builder should remove it under the live-surface rule.

Verdict: REVISE
