# Audit: Scattered Households, Kit 3, try 4

Branch `origin/claude/kit3-scattered-households-5` at 123c1f50, checked out read-only at `scratchpad/try4`. Audit folder `Build/Ministry/Operations/Audits/2026-11-30_kit3/scattered-households/`. Standard read on main: `Kit-3/Kit.md`, `Kit-3/roles/*.md` (identical on the branch), `Brief-Kit/Kit.md` Parts 1 to 3, `Brief-Kit/kinds/tradition.md`, CLAUDE.md. No repo file changed.

**Verdict A (draft):** Not ready for review as it stands. The rigor is mostly sound and the quotes are exact. But it breaks bar 13 (a jump back after the essence), it is still largely a run of sources (Kit 3 bar 14), and five factual slips need small fixes.

**Verdict B (process):** Not clean. The steps ran out of order: the outline hand found its own gap lines before any gap check, and the gap rows were added after the outline, while Stop 1 was already open. The coordinator rewrote the outline's question and appended Mark's opening without sending the outline back to an Opus hand, which is the root of draft findings A1 and A3. Every hand except the source reader was given inputs its card does not list.

## What is strong (checked, not assumed)

- **Quotes.** All three are verbatim against the print, and each rendering matches the outline's word for word. The bread prayer is at anf07 12966–12970: "Even as this broken *bread* was scattered over the hills … into Thy kingdom". Justin is at anf01 16496–16497, with the Greek at grc 1756–1757: καὶ οἱ ἔχοντες τοῖς λειπομένοις πᾶσιν ἐπικουροῦμεν, καὶ σύνεσμεν ἀλλήλοις ἀεί, so "Those of us who have means help all who are in want … we always keep together" is faithful. Dionysius is at npnf201 25114–25116, and "kept" for "passed" is fair. No rendering would mislead a listener.
- **Crediting.** The Didache is credited as of unknown author, date and place. Rome's letter is said plainly to be the only side ("Corinth's side does not survive"). Pliny is named as hostile and relying on people who had left. Hermas's material stays in his visions. Eusebius is named only for copying. Envy and "one or two people" are credited to the letter, never told in the narrator's voice. All three charges are left out, as Mark settled. Leadership is given in each source's own terms (the one who presides and deacons; bishops and deacons; bishop, elders and deacons; Polycarp with his elders; presiding elders and hospitable bishops), and the brief never settles how the offices related.
- **How they lived.** The record is carried richly: baptism with fasting and prayer, the Sunday, the share for the absent, the collection, people selling themselves to feed others, the elders' visits, widows sought "by name", hospitable bishops, and gifts to the mines. Bar 10/23 as Kit 3 changes it is met.
- **Claims checked against the lines.** Every one of the following holds: the Corinth removal (anf01 1942–1943); ch. 42 and 44 (1849–1859, 1914–1936); the plea (2228–2237); the members sold into slavery (2260–2265); the messengers (2394–2399); Pliny (mirbt 2789–2796); Magnesians 6 (5850–5857); Ignatius to Polycarp (8680–8700); the request about Antioch (8852–8864); Polycarp ch. 6 and 13 (3400–3406, 3612–3619); Justin 61, 65 and 67 (16230–16242, 16404–16416, 16490–16500).
- **Voice.** No stock words, no dashes for drama, no "not X but Y", no question asked only to answer it. Names come with roles throughout. The ending closes on Dionysius's own words, and the tie between that Corinth and the quarrel church is made explicit.
- **Self_Check is honest.** It flags the old center, the gap clause, the quarrel-letter tie and "made sure".

## Mechanical checks run by the auditor

- **Readability** (`engine/m7/readability.py`). With names: grade 9.53, reading ease 68.25. With proper names stripped: grade 8.63, reading ease 72.29. Both are inside the limits. The Self_Check's "9.6 / 70.1, names left out" does not reproduce; it is close to the with-names figure.
- **Length.** 1,048 words, 45 sentences. The mean is about 21 to 23 words, over CLAUDE.md's 12 to 20. Eight real sentences run 30 to 34 words. Self_Check reports four.
- **`tools/check_tree_overlap.py`.** One flag, "Knowing" against the tree's "Unknowing", a false match. It finds no reused quote.
- **`tools/list_second_readings.py`.** It will not run on this folder: it needs `<slug>.brief.txt` and a card file. No blind second readings exist; step 6 was stopped. I verified the quotes by hand instead.

## Findings, Part A (the draft)

**A1. Blocking.** Bar 13 (Once, in order; a jump back after the essence), with Choices tie T3 (the time-order exception withdrawn) and README pass mark item 3 ("time order broken").
- The essence is now paragraph 1. Paragraph 3 is "About the middle of the second century … Justin". Paragraph 4 then opens "Near the end of the first century …", a jump back of about half a century.
- Tie T4 allowed this only for an opening placed before the essence (Opening 1). Mark's own opening moved the essence first, so T4's premise no longer holds.
- Smallest change: this cannot be settled by wording alone, because Mark's opening asks for Justin's service up front. It goes to Mark. Either he gives a named exception, or paragraph 3 moves to after paragraph 6, with "About the middle of the second century" kept as its time clause.

**A2. Blocking (auditor's judgment; under Kit 3 a listener's finding decides).** Kit-3/Kit.md, "The story's question" and bar 14 as changed ("a run of sources, each reported for what it says, with no question followed through time").
- Every body paragraph is built on one document: "One short church manual … gives"; "Justin … told the emperor"; "the letter the church of Rome wrote"; "Pliny wrote to the emperor"; "On the road he wrote"; "Hermas wrote down"; "Dionysius … sent a letter". "Wrote" appears 10 times, which is the "one repeated sentence shape" the README pass mark names.
- Paragraph 5 (Pliny) and paragraph 7 (Hermas) make no move on either half of the question. "Who would lead" is never answered or explicitly left open at the end.
- Change: a recast, as Decision-Log 2026-11-30 item 4 provides. Open paragraphs 5 to 7 on what the churches did or faced, tie each to who leads or what kept them one through action from the record, and drop the writer-as-subject frame. This is not a wording fix.

**A3. Should fix.** Choices row "Key pieces (the story's question)" (try 4): "When the apostles and the old center were gone … the 70 to 100 gap is told plainly".
- The brief never mentions the old center. The gap is carried only by "Near the end of the first century, after years that left few of the churches' own words, the church at Corinth …". The clause is unanchored, because the listener has never been given 70. It also follows a mid-second-century paragraph.
- No packet row holds either point (Self_Check items 2 and 3).
- Smallest change pending a packet row: strike "after years that left few of the churches' own words," and send "the old center" to Mark and the gap check.

**A4. Should fix.** Bar 1 / bar 22.
- The draft says: "In one, he was told to send copies of his book abroad."
- anf02 1010–1012 says: "you will send the one to Clemens and the other to Grapte. And Clemens will send his to foreign countries."
- Change: "In one, he was told that copies of his book would be sent abroad."

**A5. Should fix.** Bar 4 / bar 1 (date not held).
- The draft says: "a Christian named Hermas wrote down, in the second century, visions …".
- No packet row dates Hermas, and the outline itself says "(no year held)". The same vision names Clemens.
- Change: delete ", in the second century,".

**A6. Should fix.** Bar 9 (Outline, Do not say: "Never stretched to Rome, Corinth … or 'the early church'").
- The draft says: "One short church manual, the Didache, or the Teaching, gives a prayer for that table".
- "That table" points back to the table every church shared for a hundred years (paragraph 1), which stretches the one manual over all of them.
- Change: "gives a prayer for the shared meal".

**A7. Should fix.** Bar 1.
- The draft says: "who prayed for them and for all others in every place, and greeted them with a kiss."
- anf01 16416 says: "we salute one another with a kiss."
- Change: "… and greeted one another with a kiss."

**A8. Should fix.** Bar 1 (a "because" on the wrong line).
- The draft says: "He also sent on the letters of Ignatius, because they spoke of faith and patience."
- Polycarp sent them "as you requested" (anf01 3615–3616). Faith and patience are why the Philippians would profit by them.
- Change: "He also sent on the letters of Ignatius, as Philippi had asked, saying they spoke of faith and patience."

**A9. Should fix.** Bar 2 / Kit 3 bar 28 (one side's view carried forward, the subject's own included).
- The draft says: "and not to look down on slaves."
- The same sentence at anf01 8694–8699 goes on: "yet neither let them be puffed up … Let them not long to be set free [from slavery] at the public expense." Cutting it there makes Ignatius gentler than the record.
- Change: delete "and not to look down on slaves", or add ", though he told slaves not to seek their freedom at the church's cost".

**A10. Should fix.** CLAUDE.md, Accessible and rigorous (one idea per paragraph, 1 to 4 sentences; average 12 to 20 words; nothing past about 25).
- Paragraph 3 has 7 sentences (174 words). Paragraph 4 has 9 (193 words). Paragraph 6 has 8 (185 words).
- The eight sentences of 30 to 34 words include the newcomer chain, the Corinth opener, the noble-minded plea, Ignatius taken, "Each should act as one", the charge to Polycarp, the charge to the elders, and "He thanked the Romans".
- Brief Kit bar 16 treats 30 words as a target, but CLAUDE.md's bar is tighter.
- Change: split paragraph 3 after "greeted them with a kiss."; paragraph 4 after "could not justly be put out."; paragraph 6 before "Afterwards Polycarp".

**A11. Note.** Length. At 1,048 words the draft is about 50% over the outline's ~700. This is allowed ("it is a target"), but the README pass mark records that listeners heard the shorter text as stronger. Mark's call.

**A12. Note.** Bar 1.
- The draft says: "He thanked the Romans for a custom …".
- Eusebius at npnf201 25094 has "commends the practice".
- Change: "He praised the Romans for a custom …".

**A13. Note.** Bar 8.
- The draft says: "bound, as he put it, for the name of Christ".
- "Of Christ" is the translator's bracket (anf01 4793).
- Change: "bound, as he put it, for the name".

**A14. Note.** Formation confidence.
- The draft says: "strife over the office of bishop".
- The translator's note at anf01 1916–1918 gives "on account of the oversight" as an equal reading. Given Mark's "not settled" ruling on leadership, "over the office of oversight" is safer. Self_Check item 7 flags this.

**A15. Note.** README pass mark item 3, the summary paragraph. Paragraph 1 names no person; it carries only a source's word ("sojourning"). This technically meets the "Stop 1 decided" wording ("a person or a source's words"). Whether it avoids the panel's "smooth summary paragraph with no person in it" is for the listeners.

**Clean in Part A:** quote wording; charges left out; Pliny's and Rome's crediting; Names (bar 18 as Kit 3 changes it); Explain it (Kit 3), with the Thanksgiving, clubs, ministrae, elders and memoirs all glossed; tells (bar 17); ending (bar 19); reading limits (bar 21).

## Findings, Part B (the process)

**B1. Should fix.** Kit-3/Kit.md, The steps, order 2 → 3 → 4.
- The outline hand was told to read cic/texts and verify quotes, and it found "GAP" lines itself. The outline card says "From `Packet.md`".
- The gap-check hand added G1, G3 to G6 and G8 "after the outline".
- The README shows Stop 1 question 1 published while those rows were "being added".
- Decision-Log item 5 authorized reusing the try-3 packet, not reversing the order of the steps.

**B2. Blocking (process; root cause of A1 and A3).** Kit-3/Kit.md, The steps ("Opus researches"), and `roles/coordinator.md` (no outline-editing duty).
- The coordinator (Sonnet) edited `Outline.md` itself. Commit 74782269 replaced the question with the reworded one and added "the 70 to 100 gap … says so plainly". Commit 878023de appended "Stop 1 decided" with its own reading of Mark's opening, adding Justin's newcomer and Sunday, which Mark's words ("context and challenge … then the bread scattering") do not name. That reading is consistent with his earlier "integrate the service description", but it was not confirmed with him.
- The outline's heart, opens/turns/resolves, essence, beats and Length still plan Opening 1, with Justin and the Didache before the essence. No beat or row carries "the old center".
- The writer was told "Stop 1 decided" governs an outline that contradicts it. The outline should have gone back to an Opus outline hand, and the old center back to the gap check, before writing.
- Also: commit eca90911 changed `Outline.md` (the G5 lines, "corrected by the gap-check hand"), although that hand was told "Edit only Packet.md".

**B3. Should fix.** Outline hand: inputs and instructions not on `roles/outline.md` (the card gives Part 2 and the bar, the kind kit, Kit-3/Kit.md, Choices.md and Packet.md).
- Files: CLAUDE.md; the Decision-Log entry; Spine_Options.md; Neighbour_Briefs.md (the told-elsewhere map is the gap check's job); Card.json (Kit 3: "Cards are not touched", bar 27 off); Old_Outline.md; on relaunch, README "Pass mark" and panel_compare/Comparison.md.
- Instructions: "check them with grep/Read" in cic/texts (the card says from Packet.md only); a list of style directives drawn from listener comments ("Time order forward", "Few names", "No summary paragraph", "Vary how beats open", "do not stretch … the Didache").
- On the card or Mark's own rulings, so not faults: Mark's chat words and try-3 rows, quoted; the recommended opening (Decision-Log, Mark's ruling).

**B4. Should fix.** Gap-check hand: missing what the card and Kit.md require.
- Kit-3/Kit.md, The steps: "Each Opus hand reads the Brief Kit's Part 1 and bar, the kind kit …". The prompt gave only gap-check.md, Kit.md, Packet.md and the outline's "Packet gaps".
- The scope was cut to six rows the outline dictated. The card's modern works, told-elsewhere map, charge count and four-way sort were not re-run against the new question, so "the old center" never reached a gap check.

**B5. Should fix.** Writer, first launch (stopped; its output is not the brief). Not on `roles/writer.md`:
- README "Pass mark".
- A list of listener-panel faults.
- The coordinator's restatement of the opening and style rules.
- Two messages sent mid-task (4a, the story test; 4b, beliefs, life and challenges). Brief Kit, The story header: "No hand is sent anything after its prompt: content the outline lacks goes back to the researcher."

**B6. Note.** Writer, cold restart (wrote brief.txt). Close to the card. Not on it:
- Mark's two chat notes. These are quoted rulings and acceptable as story-header content, but they are not "Stop 1 choices".
- Extra Self_Check sections: a per-paragraph question map, and where belief, life and challenge are carried.
- Leave to grep cic/texts. The card says "Nothing else"; quote checking is step 6's script.
- Card defect: the card's "current tier sample in `Brief-Kit/kinds/`" does not exist there (kinds/ holds no sample, and tradition.md names none). The writer used `Brief-Kit/reference/ephrem-the-syrian`.

**B7. Note.** Listener prompts.
- Section 6 (the benchmark Mark ordered): the letter scale was invented in the prompt ("A = I would play it as is …"), where the card says "by the Brief Kit's grade letters". The academic was told "Do not grade source accuracy", where the card asks the academic for a rigor grade.
- Section 7 (try 4, stopped): listeners were also given Kit-3 "Changes to the bar" and "What a brief leads with", plus an added part (1) steer. The card says Part 1 and the bar only. The README admits the scale is provisional, so the pass mark cannot be applied until Mark settles it.

**B8. Note.** Source reader (stopped). Matches the card, plus a steer to bar lines 2, 6, 13, 18 and 28. This is harmless but not on the card.

**B9. Choices.md and README opening decisions against the outline and brief.**
- Honored: question A, reworded, in its "who leads / what kept them one" half; all 15 mandatory In items present; optional I9, I13, I14 and I17 dropped through Cut first (allowed; T5 says "unless length needs them"); all three charges out; leadership in the sources' terms, unsettled; T1 (Pliny and Justin apart); T6 (care lines here); Mark's own opening (context, then the bread prayer with its rule, then Justin, credited apart); baptism as "a transition into" ("led them in to the gathered believers").
- Not honored: the "old center" and the gap told plainly (A3); T3's withdrawn exception, since the brief still jumps back (A1); README pass mark item 3 on time order and the repeated sentence shape (A1, A2).

**B10. Steps not done.** Step 6 (scripts, second readings, panel, source reader) was stopped for this audit. No grade exists, and the pass mark is untested. This is a halt, not a skip. The planted-fault check for review comes later and does not apply yet.

**Clean in Part B:** Stop 1 asked its three questions one at a time and in order (Choices rows); each pick is recorded with Mark's words; the reuse of the try-3 packet was authorized (Decision-Log item 5); and the role files on the branch match main.
