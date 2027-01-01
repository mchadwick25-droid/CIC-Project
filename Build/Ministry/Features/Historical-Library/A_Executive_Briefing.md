# A. Executive briefing

The Faithways Historical Library, 1 January 2027. About ten minutes to read.

## Since this was first written

The work has moved from a 42-book sample to the whole Library. [The full account is here.](I_The_Whole_Library.md)

- **Every file has an entry:** what it is, who wrote it, when, and whose voice it is. 3,375 in all.
- **A question can now reach most of the text.** Asked plainly, it found 21% of passages picked at random. Put in the sources' own languages, it found 59%. Latin went from 4% to 47%. It needed no preparation of the books.
- **The answers hold up, and the voices widen.** On 91 new questions about three in four got direct evidence, whichever way we searched. In the sources' languages, 120 of the 187 passages that answered were not in English. In English alone it was 5 of 184.
- **Quality is good and uneven.** Of 120 entries checked, 102 were sound, 16 had faults and 2 were misleading. We found the cause of those two and mended every case.
- **It can move.** The whole Library can be packed as plain files, checked and searched on another computer.

The rest of this page describes the first stage.

## The short answer

**The Library can find passages that answer a person's question, including passages nobody has ever studied. It can do so within your budget at the traffic we expect.**

We kept back 92 questions until the end, and 87 had an answer or part of one in our sample. The full method put a real answer in its first five results for **91%** of those. Ordinary search, given the person's own words, managed **30%**. A simpler version, which we could start with now, reached **78%**.

The surprise is where help was needed. Describing the books in advance added almost nothing. Rewriting the question in the sources' own manner, and reading carefully at the end, did nearly all the work.

**How sure are we?** Sure of the direction. Less sure of the figures. The test used 42 books, and we wrote the questions from those books. AI models did the grading, and no historian has checked it. On little-known works, expect nearer 80% than 91%.

## What we have

The Library holds 3,376 files and about 600 million words. Nearly every file says where it came from and why we may use it. That is rare and valuable.

- **Most of it has never been used.** 2,448 files appear in no research record and on no page of the Church Family Tree.
- **About 61% of the words are in files that are not mainly English.** Latin alone is a quarter.
- **The quotations are sound.** We traced all 481 quotation records that name a passage back to the source files. None is missing.
- **The judgment around the texts is harder to replace than the texts.** That means 2,644 research records, the shelves, the notes on who is speaking, and the searches that found nothing.
- **Our records see the early church mostly through one Victorian series.** Nine of the twelve most-used files belong to it.

## What stops people finding it now

1. **Search matches words, and people ask about situations.** "I have three children and barely enough to feed them. So what would you expect me to give?" contains almost no word a bishop would have used.
2. **Research records became the doorway.** In our sample, all the records together touch 1.5% of the passages.
3. **An old test pointed the wrong way.** It counted a passage as right only if a record already cited it. A better passage scored zero. That is where the "2%" figure came from, and it does not show that searching the sources fails.
4. **Nothing warns you about a bad scan.** In 48 files the original script is almost entirely missing. A search there finds nothing and looks like an honest silence.

## What the experiments showed

Share of kept-back questions with a direct answer in the first five results:

| Method | Result |
|---|---:|
| Existing research records alone | 15% |
| Ordinary search, in the person's own words | 30% |
| Question restated first, word search, careful reader | 78% |
| **Question restated first, word and meaning search, careful reader** | **91%** |

- **Rewriting the question did most of the work.** A model uses what was said earlier, writes the question several ways in words the sources might use, and imagines what an answer would sound like. Each is searched. None of it is ever shown to anyone.
- **A careful reader did the rest.** It looks at the best 25 passages and keeps those that answer. It also says when nothing does. Of nine questions with no answer, it never claimed to have found one, though it called three "partly" answered.
- **Follow-up questions worked, in a very small test.** All 8 questions that depended on something said earlier got a direct answer, including yours about the three children. Ordinary search managed one.
- **It finds unresearched evidence.** Of 239 directly answering passages it placed in its first fives, 204 are cited by no record.
- **It answers questions our earlier systems failed.** We took 14 real failures, such as tithing, lending at interest, and anger at God after a death. Over the whole Library, the simpler version found a passage that answers 13 of them. Plain word search found one.
- **It copes with questions we did not write.** Of 50 taken at random from our list of what visitors ask, it found a direct answer to 34 and something useful for 47. Plain word search found one.
- **It works across the whole Library.** The simpler version, run over all 3,376 files, gave a direct answer to 38 of 48 practice questions. It drew on 24 books outside the test sample, among them Amanda Smith's autobiography and a life of Samuel Crowther.

## What did not work

- **Writing a description for every passage.** It added nothing to finding an answer once the question had been restated. One description in 80 was seriously wrong. I recommend against doing this across the collection.
- **A popular small re-ranking model.** It pushed good passages down.
- **Records as the only way in.** They remain valuable for context and checking.
- **Using the cheapest model for everything.** It reads well but rewrites questions poorly.
- **Reaching sources in Chinese, Latin and Arabic reliably.** Five of the first eight failures were there. Also rewriting the question in those languages recovered three, though not the Chinese ones. It is promising and needs fresh questions to confirm.
- **Searching by whole sections.** It did slightly worse than searching by passage.

**An outside challenge found a real fault.** One independent reviewer checked everything. It discovered that a label meant to set editors' prefaces aside was hiding some ancient texts too. We removed it and tested again: still 91%. The reviewer also corrected our costs and our claims.

## What I recommend

Keep the original texts as plain files that are never edited. Build one search file from them. Put a model at the front to understand the question and one at the back to read. Let records, shelves and dates add help, and never let them hide a passage.

Begin with word search over the whole Library, which already runs. Add meaning search after a trial with real questions. The most useful preparation is modest: **who wrote each work, when, and whether the words are their own or an editor's.**

## What it would cost

| | Once | Each month |
|---|---:|---:|
| Build and test on one computer | $0 | $0 for hosting |
| A hosted Library, 1,000 questions | $14 to $220 | about $40 |
| The same, 10,000 questions | | about $108 |

These use a mid-priced model to rewrite the question and the cheapest to read. The one-time cost is for meaning search. A cheaper hosted service would take about $31 off each month, with less control for scholarly checking. Hours spent labelling books are not included. Nothing was bought, and no paid service was used.

## What I need from you

None is urgent today.

1. **Approved and ready: a private trial over the whole Library.** You and a few researchers can ask about 50 real questions on [this private page](https://claude.ai/artifact/M1Jdn7SCRjQRjfC5ZM1xMH), and mark whether each answer helped. It runs inside your plan.
2. **Who could check our grading?** An hour from a historian on `evaluation/human_check.md` would tell us more than another round of our own tests.
3. **Should we keep a second copy of the original texts outside GitHub?** It costs cents a month. I recommend yes.

Later, and only if the trial goes well: a capped comparison of paid models (about $50), hosting, and moving the texts out of the code repository.

## The most valuable next step

Ask it real questions. Only two of the questions so far came from real people.

---

More detail: [the Library](B_Library_Assessment.md), [the recommendation](C_Architecture_Recommendation.md), [the tests](E_Evaluation.md), [the challenge](H_Independent_Challenge.md), [moving safely](G_Migration_Pathway.md), [costs](research/F_Infrastructure_and_Costs.md).
