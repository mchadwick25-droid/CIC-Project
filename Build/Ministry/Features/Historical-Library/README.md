# Faithways Historical Library

Strategic research, tests and a working prototype, 1 January 2027. **Start with the [executive briefing](A_Executive_Briefing.md)** (ten minutes).

## Morning status

**In one sentence:** the research, the Library assessment, the prototype, the tests and the independent challenge are done, nothing in production was touched, and nothing was spent.

| | Work | State |
|---|---|---|
| A | [Executive briefing](A_Executive_Briefing.md) | Done |
| B | [Library assessment](B_Library_Assessment.md), with a row for [every file](inventory/files.csv) | Done |
| C | [Recommendation](C_Architecture_Recommendation.md), resting on [library practice](research/A_Digital_Libraries_and_Standards.md) and [search research](research/B_Retrieval_Research.md) | Done |
| D | [How to run everything](D_Running_the_Experiments.md). Code in `Sandbox/historical-library/` | Done |
| E | [Evaluation](E_Evaluation.md): 140 questions written for this, 64 visitor questions, about 6,500 grades | Done. No human has checked the grades |
| F | [Infrastructure and costs](research/F_Infrastructure_and_Costs.md) | Done |
| G | [Migration pathway](G_Migration_Pathway.md), with a portable package rebuilt elsewhere, and [an address for every record citation](inventory/record_addresses.csv) | Package shown for 7 editions. Addresses drafted for all records |
| H | [Independent challenge](H_Independent_Challenge.md) | Done. Four serious findings, all acted on |

**Experiments actually run:** about twenty ways of searching, a comparison of written descriptions, a small re-ranking model, a cheap model against a mid-priced one, searching by section, searching in the sources' languages, a searching agent, and three runs over the whole Library.

**Results established**

- The full method put a direct answer in the first five for 91% of kept-back questions, against 30% for ordinary search (42 books).
- The simpler version, over all 3,376 files, answered 13 of 14 questions our earlier systems failed, and 34 of 50 visitor questions. Plain word search answered one of each.
- Most of the answering passages are cited by no record.
- Describing passages in advance added nothing once the question was restated.
- Every passage in the sample can be cut again exactly from its original, and no quotation in our records is missing from its source.

All grades come from AI models, so these are strong indications, not proof.

**Partly done**

- Meaning search ran on 42 books, not the whole Library.
- The agent was tried on 16 questions only.
- Questions in Greek, Armenian and German were not tested.

**Prevented by real limits**

- Paid models: no spending was authorized.
- A historian's judgment: none was available overnight.
- Real visitors' questions: only two were on hand.

**Left alone:** production engines, source files, published material, the original 100 questions and the sealed tests. All of this is on the branch `claude/friendly-rubin-mfhxoh`, unmerged.

## Decisions for Mark

1. ~~A private trial over the whole Library.~~ **Approved and set up.** It is waiting for questions on [this private page](https://claude.ai/artifact/M1Jdn7SCRjQRjfC5ZM1xMH).
2. Who could check our grading: an hour on the [blind sheet](evaluation/human_check.md).
3. A second copy of the original texts outside GitHub, for cents a month. Recommended.

**Most valuable next step:** ask it real questions.
