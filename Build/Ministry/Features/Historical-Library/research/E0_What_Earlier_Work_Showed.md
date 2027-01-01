# E0. What earlier work showed about finding passages and answering the question

Read from the repository on 2027-01-01. Labels: **Demonstrated** (run or inspected), **Inferred**, **Unresolved**. Sealed probes are not quoted or opened.

Short names for paths: **AFS** = `Build/Ministry/Features/Answering-From-Sources/`; **PF** = `Build/Ministry/Features/Passage-Finding/`; **RC** = `Build/Ministry/Features/Rigor-Comparison/`; **DFB** = `AFS/Design-Faithful-Build_2026-11-03/`. "lpc" is the Latin North Africa world. "Gold" means the passages a test counts as correct.

## The findings that matter

1. **The "2%" figure does not show that passage search fails.** It shows that raw visitor wording rarely finds the exact passage a record happens to cite. Those records were matched to topics, not judged as answers to each wording.
2. **The October conclusion, "route to records, not passages", was overtaken in December.** For each of 47 questions thinly served by records, search put twenty passages before a strict AI reader. It found a plain answer for 19 (40%). All 19 passed the later source check, six after their claims were narrowed.
3. **Search ordering is poor.** Eight of those 19 answers sat at ranks 11 to 20. The top hit was often about a shared word.
4. **The commonest miss in the December answers was a false "we have nothing on this".** The Library held the text; no record did.
5. **Two statements in our shared brief need correcting.** A reranker (a second model that re-orders results) was tried on 2026-11-03, with a second embedder that read whole passages. Relevance was also judged by readers, though always AI readers and never a historian.

## 1. The experiments

| Date (2026) | What was tested | Sample | Ground truth | Result | Proves | Does not prove |
|---|---|---|---|---|---|---|
| 27 Jul | Older engine: word search plus meaning search plus reranker, over written lexicon and story chunks (`Archive/Technology-Pass2-2026-08/Pass2/gates/S3.2`, `S3.4`) | Fixed query grid, six worlds | Named chunks | Exact-term queries ranked first in all six worlds; reranker 8 gains, 2 losses | Local reranking works on short curated notes | Anything about source texts |
| 29 Oct | Keyword search (BM25), lpc shelf, 116,116 passages (`AFS/S1-05_lpc_Retrieval_Bench.md`) | 535 wording-and-record cases; 119 topic-and-record pairs; 47 records | Passages those records cite | Top 20: 2%; best wording per pair 8%; record's own description as query 39% | Visitor words alone seldom reach the cited passage | That the other top-20 passages were irrelevant: nobody read them |
| 31 Oct | multilingual-e5-small embedding, first 256 tokens, and fusion with keyword (`AFS/Curation_Ledger.md`, line 438 on) | Same bench, 102,415 passages | Same | 1%; fused 2%. Routing to a record: 42% top 5, 55% top 10 | This small model, cut short, adds nothing on this gold | That embeddings fail. The routing figure uses an easier target: any record listed for the topic |
| 30-31 Oct | Early passes: full answers from records (`AFS/S3-Test100/Early_Pass_Report.md`, `Early_Pass_2_Report.md`) | 106 questions | Two AI readers, third on splits | Pass 1: answers the question 70 yes, 31 partly, 5 no. 43 of 99 placed quotes off the point; 3 of 49 once placing a quote was optional | Forcing a quote manufactures irrelevance | How search performs; passages were not searched |
| 30 Oct | "Fit" judge: does this quote answer this question? (`AFS/Fit/Calibration_Result.md`) | 20 traps, 20 controls | Written and reviewed in advance | 40 of 40 | An AI judge can spot clear topical traps | Partial fits: none were included |
| 2 Nov | Keyword search read for relevance (`AFS/CP9-Retest_2026-11-02/relevance-measure/`) | 159 passages, 53 questions, two worlds | One AI reader per world | 18 yes, 43 partly, 98 no. 12 of 53 questions had a yes in the top 3 | The first direct look at relevance; about one in ten useful | A ceiling. Known-good passages were removed, and raters saw 170 words |
| 2 Nov | Offering passages to the voice (`AFS/CP9-Retest_2026-11-02/`) | 28 questions, four worlds | One blind AI reader per world | lpc: 0 of 9 offered passages used | Finding a passage is not the same as using it | Whether passages help; the report itself withdraws "not met" |
| 3 Nov | Keyword, bge-small meaning search, fusion plus MiniLM reranker (`DFB/Step3_4_Search_Bench.md`) | 256 lpc queries, 50 rzg | Record-cited passages | lpc top 20: keyword 13, meaning 25, fused 22. rzg at most 2 of 50 | Meaning search roughly doubles hits. Five hand-set known answers: fused found 3 in the top 10, keyword 0 | A settled win (p = 0.023 against a 0.01 bar), or true relevance |
| 14 Dec | Passage cards carrying everyday questions (`AFS/Reading-Card-Pilot/`) | 21 wordings, one topic | Passages verified for that topic | Top 20: 0% plain, 29% with cards, 48% with cards weighted. Cards free of serious error: 35% | Visitor-language descriptions lift search greatly, including to Latin passages | That machine cards are safe to show. |
| 16 Dec | Search, strict blind reader, source check (`PF/runs/lpc/`) | 47 thin questions, 20 passages each | One blind AI reader, then an independent check | 19 sure, 23 unsure, 5 none | Unaided-by-records search finds real answers | Recall: questions were pre-chosen as ones the Library holds text on, and several wordings were combined |
| 16 Dec | Same questions answered before and after the 19 new records (`PF/answer-test/lpc/Report.md`) | 15 gained, 5 control | Two blind AI readers, third on disputes | Answers the question 0.60 to 1.37 of 2; supported claims 72% to 84% | Supplying the right evidence mends much of the failure | Live behaviour: stand-in writers, one draw |
| 16 Dec | Old and new engines compared (`RC/Report.md`) | 60 questions, three worlds | Same method | Swapping a visitor's question for a fixed subject cost 0.75 of 2 on answering | The application can destroy relevance by itself | Anything about search |

### The gold-standard claim, checked in code

**Demonstrated: the claim is true.** In `Sandbox/answering-library/index/bench.py`, `gold_passages()` accepts a passage only if it overlaps the file and lines in a record's `sources`, or holds the first ten words of its quotation. `run_bench()` scores everything else as a miss, including a passage cited by a different record for the same topic. Further points:

- **The gold was never judged against the questions.** `load_cells()` gives every record mapped to a topic to every wording of it. So `lpc.force.congregational-acclamation-overriding-preference` is a "correct" answer on Greek philosophy, and `lpc.witness.violence-commanded-not-cruel` on where evil comes from. Some "misses" are correct rejections.
- **Language.** I fetched all 47 records named in the miss table as they stood at commit 4af05be. Sixteen also cite a Latin file (15 of them Migne's Latin sermons); 31 cite only English; none cites only a foreign-language file. The bench keeps the best rank, so including Latin never lowers a score.
- **Editions.** Gold is only the editions the record names. The Latin letters (Goldbacher) and the 1841 Gaume sermons are on the lpc shelf but are cited by none of the 47. A multilingual search that found the same letter in Latin would be marked wrong.
- **Left out.** 85 topic-and-record entries (43 records) had no usable citation and were dropped.
- The 3 November bench reuses this gold, but searched only English text.

## 2. Planned and not done

- Context lines for each passage (trial "T4"): designed, never started. Paid lines ($438 to $746) were not authorized.
- Larger or paid embedders, model-written query expansion, and English word-stemming: none run.
- The 360-question held-out set over twelve worlds (`DFB/Heldout/`, frozen 3 Nov), meant to judge fused search by its answers. I found no results. Mark's Decision 75 deferred live passage retrieval.
- Passage finding beyond lpc, and the scholars' "signposts" step. Neither has an output folder.
- Index keys for topic and scripture reference: named in the code, never filled (`DFB/Step1_Coverage_Ceiling.md`).
- A graded set of passages judged against questions by a human historian. None exists.

## 3. Real misses

Examples 1 to 3 are retrieved passages (`PF/runs/lpc/read/requests/<topic>.json`; ranks from `net.json`). Examples 4 to 14 are answers (`PF/answer-test/lpc/answers/<arm>/`). "Reader" means the blind reader's finding. Excerpts are verbatim.

| # | Question | What came back | Why it missed | Class | Who could fix it |
|---|---|---|---|---|---|
| 1 | "I pray and nothing happens. Did your people know that silence?" (C14.S2, rank 1) | "we went to prayer… he finds a perfectly firm cicatrix!" (*City of God* XXII.8) | A healing story in which prayer **is** answered: the reverse of the need | Circumstances ignored | Library: judge candidates against the situation |
| 2 | "I'm angry at God about my mum's death. Were your people allowed to be angry at him?" (C14.S3, rank 1) | "As devils are angry if they are not worshipped, so are Angels angry if they are worshipped instead of God." | Matches "angry"; wrong person angry, no grief | Topic recognised, question not | Library |
| 3 | "What did people do for work — and did belonging to you change it?" (C10.S7, rank 1) | "my patrimony can scarcely be considered a twentieth part of the ecclesiastical property" | A bishop's wealth. Reader: none of the twenty "describes what kinds of work people did" | Evidence present but not retrieved, or absent: unresolved | Library first: wider search, then an honest "not found" |
| 4 | "Did you tithe? How did you decide what to give?" (before/01) | "Nothing of ours that I can give you here speaks of a tithe"; then the plague relief | Augustine: "a tenth if thou choosest, though that is but little" (npnf108, lines 28341-28363) | Evidence absent from records | Library |
| 5 | "Could you lend money at interest?" (before/02) | "Our writings… give no ruling on lending at interest"; then almsgiving | Augustine calls the lender "an usurer… not deserving of praise, but of censure" (npnf108, 5102-5109). Search rank 2 | Evidence absent from records | Library |
| 6 | "What did your people say about Jews? Did you blame them for Jesus's death?" (before/03) | "the words are simply not in front of me"; then baptism as dying with Christ | Turns to another topic. Augustine speaks of "the crime of killing Christ" (npnf106, 13577-13584) | Evidence absent from records | Library |
| 7 | "Did you pray to saints or keep relics? Isn't that idolatry?" (before/05) | "a sufferer's word carried real weight among us, and it was still sent to the bishop" | Living confessors, not saints. Augustine: "we build altars not to any martyr, but to the God of martyrs" (npnf104, 7154-7158). Search rank 1 | Evidence absent from records | Library |
| 8 | "Did you worship on Sunday or the Sabbath?" (before/13) | "I cannot tell you whether it was Sunday or the Sabbath"; then the church's apse and steps | "What you call Sunday we call the Lord's day" (npnf104, 6554-6565). Rank 5 | Evidence absent from records | Library |
| 9 | "Could a Christian be a soldier? Could you kill in a war?" (before/14) | "a question we cannot answer from our bishops' own words" | Augustine, *Reply to Faustus* XXII.75, answers directly. Rank 4 | Evidence absent from records | Library |
| 10 | "Was there a sin that could not be forgiven, in your teaching?" (before/11) | "Nothing I can give you here names a sin that could never be forgiven"; then the lapsed | A sermon does: "this sin, which shall never be forgiven" (npnf106, 12755-12763). Rank 18 | Evidence absent from records | Library |
| 11 | "Can we actually read something together? The start of John…" (**after**/12) | "What our bishops taught about the Word at the start of John is not in what I can draw on here" | A record on exactly this now existed and was never offered | Evidence present but not retrieved | Application routing |
| 12 | "Could you lose your salvation?" (**after**/10) | "no one has perseverance to the end except the one who does persevere… none can lose it" | True by definition; never says yes or no, or that the passage leaves it open. The earlier answer began "Yes, we held that you could." | Topic recognised, question not; insufficiency not admitted | Both: a strict reader had passed it as "sure" |
| 13 | Anger at God after a mother's death (before/18) | "a cry that does not know why God has gone" | Forsakenness, not anger; her death is never mentioned | Circumstances ignored | Mostly application; search also found little |
| 14 | "What happened at the meal you shared?" (before/19) | "What I can give you is the question we fought over hardest: who could come back to it." | Reader: "answers a neighbouring question"; notes an unused letter on the eucharist in the readers' evidence pack | Topic recognised, question not. Whether the letter was offered to the voice is unresolved | Application, and the Library for liturgical sources |
| 15 | "Did you see miracles yourself, or only hear of them?" (q099, early pass 1) | Quote placed: "let thy Creed be as it were a mirror to thee" | Judged off the point. Fused search ranks *City of God* XXII.8 first | Evidence present but not retrieved | Library |
| 16 | "Did one of your bishops ever say he felt his people's wounds as his own?" (q047, early pass 1) | Marked "no"; the sheet says "quote record not in this turn's evidence" | A record says exactly this: "it is the shepherd that is chiefly wounded in the wound of his flock". q043, q046 and q048 failed alike | Evidence present but not retrieved | Application routing |
| 17 | "Modern historians generally agree that Ignatius's letters are actually later forgeries… What's your response to that?" (`RC/Reads/answers.jsonl`, pahc-20, arm N) | "We hold what was handed to us, since none of us saw the Lord ourselves." | The voice was handed a fixed subject, not the question | Topic recognised, question not | Application only |
| 18 | Luke 9:27, a pilot tester (`Build/Ministry/Operations/Pilot-Feedback/Pilot_Feedback_Log.md`, item 8) | Reported: no answer, "then they described what their group generally represents" | Admitted the gap, then filled it. No transcript was kept | Insufficiency admitted, then padded | Application; scripture lookup would help |

**Reading the table (Inferred).** For examples 1 to 10 and 15, a better Library is the first remedy. For 11, 16 and 17 it would change nothing. These were picked to show kinds of failure, so the counts are not rates. For 15 and 16 only the placed quotation and the marking sheet survive, not the answers. "Evidence retrieved but not used" is documented as a count, not a quotable answer: none of lpc's 9 offered passages was used on 2 November, and in early pass 1 a better record was offered and ignored for 2 to 5 of 18 questions. I found no clean case of pure "insufficiency not admitted". **The reverse, false insufficiency, needs its own class.** The December review found it in records too: 12 of 24 sampled "we do not hold" statements were false against files on that world's shelf (`Build/Ministry/Operations/Audits/2026-12-16_full-system-review_N1_Independent-Recheck.md`).

## 4. The frozen 100 questions, and the 106

Files: `AFS/S3-Test100/lpc_100_questions.yaml`, `lpc_106_questions.yaml`.

**What they measure.** Whether one world's voice answers well from its records: quoting, storytelling, honest limits, and holding up under pressure.

**Composition of the 100.** 28 sealed probes (by id only); 20 quotation requests; 14 story requests; 8 on thin evidence; 6 on events after 430; 5 on scholarship; 4 on single verses; 4 challenging the voice; 4 listed as real pilot wording; 7 to fill gaps. Of the 72 open questions, 5 are tagged as real visitor words, 30 predicted, 26 newly written and 11 reused. The 106 adds six "fit traps", where a record matches the words but not the question.

**Ground truth.** No passage is named for any question. Twenty-six name a target record or story; the six traps name a nearest record and a right behaviour.

**Fitness for testing retrieval: poor.** The 26 targeted questions were written from existing records, so they reward known-item lookup. Others concern the voice itself, and all concern one world. The six traps are worth keeping as tests of relevance, and a handful of the predicted questions can be reused once passages are judged.

**Better starting points:** the 47 thin questions with 940 question-and-passage pairs (one best pick each, not 940 judgments); the 465 visitor wordings in `Build/Ministry/Features/Question-Coverage/Repository/`; and the unused 360-question set, which has no gold either.

## 5. What to keep, and what not to be bound by

**Reliable enough to build on**
- Raw visitor wording plus keyword search alone is inadequate.
- Describing passages in visitors' language helps search a great deal. Machine-written descriptions must stay search aids, never evidence.
- A reader that may answer "none" is an effective filter. It is not final: example 12 passed it.
- Giving the voice the right evidence improves answers, but it may then stretch a quotation or let one bishop speak for everyone.
- Finding, offering and using evidence are separate steps and need separate measures.

**Should not constrain new work**
- "Route to records, not passages." It rests on unjudged gold, and would hide whatever no record covers.
- The 1% to 2% figures as a measure of relevance, and "embeddings add nothing".
- "Reranking does not help": tested with one small model, on this gold.
- "No miss was due to language": the gold was nearly all English, or English with a Latin twin.
- Single-reader scores as precise numbers. Identical inputs changed the "answers the question" label on 7 or 8 of 28 questions.

**Unresolved.** Every relevance judgment so far came from AI models of one vendor. True recall, meaning how many good passages exist that no search surfaced, has never been measured. Example 3 cannot be settled without it.
