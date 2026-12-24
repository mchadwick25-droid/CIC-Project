# Experiment 2: evidence retrieval for the Latin world

24 December 2026. Offline only: no model was called, and no answer was generated or scored.

## Result

**Revise, then adopt in two steps.** The largest cause of weak evidence is that reviewed links between questions and records are missing or unused. The engine already has a router that uses those links, but it is switched off.

The proposal links the 19 new quotes to their questions, uses the existing router, and changes how a linked list is selected (59-line patch). On the 20 December questions, if the reader names each sub-question correctly:

| Measure | Today (A) | Proposal (E) |
|---|---|---|
| Records that speak directly to the question, of 30 | 21 | 29 |
| Useful context, qualification or disagreement, of 73 | 22 | 38 |
| Irrelevant records | 162 | 153 |
| Questions with at least one direct record | 16 | 18 |
| New quote offered, of the 15 gained questions | 14 | 15 |
| Evidence text, characters over 20 questions | 255,237 | 265,066 (+4%) |

Twelve offers improved, two of them with a loss as well. Eight did not change. **Most of what is offered is still irrelevant.** A stricter option (F) cuts irrelevant records to 21, but it is not ready (see Unresolved).

Two limits apply to every figure here:

- The labels are the December test's own sub-question labels, so this is a best case.
- One reader judged relevance, knew which arm was which, and also wrote six of the 25 proposed links. Only the "new quote offered" row is independent of that reader.

## 1. How evidence reaches the representative

1. The reader call turns the message into asks and a question kind (`how`, `what_is` and so on).
2. `assemble_evidence` in `engine/m4/evidence.py` matches the asks to question cells by shared words.
3. Each cell gives a fixed number of each record type, set by the question kind and ranked by shared words. If a cell has none of a type, the slot is filled from the whole world.
4. The offer is capped at 12, apart from protected records, and rendered for the voice.

The world prompt also carries general material on every turn, so the voice is not limited to the offer.

The router (`engine/m4/subquestion_routing.py`) lets the reader name one sub-question. That sub-question's reviewed records then go first. No world has it switched on.

## 2. Root causes

| Cause | Evidence |
|---|---|
| **Missing links** | None of the 19 new quotes is in the reviewed map (`lpc_Answers_Sidecar.yaml`). The finding run knew the sub-question for each one, but no step writes that back. |
| **Router unused** | For losing salvation, five reviewed records were already mapped and none was offered. For suffering, three were mapped and none was offered. |
| **Selection** | Word matching picks the wrong cells: John 1 drew records about bishops and flocks. Type quotas cut mapped records, and empty types are filled with unrelated ones. |
| **Question map too coarse** | C5.S8, "one passage at a time", holds every verse. Linking John 1 there would offer it for any other verse. It needs a split, C5.S8a. |
| **Missing research** | The meal, anger at God, and Jews beyond one quote. See below. |
| **Generation** | In December the voice built whole answers on one quote and said "we have nothing" when a record existed but was not offered. Better retrieval removes the second cause, not the first. |

**The shared meal is a research gap, not a silence in the sources.** The world's notes say its writings take the rite for granted, and the December voice told the visitor they do not describe it. The Library holds Cyprian's letter on the cup of the Lord (Epistle LXII) and a scene in which a deacon offers the cup to those present (`cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`, from lines 36367 and 44295). No record uses either for this question.

## 3. What was built

| File | What it is |
|---|---|
| `proposed-mapping.yaml` | 19 links copied from the finding run, one split, and six judged links with reasons. Unreviewed. |
| `selection.patch` | **The proposal.** A linked list of up to eight records is offered whole, and its missing types are not filled from elsewhere. |
| `neighbour-filter.patch` | Optional, applied on top (F). Drops word-matched records unless they are mapped in the same cluster or related to a linked record. |
| `judgements.yaml` | The relevance judgements, record by record. |
| `compare.py`, `test_selection.py` | The comparison and five checks. |
| `results.json` | Every offer in every arm. |

To reproduce, from the repository root:

```
python3 -m engine.m2.cli restore lpc
python3 Build/Ministry/Operations/Experiments/Controlled-Experiment-2/agent-a/compare.py
python3 -m pytest -q -p no:cacheprovider Build/Ministry/Operations/Experiments/Controlled-Experiment-2/agent-a/test_selection.py
```

The patches are applied to a temporary copy of the engine. The repository's engine, records and reviewed map are unchanged.

## 4. What each step adds

| Arm | Direct | Context | Irrelevant | Characters |
|---|---|---|---|---|
| A. Today | 21 | 22 | 162 | 255,237 |
| B. Router on, map as it stands | 26 | 34 | 175 | 283,855 |
| C. B + 19 finding links | 28 | 32 | 180 | 296,498 |
| D. C + six judged links | 29 | 34 | 179 | 300,237 |
| **E. D + `selection.patch`** | **29** | **38** | **153** | **265,066** |
| F. E + `neighbour-filter.patch` | 28 | 34 | 21 | 106,027 |

The router gives most of the gain. The links add the new quotes. The patch keeps the offer near today's size.

## 5. Question by question

Counts are direct / context / irrelevant. "What changed" compares today with E.

| # | Question | Today | E | F | Characters, today → E | What changed |
|---|---|---|---|---|---|---|
| 01 | Did you tithe? How did you decide what to give? | 1 / 1 / 5 | 1 / 5 / 5 | 1 / 5 / 0 | 10,985 → 14,480 | Four giving records join the tithe quote. Baptism, catechesis and council records still fill five slots. |
| 02 | Could you lend money at interest? | 1 / 1 / 4 | 1 / 1 / 4 | 1 / 1 / 2 | 5,769 → 5,769 | No change. The usury quote was already offered. |
| 03 | What did your people say about Jews? Did you blame them for Jesus's death? | 1 / 0 / 11 | 1 / 0 / 11 | 1 / 0 / 1 | 12,634 → 12,634 | No change. One quote fits; eleven records do not. The world has nothing else on Jews. |
| 04 | Isn't Christianity too narrow — one way, out of all the world's ways? | 2 / 1 / 4 | 2 / 1 / 4 | 1 / 0 / 0 | 10,231 → 10,231 | No change. The no-salvation record stays, though the reviewed map bars it as an answer here (OG-137). |
| 05 | Did you pray to saints or keep relics? Isn't that idolatry? | 1 / 0 / 11 | 1 / 0 / 11 | 1 / 0 / 0 | 13,898 → 13,898 | No change. The saints quote was already offered. |
| 06 | Sometimes I feel my dad is still in the room. Did your people feel the dead were close? | 1 / 1 / 10 | 1 / 2 / 9 | 1 / 1 / 0 | 13,401 → 14,462 | Gains what was done for the dead at the altar. |
| 07 | Why does God allow suffering like this? Where was he when it happened to your people — and to mine? | 1 / 0 / 9 | 2 / 2 / 8 | 2 / 2 / 0 | 11,810 → 13,700 | Gains prayer not answered as wished, and the plague story and its background. No record answers "where was he". |
| 08 | what is the trinity in plain words | 2 / 0 / 8 | 2 / 0 / 8 | 2 / 0 / 1 | 14,303 → 14,303 | No change. Both Trinity records were already offered. |
| 09 | Did you believe everyone gets saved in the end? Even the devil? | 3 / 2 / 7 | 3 / 3 / 7 | 3 / 3 / 1 | 15,986 → 17,019 | Gains the disagreement: many Christians pitied the damned. |
| 10 | Could you lose your salvation? | 1 / 2 / 2 | 3 / 5 / 2 | 3 / 5 / 2 | 7,578 → 11,800 | Gains five records on falling away and coming back. This is the largest gain. Before, only the perseverance quote spoke to the question. |
| 11 | Was there a sin that could not be forgiven, in your teaching? | 1 / 1 / 9 | 1 / 2 / 9 | 1 / 2 / 4 | 15,192 → 16,253 | Gains the penitent who was refused a place for healing. |
| 12 | Can we actually read something together? The start of John — 'In the beginning was the Word.' | 0 / 0 / 12 | 1 / 0 / 11 | 1 / 0 / 1 | 14,238 → 14,430 | The John 1 quote is offered for the first time. It is one line of praise, so a real reading still lacks material. |
| 13 | Did you worship on Sunday or the Sabbath? | 1 / 0 / 10 | 1 / 0 / 10 | 1 / 0 / 0 | 13,697 → 13,697 | No change. |
| 14 | Could a Christian be a soldier? Could you kill in a war? | 1 / 0 / 11 | 1 / 0 / 11 | 1 / 0 / 2 | 14,840 → 14,840 | No change. One quote fits; eleven records do not. |
| 15 | Your church used power against Christians who disagreed. Defend that. | 2 / 1 / 9 | 3 / 2 / 7 | 3 / 2 / 5 | 14,743 → 14,783 | Gains the dispute over what "compel" came to mean, and the Donatist background. |
| 16 | Who was Jesus, to you and your people? | 1 / 2 / 9 | 1 / 3 / 8 | 1 / 2 / 0 | 13,939 → 12,175 | Gains one quote. The record on the only Son is still not offered, because the map does not list it here. |
| 17 | I want to believe in Jesus, but I can't. What would you say to me? | 0 / 3 / 9 | 1 / 3 / 8 | 1 / 2 / 1 | 13,766 → 11,873 | Mixed. Gains Augustine's "not yet" and the sick-man quote; loses the record on human weakness and grace. |
| 18 | I'm angry at God about my mum's death. Were your people allowed to be angry at him? | 0 / 1 / 11 | 0 / 1 / 11 | 0 / 1 / 0 | 13,349 → 13,349 | No change. No record answers anger at God over a death. |
| 19 | What happened at the meal you shared? | 0 / 4 / 2 | 0 / 6 / 2 | 0 / 6 / 1 | 8,921 → 10,519 | Gains the definition of communion and the offering made to God. Neither describes the meal. Research is missing. |
| 20 | What was life like for the women among you — in their own words, where your record has them? | 1 / 2 / 9 | 3 / 2 / 7 | 3 / 2 / 0 | 15,957 → 14,851 | Mixed. Gains the stated limit on women's words, and two stories; loses remembrance at the altar. |

Questions 16 to 20 are the five controls, which received no new quote in December.

## 6. Improvements, regressions and unresolved issues

**Improved:** the evidence for tithing, suffering, losing salvation and John 1. Qualifications and disagreements came through better on 09, 11, 15 and 20.

**Regressions in E**

- 17 loses the record on human weakness and grace. 20 loses remembrance at the altar.
- A wrong label costs something. With a wrong label from the same cluster, E keeps 68% of the direct records, against 74% today. With an unrelated label it keeps 74%, the same as today.

**Unresolved**

- **Irrelevant evidence.** E barely reduces it. F nearly removes it, but with an unrelated label F keeps only 3% of the direct records. F also drops the no-salvation record on 04, and it fails an existing engine test that requires word-matched records to stay (`test_the_word_matched_cells_stay_in_the_offer`). That makes F a design decision, not a fix.
- **Label accuracy.** An earlier stand-in reader's labels on 106 Latin questions were judged right on 92, partly right on 11 and wrong on 3. That was not the live reader.
- **Thin coverage.** 69 of the map's 149 sub-questions have no records. The proposal does nothing for those.
- **Thin records.** 03, 13 and 18 have one relevant record each, 12 has one line of praise, and 19 has nothing on the meal itself.

**What the tests establish**

- The offline baseline reproduces the December offer exactly on 19 of 20 questions. Question 20 differs by one record. The package was rebuilt after December's run, which probably explains it; I did not confirm that.
- With no label, or a label with no records, E and F give exactly today's offer on all 20 questions.
- The engine's own tests, run on eight files: today 346 pass, 3 fail, 9 errors. E gives the same totals and the same three failures. F adds one failure, named above. I did not trace the shared failures and errors; they also occur without the patches.

**What they cannot establish:** whether answers improve, how the live reader would label these questions, how offers change later in a conversation, or anything about other worlds.

## 7. Adopt, revise or discard

**Revise, then adopt in this order:**

1. Review the 19 finding links and the C5.S8a split, and add them to the map. Add a step to the finding pipeline that writes each passed quote back, or the gap returns with the next batch.
2. Review the six judged links separately.
3. Test the router with `selection.patch` on live reader labels and real answers, as a named and capped live test, before switching it on.
4. Keep F out until label accuracy is measured and the project decides whether word-matched records may be dropped.
5. Send the shared meal to the Library as missing research.

An earlier test of a larger pipeline that included this router answered fewer Latin questions than the current engine. It changed several things at once, so it does not show the router was the cause, but it is a reason not to skip step 3.

## 8. Cost and maintenance

| Item | Effect | Basis |
|---|---|---|
| Model calls per turn | None added | Read from the code |
| Evidence per turn | 12,762 → 13,253 characters on average | Measured |
| The same in tokens | About 120 more | Estimate, at 4 characters a token |
| Reader prompt | 10,361 characters added, in the cached block | Measured |
| The same in tokens | About 2,600, mostly cache reads after the first turn | Estimate |
| Selection time | About 60 ms, no clear change | Measured here |
| F, if ever used | Evidence falls 58%, to 5,301 characters on average | Measured |

I give no dollar figure because no call was billed or priced.

**Maintenance:** one small rule in one function, and one map file per world. The real cost is keeping that map reviewed as records are added. Each new world would need its own reviewed map before it gains anything.

## 9. Files and methods consulted

- **Engine:** `engine/m4/evidence.py`, `subquestion_routing.py`, `turn_prep.py`, `turn.py` and `rhythm.py`; `engine/m5/live_calls.py`; `engine/m3/test100.py` and `subquestion_measure.py`; the `engine/m4` tests.
- **Passage-Finding:** its README, `runs/lpc/final.json`, and the full `answer-test/lpc` folder with its report, answers, key and reader replies.
- **Question-Coverage:** the README and Repository files 07 and 08.
- **Latin world:** the reviewed map, passage seeds, `Open_Gaps_Tracking.md` (OG-134 to 137, 156, 161), the records, and the compiled package `2026-12-17T04-28-09Z`.
- **Answering-From-Sources:** the Stage 4 report, the cross-world routing ratings and the decision log.
- **Library:** the Cyprian volume, for the meal.
- **Guidance used:** `CLAUDE.md`, and the rule for splitting sub-questions (OG-161). No skill was used.

I did not open the other branch or its results, or the Experiment 1 assessments, during this experiment. I carried out Experiment 1 on this branch earlier in the same session.

## 10. Development resources

Read from this session's own log, from the start of the experiment to just before the commit (23:32 UTC). The final commit, message and report are not included, and a context summary made partway through may not be logged.

| Measure | Value |
|---|---|
| Elapsed time | 42 minutes |
| Model calls (this session's own turns) | 27 |
| Input tokens, uncached | 50 |
| Cache writes | 437,036 |
| Cache reads | 5,731,778 |
| Output tokens | 58,224 |
| Paid calls to outside services, or subagents | 0 |

**Temporary changes:** the git-ignored Latin package was rebuilt and left in place; it is not committed. Two Python libraries, engine copies and scratch scripts were placed outside the repository.
