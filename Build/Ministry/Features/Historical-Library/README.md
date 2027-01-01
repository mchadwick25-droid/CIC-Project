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
| E | [Evaluation](E_Evaluation.md): 140 questions, 5,771 grades | Done. No human has checked the grades |
| F | [Infrastructure and costs](research/F_Infrastructure_and_Costs.md) | Done |
| G | [Migration pathway](G_Migration_Pathway.md), with a portable package rebuilt elsewhere | Done for 7 editions |
| H | [Independent challenge](H_Independent_Challenge.md) | Done. Four serious findings, all acted on |

**Experiments actually run:** seventeen ways of searching, a comparison of written descriptions, a small re-ranking model, a cheap model against a mid-priced one, a searching agent, and two runs over the whole Library.

**Partly done**

- Meaning search ran on 42 books, not the whole Library.
- The agent was tried on 16 questions only.
- Questions in Greek, Armenian and German were not tested.

**Prevented by real limits**

- Paid models: no spending was authorized.
- A historian's judgment: none was available overnight.
- Real visitors' questions: none exist yet for this purpose.

**Left alone:** production engines, source files, published material, the original 100 questions and the sealed tests. All of this is on the branch `claude/friendly-rubin-mfhxoh`, unmerged.

## Decisions for Mark

1. A private trial over the whole Library, with about 50 real questions. Recommended.
2. Who could check our grading: an hour on the [blind sheet](evaluation/human_check.md).
3. A second copy of the original texts outside GitHub, for cents a month. Recommended.

**Most valuable next step:** ask it real questions.
