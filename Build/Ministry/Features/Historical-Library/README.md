# Faithways Historical Library

Strategic research, tests and a working prototype, 1 January 2027. **Start with the [executive briefing](A_Executive_Briefing.md)** (ten minutes), then [the whole Library](I_The_Whole_Library.md), which has the newest results.

## Where it stands

**In one sentence:** every file in the Library now has a catalogue entry, a question in the sources' own languages can reach most of the text, and the whole can be carried to another computer and rebuilt. Nothing in production was touched and nothing was spent.

| | Work | State |
|---|---|---|
| A | [Executive briefing](A_Executive_Briefing.md) | Done |
| B | [Library assessment](B_Library_Assessment.md), with a row for [every file](inventory/files.csv) | Done |
| C | [Recommendation](C_Architecture_Recommendation.md), resting on [library practice](research/A_Digital_Libraries_and_Standards.md) and [search research](research/B_Retrieval_Research.md) | Done |
| D | [How to run everything](D_Running_the_Experiments.md). Code in `Sandbox/historical-library/` | Done |
| E | [Evaluation](E_Evaluation.md) on a 42-book sample: 140 questions, about 6,500 grades | Done. No human has checked the grades |
| F | [Infrastructure and costs](research/F_Infrastructure_and_Costs.md) | Done |
| G | [Migration pathway](G_Migration_Pathway.md) | Package built and verified for the whole Library |
| H | [Independent challenge](H_Independent_Challenge.md) | Done. Four serious findings, all acted on |
| I | [The whole Library](I_The_Whole_Library.md): catalogue, witnesses, reach, comparison, quality, gaps | Done. No historian has checked it |
| J | [The wider Library](J_The_Wider_Library.md): research, people, pictures, recordings, films, the links between them, and what can be read in English | Done. Proposed links wait for a person |
| K | [Read-only trial in story research](K_Story_Research_Trial.md) | Steps 1 and 2 done. The new search did not beat today's way, and adds to it. Step 3, [a second look](Second_Look.md), has been used on two stories; the result waits until they are written |

**Kept safe:** a full copy is in private storage outside GitHub. [How to recover the Library from it](preservation/RECOVERY.md); [what was preserved and tested](preservation/Recovery_Report.md).

**Private pages:** [the Historical Library](https://claude.ai/artifact/DPMJYaLyJ66EHsiU5QUe1U) to browse and read; [Ask the Historical Library](https://claude.ai/artifact/M1Jdn7SCRjQRjfC5ZM1xMH) with the 72 open questions answered.

**Data:** `catalogue/entries.jsonl` (3,375 entries), `catalogue/witnesses.jsonl` (passages translated in full), `evaluation/` (every question, grade and check), `inventory/` (every file), `collections/` (research, pictures, recordings, films, people, works and links).

**Left alone:** production engines, source files, published material, the original 100 questions and the sealed tests. All of this is on the branch `claude/friendly-rubin-mfhxoh`, unmerged.

## Decisions for Mark, none urgent

1. Who could check our grading: an hour on the [blind sheet](evaluation/human_check.md).
2. Five questions from a working historian, marked by that historian.
