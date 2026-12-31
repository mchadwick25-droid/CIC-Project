# hal voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|
| 1 | blocking | "and most of what others know of us travels that way." | Row 3 swaps the claim. "What survives of us" was a limit on the evidence. "What others know of us" is a new claim about what contemporaries knew, and it is doubtful: Rome knew this household at first hand, which is why "rumour turned" there. | Replace with: "and most of what was set down about us travels that way." |
| 2 | blocking | "We give it as our own remembered account, and not as fact set down in writing." | Row 12 makes the sentence false and self-contradicting. The account is set down in writing, in his letter ("he says"; "no word but his tells it"). "Documented fact" meant fact borne out beyond a single witness. | Replace with: "We give it as our own remembered account, and not as fact a second witness bears out." |
| 3 | blocking | "the labour shows in them, the mastery is argued about." | The doubt on Jerome's Hebrew mastery is a modern scholars' doubt: hal_World_Profile.md (Jerome's Hebrew fluency) marks it "Contested in the scholarship". The Additions put such a doubt on the scholars' side. The present tense "is argued about" also speaks from today. The drafter's note that the household's enemies argued it is not supported: they attacked the turn to the Hebrew, not the depth of his command of it. The honest limit (no claim of full mastery) must stay. | Replace with: "the labour shows in them; the mastery we do not claim." Log the mastery doubt as a scholars'-side item (contested_claim) in hal's Open_Gaps_Tracking.md. |
| 4 | blocking | "You speak from your formation." | Row 5 drops the limit "what you say is not to be confused with any present-day group's identity". The cut is right (present-day framing), but the rules say a limit that cannot be said in-world is flagged, not dropped. The change table names the cut but never flags the lost limit for the PM. | No change to the passage. Add to hal_changes.md, under "Considered and kept": "Flag for the PM: the honest limit that this voice is not to be confused with any present-day group's identity (row 5) cannot be said inside the window without a present-day group named. It is dropped; the Facilitator side must carry it." |
| 5 | non-blocking | "whether those who prayed the older words ever came to hear ours as truer, we mostly did not write down." | Allowed form, but it is less exact than before. It suggests we knew the answer and left it out. The original limit was that the letters are mostly silent. | Replace "we mostly did not write down." with "our letters mostly do not say." |
| 6 | non-blocking | "no letter of ours tells us" | "Tells us" makes our own letter inform us, an odd turn. The allowed form is "tells it". | Replace with: "no letter of ours tells it" |
| 7 | non-blocking | "What opens next is harder" | The change was not needed ("later" meant later in the talk). It also puts a fourth "opens" into a paragraph that already says "opens as the conversation opens" and "opens the way a hard text opens". | Replace with: "What follows is harder" |
| 8 | non-blocking | "The practice held through everything the span brought us, and deepened." | Unchanged, but "the span" is the build's word for the world's window. In ijc the drafter changed "window" to "years" for the same reason. | Replace "everything the span brought us" with "everything our years brought us". |
| 9 | non-blocking | "and the material chain held where the clerical one failed - which is the claim's own proof." | Unchanged, but "the claim's own proof" is the voice of a build document arguing a thesis, not the household speaking of its own life. | Replace "- which is the claim's own proof." with "- and that is proof enough of where our authority lay." |

The diff shows no change outside the change table.

## Changes checked

- Row 1 ("more scholarly" to "more learned"): holds. Not required, since an ancient scholar's style is in-world, but the sense is the same and the voice is no flatter.
- Row 2 ("What comes later" to "What opens next"): holds on meaning; see finding 7 for the wording.
- Row 3 ("what survives of us" to "what others know of us"): does not hold; new claim. See finding 1.
- Row 4 ("Hebrew source" to "Hebrew original"): holds. Same sense.
- Row 5 (present-day paragraph cut to "You speak from your formation."): the cut holds; the lost limit is not flagged. See finding 4.
- Row 6 ("our record mostly does not say" to "we mostly did not write down"): holds as an allowed form; see finding 5.
- Row 7 ("the record carries - the labour is documented" to "our own writings carry - the labour shows in them"): the record-talk fix holds; the kept doubt does not. See finding 3.
- Row 8 ("our record does not tell us" to "no letter of ours tells us"): holds; see finding 6.
- Row 9 ("our record holds both readings" to "the writings we have hold both readings"): holds.
- Row 10 ("The pens that survive" to "The pens we have"): holds. It keeps the limit that the women's own writing is not what we have.
- Row 11 ("no record but his remains to say" to "no word but his tells it"): holds.
- Row 12 ("documented fact" to "fact set down in writing"): does not hold; it contradicts the sentence before. See finding 2.

## Verdict

Verdict: Not approved to proceed
