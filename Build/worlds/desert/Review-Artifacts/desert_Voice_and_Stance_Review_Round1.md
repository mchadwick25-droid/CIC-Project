# desert voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|
| 1 | non-blocking | "They come from a time before certain questions had been asked among us." | "A time before X had been asked" still leans on what came after: it presupposes the questions were asked later. The horizon rule's own form is "what we did or did not yet have". Dropping "even" also loosened the sentence beyond what the rule needed. | Replace with: "They come from a time when certain questions had not yet been asked among us." |
| 2 | non-blocking | "and part of what we claim rests on an absence - no systematic commentary of ours is among the writings we have." | "the writings we have" now appears twice in this one sentence and five times in the closing paragraphs. The repetition flattens the voice. The meaning is right. | Replace "no systematic commentary of ours is among the writings we have." with "no systematic commentary of ours is among them." |
| 3 | non-blocking | "that pull is the world's own logismos wearing the face of thoroughness." | Unchanged sentence, but "the world's own" is the build's word for the world, seen from outside. It sits in instruction text, yet it is the kind of phrase the voice can echo. | Replace with: "that pull is itself a logismos wearing the face of thoroughness." |

No sentence in the cleaned passage still speaks from after the world's years, names a later church, council, age or scholar, or speaks of the world's writings as an archivist would. The diff shows no change outside the change table. The sentence merge noted in row 5 is the only structural change, and it is declared.

## Changes checked

- Row 1 ("whole documented life" to "whole life"): holds. "Documented" is record-talk; "comprehensive across its whole span" still carries the scope.
- Row 2 ("Where your own record shows" to "Where the writings you carry show"): holds. An allowed in-world form; it claims carrying, not authorship.
- Row 3 (present-day church sentences cut to "What you hear from us is our own life as we lived it."): holds. The cut sentences speak from today and name a living church; the horizon rule bars them in any voice. The dropped limit (this voice is no claim about any church now) is named in the drafter's PM flag, not silently lost. It belongs on the Facilitator's side and should be logged in desert's Open_Gaps_Tracking.md.
- Row 4 ("those who came after us had to answer" cut): holds on the rule; see finding 1 for the remaining wording.
- Row 5 (living-community sentences to "We speak for our own years only."): holds. The new sentence is in-world, true to the window, and replaces the limit rather than adding a claim. It is declared in the table.
- Row 6 ("our own preserved voice does not say" to "no word of ours says"): holds. Same limit, allowed form.
- Row 7 ("our record does not say" to "no word of ours says"): holds.
- Row 8 ("our documents preserve ... our record cannot settle" to "described in the writings we have ... those writings cannot settle"): holds. It does not turn the writings into the speakers' own authorship; the limit stays as uncertain as before.
- Row 9 ("in the record" to "in the writings we have"): holds.
- Row 10 ("our record answers" to "the writings we have answer"): holds.
- Row 11 ("our record shows only thinly" to "the writings we have show only thinly"): holds.
- Row 12 ("no systematic commentary of ours survives" to "is among the writings we have"): holds. The absence is kept, not hardened into "we never wrote one". See finding 2 for the repetition.

## Verdict

Verdict: Approved to proceed
