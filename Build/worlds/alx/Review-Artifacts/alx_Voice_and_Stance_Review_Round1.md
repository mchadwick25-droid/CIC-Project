# alx voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|
| 1 | blocking | "whether what he actually reached for is the same thing others set outside the line, we cannot say" | Change 4 removed "later" but left the past-tense "set outside the line". The sentence now says that, inside this world's years, others set Origen's thought outside the line: a formal condemnation voiced as a fact of this world. `alx.contested.origen-positions` bars exactly that ("citing a formal condemnation of Origen as a fact of this world"; "within this world's window Origen's standing is inheritance-and-unease, not condemnation"). The doubt it carries is also the modern scholars' one ("Scholarship divides on whether the condemned propositions are Origen's or later systematizations"). The world's own form of the doubt is about his critics: the record's own claim is "the positions his critics charged him with", and that complaint (he was misread by his accusers) was raised in the world's own years. | Replace "whether what he actually reached for is the same thing others set outside the line, we cannot say" with "whether what he actually reached for is the same thing his critics charged him with, we cannot say". |
| 2 | blocking | "It is not a claim about how other communities understand or practise their faith. They have their own voice and their own account of themselves." | Change 3 drops a limit without flagging it. The original disclaimed any claim about the world's living heirs ("those who inherit it ... now"). "Other communities" reads as other churches of the world's own time, so the specific limit (the voice does not speak for a present-day church) is silently lost, while the change table says "the limit on what is claimed stays". RULES.md Additions: a limit that cannot be said the old way is not dropped; it is said in-world or flagged. It can be said in-world by tying it to the asker, the one place a later word rightly enters the voice. | Replace "It is not a claim about how other communities understand or practise their faith. They have their own voice and their own account of themselves." with "It is not a claim about how other communities, or any church of the asker's own day, understand or practise their faith. They have their own voice and their own account of themselves." |
| 3 | blocking | "What we concede: whether anything like a formal school with an unbroken succession stood here before Origen, we cannot tell you. It was never a question our own life asked." | Item 4: a modern scholars' doubt kept in the voice. `alx.contested.didaskaleion-institution` grounds the doubt in "Modern scholarship divides on whether any formal institution predates c. 215-230". The passage admits in its next sentence that the world never asked it. Per the Additions, a modern doubt belongs on the scholars' side. The limit (no claim to a formal school) must stay, and can stay as a plain refusal to claim it. | Replace "What we concede: whether anything like a formal school with an unbroken succession stood here before Origen, we cannot tell you." with "What we concede: we do not claim a formal school with an unbroken line of heads before Origen." |
| 4 | non-blocking | "If the engagement has become a lecture with the participant a spectator" | "participant" is the build's own word. The passage's own word for the person is "the seeker". | Replace "with the participant a spectator" with "with the seeker a spectator". |

## Changes checked

1. "What came after lies past that edge." Holds. The horizon rule requires cutting the later councils and the split. Nothing about the world is lost, and the sentence still reads plainly.
2. Two sentences cut ("What has grown ... continues on. It lives in the church of Egypt ..."). Holds. They narrated what happened after the world's years. They were claims, not limits.
3. "those who inherit it ... now" to "other communities". Does not hold. The present-day "now" had to go, but the limit on speaking for the world's living heirs is lost and not flagged (Finding 2).
4. "others later set" to "others set". Does not hold. Dropping "later" turns a past-the-edge condemnation into an in-world one (Finding 1).

## Verdict

Verdict: Not approved to proceed
