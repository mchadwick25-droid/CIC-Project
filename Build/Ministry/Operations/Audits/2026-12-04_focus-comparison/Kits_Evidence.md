# Why Kits 1 and 2 did better: the evidence

Paths are shortened as follows. `CFT/` = `Build/Ministry/Features/Church-Family-Tree/`. `AUD/` = `Build/Ministry/Operations/Audits/`. `DL` = `CFT/Decision-Log.md`. Line numbers are those of the file as it stands on 2026-12-03. Quotation marks hold exact text only.

A caution before the evidence. The kits' pages describe the process as it stands now, not as it stood when each brief was made. The Brief Kit was created on 2026-11-17 (DL 4211–4219) and changed many times afterwards. For example, the 2026-11-28 change order (DL 6568–6583) cut the number of hands and added fixed samples. So a brief from batch 11 (2026-11-25) was not made under today's `Brief-Kit/Kit.md` text.

---

## Kit 1: the Brief Kit (`CFT/Brief-Kit/`)

### A. Mechanics

- **What the writer writes from.** `roles/writer.md` 3–7: "Write from these files and nothing else in the repository: `{FOLDER}/Outline.md`", Part 1, the kind kit, and "the sample the kind kit names for the story's tier ... read once for voice and length". The outline "cites the sheet's row IDs ... a quote and its rendering are given in full" (`Kit.md` 41). The outline is meant to run "about 800 words for a thin record, 1,200 for an ordinary one, 1,800 for a major figure" (`Kit.md` 41).
- **The source sheet holds verbatim text.** For every claim the researcher gives "the file and its own line numbers, the witness kind ... the confidence level ... and the text verbatim" (`roles/researcher.md` 12). One example sheet has a column headed "Verbatim" (`AUD/2026-11-25_batch-11/post-apostolic-house-church/Source_Sheet.md` 28).
- **Excerpts: two pages disagree.** `Kit.md` 67 says `Excerpts.md` "holds only the lines the source sheet and outline cite; every hand reads it". `roles/writer.md` 3–7 does not list `Excerpts.md` among the writer's files.
- **How the writer approach began.** DL 4217 (2026-11-17): "The writer works from an outline, not the source sheet". The reason given at DL 4213: "The writer's sheet was mostly verbatim quotes, so the easiest brief to write strung quotes together."
- **Hands and roles.** Each step is done by a separate fresh hand: "Every step is done by a fresh hand" (`Kit.md` 67). The steps are research, outline check, a fix pass, write, brief review (with "two bare readers and the modern reader", "the listener", "a fresh hand gives the third read", then "the editor's review"), "the one revision", card, final check, blind comparison and release (`Kit.md` 70–81). The reviser is a different hand from the writer.
- **Hand counts in practice.** Before the 2026-11-28 change: "Each story went through about twenty fresh hands" (DL 6447). Tertullian had "about 20 Opus hands" (DL 6570). The batch 11 House Church folder holds `Trust.md`, `Trust_Second.md`, `Fresh_Trust.md`, `Fresh_Trust_Second.md`, `Fresh_Read.md`, `Fresh_Listen.md`, `Review.md`, `Recheck_Review.md` and v1–v7 brief backups (folder listing, `AUD/2026-11-25_batch-11/post-apostolic-house-church/`).
- **Verification.** There are three checks against the sources:
  - The outline checker opens "each cited source file at its cited lines" and makes "your own rendering of each quote first" (`roles/checker.md` 7, 9).
  - The editor's review checks "every sentence ... once against the line in `cic/texts/` it rests on", and "A quote rendered from the original language is checked against the original" (`roles/reviewer.md` 23).
  - The final checker renders "each quote blind from its original" (`Kit.md` 76) before reading the brief (`roles/final-check.md` 7).
  - Scripts used along the way: `profile_readability`, `check_brief_craft.py` (`roles/writer.md` 11), `check_tree_overlap.py` (`Kit.md` 73) and `list_second_readings.py` (`Kit.md` 76).
  - One guard: "the brief review of one story reads a test copy of the draft with one detail planted in it" (`Kit.md` 142).
- **Models shown to the writer.** Person briefs have fixed tier samples: "thin, Moses the Black; ordinary, Ephrem the Syrian; major, John Wesley" (DL 6581). Tradition briefs have none: `kinds/tradition.md` 34–36 says "None of its kind yet. Read the person references for voice." Batch 11 recorded the same gap: "`reference/` holds only person stories, so there is none to read for this kind" (`AUD/2026-11-25_batch-11/README.md` 84). In the kit's first form, writers saw no example prose at all: "Shapes, not model briefs ... no example prose" (DL 4218).
- **Story form, tone and reading level.**
  - The narrator is "One adult documentary narrator ... in the register of a BBC or National Geographic documentary" (`Kit.md` 13).
  - The story's question is defined as conflict: "Keep the story's own question alive: the risk, quarrel or choice the record holds" (`Kit.md` 22).
  - For traditions: "What they faced is the story's tension" (`kinds/tradition.md` 22).
  - On force: "never soften the record by leaving out its force or conflict" (`Kit.md` 29).
  - Reading level: "Aim for reading grade 8 to 9. Grade 10 and reading ease 60 ... are hard limits" (`Kit.md` 37). The writer is also told: "If the grade is under 8, look for runs of short one-act sentences and link them" (`roles/writer.md` 11).
- **Reporting to Mark.** The batch thread "never reads a source, an excerpt, a draft or a review file" (`Kit.md` 67). The project manager never does either: "Read a source, an outline, a draft or a review file" is on its never-do list (`roles/project-manager.md` 20). What Mark sees is the work itself: "the brief, the card, the three reviews' counts, the grade with its findings, and the blind result" (`Kit.md` 80). **Not found:** any step that checks the thread's own report (searched `Kit.md`, `roles/`).

### B. Outcomes

- **First batch.** "yes it reads as a kids book". The Decision-Log adds: "The rigor held; the voice failed" (DL 4227). After the standard was rebalanced, round two passed: "all six passed. Grades 7.8 to 9.2" (DL 4238).
- **Batch 11 traditions** (`AUD/2026-11-25_batch-11/`).
  - First grade: "3 B, 7 C, 2 D". Regrade: "6 B, 5 C, 1 D". Also: "Every listener would listen to the end" (`Grades2/Grades.md` 20).
  - The House Church went from "C/D/D" (old text) to C (`Grades/Grades.md` 16), then to "B (from C)" (`Grades2/Grades.md` 8).
  - Ebionites stayed at "D: summary (outside writers describing the group)" (`Grades2/Grades.md` 18).
  - The live House Church census text is that batch's brief. Both begin "Early in the second century, Pliny governed a Roman province" (`cic-website/data/world-census.json` 37622; batch-11 `post-apostolic-house-church.brief.txt` line 1).
- **Batch 12 persons** (`AUD/2026-11-28_era1-new-grades/README.md` 30–40). New grades: "F 3, D 1, C 6, B 5". The old texts had "F 10, D 5". Josephus, Tatian and Suetonius are "F on rigor for one modern guess told as the record". Under the whole-text grading the result was "B 10, C 3, D 2, F 0" (README 57).
- **Batch 14** (`AUD/2026-11-28_stories/grade-batch-14/Grades_Whole.csv` 2–4). Methodius: rigor A, craft D, overall D. Anatolian: B. Antiochene: "A,0.0,A,0.0,A,great as is". The blind judge on Antioch against the Wittenberg narration: "Better overall: Y, clearly" (`blind/R2.md` 1; `blind/Key.md` 3 maps P2's Y to Antioch).
- **Mark's words.**
  - "kit 1 and 2 did better, i want to know why" (DL 6986).
  - "we had some good writing quality on kit 1 and 2, but wrong focus, being more dark and dramatic" (DL 6950).
  - On the second Kit 3 draft: "I don't think we should just add fix on fix, the original kit did better" (DL 6840).
- **Which process made which brief.** The census records no process field. The keys of an entry include `reviewStatus` but no kit name (checked on `post-apostolic-house-church`). The Who profiles of 2026-11-12 to 11-15 (DL 2342–3707) came before the Brief Kit existed (DL 4211). I cannot tell which process made those.

### D. Where Kit 1 also failed

- **Darkness.** "it get really dark with all the contriveries and persecution ... are we missing a positive side" and "there are times where i feel like we are gossiping when we rely on a single opposing voice" (DL 6795).
- **The live House Church: wrong heart.** The Kit 3 gap check reviewed it and found "Verdict: wrong heart. Opens on cost in a hostile voice ... **Holds.** The opening (110 words) is Pliny's informer, his doubt over punishment and two tortured women" (`CFT/Briefs/post-apostolic-house-church/earlier-research/Kit3_Packet.md` 15).
- **The live House Church: a list, not a story.** "the published Scattered Households has the same run-of-documents fault as the Kit 3 drafts" (DL 6950).
- **The live House Church: its grade swung.** "graded B at release and F in today's blind comparison. Rigor was A both times" (DL 6919).
- **Rigor slips in released text.** The House Church said letters "greet one another household by household". The record notes "only Ignatius greets a church's households, and only Smyrna's" (DL 6313). A second fix was also needed: "Two Corinth phrases ... needed correcting" (DL 6527). Suetonius named "a later writer for his argument" and was recalled (DL 6704–6706).
- **A low grade.** Justin Martyr: "The final grade is D (rigor C, craft F)" (DL 6601).
- **No ready models among its best work.** "An Opus scan of 28 top-graded pieces found none ready to be a model" (DL 6950).
- **Cost.** About "937 on the sessions' own `total_cost_usd` measure" for the 26–28 November runs (DL 6447).

---

## Kit 2: the Stage Two Kit (`CFT/Stage-Two-Kit/Kit.md`)

### A. Mechanics

- **Scope.** It runs only after the writing is done: "Stage two begins once a brief has passed its brief review and its one revision. The Brief Kit ... stays as it is" (line 3). It covers the card, the timeline, dates, recording and grading (sections 1–5). The timeline "is made after the brief, so it never shapes the brief" (line 18).
- **Grading.** Done by the Brief Kit's readers: "two bare-statement readers, one modern-opinion reader, a third read ... and one first-time listener". Then: "Rigor and craft are graded apart, and the overall grade is the lower of the two" (line 39).
- **Not a gate.** "The grade and the blind comparison ... are never a gate and never reopen a story" (line 38).
- **Writer's inputs, models, tone.** Not stated in this kit. It defers to the Brief Kit (line 3).

### B. Outcomes

- Approved by Mark with the words "3. yes" (DL 6180).
- Batch 11 recording, sample first: "A: The sample is good, so record the other seven" (DL 6188).
- **Not found:** any brief that Kit 2 alone produced. By its own scope it made no brief text.

### D. Where Kit 2 also failed

- Mark: "thats not a helpful grading then", about grading finding by finding (DL 6497).
- Its weighted scale swung the House Church grade: "a single 'unfilled test line' finding weighed 6 and capped the grade" (DL 6919).

---

## Kit 3 (`CFT/Kit-3/`), cancelled 2026-12-01

### A. Mechanics

- **What the writer writes from.** "the outline, `Packet.md`, Mark's Stop 1 choices and the sample brief. Nothing else" (`roles/writer.md` 3).
- **The named sample did not exist.** "the card's 'current tier sample in `Brief-Kit/kinds/`' does not exist there ... The writer used `Brief-Kit/reference/ephrem-the-syrian`" (`AUD/2026-12-01_kit3-try4-audit/Try4_Audit.md` 131).
- **The gap check is not new research.** "This is not a new research round" (`roles/gap-check.md` 3). It also reads "two or three modern works" (line 5).
- **Hands and roles.**
  - The steps are gap check, outline, Stop 1, write, scripts, panel and source reader, review, final check, and Stop 2 (`Kit.md` 43–51).
  - No role checks the outline. The `roles/` folder holds coordinator, final-check, gap-check, listener-panel, outline, reviewer, source-reader and writer (folder listing).
  - The writer revises its own draft: "You are also the reviser" (`roles/writer.md` 6).
- **Verification.**
  - The reviewer checks "every claim and quote against its cited lines in `cic/texts/`" (`roles/reviewer.md` 5).
  - A source reader does the same (`roles/source-reader.md` 5).
  - The coordinator runs the blind second readings (`roles/coordinator.md` 5).
  - In try 4 that script failed: "`tools/list_second_readings.py`. It will not run on this folder ... No blind second readings exist" (Try4_Audit 23).
- **Story form and tone.**
  - "The story's question (comes first)" (`Kit.md` 9).
  - Opening: "the moment leans positive" (`Kit.md` 12).
  - A new bar line, "28 Not darkened, not spun" (`Kit.md` 32).
  - A new told-once rule: "each event, scene and quote has one home on the tree" (`Kit.md` 19).
- **Grading.** By listeners: "The craft grade is the median of the five" (`Kit.md` 53).
- **Reporting.**
  - The coordinator builds Mark's stop pages (`roles/coordinator.md` 11–15).
  - Audit B2 found: "The coordinator (Sonnet) edited `Outline.md` itself" (Try4_Audit 107).
  - Audit B3–B5: several hands were "given inputs its card does not list" (Try4_Audit 7).
  - DL 6930 confirms: "Try 4's coordinator confirmed it gave the writer and outline hands inputs their cards do not list, and checked the draft against Mark's notes, not the bar."

### B. Outcomes

No Kit 3 brief was approved. The only Kit 3 file on `main` is `earlier-research/Kit3_Packet.md` and its sibling. The audit cites the try folders at `AUD/2026-11-30_kit3/`, but that folder is not found on `main`.

- **Try 1.** "it lost the plain modern English" (DL 6828).
- **Try 2.** "better but to simplistic it would not meet the 8th grade floor and doesn't show the names" (DL 6840).
- **Try 3.** "still failed at all levels, it reads as a list of documents not a story ... we have lost real ground" (DL 6882). The decision record adds: "the independent listener heard 'a run of documents' in all three grade runs and the reviewer overruled it each time" (DL 6882).
- **Try 4, draft.** "The rigor is mostly sound and the quotes are exact. But it breaks bar 13 ... it is still largely a run of sources" (Try4_Audit 5). It needed five factual fixes (A4–A9). Its length was "about 50% over" (A11, line 78). Its sentence mean was "about 21 to 23 words" (line 21).
- **Try 4, process.** "Not clean. The steps ran out of order" (Try4_Audit 7).
- **Mark's words.**
  - "everything is failing and not disciplined to the kit, CLAUDE.md or the rigor snd craft" (DL 6930).
  - "we need to can the whole kit 3 and start over" (DL 6939).
  - Kit 3 "seemed to go in the right direction, but the writing quality went bad" (DL 6950).
- **Cost.** "Try 4 stopped at about 357,000 tokens and $29.59; try 3 at $51.17" (`CFT/PM-Status.md` 29).
- **Changes during the run.** "Kit 3 changed about eight times on 2026-11-30 and no brief has finished under any one version" (DL 6930).

---

## The Brief Engine (`CFT/Brief-Engine/`)

### A. Mechanics

- **What the author writes from.** "Write the brief from the plan and the research file only" (`steps/write.md` 244). The research file is "the author's only material" (`steps/research.md` 197).
- **The research file holds paraphrase, not verbatim text.** "One row for each thing the sources say, in plain paraphrase" (`steps/research.md` 201). The run's file has a column headed "What the source says, in plain paraphrase" (`Briefs/post-apostolic-house-church/Research.md` 40). It was built from older research: "The existing research is sorted by home" (`PM-Status.md` 16).
- **The plan.** A one-page plan of "about 400 words" (`steps/plan.md` 192).
- **Hands and roles.**
  - Research is one Opus hand. The plan, the writing and the mend are one author: "the same author" (`steps/coordinator.md` 110–115). The rule: "1, one author checked by others" (DL 6958).
  - No step checks the research file against the sources before the plan is written (searched `steps/`).
- **Verification.**
  - One fresh source checker. It renders each quote "yourself, before you read the brief's rendering" (`steps/source-check.md` 215).
  - Quote scripts are missing: "the quote scripts ... are not yet brought into `Brief-Engine/checks/`, so until then the source checker verifies each quote by hand" (`CFT/Open-Gaps.md` 4324, item b).
  - `check_brief.py` checks sentence length, reading level and tells (`README.md` 21).
- **Models.**
  - The pages require a model: "`models/<kind>/` | The fixed model brief of a kind" (`README.md` 11). The plan reads "the kind's model" (`steps/plan.md` 178).
  - But there was none. "`models/` is empty until the Scattered Households model passes" (Open-Gaps 4324, item e). The folder listing has no `models/`.
  - The side-by-side runs only "Once the kind has a model" (`steps/coordinator.md` 113).
- **Story form and tone.**
  - "Life leads ... Tell first and fully what the sources hold on faith and life" (`Standard.md` 57–59).
  - "Choose four to six scenes, in time order" (`steps/plan.md` 183).
  - For a movement: "Follow one thing its people shared, and let each place show it" (`shapes/movement.md` 18).
- **Reading level.** Only upper limits are set: "Reading grade 10 and reading ease 60 ... are hard limits" (`Standard.md` 84). The open gap records that "the engine sets no lower bound" (Open-Gaps 4324, item g).
- **Reporting.** The coordinator "writes no text for a brief and judges none" (`steps/coordinator.md` 105). The lessons file records: "No step of the engine checks what the coordinating thread tells Mark" (`AUD/2026-12-03_brief-engine-first-run/Lessons_Learned.md` 40).

### B. Outcomes (one run, the Scattered Households, 2026-12-03)

- **The steps** (Lessons_Learned 20–24):
  - The plan had "Six scenes, each a different place, time and witness", approved by Mark.
  - First source check: "45 of 47 sentences held; five of five listeners answered 'list'".
  - After the mend: "39 of 42 sentences held; five of five listeners answered 'list'".
- **Rigor.**
  - "The author changed its sources in both drafts" (line 28).
  - "The first source check held a sentence that left out part of its passage" (line 29).
  - "The coordinating thread invented source details in its reports to Mark" (line 31). For example, "There is no one else to ask" set against what the source holds: "Nothing" (line 36).
- **Craft.**
  - "Not fully cured: the scene order stands as time order, one witness per place" (line 45, quoting `reports/Mend.md` 7).
  - "The plan Mark approved already had this form. The plan stop did not show it" (line 47).
- **Accessibility.**
  - "The check script passed both drafts (grade 6.13 and 6.81 ...) while listeners lost the thread" (line 51).
  - Words were left unexplained: "'clubs', 'servers', 'the mines', 'Asia'" (line 52).
- **Mark's words.** "its about rigor, you did not hold rigor and that is a fatal fail" and "the failure what all three rigor, craft and accessability" (DL 6982–6985).

---

## C. Differences in mechanics between Kits 1–2 and Kit 3 / the Engine

1. **The outline was checked against the sources before writing.** Kit 1 does this as "Review 1: the outline check ... Every line tested against the source texts" (`Brief-Kit/Kit.md` 72). Kit 3 has no checker role (`Kit-3/roles/` listing). The Engine has no check of the research file before planning (`Brief-Engine/steps/coordinator.md` 109–115).
2. **The writer was kept apart from the reviser.** In Kit 1 a fresh hand does each step (`Kit.md` 67), and "the one revision (`roles/reviser.md`, by an Opus hand)" comes after (`Kit.md` 74). In Kit 3, "You are also the reviser" (`Kit-3/roles/writer.md` 6). In the Engine the mend is done by "the same author" (`steps/coordinator.md` 115).
3. **What the writing material holds.** Kit 1's sheet has "the text verbatim" (`roles/researcher.md` 12), and its outline gives quotes "in full" (`Kit.md` 41). The Engine's research gives rows "in plain paraphrase" (`steps/research.md` 201).
4. **A model existed or did not.** Kit 1 person briefs had fixed tier samples (DL 6581). The Kit 3 sample path pointed to nothing (Try4_Audit 131). The Engine's `models/` was empty (Open-Gaps 4324 e). Against this: Kit 1 traditions also had "None of its kind yet" (`kinds/tradition.md` 36).
5. **How many independent source reads, and with what tools.**
  - Kit 1 has three source-reading reviews plus reader scans (`Kit.md` 72–76). Batch 11 added several trust reads (folder listing).
  - Kit 1 has blind quote renderings by script (`Kit.md` 76). In Kit 3 that script did not run in try 4 (Try4_Audit 23). In the Engine it was not brought in, so quotes were checked "by hand" (Open-Gaps 4324 b).
6. **A grade floor.** Kit 1 aims at "grade 8 to 9" (`Kit.md` 37) and tells the writer what to do "If the grade is under 8" (`roles/writer.md` 11). The Engine "sets no lower bound" (Open-Gaps 4324 g). Its draft scored 6.13 and 6.81 (Lessons 51).
7. **The coordinating thread's distance from the content.** Kit 1's thread "never reads a source, an excerpt, a draft or a review file" (`Kit.md` 67). Kit 3's coordinator "edited `Outline.md` itself" (Try4_Audit 107). The Engine's thread reported source details it invented (Lessons 31–40).
8. **Story focus.** Kit 1 defines the story's question as "the risk, quarrel or choice" (`Kit.md` 22). Kit 3 and the Engine lean positive: "the moment leans positive" (`Kit-3/Kit.md` 12) and "Life leads" (`Brief-Engine/Standard.md` 57).
9. **Stability.** Kit 3 "changed about eight times on 2026-11-30" (DL 6930). The Engine's first run used pages written the same day (DL 6948–6984).

---

## Inferences (not established)

1. Kit 1's outline check, and its separate reviser, may have caught source drift before and after writing. The Engine and Kit 3 lacked both, and their drafts changed their sources. This leans on C1, C2, Lessons 28 and Try4_Audit A4–A9. Not tested.
2. Writing from paraphrase rows rather than verbatim lines may have made it easier to stretch a source. This leans on C3 and Lessons 28 (the drafts "changed its sources"). No file says this caused it.
3. The "list" fault may be tied to the material more than to the process. The Kit 1 House Church shows it too (DL 6950), and every tradition attempt lacked a tradition model (C4). This leans on DL 6950, `kinds/tradition.md` 36 and Lessons 44.
4. Kit 1's apparent advantage on rigor may partly reflect much greater spend per story: about twenty hands (DL 6447) against about eight in the Engine. This leans on DL 6447 and Lessons 17–24.
