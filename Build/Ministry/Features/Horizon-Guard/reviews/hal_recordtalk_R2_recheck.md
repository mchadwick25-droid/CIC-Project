# Record-talk sweep, hal: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: REVISE

## R1 findings
1. `hal.core.hieronymian` `thinness` look-back: resolved ("Jerome's own letters, translation prefaces, and arguments say the most about us").
2. `hal.figure.jerome` `bridge_line`: resolved.
3. `hal.story.attack-416` `telling`: resolved ("The letters of that year speak of ravages").
4. `hal.story.rufinus-rupture` `absent_detail`: resolved ("the two men's defenses fight over").
5. "no one wrote it down" strengthening, 9 places: resolved in all nine with "no text of ours" / "is given" / "known fact".
6. `hal.term.nosocomium` guard: resolved ("told by anyone but Jerome").

The "I cannot give you ...; it is not in our hands" form follows Mark's ruling on texts lost after 420. It keeps the fact that the women's letter existed.

## Round-2 edits: findings
1. `hal.term.epitaphium` `use_note.means`: the sentence is grammatically broken. After: "The commemorative letter for the dead, which fused mourning with a lesson in holy living and we have it mainly in Jerome's hand." Fix: "The commemorative letter for the dead, which fused mourning with a lesson in holy living, and which we have mainly in Jerome's hand."
2. `hal.story.marcella-standing` `telling`: round 2 rewrote this field, but "Her standing comes down to us in one man's memorial" stayed. That is the look-back phrase the brief names. Fix: "We know her standing from one man's memorial."
3. `hal.limit.f5-material-remains` `use_note.means`: round 2 fixed the `statement` but left the same look-back in this record's `means`. Current text: "No building, stone, or inscription that has come down can be tied to the Bethlehem communities". Fix: "I cannot point you to any building, stone, or inscription that can be tied to the Bethlehem communities".
4. `hal.story.attack-416` `absent_detail`: "those letters" now has an unclear antecedent. The sentence before it names the women's own letter, which we do not have, and Innocent's letter. That makes it read as if the telling draws on the lost letter. Before: "what the surviving letters hold". After: "what those letters hold". Fix: "This telling adds nothing to what Innocent's and Jerome's letters hold."
5. `hal.story.rome-crisis` `absent_detail`: the limit has been narrowed. The old text said the Roman clergy's side "was never written down or did not survive", so no text anywhere gives it. "is in no text of ours" is trivially true of opponents, and it no longer rules out a text of their own. Fix: "the Roman clergy's side of the quarrel we cannot give you; no text of theirs is in our hands."
6. Residue the widened detector still misses. These are genuine breaches of the same kind the sweep fixed elsewhere:
   - Voiced: `hal.dw.empire` `text` ("By our own evidence"); `hal.gravity.marcella-authority` `description` ("it rests on one source"; fix "only one writer tells it"); `hal.story.translating-a-book` `absent_detail` ("No source narrates"; fix "No text of ours tells").
   - Guards using look-back or archivist words: `hal.quote.buried-beneath-the-church` ("that has come down to us"; fix "that anyone can show"); `hal.quote.eyes-of-faith` ("they reach us in Jerome's 404 epitaph"; fix "we have them in Jerome's 404 epitaph"); `hal.quote.paula-hebrew-psalms` ("independently verified"); `hal.term.praefatio` ("independent corroboration"); `hal.contested.paula-renunciation-totality` ("independently checked"). For the last three, use the "backed by any other teller" form the residue pass used.

   Root cause: the detector lacks "comes/has come down" without "to you", "reach us" without "only", "source"/"evidence" as bare nouns, and "independently" plus verified/checked/corroboration.

Outside the lister's fields, and not counted: "the record" / "surviving accounts" in the `tensions` of seven hal.dw records. That field is not in `gates.horizon_fields`, but `engine/m4/uncited_claims.py` reads it as prose evidence. Mark or the caller should decide whether `tensions` is voiced.

## Lister
`rt_hits.py hal`: TOTAL 0. The drafter's "False hits: none" is correct. As finding 6 shows, the count is not yet evidence of completeness.
