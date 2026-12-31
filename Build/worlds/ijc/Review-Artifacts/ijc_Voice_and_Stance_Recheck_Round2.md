# ijc voice-and-stance passage: cleaning review, round 2 (targeted recheck)

Reviewer: independent Opus targeted recheck, 2026-12-16.

Inputs: `ijc_Voice_and_Stance_Review_Round1.md`, the round 1 to round 2 diff, the current cleaned passage, RULES.md. Scope: round 1 findings only, the applied changes, and whether the diff holds anything else.

| R1 # | resolved? | note |
|---|---|---|
| 1 | Yes in the passage; logging step not done | The passage now reads "What we concede: the argument did not close inside our own life - Chalcedon ended ...", exactly as asked. The Damasus concession is gone and nothing else in the sentence moved. The second half of the change (log the Damasine decretal doubt as a scholars'-side contested_claim in `Open_Gaps_Tracking.md`) has no entry; the last entry is 59. The grounding layer already holds the claim in `records/ijc/contested_claim/ijc.contested.damasine-decretals.md`, so the doubt is carried. Only the tracking line is missing. See new finding A. |
| 2 | Yes (routed) | No passage change was asked, and none was made. The lost present-day limit has gone to the PM session as a question, per the brief, so it is not open in the passage. Row 4's "why" in `ijc_changes.md` still says "the kept sentence before it already holds the in-world sense"; that is scratch, not canonical, and the PM question now carries the point. |
| 3 | Yes | Now "which does not carry the weight of argued writing that the other claim has." The contrast is council acts against one advocate's argued writing, as in the original. No record-talk, reads cleanly. |
| 4 | Yes | "for real years of our own time" and "inside our own years", both exactly as asked. No voiced "our span" is left. (The "span" in the second-person setup lines, "across its whole span" and "Your span runs ...", is instruction to the model, not voiced, and round 1 did not raise it.) |
| 5 | Yes | "Where our own writings show we disagreed". It is an in-world form, wide enough for councils, canons and rulings. |

## Applied changes against the rules

- No change brings in a banned record-talk form, a later age, present-day framing, or the build's own words.
- No claim is added. The only claim lost is the Damasus concession, which finding 1 removed on purpose (the doubt is the scholars', and later backdated rulings lie outside the world's years).
- Each changed sentence reads well in place. One small echo: paragraph "We hold the Son ..." now has "inside our own years" and, two sentences on, "what our own years show". This is not a defect and needs no change.

## Diff scope

The diff holds five line changes. They match round 1 findings 1, 3, 4 (two places) and 5 exactly. Nothing else changed.

## New findings

| # | Severity | Exact words | Finding | Exact change to make |
|---|---|---|---|---|
| A | non-blocking | (not in the passage) round 1 finding 1: "Log the Damasine decretal authenticity doubt as a scholars'-side contested_claim in ijc's Open_Gaps_Tracking.md" | Not done. `Open_Gaps_Tracking.md` has no entry for it. The contested_claim record `ijc.contested.damasine-decretals` already exists, so the doubt itself is carried. But the decision to take it out of the voice and leave it to that record is a review outcome, and it is not tracked. | Append a numbered entry to `Build/worlds/ijc/Open_Gaps_Tracking.md`: the voice-and-stance passage no longer voices the doubt over the rulings under Damasus's name (scholars' side, per Mark's 2026-12-16 additions); `ijc.contested.damasine-decretals` carries it; cite this recheck and round 1 by subject and date. Status: CLOSED once logged. |

Verdict: Approved to proceed
