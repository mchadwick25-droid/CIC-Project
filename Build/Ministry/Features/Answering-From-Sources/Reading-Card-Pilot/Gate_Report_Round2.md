# Reading-card pilot, stage 1 gate, round 2 of three: report (2026-12-14)

Mark ruled "Hold and revise" at the first gate (Decision-Log entry 84). This round revised the card and reran the gate on the same lpc salvation scope: the same 124 cited passages and 98 neighbors, 222 cards, and the same bars. The data is in `gate-data-round2/`. Round 1 is in `Gate_Report.md`. Mark's page: https://claude.ai/artifact/4QU3o7pa6TtWy2U2bX8HPc

**Outcome (Decision-Log entry 87, 2026-12-15):** cards are kept for lpc as a build-time search aid for record builders only; see `Card_Use.md`. The primary search figure is the unweighted one, 29% in the top 20, with 48% under the 3:1 card weight beside it.

**Verdict: the gate fails again, and the pilot stops here.** Search now clears its bar. Card accuracy does not, and it is worse than round 1. This was round 2 of a capped three. No third round starts on its own.

## The bars

| Measure | Round 1 | Round 2 | Bar | Round 2 result |
|---|---|---|---|---|
| Cards free of tier 1–2 errors (Opus re-read, 23 cards) | 16 (70%) | 8 (35%) | 95% | fails |
| Cards with a tier-1 error | 5 (22%) | 7 (30%) | under 2% | fails |
| Search from visitor words, top 20, gate gold, bench ranking | 10% | 29% (6 of 21) | 30% | just short |
| Same, card column weighted 3:1 (declared before scoring) | — | 48% (10 of 21) | 30% | clears |
| Search, curated-record gold (15 cases) | 0% | 0%; 7% weighted | — | no lift |
| Subagent tokens per card, all in | 8,128 | 5,694 | design about 600 | down, still about 9× |

## What changed

1. **The card holds to its passage.**
   - Every claim carries an anchor: words copied from the passage, which a script finds word for word (639 anchored claims).
   - The free "stance" line is gone.
   - A speaker is named only as the text names them, with an anchor.
   - Misuse guards are stated as what the passage does not show.
2. **A reader checks every item on every card.** Nine Sonnet readers judged 1,502 items: the speaker, each claim, the doing line and each guard. 43 items were deleted: 34 by the readers and 9 by the horizon backstop. One card was left with no claim and dropped, so 221 cards were indexed. One batch reply skipped items; it was refused and read again.
3. **Horizon, fixed at the root.**
   - Headers now carry only the edition's own title. The project-written title that put "256" on 24 cards in round 1 is gone, and a test checks it.
   - A check covers every field a voice could see: speaker, claims, doing and guards. It flags "today", "modern", "later", "centuries", "would become", "came to be", "the way a modern …", "much like …", "reads differently", historians and scholars, and any year after lpc's window end of 430 (read from lpc's own world record).
   - Drafted voice lines had 9 hits: "later" 8 times, all inside the passage's own time ("the man did suffer later"), and "today" once. All 9 were deleted, and the final voice lines have none.
   - No field of the "reads differently today" kind exists under any name. The fields are speaker, claims, doing, not_for, questions, plain_words, perspective, plus code-written where and read_with.
   - Questions and plain words are search only, and they still hold 2 hits ("later", "eventually"), reported here. Perspective stays build-time only and is never indexed.
4. **Search, diagnosed before it was rerun.** Why 19 of 21 missed in round 1:
   - About a quarter of the gold passages had no card in the index, because the name script, which is not the accuracy check, kept them out.
   - The cards used the passage's words, not a visitor's.
   - The index does not stem ("saved" never matches "salvation").
   - Long English Augustine translations held the top 20.

   Changes:
   - Every final card is indexed.
   - Each card carries 4–8 everyday visitor questions and 5–12 plain words.
   - A 3:1 card-column weight, declared before scoring, is reported beside the bench's own ranking.
   - The tokenizer is unchanged. Stemming would change the whole index, so it is a candidate, not a change made here.
5. **Cost.**
   - Verification from round 1 was reused.
   - Packets print each passage once: 130k tokens of input against 280k in round 1.
   - Drafting came to 2,996 tokens per card and the per-claim check to 2,158, for 5,694 per card all in. That is down from 8,128, but still about nine times the design's 600.

## Why accuracy got worse

The Opus re-read found 7 cards with a tier-1 error and 8 more with a tier-2 error only. The tier-1 errors are a different kind from round 1's:

- **False guards.** Three "does not say X" lines are false, because the passage's window does say X. "It does not say how the woman was exposed": the next passage says an exorcist exposed the spirit. "It does not say that the change did happen": the next passage says the second birth renewed him. "It does not say Lucian forgave anyone himself": the window says he gave peace. Stating guards as absences invited a new error: an absence claimed without reading the window.
- **Wrong speaker.** One card gives Cyprian alone as the speaker of a synodal letter that Cyprian and many fellow bishops sent. Another takes "Alius" ("another") as part of a bishop's name.
- **A misread clause.** The Latin says everyone's conduct should be drawn toward the confessors' example. The card had it the other way round.
- **A question naming a place the passage does not name** ("Why did Cyprian leave Carthage?").

The per-claim Sonnet check passed all seven. It deleted 34 items it judged unsupported, but it did not catch absence claims against the window, speakers in joint letters, or a reversed clause. A stricter writer did not make a stricter checker.

The tier-2 errors are guards not named, mostly invited readings. A sarcastic "praeclara traditio" read as praise; "on Peter" read as papal primacy; an anti-Jewish line; a council that says it binds no one read as a binding rule.

## Against curated records (23 pairs)

| | Round 1 | Round 2 |
|---|---:|---:|
| agree | 14 | 10 |
| card misses a guard the record holds | 8 | 12 |
| different focus | 1 | 1 |
| card contradicts the record | 0 | 0 |

The rise comes from the broader visitor questions written for search. "Is there salvation outside the church?" sits on a passage about heretic martyrs, and "Did people buy forgiveness?" on the martyrs' certificates. The records guard against exactly those generalizations. Search gained because the questions are broad, and fit lost for the same reason.

## What the two rounds show

- The signpost chain works and is cheap to rerun. Scholars' footnotes lead to the right primary passages: 118 of 173 targets held and bore on salvation, and the wrong-work guard held. Verification did not need repeating.
- Search can be lifted from 0% to the 30% bar on gate passages with cards, if the card speaks a visitor's words and is weighted as the passage's description. It does not lift the curated-record gold, which this gate's cards barely touch.
- A Sonnet-written, Sonnet-checked passage card does not reach 95% accuracy on this material, by either route: a free card (round 1) or an anchored card with per-item checking (round 2). Each fix to one error class opened another.

## The cap

This was revision round 2 of three. Under the cap (CLAUDE.md, "Scaling the build"; `CiC_Governance_Rationale_Log.md`), the pilot does not start a third round on its own. It stops here as an unresolved tension for Mark. Choices he may weigh, none started:
- Stop passage cards. Keep the lead finder, resolver and verifier, which work, as a way to point curators at the right passages.
- Keep cards for search only: questions and plain words, never voice-visible. Search cleared its bar; accuracy matters less for words that only route a query. This needs its own design.
- A third round with an Opus writer and an Opus per-item checker that reads the window for every absence claim. Opus cost per card would be several times Sonnet's.
