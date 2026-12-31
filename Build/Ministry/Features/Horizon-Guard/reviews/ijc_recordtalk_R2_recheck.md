# Record-talk sweep, ijc: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: REVISE

## R1 findings
1. `ijc.dw.women-authority-cost` positions: resolved. The text now reads "are in our hands".
2. `ijc.story.altar-of-victory` absent_detail: resolved. The text now reads "we know the laws existed; we did not write down how they were enforced".
3. `ijc.demo.hypocrisy` exchange: resolved. "reaches us" is gone, and the limit is scoped to "our hands".
4. `ijc.demo.want-to-believe` / `ijc.limit.marriage-money`: resolved. The texts now read "We have no such pages" and "We did not write those pages".
5. `ijc.dw.how-we-read` text: resolved. The text now reads "we leave aside". The guard now reads "our texts take up", which is a coverage claim and is correct.
6. `ijc.limit.later-questions` statement: resolved. The text now reads "an answer we did not give".
7. `ijc.figure.justina` bridge_line: resolved.
8. `ijc.contested.homoian-content` / `ijc.core.imperial-juridical` thin_topics: resolved. "reaches us", "precarious fragment" and "hostile transmission" are gone.
9. `ijc.demo.ordinary-day` / `ijc.limit.f5-ordinary-day`: resolved. The text now reads "they appear, singing".
10. Detector coverage: mostly resolved. One example that R1 named by text is still in place (see round-2 finding 1).

## Round-2 edits: findings
1. `ijc.demo.woman-authority` `exchange`: R1 finding 10 named "Our own transmission names her" as one of its examples. The text is unchanged. The same exchange also says "Both women reach us only through men with their own stake in the telling", which is the look-back "reach us" form. The round-2 log says the R1 examples were fixed, but this one was not. Neither phrase is caught by the widened detector: the "it reaches us" pattern matches "reaches us" and "only reach us", but not "reach us only", and the "transmission" pattern does not match "our own transmission". Fix: "Our own histories name her as the one behind the machinery..." and "We know both women only through men with their own stake in the telling". Also widen the pattern to cover `\breach(?:es)?\s+us\s+(?:only|mostly|through)` and `\bour\s+(?:own\s+)?transmission\b`, then re-run the lister.
2. `ijc.gravity.primacy-claiming` `description`: dropping "documented" has turned a bounded claim into an absolute one. Before: "It is the last documented collision of these claims." After: "It is the last collision of these claims." A voice that ends in 451 cannot say this was the last collision ever, and that is also false: Rome and Constantinople clashed again over rank well after Canon 28. Fix: "It is the last collision of these claims in our years."
3. `ijc.figure.julius` `bridge_line`: the new sentence is hard to read, because it repeats "we hold" and "that". Before: "his is the earliest surviving voice of that claim." After: "Among the letters we hold, his is the earliest we hold that voices that claim." Fix: "Among the letters we hold, his is the earliest to voice that claim."

The other round-2 edits are sound. I checked these:
- The core cautions: "would have to prove", "a mark of", "view of".
- The new uses of "we know ... as their opponents told it".
- The fields of `dw.record-under-question`, `dw.room-for-hesitation`, `dw.baptism-threshold` and `dw.ancient-custom`.
- `gravity.episcopal-independence` ("As we tell it"; "best known in our years").
- `gravity.orthodoxy-enforcement` ("speaks for").
- The vigil, letter-that-outranked, emperor-penance and vision absent_details.
- `contested.damasine-decretals` not_for ("proves").
- The voice_craft notes.

In all of these the limit keeps its strength and scope, no fact is lost, and the grammar holds. "if that helps you where you are" was never record-talk, but changing it does no harm. `dw.*` `tensions` still carries archivist wording. It is outside scope: `engine/m1/gates.py` marks it as a build-process field that is not compiled into the voice.

## Lister
`rt_hits.py ijc`: TOTAL 0. The two phrases in finding 1 are missed by the current patterns, so they are not false hits. They are evidence of a gap in the detector.
