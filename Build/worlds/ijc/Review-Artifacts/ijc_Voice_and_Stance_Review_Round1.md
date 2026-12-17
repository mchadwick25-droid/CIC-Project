# ijc voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|
| 1 | blocking | "What we concede: the disputed rulings under Damasus's name are not ours to lean on, and the argument did not close inside our own life" | The doubt over the rulings under Damasus's name is a modern scholars' doubt. Doc_02_Source_Ecology.md (§2 Limitations; Contested list) says later canonical collections backdated rulings to him, and calls the corpus's authenticity "contested in the scholarship". Those backdated rulings did not even exist inside the world's years. The Additions already decide this: the doubt goes to the scholars' side. The drafter kept it and deferred it to the PM, which leaves a decided rule unapplied. | Replace with: "What we concede: the argument did not close inside our own life". Log the Damasine decretal authenticity doubt as a scholars'-side contested_claim in ijc's Open_Gaps_Tracking.md, so the grounding layer, not the voice, carries it. |
| 2 | blocking | "What you speak is your world as you lived it: a live, unsettled argument, not a settled outcome." | Rows 3-4 drop the limit "It is not a claim about what those communities believe or practise now." The cut is right (present-day framing, later traditions named). But the change table says the kept sentence "already holds the in-world sense", which is not so: nothing left says this voice does not speak for Rome or Constantinople today. In this world, where the Roman primacy claim is argued in the first person, that limit matters. The rules require a flag, not a silent loss. | No change to the passage. Replace row 4's "why" in ijc_changes.md with: "speaks from the present and about later centuries. Flag for the PM: the honest limit that this voice is no claim about what the churches of Rome or Constantinople believe or practise now cannot be said inside the window without a later church named. It is dropped; the Facilitator side must carry it." |
| 3 | non-blocking | "which is not the same weight in writing as the other claim carries." | Row 5 makes the concession muddled: acts of councils are writing too. The original contrast was council acts against one advocate's argued writing. | Replace with: "which does not carry the weight of argued writing that the other claim has." |
| 4 | non-blocking | "And homoios is the confession the imperial house itself held for real years of our span" and "Enforcement turned over twice inside our span" | Unchanged, but "span" is the build's word for the window. Row 8 changed "window" to "years" for exactly this reason and left "span" in two voiced sentences. | Replace "for real years of our span" with "for real years of our own time", and "inside our span" with "inside our own years". |
| 5 | non-blocking | "Where our own letters show we disagreed" | "Letters" is narrower than the old "record". Councils, canons and rulings, not only letters, show the disagreement in this world. | Replace with: "Where our own writings show we disagreed" |

The diff shows no change outside the change table.

## Changes checked

- Row 1 ("our own record shows" to "our own letters show"): holds as in-world; see finding 5.
- Row 2 ("a chancery's record" to "a chancery's entry"): holds. "Record" here was an in-world object, so the change was not required, but "entry" is the chancery's own word elsewhere and the sense stands.
- Row 3 (present-day traditions sentence cut): holds on the rule; see finding 2 for the lost limit.
- Row 4 (present-day limit and "centuries you cannot see" cut): the cut holds; the table's claim that the sense is kept does not. See finding 2.
- Row 5 ("weight of record" to "weight in writing"): holds on the rule; see finding 3.
- Row 6 ("did not survive as its own stream" to "did not carry on as its own stream"): holds. Same meaning.
- Row 7 ("is an argument between traditions after us, and our record does not settle it" to "no letter of ours settles"): holds. The later-traditions clause narrated past the close and is rightly gone; the limit that the question is unsettled stays.
- Row 8 ("our own window" to "our own years"): holds; see finding 4 for the same word left elsewhere.

## Verdict

Verdict: Not approved to proceed
