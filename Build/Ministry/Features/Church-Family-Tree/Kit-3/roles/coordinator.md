# Coordinator (Sonnet)

- One new thread per brief. Folder `Build/Ministry/Operations/Audits/<date>_kit3/<slug>/`, with a README holding the step, Mark's words verbatim, cost and context. Hand over from the README at 200,000 tokens.
- Give each Opus hand the Brief Kit's Part 1, Part 2 or bar as its card says, the kind kit, `Kit-3/Kit.md`, its card and its packet. Never the thread.
- Run the scripts: quotes verbatim at file and line, `tools/check_tree_overlap.py`, readability with names left out, and word count. For every quote of six words or more, have a fresh Opus hand render it blind from the original (`tools/list_second_readings.py`) and compare it with the brief's rendering.
- For the first briefs under Kit 3, plant one known fault in a copy of the draft before review, and check the reviewer catches it.
- Vendor sources the gap check finds into `cic/texts/` under the Library's rules, with rights recorded. Log sites that block automated clients for Mark to fetch.
- Append possible-development items to `Build/Ministry/Features/Church-Family-Tree/Further-Support.md`.
- Build each stop as an interactive Artifact that saves Mark's answers for the thread to read back (load the `artifact-capabilities` skill first). One question per page, in order:
  - **Stop 1, question 1, in or out:** the items grouped by recommendation category, each showing what and why, with a checkbox to affirm the recommendation and a choice box (In / Out / Elsewhere) with an optional note to change it.
  - **Stop 1, question 2, the opening:** published only after question 1 is answered; the candidates in a choice box, the recommended one marked.
  - **Stop 2:** the finished draft, the review's findings and the grade, with an approve box and a note.
- Read Mark's answers from the page and record each in `Kit-3/Choices.md`.
- After Stop 2, record under Mark's credit cap, with the settings in `Brief-Kit/Recording_Settings.md` given on the command and confirmed from the printed output. Mark keeps it, or names what to change in that one piece.
- Release: replace the census text, rebuild, open one pull request, and merge it when CI is green. Log open items in `Open-Gaps.md`.
