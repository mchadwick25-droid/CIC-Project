# E. Evaluation: can a search find passages that actually answer?

Everything here is **Demonstrated** on 2027-01-01 unless marked. The searches, questions and grades are saved, so any figure can be recomputed (`D_Running_the_Experiments.md`).

## 1. What the tests showed

**The Library can be searched in a way that answers the question and not just the topic.** On 92 questions kept back until the end, the chosen method put a directly answering passage in the first five results for **91%** of the questions that had one. Ordinary combined search, given the person's own words, managed **30%**.

| Method | Direct answer in first five | First result is direct | Questions |
|---|---:|---:|---:|
| Words only, as the person asked | 17% | 6% | 87 |
| Existing research records as the only route | 15% | 13% | 87 |
| Words and meaning combined, as the person asked | 30% | 16% | 87 |
| The same, then a small local re-ranking model (after restating) | 67% | 26% | 87 |
| Question restated several ways, words only | 74% | 52% | 87 |
| Question restated several ways, words and meaning | 80% | 68% | 87 |
| Restated, words only, then a careful reader | 78% | 72% | 87 |
| **Restated, words and meaning, then a careful reader** | **91%** | **84%** | 87 |

Five of the 92 have no useful passage in the sample, by the judges' reading, and are scored separately (section 4).

The gain over ordinary search was 61 points (95% range 53 to 69, resampling whole groups of questions). It was better on 54 questions and worse on 1.

Three steps produce it:

1. **Restating the question before searching is the largest gain.** A model turns "So what would you expect me to give?" into a full question using what was said before, adds five short phrasings in the sources' own manner, and imagines one passage that would answer. Each is searched.
2. **A careful reader at the end** looks at the best 25 passages and orders those that help. This added 10 points (range 5 to 16) and was worse on no question.
3. **Meaning search beside word search** added 13 points (range 5 to 21). Most of that came from sources not in English: where no direct passage was in English, 64% against 14%.

## 2. The findings that change the plan

**Describing every passage in advance is not worth doing now.** We wrote a one-line context and up to three everyday questions for 1,182 passages and searched with and without them.

| Practice questions, closed set of 1,181 passages | Plain | With both kinds of description | Difference |
|---|---:|---:|---:|
| Searched once, as asked | 55% | 70% | +16 points (3 to 26) |
| Searched several ways | 93% | 93% | 0 points (-6 to 7) |

Descriptions help a simple search. Once the question is restated, they no longer bring a direct answer into the first five. They still improve the order a little. They cost about 670,000 tokens for these passages, which is 1 in 2,900 of the collection. In an independent check of 80, 74 were sound, five had minor faults and one was seriously wrong; six added facts that are not in the passage. The speaker was labelled rightly in 74 of 80.

**A general re-ranking model did harm.** The small open model many systems use pushed good passages down: 67% against 80% without it.

**Existing records are not a gateway.** Used as the only route they reach 15%. In the sample, 441 records touch 1.5% of the passages. Of the 239 direct passages the chosen method put in its first fives, 204 are cited by no record. Adding records to plain search did not clearly help.

**A cheap model can do the reading.** On the practice questions the cheapest current model ordered passages as well as the mid-priced one (95% each). It was worse at admitting defeat: on four questions with no answer, it said so once, where the other said so three times.

**An agent using only word search did as well on a small trial.** Given the plain search tool and told to look around, a model found a direct answer in its first five for 15 of 16 practice questions, the same as the chosen method on those questions. It needs no meaning index at all. The sample is small, and it costs more per question.

## 3. Does it hold on the whole Library?

Partly. The comparison above uses 42 files. We then ran the words-only version, with a reader, over **all 3,376 files** for the 48 practice questions.

- **38 of 48** had a direct answer in the first five, and 42 of 48 had something useful.
- The 77 direct passages came from 39 different files. 43 were in files no record cites, and 21 in files with no record and no Tree page. They include the Niger journals of Crowther and Schön, Gollock's *Sons of Africa*, Amanda Smith's autobiography and Basil's monastic rules.
- About 28% of the first five results were on the topic but from the wrong period, or were an editor's words. In the 42-file test, with dates and speakers supplied, the same flag fell on 15 to 16% of held-out results.

So the method scales, and the missing piece is plain: **who wrote it, when, and whether it is their own voice.** Searching meaning over the whole Library was not tried; it needs about a week of this machine or a paid run.

## 4. Knowing when there is no answer

The reader gives a verdict as well as an order. Our questions include nine whose authors, after searching, found no answer in the sample.

| | Reader said "answered" | "partly" | "not answered" |
|---|---:|---:|---:|
| Authors say there is an answer (122) | 110 | 9 | 3 |
| Authors say only part of one (9) | 5 | 4 | 0 |
| Authors say none (9) | 0 | 1 | 8 |

It never invented an answer where there was none. It missed three that existed; all three stand in non-English text that search had not brought up. This matters because the commonest failure found in December was a false "we have nothing on this".

## 5. Where it still fails

Eight answerable held-out questions had no direct passage in the first five.

- **Five need a source not in English:** two in Chinese, two in a Latin and French inquisitor's manual, one in Arabic. Search did not bring the passages into the top 100 for most of these. **Proposed:** also restate the question in the languages the Library holds, and reserve a few places for them. Not tested, because testing it now would be tuning to the kept-back questions.
- **Three are ordering problems:** the direct passage was found, but first at ranks 30 to 33, just beyond the 25 the reader saw.

Part of what the first five contain is still off: in the chosen method's held-out results 52% were direct, 11% partial, 25% on the topic only and 11% unrelated. If an application shows only what the reader kept, the mix is 67% direct and 15% partial. So an application must use the reader's choice, never fill up to five.

## 6. How the test was built

- **140 questions in 25 groups**, written by reading the sources. They cover follow-ups in conversation, a person's circumstances, false premises, time and place limits, misleading words, sources in other languages, and questions with no answer. They include the commission's own examples on fasting, giving with three children, and those who denied Christ.
- **742 quotations** mark the authors' evidence and decoys. Every one was found word for word in a passage.
- **48 practice, 92 kept back.** The split is by group. The chosen method was written down and committed before the kept-back questions were graded (`evaluation/Choice_Before_Heldout.md`). Nothing was changed afterwards.
- **5,277 grades.** For each question, the first five results of each method being graded, the authors' evidence and the decoys were shuffled onto one sheet. Judges saw the question and what would count as an answer, never the method. Grades run from 0 (unrelated) to 3 (directly answers).
- **New evidence counts.** A passage earns its grade whether or not an author had listed it. More than half the direct passages were ones the authors had not listed.
- **A second, stronger judge** re-graded 510 passages blind. It gave the same grade 91% of the time and agreed on "useful or not" 97% of the time. Of 67 passages graded 3, it confirmed 63 and called the rest partly useful.

The project's original 100-question set was not opened for tuning, changed or used here. It names no correct passages and tests one world's voice, so it cannot measure search.

## 7. How far to trust this

**Blocking for any public use**

1. **No human has checked the grades.** Authors, restater, reader and judges are all AI models from one company. They may share blind spots, and the reader's advantage is the figure most exposed to that. `evaluation/human_check.md` is a blind sheet of 46 passages made for this purpose. A historian's hour on it would say more than another round of ours.
2. **The questions were written by reading these sources.** Real visitors will ask things the sample does not answer.

**Not blocking**

- The restater knows famous texts. For 40 of 140 questions its phrasings share a run of five words with the evidence. Without those, the held-out figure is 87% for the chosen method against 26% for ordinary search, so the gain is not mainly memory. Obscure works may still do less well.
- Evidence is concentrated in a few volumes, and English dominates.
- Dates and speakers in the 42 files were assigned for this experiment and not checked by a scholar.
- Questions with "no answer" rest on searching and reading, not on reading every page.
- The subject of slavery appears in both halves, for different periods. One Jesuit volume serves questions in both.
- Five held-out questions first carried the same labels as five practice questions. The labels were changed before anything was run; the questions were not.
- Only the methods in the table were graded on the kept-back questions. Figures for others come from the practice half.
- Results beyond a method's first five are partly ungraded and count as wrong, which slightly understates methods that were not pooled.
