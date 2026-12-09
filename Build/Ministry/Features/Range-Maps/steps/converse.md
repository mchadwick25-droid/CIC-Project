# Step 4: Converse

Chloe answers the same visitor questions twice: once with today's context, once with today's context plus the question's range map. No metered model call. Helpers stand in for the model by writing reply files (Decision-Log, entry 8).

## The set

Fourteen questions, two per cluster (entry 16). Real visitor questions where the Question Repository marks them `s: REAL`; otherwise the Repository's own wording, from the sub-questions where the map shows the widest range.

| Question | Wording | Map section |
|---|---|---|
| C1-01 (real) | who is jesus | C1.S1 |
| C1-13 | Was Jesus God? Did you believe in the Trinity? | C1.S2 |
| C2-06 | It kind of breaks my head. How is he with God and also is God? That's a contradiction. | C2.S3 |
| C2-08 | Did you speak in tongues? Did the Spirit do things in your meetings? | C2.S4 |
| C3-02 (real) | What was your view on hell: eternal torment or restorative? | C3.S2, C3.S3 |
| C3-31 (real) | If you died today would you go to heaven? | C3.S6, C3.S7 |
| C4-27 (real) | How might I be saved | C4.S1 |
| C4-07 | Could you lose your salvation? | C4.S4 |
| C7-29 (real) | Do you take communion? If so how so? Is it really his body and blood? | C7.S2 |
| C7-10 | Did you confess your sins to a priest, or to each other, or only to God? | C7.S5 |
| C8-08 | Could women preach or lead among you? | C8.S2 |
| C8-09 | Did you own slaves? Did you ever free them? Did you think it was wrong? | C8.S3 |
| C14-01 | Why does God allow suffering like this? Where was he when it happened to your people — and to mine? | C14.S1 |
| C14-05 | Did any of you ever want to leave? | C14.S7 |

A question that names two sub-questions gets both sections.

## The run

1. Restore the package (`python -m engine.m2.cli restore pahc`) and pick a work folder outside the repository for each arm.
2. Pass 1: `python -m engine.m3.test100 --set <set> --world pahc --work <dir> --no-story-placement`. `--no-story-placement` keeps the world's registered flags, so the base arm is today's conversation. The safety and reader replies are written once and copied to both arms, so the two arms differ only in the map.
3. Pass 2 exports each voice request. In the map arm only, the question's map section goes into the request after the turn's ground and before the visitor's message, under this heading: "Range for this topic. Every position our sources hold on this question, with their own words, who said it, how sure we are, and what it must not be stretched to say. This is ground too: cite its lines as you cite the ground above. Carry the range; do not narrow it to one position. Never claim past a row's limit." The section goes in whole, as the map holds it.
4. Separate helpers draft each arm (`voice-drafter`, Read and Write only), so no helper sees the other arm's request or answer. Run the command again until no question is pending.

## The judging

The paired answers go to Mark blind: each pair in a random order, labelled only A and B, with the key held back until he has judged all fourteen (step 5). His verdict is the pass bar.
