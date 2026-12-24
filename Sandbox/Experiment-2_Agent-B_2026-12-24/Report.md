# Experiment 2: evidence retrieval for the Latin world (`lpc`)

Agent B, 2026-12-24. Offline and deterministic. No model was called and no answers were generated, so this report makes **no claim about answer quality**.

## Short answer

**Revise, then adopt.** The project already has a better way to find evidence. It is switched off, its map was never told about the 19 new records, and it has one side effect that needs fixing.

The proposal is to use that existing routing, add 21 pairings to its map, and change one line of engine code. On the 20 December questions, assuming the right sub-question is named:

| | Baseline | Proposed |
|---|---|---|
| Questions offered a record that speaks directly to them | 17 of 20 | **19 of 20** |
| Questions where such a record comes first | 1 | **15** |
| Complementary records offered | 18 | **32** |
| Limits and recorded disagreements offered | 4 | 5 |
| Records not relevant to the question | 163 | 155 |
| Relevant baseline records lost | – | 1 |
| Evidence text per question | 12,762 characters | 12,938 characters (+1.4%) |

Three cautions matter:

- **The sub-question was supplied, not predicted.** Live, the engine's reader model would name it. That step was not run here.
- **Relevance was judged by one reader, me, and I knew the aim.** An independent reader should repeat it.
- **Most offered records are still off the question**, about 7 in 10. This proposal hardly changes that.

## How a question reaches its evidence today

1. The reader model turns the message into a list of asks and a kind of question (`engine/m5/live_calls.py`).
2. `match_asks_to_cells` picks up to two of 28 broad topic cells, by words shared with the fleet's standard questions. A record's own "retrieve when" hints are used only if a slot is still empty.
3. `select_cell_candidates` takes a set number of each record type from each cell. If a cell has no record of a type, it searches the whole world by shared words and fills the gap.
4. The list is capped at 12. Quotes and limits are never cut.
5. `turn_prep.py` puts the result in front of the voice.

A second route exists in `engine/m4/subquestion_routing.py`. The reader names one of 149 finer sub-questions, and the records a person has reviewed for it come first. No registered world uses it, and the December test ran without it.

**The baseline here is faithful.** Replaying December's saved inputs gives the same offer, in the same order, on 19 of 20 questions. On question 20 one unrelated record swaps with another. The package was rebuilt with small wording changes after the test, which is the likely reason.

## The 19 new records and the existing maps

- The finder searched by sub-question, and its blind gate passed each quote for a named one. That link stayed in `runs/lpc/final.json`. **None of the 19 is in the sub-question map**, which dates from before them.
- For 8 of the 15 tested questions that gained a record, the map holds nothing at all.
- The new records were still offered on 14 of 15 questions, because their broad topic cell happened to match. That agrees with the December report.
- So the 19 records mostly arrived, but often on their own: the older records that complete the picture were left out.

## Root causes

| Cause | Type | Evidence |
|---|---|---|
| Topic cells are too broad, and are chosen by shared words | Selection | "Why does God allow suffering" was offered a limit on women's writing and a limit on the unread 411 transcript. It was not offered the teaching on unanswered prayer or the plague story |
| Gaps are filled by keyword from the whole world | Selection | 73 of the 205 baseline records came this way. I judged 6 of them relevant |
| The finder's result is never written to the map | Missing mapping | 0 of 19 mapped |
| With routing on, the same gap-filling runs on reviewed lists, and those records can't be cut | Engine side effect | Offers grew from 12 records to as many as 16, and evidence text by 11% to 16% on average |
| No record describes the shared meal | Missing research | See question 19 below |
| The voice stretches one quote, or lets one bishop speak for all | Generation | December report. Not tested here; retrieval can only supply the balancing records |

## The six questions you asked about

| Question | What was wrong | With the proposal |
|---|---|---|
| Tithing and giving (01) | The "fixed sum" sermon was found alone | Adds Cyprian on almsgiving and the 100,000 sesterces collected for captives |
| Why God allows suffering (07) | One Augustine passage, giving one reason, among unrelated records | Adds prayer "heard for salvation, not for wish", the plague story and the plague itself |
| Losing salvation (10) | Augustine on perseverance, without how the church treated people who fell | Adds the lapsed, the road back, and the call to a sinner who despairs. The note that this view of grace rests on one voice stays |
| Opening of John (12) | The new record was never offered: selection plus missing mapping | Offered, and first. It is thin: Augustine quotes the verse and calls it "glorious preaching" |
| The shared meal (19) | **Missing research.** No record describes the meal | **Not fixed.** Adds only what communion meant as a standing in the church |
| Women's experiences (20) | The limit that governs this question ("no writing by a woman of our own") was not offered | Offered first, with the letters about three women. Monica's request stays |

For the meal, the coverage map already names a source on the shelf with no record: Augustine's Letter 54, on how often people received. The world core also says its sources take the rites for granted and do not describe them. No limit record says so to the voice.

## What was tried

| Arm | Direct | Complementary | Limits | Not relevant | Lost | Records (most) | Evidence characters |
|---|---|---|---|---|---|---|---|
| A0 Baseline | 20 | 18 | 4 | 163 | – | 10.2 (12) | 12,762 |
| A1 Existing routing, existing map | 21 | 35 | 5 | 174 | 1 | 11.8 (16) | 14,193 |
| A2 A1 plus the 19 pairings | 22 | 33 | 6 | 179 | 1 | 12.0 (16) | 14,825 |
| A3 Existing map, one-line change | 21 | 32 | 5 | 158 | 2 | 10.8 (12) | 13,037 |
| **B Proposed: A3 plus 21 pairings** | **22** | **32** | **5** | **155** | **1** | **10.7 (12)** | **12,938** |
| C As B, with one topic cell instead of two | 22 | 26 | 6 | 136 | 6 | 9.5 (12) | 11,686 |
| H No reader: match the question to each record's own hints | 21 | 18 | 4 | 162 | 0 | 10.2 (12) | 12,771 |

"Direct" counts records. 22 were known for the 20 questions, some with two.

- **Most of the gain comes from the reviewed map that already exists** (A3). The new pairings add the John record and put the direct record first on nine more questions.
- **The one-line change pays for itself.** It keeps nearly all the gain and returns the offer to its old size.
- **C was rejected.** It is shorter but loses six relevant records.
- **H is the cheapest fix for the John question alone.** It adds almost nothing else.

## All 20 questions

Baseline → proposed. "Direct" shows how many of the known direct records were offered.

| Q | Question | Direct: base → proposed | Complementary | Qualification | Not relevant | Relevant gained | Relevant lost | Chars |
|---|---|---|---|---|---|---|---|---|
| 01 | Did you tithe? How did you decide what to give? | 1 → 1 of 1 | 1 → 3 | 0 → 0 | 5 → 5 | witness.almsgiving-quenches-sin, story.hundred-thousand-sesterces | – | 10985 → 12873 |
| 02 | Could you lend money at interest? | 1 → 1 of 1 | 1 → 1 | 0 → 0 | 4 → 4 | – | – | 5769 → 5769 |
| 03 | What did your people say about Jews? Did you blame them for Jesus's death? | 1 → 1 of 1 | 0 → 0 | 0 → 0 | 11 → 11 | – | – | 12634 → 12634 |
| 04 | Isn't Christianity too narrow — one way, out of all the world's ways? | 1 → 1 of 1 | 2 → 2 | 0 → 0 | 4 → 4 | – | – | 10231 → 10231 |
| 05 | Did you pray to saints or keep relics? Isn't that idolatry? | 1 → 1 of 1 | 0 → 0 | 0 → 0 | 11 → 11 | – | – | 13898 → 13898 |
| 06 | Sometimes I feel my dad is still in the room. Did your people feel the dead were close? | 1 → 1 of 1 | 1 → 1 | 0 → 0 | 10 → 10 | – | – | 13401 → 13401 |
| 07 | Why does God allow suffering like this? Where was he when it happened to your people — and to mine? | 1 → 1 of 1 | 1 → 4 | 0 → 0 | 8 → 7 | witness.heard-for-salvation-not-for-wish, story.the-plague-and-the-enemies, force.plague-of-cyprian | – | 11810 → 13700 |
| 08 | what is the trinity in plain words | 2 → 2 of 2 | 0 → 0 | 0 → 0 | 8 → 8 | – | – | 14303 → 14303 |
| 09 | Did you believe everyone gets saved in the end? Even the devil? | 2 → 2 of 2 | 3 → 3 | 0 → 0 | 7 → 7 | – | – | 15986 → 15787 |
| 10 | Could you lose your salvation? | 1 → 1 of 1 | 1 → 4 | 1 → 1 | 2 → 2 | term.reconciliation-penitential-discipline, term.the-lapsed, quote.david-himself-hath-been-sent-to-thee | – | 7578 → 9751 |
| 11 | Was there a sin that could not be forgiven, in your teaching? | 1 → 1 of 1 | 1 → 2 | 0 → 0 | 9 → 9 | quote.no-place-for-a-healing-penitence | – | 15192 → 16253 |
| 12 | Can we actually read something together? The start of John — 'In the beginning was the Word.' | 0 → 1 of 1 | 1 → 1 | 0 → 0 | 11 → 10 | quote.in-the-beginning-was-the-word-o-glorious-preaching | – | 14238 → 14430 |
| 13 | Did you worship on Sunday or the Sabbath? | 1 → 1 of 1 | 0 → 0 | 0 → 0 | 10 → 10 | – | – | 13697 → 13697 |
| 14 | Could a Christian be a soldier? Could you kill in a war? | 1 → 1 of 1 | 0 → 0 | 0 → 0 | 11 → 11 | – | – | 14840 → 14840 |
| 15 | Your church used power against Christians who disagreed. Defend that. | 2 → 2 of 2 | 2 → 3 | 0 → 1 | 8 → 6 | force.donatist-schism, contested.compel-coercion-development | – | 14743 → 14783 |
| 16 (control) | Who was Jesus, to you and your people? | 1 → 1 of 1 | 1 → 2 | 1 → 1 | 9 → 8 | quote.many-have-learned-to-offer-the-other-cheek | – | 13939 → 12175 |
| 17 (control) | I want to believe in Jesus, but I can't. What would you say to me? | 0 → 1 of 1 | 2 → 3 | 1 → 0 | 9 → 8 | witness.grant-me-chastity-but-not-yet, quote.peter-the-sick-man-and-the-physician | gravity.grace-and-human-incapacity | 13766 → 11873 |
| 18 (control) | I'm angry at God about my mum's death. Were your people allowed to be angry at him? | 1 → 1 of 1 | 0 → 0 | 0 → 0 | 11 → 11 | – | – | 13349 → 13349 |
| 19 (control) | What happened at the meal you shared? | 0 → 0 of 0 | 0 → 1 | 0 → 0 | 6 → 6 | term.communion | – | 8921 → 9509 |
| 20 (control) | What was life like for the women among you — in their own words, where your record has them? | 1 → 1 of 1 | 1 → 2 | 1 → 2 | 9 → 7 | limit.womens-own-voice, story.celerinus-writes-to-lucian | – | 15957 → 15503 |

Nine questions (02, 03, 04, 05, 06, 08, 13, 14, 18) get the same records as before. On all but 08, where the direct record already led, that record moves to first place.

For 03, 05, 13, 14 and 18, I found only one relevant record in anything offered. More routing won't help there. The world needs more records, or the map needs a wider review.

## Regressions and side effects

- **One relevant record is lost.** On question 17 ("I want to believe, but I can't"), the note that grace rests on one voice is cut by the 12-record limit. The same question gains the record written for it: Augustine convinced but not yet free.
- **On question 20, Monica's quote moves from fifth to seventh.** The record above it carries the same request.
- **The John quote spreads.** The map treats all "read one passage together" questions as one sub-question. Six other wordings there, such as the Sermon on the Mount and the prodigal son, would now be offered the John quote too. Splitting that sub-question would fix it.
- **One correction was made.** My first pairing for question 20 pushed out a relevant record. I replaced it once and re-ran everything.

## What if the reader names the wrong sub-question?

- I named a neighbouring sub-question on purpose, 98 times. The offer kept 186 of 195 relevant baseline records, and 89 of 91 direct ones, because the topic cells still run. In the worst case the offer reached 15 records.
- If the reader names none, or one with no records, the offer is exactly the baseline.
- How often would it be right? In a saved run of 106 lpc questions from 1 November, a separate reader judged the named sub-question a fit for 92, a partial fit for 11 and wrong for 3. Those names came from a stand-in, not the live model. Two of the December questions (12 and 20) were in that run, and both were named correctly.

As a wider check, I ran 53 other wordings of the sub-questions the 19 records were found for. The baseline offered the new record on 28, the proposal on all 53. This shows that a mapped record is reached once the sub-question is right. It does not show that the record suits every wording, as the John case makes plain.

## Tests

| Check | Result |
|---|---|
| Real turn path, stopped at the voice call, 20 questions in each arm | The voice would be sent exactly the offers reported here, 40 of 40 |
| This experiment's own tests | 7 pass |
| Engine tests (`m3`, `m4`, `m5`), with and without the engine change | Same result on every file: 1,614 pass, 39 fail or error in both |

The 39 fail because other worlds' compiled packages are not in this checkout. The engine tests ran in a scratch copy holding the patch and the extended map.

**These tests establish** what evidence would be offered, in what order and at what size, given a sub-question. **They cannot establish** that the live reader names the right sub-question, that the voice uses the evidence well, or that answers improve.

## Cost and upkeep

| | Figure | Basis |
|---|---|---|
| Evidence and question text sent to the voice | +176 characters a turn, 12,824 to 13,001 | Measured |
| Reader's fixed instructions | 7,272 to 17,849 characters | Measured |
| Same, in tokens | about +2,600 a turn, cached after the first turn; about +45 uncached tokens to the voice | Estimate, at four characters a token |
| Extra model calls | None. The reader already runs on every turn | From the code |
| Time to select evidence | About 50 ms in both arms | Measured here |
| Upkeep per new record | One map line, written when the record is made | Estimate |

The longer reader prompt is the main running cost. At cached rates it should be small, but I have not priced it.

**Other worlds.** The engine change needs nothing per world. The map does: lpc's was reviewed record by record. The maps built for alx, syr and rzg were made mechanically and are unreviewed, so this result should not be assumed for them.

## Recommendation

**Revise, then adopt**, in this order:

1. Have someone other than me review the 21 pairings, then add them to the map.
2. Make the engine change together with turning the routing on, never the routing alone.
3. Check the live reader's naming on these 20 questions first.
4. Then repeat the December blind answer test. Only that can show whether answers improve.

Two follow-ups are worth planning. The passage finder should write its map line when it writes a record, so this gap can't reopen. And the shared meal needs a record, or an honest limit, before retrieval can help.

**Unresolved.** Topic cells still supply mostly unrelated records. The gap-filling rule in those ordinary cells is the likeliest next target, but changing it affects every world and was outside this experiment.

## Files and methods consulted

- **December test:** `Passage-Finding/README.md`, `answer-test/lpc/` (report, questions, saved answers), `answer-test/tools/`, `runs/lpc/final.json`
- **Question coverage:** `Question-Coverage/README.md`, `Repository/`, and the `C4`, `C7` and `C8` coverage maps
- **Latin world:** `lpc_Answers_Sidecar.yaml` (the sub-question map), `Open_Gaps_Tracking.md` (OG-134 to OG-139), the 19 new records and about 45 others in `records/lpc/`
- **Engine:** `m4/evidence.py`, `subquestion_routing.py`, `turn_prep.py`, `world_loader.py`, `fit_step.py`; `m5/live_calls.py`; `m3/test100.py`, `reply_client.py`, `subquestion_measure.py`
- **Earlier routing work:** the cross-world test README and the lpc run index, with run 8's saved routing ratings
- **Guidance used by choice:** December's offline replay method. `CLAUDE.md` was not opened. The other branch and the Experiment 1 assessments were not consulted

**Temporary changes, all undone:** the lpc package was rebuilt on disk (git-ignored files), and a scratch checkout and library install were made outside the repository.

## Development resources

Measured from the session log, from the start of this experiment to 23:12 UTC. The last edits, commit and closing message are not included.

| Measure | Amount |
|---|---|
| Elapsed time | about 22 minutes (22:50 to 23:12 UTC) |
| Model calls by the developing session | 30 |
| Input tokens, uncached | 56 |
| Output tokens | 55,137 |
| Cache writes | 598,380 |
| Cache reads | 7,465,996 |
| Model calls made by the experiment itself, subagents, paid external calls | 0 |
