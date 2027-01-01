# H. Independent challenge, and what changed

One reviewer, a stronger model that had taken no part in the work, was given the draft recommendation, the code, the data and the questions in the commission. It recomputed the main figures itself, read 30 passages graded as direct answers, and was asked to find fault. There was one round, by design.

**Its verdict:** the direction is sound and the arithmetic is honest, but the prototype broke its own rule that a label never hides a passage, the 91% needs its limits stated beside it, and the costs assumed a cheap model nobody had tested. We checked each finding. All four blocking ones were right.

## Blocking findings and what we did

**1. A label was hiding original text. Repaired.** A rule meant to set editors' prefaces aside also removed 2,405 of 42,764 passages from every restated search. Among them were an anonymous ancient treatise against Novatian, another on rebaptism, and Jerome's and Cassian's own prefaces. Now every passage is searched. The label is shown to the reader as a warning and removes nothing.

**2. The headline described a small sample. Restated.** The 91% is for 42 books, with questions written from those books. The version to build first, with word search only, scored 78% there. Every document now says so.

**3. "Restating" was described too kindly. Measured and reworded.** We graded the missing case. Making a question complete, and searching once, gives 33%, hardly better than 30%. The gain comes from writing **several phrasings in the sources' own manner, plus an imagined answer**. That draws on what the model already knows about old Christian writing. Where its wording shares no run of five words with the evidence, the method finds a direct answer for 80%, against 22% for ordinary search. Where it does share one, 100%.

**4. The cost rested on an untested model. Tested, and the budget corrected.** We ran the practice questions with the cheapest current model doing both jobs. It found a direct answer for 73%, against 93%. Reading works cheaply; restating does not. The recommendation now uses a mid-priced model to restate, which raises the cost (see the briefing).

## The repaired method, measured

The repair also adds the person's own words as one more search, so that a misreading has a fallback. We ran it on all 140 questions and had new results graded blind.

| | Before | After |
|---|---:|---:|
| Kept-back questions, direct answer in first five | 91% | 91% |
| Practice questions | 95% | 93% |
| No-answer questions recognised (of 9) | 8 | 6 (the other 3 were called "partly") |

The repair was made for correctness, and it cost nothing measurable. This was a second look at the kept-back questions, so they are no longer fresh. The next test needs new ones.

## Other findings

| Finding | What we did |
|---|---|
| Reader and judge follow similar instructions and come from one model family | Stated in E. The human check is the remedy |
| The reviewer would accept 27 of 30 "direct" grades and call 3 partial | Reported in E. It suggests the true figures are a few points lower |
| In scanned books, an editor's introduction carries the author's name | Stated. "Own voice or editor's" is now first among the preparation tasks |
| Meaning search was never run over the whole Library. Full-size vectors need 14.7 GB and the proposed server has 2 GB | Stated. A compressed form of 0.5 GB should fit, but has not been tested |
| A restated question takes about 4 seconds over the whole Library, before any model call | Added to C. Acceptable for research, slow for conversation |
| Labels are written by hand for each file | Label only what searches reach, and count the hours in the trial |
| Search bait is written in English, and most failures are not in English | Restating in the sources' languages heads the list of next tests |
| About 3% of characters fall in no passage | Probably markup. Not confirmed |

## Short answers to the commission's questions

| Question | Answer |
|---|---|
| Is contextual relevance addressed? | Telling "same topic" from "answers it": yes. Earlier conversation: promising, but only 8 questions tested it |
| Can it find evidence nobody has explained? | Yes. More than half the direct passages were unknown to the question authors |
| Legacy assumptions? | One found, the hidden editor label. Removed |
| Too complex? | No. The core is about 800 lines |
| Is source integrity protected? | Yes. Every passage was cut again exactly from unchanged files |
| Do interpretations restrict anything? | They did. Not now |
| Is the evaluation credible? | Inside its limits. It has no human judge yet |
| Leakage? | None found in the procedure. The model's memory of famous texts is the real risk |
| Are costs complete? | Now, apart from the hours for labelling |
| Can a tiny team maintain it? | The word-search version, yes |
| Could something simpler match it? | It reaches 78%. Most of the gap is in other languages |
| What would a historian object to? | Editors' words under authors' names, damaged scans, and no human grading |
| What would an engineer object to? | A small sample, and meaning search untested at full size |
| What is costly to reverse? | Citing passage numbers, editing originals, and promising "91%" in public |
