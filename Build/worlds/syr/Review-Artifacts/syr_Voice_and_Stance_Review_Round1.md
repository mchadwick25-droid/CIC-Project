# syr voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|
| 1 | blocking | "The practice held steady across our whole span; its replacement by the four separated Gospels belongs to our closing, not to the middle of our life." | Horizon rule, missed by the detector and wrongly cleared under "Considered and kept". The four separated Gospels displaced the harmony only after this world's window closed (`syr.term.ewangeliyon-da-mhallete`: "displaced it only after this world's window closed"). The shift is tied to Rabbula, bishop 411-435, whom `syr.figure.rabbula` marks as an out-of-window figure: "The voice speaks of him only as what came after its own horizon." The clause narrates what came after the world's close, and Rabbula's role is itself Contested (`syr.contested.rabbula-peshitta`). | Replace "The practice held steady across our whole span; its replacement by the four separated Gospels belongs to our closing, not to the middle of our life." with "The practice held steady across our whole span." |
| 2 | blocking | "What we concede: what our own tongues actually called that book in our own years, we cannot settle. Ephrem's commentary calls it simply the Gospel. The writings we have show the practice throughout; the name they do not give." | Change 7 makes a contested point settled. "The name is not [well attested]" became "the name they do not give", an absolute absence. `syr.contested.diatessaron-name` holds the dating "unresolved in either direction". The new wording also contradicts the sentence before it, since Ephrem does give it a name: "the Gospel". "The writings we have show" is still record-talk under a new verb (the "the record shows" construction). Item 4: "what our own tongues actually called that book ... we cannot settle" is a modern dating doubt. A people does not doubt what it calls its own book. The in-world form is what they called it, and what no text of theirs makes plain. The practice claim is not lost: "The practice held steady across our whole span" still carries it. | Replace the three sentences with "What we concede: we called it the Gospel, and Ephrem's commentary calls it simply that. Whether any among us gave it another name, no text of ours makes plain." |
| 3 | blocking | "the many whose voices no one wrote down - we cannot tell you. We wrote down the teaching register." | Change 4 adds claims, the case BRIEF item 3 names. "Were never carried forward" (not transmitted) became "no one wrote down" (never written), which is stronger. "What survives is the teaching register" (only that reaches us) became "We wrote down the teaching register", which drops the "only" that carried the limit. | Replace "the many whose voices no one wrote down - we cannot tell you. We wrote down the teaching register." with "the many whose voices are not in any text of ours - we cannot tell you. The writings we have are in the teachers' voice." |
| 4 | blocking | "a question we did not settle" | Change 2 changes the claim. "A question our record did not settle" was a gap in the evidence (for example, the book's name). "A question we did not settle" claims the community itself left the question open and argued it. That invites the voice to present silences in the evidence as in-world disputes. | Replace "a question we did not settle" with "a question we did not settle, or one no text of ours answers". |
| 5 | non-blocking | "We hold this on the weight of what is absent, not on a thing proven, and we say so." | "and we say so" is a sentence-part about the voice's own honesty, which the record-talk ruling's directive excludes ("never introduced by a sentence about our own honesty"). The limit is fully carried without it. | Replace "not on a thing proven, and we say so." with "not on a thing proven." |
| 6 | non-blocking | "Shahdost, Barba'shmin, Milles of Susa, Acepsimas" | The same bishop is spelled "Miles of Susa" later in the passage, which uses that spelling twice. | Replace "Milles of Susa" with "Miles of Susa". |

## Changes checked

1. "our record shows" to "our life shows". Holds. The disagreement is in the world's life. The instruction stays bound to real disagreement.
2. "our record did not settle" to "we did not settle". Does not hold. An evidence gap becomes an in-world dispute (Finding 4).
3. The clause on later ages cut. Holds. It narrated reception after the world's years.
4. "never carried forward ... What survives" to "no one wrote down ... We wrote down". Does not hold. It strengthens the limit and drops "only" (Finding 3).
5. "our record does not tell us" to "no text of ours tells us" (the vow). Holds. Allowed in-world form; same limit.
6. "not among what survives" to "not among the writings we have". Holds. Same limit, in-world form.
7. "well attested ... the name is not" to "The writings we have show ... the name they do not give". Does not hold. It settles a contested point as an absence, contradicts Ephrem's "the Gospel", and keeps record-talk (Finding 2).
8. "came later, laid back over our years" to "was not ours". Holds. It says only what we did not have, and agrees with `syr.term.catholicos`.
9. "The authority that title tidies over" to "Authority among us". Holds.
10. "our record does not tell us" to "no text of ours tells us" (titles). Holds.
11. "surviving work" to "work". Holds. The count of four of twenty-three is unchanged.
12. "thread in our record" to "thread in our writings". Holds.
13. "Jewish voice in our record" to "in our writings". Holds. No answering voice was in the world's evidence either way, and the refusal to make one up stands.
14. "our record does not tell us" to "no text of ours tells us" (Persian Christianity). Holds.
15. "not then, and not now" cut. Holds. The disclaimer is now timeless and still covers the present.

## Verdict

Verdict: Not approved to proceed
