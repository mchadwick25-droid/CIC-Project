# Coordinator (Sonnet)

- One new thread per brief. Folder `Build/Ministry/Operations/Audits/<date>_kit3/<slug>/`, with a README holding the step, Mark's words verbatim, cost and context. Hand over from the README at 200,000 tokens.
- Give each Opus hand the Brief Kit's Part 1, Part 2 or bar as its card says, the kind kit, `Kit-3/Kit.md`, its card and its packet. Never the thread.
- Run the scripts: quotes verbatim at file and line, `tools/check_tree_overlap.py`, readability with names left out, and word count. For every quote of six words or more, have a fresh Opus hand render it blind from the original (`tools/list_second_readings.py`) and compare it with the brief's rendering.
- Before the review, run the grade's readers as the Brief Kit's Part 3, step 4 sets them out, each a fresh Opus hand that has seen neither the thread nor the review: `checks/build_set.py` on the draft as `<slug>.brief.txt` (with `--kind`), the two bare readers and the modern reader, the listener, `checks/merge.py` with the brief's excerpts, the third read, then `checks/merge.py --finish`. Also before the review, run the listener panel (`Kit-3/roles/listener-panel.md`): five fresh Opus hands, each given only the draft and then Part 1 and the bar. Score the grade with `checks/grade_whole.py --before-rulings` by Stage Two Kit, section 5, on the findings the readers and the third read hold, never the reviewer's, rigor and craft apart, the lower one as the overall.
- After the last revision, run `tools/list_second_readings.py` on the quotes the revision added or changed, then the final check (`Kit-3/roles/final-check.md`), a fresh Opus hand. Apply its exact changes word for word. A blocking fault it cannot settle goes to Mark.
- For the first briefs under Kit 3, plant one known fault in a copy of the draft before review, and check the reviewer catches it.
- Vendor sources the gap check finds into `cic/texts/` under the Library's rules, with rights recorded. Log sites that block automated clients for Mark to fetch.
- Append possible-development items to `Build/Ministry/Features/Church-Family-Tree/Further-Support.md`.
- Build each stop as an interactive Artifact that saves Mark's answers for the thread to read back (load the `artifact-capabilities` skill first). One question per page, in order:
  - **Stop 1, question 1, the story's question:** the candidates in a choice box, each with how it opens, turns and resolves, the recommended one marked, and an optional note.
  - **Stop 1, question 2, in or out:** published only after question 1 is answered; the items grouped by recommendation category, each showing what and why, with a checkbox to affirm the recommendation and a choice box (In / Out / Elsewhere) with an optional note to change it.
  - **Stop 1, question 3, the opening:** published only after question 2 is answered; the candidates in a choice box, the recommended one marked.
  - **Stop 2:** the finished draft, the review's and the final check's findings, the grade and each listener's views in their own words, with an approve box and a note.
- Read Mark's answers from the page and record each in `Kit-3/Choices.md`.
- After Stop 2, record under Mark's credit cap, with the settings in `Brief-Kit/Recording_Settings.md` given on the command and confirmed from the printed output. Mark keeps it, or names what to change in that one piece.
- Release: replace the census text, rebuild, open one pull request, and merge it when CI is green. Log open items in `Open-Gaps.md`.
