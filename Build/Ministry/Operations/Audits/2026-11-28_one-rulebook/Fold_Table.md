# One rulebook: the fold table, 2026-11-28

Mark approved on 2026-11-28 ("follow your recommendations"): the Church Family Tree story process has one rulebook. Every check judges against the same written bar, a rule not in the bar is not a finding, and the grade and the blind comparison become trend measures, not gates. This is step 1, the fold. The drafted edits are uncommitted on `claude/zen-fermi-90u0qv`.

The kit's bar is `Brief-Kit/Kit.md`, Part 3, "The bar", as it stood on `origin/main` before this draft: the test, never inventing, the record's force kept, the listener held to the end, no tell Part 1 names, every craft line the brief review names, and anything else only where a listener would believe something false or lose the thread. Status is judged against that bar and the Part 1 lines it points to. The "Draft bar" column gives the number each rule takes in the drafted numbered bar.

**Checks:** R1 outline check (`roles/checker.md`); R2 brief review (`roles/reviewer.md`); R3 final check (`roles/final-check.md`); GB the two bare-statement readers; GM the modern-opinion reader; GT the third read; GL the grade's listener; GS the scoring (`grade.py` of 11-25, `grade_whole.py` of 11-28, and the rulings they encode); BC the blind comparison (Suetonius `Blind_Packet.md`, Tertullian `p01/prompt.txt`).

**Files:** Kit = `Brief-Kit/Kit.md`; S2 = `Stage-Two-Kit/Kit.md`; RP, MRP, TRP = the 11-23 `Reader_Prompt.md`, `Modern_Reader_Prompt.md`, `Third_Read_Prompt.md` (copied unchanged into 11-28 `scans/`); LP = `Listener_Prompt.md` (11-25 person-council, copied into 11-28; the tradition copy differs only in its test lines); DL = `Decision-Log.md`.

**Proposal:** FOLD (into the bar as worded), FOLD+ (with a change, named), DROP (not a finding), TREND (kept only as trend scoring, never a finding or a gate).

## Rigor

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 1 | No added detail, age, motive, cause, date or connection; nothing that cannot be found | Kit Part 1 Rigor; Part 3 bar; reviewer NOT HELD | R1 R2 R3 BC | SAME | 1 | FOLD. The bar's "never inventing"; CLAUDE.md "never invent". |
| 2 | Every "so" or "because" stands on an old line | Kit Part 1 Rigor; RP table ("source", "Says who?") | R2 GB GT | SAME | 1 | FOLD. Already Part 1's rule; the reader now cites bar 1. |
| 3 | Add no feeling or detail for effect | Kit Part 1 Rigor | R2 | SAME | 1 | FOLD. "Feeling" added to bar 1's list so the line lives once. |
| 4 | No softening or change a listener would take differently | Kit bar; reviewer NOT HELD | R1 R2 R3 | SAME | 2 | FOLD. |
| 5 | The record's force or conflict never cut or softened | Kit Part 1 (four faults; witness); bar ("force kept") | R2 BC | SAME | 2 | FOLD. |
| 6 | No modern work or writer named in the story | Kit Part 1 Rigor; MRP 1 | R2 GM GT | SAME | 3 | FOLD. |
| 7 | A claim only a modern work makes, or rated DMR or Inferential-Thin, stays out of story and card | Kit Part 1 Rigor; checker 1; reviewer | R1 R2 R3 | SAME | 3 | FOLD. |
| 8 | A guess told as the record | MRP 2; DL 2026-11-25 "guess as F"; grade_whole "medium" | GM GT GS | SAME (rule); STRICTER (grade F) | 3 | FOLD the rule; the F and the weight are TREND scoring only. |
| 9 | The date rule (fixed or Widely Accepted plain; worked out as "about" with the old reckoning; an editor's guess roughly or out) | Kit Part 1 Rigor | R2 R3 | SAME | 4 | FOLD. |
| 10 | A date hedged only on modern reckoning is one ordinary modern finding | DL 2026-11-26 "A hedged date counts as one modern finding"; `Hedged_Dates.json`; grade_whole "small" | GM GS | LOOSER (under the date rule it blocks) | 4 | FOLD+: the reader flags it as bar 4; its "one modern finding" weight stays TREND. |
| 11 | The card's shown `dates` and `datesNote` follow the date rule | Kit Part 1 Rigor; S2 section 3 | R3 | SAME | 4, 27 | FOLD. |
| 12 | An era may draw on the broad scholarship | Kit Part 1 Rigor; `kinds/era.md` Sources | R1 | SAME | 3 | FOLD as the bar 3 exception. |
| 13 | What came of a subject may rest on a reliable later witness who quotes, keeps or answers it | Kit Part 1 Rigor; reviewer HELD | R2 | SAME | 1, 5 | FOLD+: rewritten by Mark's line (row 14), per "a ruling rewrites the line it touches". |
| 14 | A later writer may be named for what he did with the text (copying, quoting or answering it), never for his argument about what happened | Mark, 2026-11-28 (not yet in the kit) | none yet | ABSENT | 5 | FOLD into Part 1 Rigor and bar 5. Mark's ruling. |
| 15 | Old witnesses, "a medieval chronicler", "are the record ... You never flag them" | MRP; TRP | GM GT | LOOSER | 5 | FOLD+: a later writer named for his argument about what happened is now flagged (bar 5), per row 14. |
| 16 | "Later writers" named in the text tallied with modern editors and scholars | 11-25 person-council README, Rigor result | GS | CONFLICTS (Kit Part 1 Rigor: "a reliable later witness who shows it") | 5 | Edge 6, settled by Mark's line; the residual boundary stays open. |
| 17 | Where the old sources differ, say so and credit each | Kit Part 1 witness | R2 BC | SAME | 6 | FOLD. |
| 18 | A wonder, praise or blame stays in its witness's voice | Kit Part 1 witness; four faults | R2 | SAME | 6 | FOLD. |
| 19 | An enemy's charge in the narrator's voice only where another held old source makes it | Kit Part 1 witness; reviewer | R2 | SAME | 6 | FOLD. |
| 20 | A date or detail moved onto the wrong event | Kit Part 1 four faults | R2 R3 | SAME | 7 | FOLD; it caught Josephus's year slip (DL, "Grading on the whole text", 2026-11-28). |
| 21 | Name a witness only where the listener would otherwise be misled (no excess tags) | Kit Part 1 witness | BC (Ephrem: "too many witness tags") | ABSENT from the bar | none | DROP as a finding; Part 1 keeps it for writers. A heavy tag load that loses the listener is already bar 20. |
| 22 | Only the outline's quotes, word for word | Kit Part 1 Rigor; reviewer; final-check | R2 R3 | SAME | 8 | FOLD. |
| 23 | A quote's rendering: SAME, MINOR or MEANING; MEANING is corrected | final-check 2 | R3 | SAME | 8 | FOLD. CLAUDE.md: every quote re-verified. |
| 24 | Printed wording verbatim at its file and lines | final-check 2; card role | R3 | SAME | 8 | FOLD. |
| 25 | A quote only where its words do what the narrator's cannot | Kit Part 1 Rigor | BC (Suetonius: "a long quote doing the narrator's job") | ABSENT from the bar | none | DROP as a finding: a "could be stronger" judgment, which the bar and CLAUDE.md's review cap rule out. |
| 26 | Honor the outline's Do not say list | Kit Part 1 Rigor; Part 2 | R2 | SAME | 9 | FOLD; the blind judge now gets the list (rows 96 to 97). |

## Craft

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 27 | The kind kit's test lines filled after one hearing | Kit Part 1 test; kind kits; reviewer verdict; LP 1 | R2 GL GS | SAME | 10 | FOLD. |
| 28 | A person's four test lines (who; what they did; what they taught, made or stood for; what it changed) | LP 1 only; `kinds/person.md` has no test line | GL | ABSENT from the kit | 10 | FOLD+: one "The test, for a person" line added to `kinds/person.md`, so the listener reads it from the kind kit like the others. |
| 29 | The right heart for its subject | reviewer 3; checker | R1 R2 | SAME | 10, 23 | FOLD. |
| 30 | The essence plainly within the first minute (150 words, 130 for a council) | Kit Part 1; reviewer | R2 | SAME | 11 | FOLD. |
| 31 | Open on one moment, image or line from the record, in about three sentences | Kit Part 1; reviewer craft 1 | R2 BC | SAME | 12 | FOLD. |
| 32 | The name never a held-back reveal | Kit Part 1 | R2 | SAME | 12 | FOLD. |
| 33 | The opening pulls the listener in | reviewer craft 1; LP "Pulls in"; grade_whole "medium" | R2 GL GS | SAME | 12 | FOLD. |
| 34 | Who, where or when missing after the first three sentences is a fault | LP 2; grade_whole "small" | GL GS | CONFLICTS (Kit Part 1: "Let time, place and tradition come in a clause at a time"; "bringing the name in where the moment allows") | 12 | Edge 5. |
| 35 | Told once, in order: never an event twice, never the ending and then back | Kit Part 1; reviewer craft 3 | R2 BC | SAME | 13 | FOLD. |
| 36 | The hook and the essence may reach ahead; the rest does not go back | Kit Part 2, Story beats | R1 | CONFLICTS (Kit Part 1: "never the same event twice") | 13 | Edge 1. |
| 37 | A line back to the opening is a fault | BC (Tertullian: "the line back to the opening"); reviewer craft 3 "no jump back after the essence" | R2 BC | CONFLICTS (Kit Part 1: "or the opening image again") | 13, 19 | Edge 9. |
| 38 | A story with people acting, not a summary of facts, offices or books | reviewer craft 4; LP "Form" | R2 GL GS | SAME | 14 | FOLD. |
| 39 | Never quotations linked by commentary, never a report about the record | Kit Part 1 Craft | BC (Suetonius: "a report about the record") | ABSENT from the bar | 14 | FOLD into bar 14: a Part 1 "never", and Mark's Suetonius fix pass already acted on it. |
| 40 | A summary is at most D on craft, F under the kind's floor; "short" is a large fault | 11-25 READMEs (DL 2026-11-25, ruling 3); grade.py; grade_whole | GS | STRICTER (kind kits: "unless the record is too thin to carry it") | none | TREND only. |
| 41 | Explain it: each thing named says what it was and why it mattered | Kit Part 1 Craft; reviewer craft 5; checker 1; LP 3; RP | R1 R2 GL GB GT BC | SAME | 15 | FOLD. |
| 42 | An act of conflict says why where the old sources give it; where they give only the act, no reason and no word on the missing one | Kit Part 1 Craft | R2 | SAME | 15 | FOLD. |
| 43 | Every arrest, exile or ruling with no why is a finding | RP table; LP 3; TRP | GB GL GT | CONFLICTS (Kit Part 1: "where they give only the act, tell it as they give it") | 15 | Edge 8. |
| 44 | A named thing the old sources do not explain (Chrestus) is a fault | BC (Suetonius: "Chrestus and Chrestians left unclear") | BC | CONFLICTS (Kit Part 1: "If ... the old sources do not, leave it out: do not fill the gap") | 15 | Edge 2. |
| 45 | "His ideas" never alone; ordinary acts need no gloss | Kit Part 1; LP 3; RP | R2 GL GB | SAME | 15 | FOLD. |
| 46 | Bare weights (Crucial, Supporting, Passing); one Supporting is C; the higher of two weights stands | RP; DL 2026-11-25 rulings 5; grade.py | GB GS | ABSENT (scoring) | none | TREND only. |
| 47 | Its own voice: a vivid line never flattened into generic phrasing | reviewer craft 6; CLAUDE.md "distinctive" | R2 | SAME | 16 | FOLD. |
| 48 | The tells Part 1 names (moral close, "not X but Y", dash, question to answer, stock word, machine-made line) | Kit Part 1; reviewer craft 7; LP 4 | R2 GL BC | SAME | 17 | FOLD. |
| 49 | No sentence that only says what is missing | Kit Part 1 Craft; LP 4; BC ("Suetonius does not say who Chrestus was") | R2 GL BC | CONFLICTS (`kinds/person.md` Outside witness: "Say plainly how short the passage is, and what the old sources leave open") | 17 | Edge 3. |
| 50 | The old sources' silence, said plainly, is not a modern finding | MRP | GM | SAME (outside the reader's scope) | 17 | FOLD+: the reader is told it is bar 17's business, not its own. |
| 51 | "An add-on statement" is a tell | LP 4 | GL | ABSENT | none | DROP: Part 1 names no such tell, and the bar holds only the tells Part 1 names. |
| 52 | Hold the listener with what happened, never with the narrator's drama | Kit Part 1; LP 4 | R2 GL | SAME | 17 | FOLD. |
| 53 | One witness: say so once, inside a sentence about the witness, never as a stock how-we-know sentence | Kit Part 1 witness | BC (Suetonius: "a how-we-know sentence") | ABSENT from the bar | 17 | FOLD into bar 17: a Part 1 "never" that a check already used. |
| 54 | Name a person only when they act or link | Kit Part 1 Craft; checker 6 (Names field) | R1 BC | ABSENT from the bar for the brief | 18 | FOLD into bar 18; Edge 4 for a ruler named only for a date. Mark kept a name that neither acts nor links once, for Bardaisan alone ("Keep Philip"). |
| 55 | Past about six names, ask whether each is needed | Kit Part 1 Craft | BC ("about twelve" names, both texts) | ABSENT | none | DROP as a finding: Part 1 makes it a question, not a limit; bar 18 blocks the name that neither acts nor links. |
| 56 | End on the subject; on a later writer only when that is the point | Kit Part 1; reviewer craft 8 | R2 | SAME | 19 | FOLD. |
| 57 | A sentence that loses the thread | bar; LP 5; grade_whole "medium" | R2 GL GS | SAME | 20 | FOLD. |
| 58 | The listener stays to the end | bar ("held to the end"); LP; grade_whole "large" | R2 GL GS | SAME | 20 | FOLD. |
| 59 | Where attention first drifts | LP "Drift"; grade_whole "note", weight 0 | GL GS | ABSENT | none | TREND only, as now (weight 0). |
| 60 | Keep the story's own question alive | Kit Part 1, narrated story | BC (Suetonius: "keeps a question alive") | ABSENT from the bar | none | DROP as a finding; its failure shows as bar 20, the listener leaving, which is the bar's own measure of it. |
| 61 | The connection made clear through what people did | Kit Part 1; test line 4 | R2 BC ("weak connection") | SAME | 10 | FOLD, as test line 4. |
| 62 | Sentences under about 30 words; no runs of short ones | Kit Part 1 Craft (targets, not cuts); `check_brief_craft.py` | R2 | SAME (a warning) | none | Stays a warning, as the bar's "How findings are given" says. |
| 63 | Clumsy or awkward sentences ("in runs", "He was a young man twenty years after...") | BC | BC | ABSENT | none | DROP: a preference of wording is not a finding; a sentence that loses the listener is bar 20. |
| 64 | Anything else blocks only where a listener would believe something false or lose the thread | bar; checker; reviewer; final-check | R1 R2 R3 | SAME | 20, 22 | FOLD. |

## Accessibility

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 65 | Reading level: grade 10 and ease 60, names out, are hard limits | Kit Part 1; S2 section 5; writer and reviser "must pass" | R2 (tool run) GS | SAME in Part 1; ABSENT from the bar (listed only as a warning) | 21 | FOLD the hard limits into bar 21; inside them a score stays a warning. |
| 66 | Aim for grade 8 to 9 | Kit Part 1 | R2 | SAME (a warning) | none | Stays a warning. |
| 67 | A listed church or period word glossed the first time | Kit Part 2, Words to explain | R1 R2 | ABSENT from the bar | 21 | FOLD: Part 2 already says Do not say bars it, so it blocks today by another route; one line holds it. |
| 68 | Plain modern words; a puzzling word worked into the sentence | Kit Part 1 Accessibility | BC ("runs", "cell" unglossed) | ABSENT from the bar | 15, 21 | FOLD+: blocks only as a listed word (21) or a named thing (15); otherwise a note. |
| 69 | "The Jewish people", not "the Jews", in our own English | Kit Part 1 Accessibility | none named | ABSENT from the bar | 21 | FOLD: a Part 1 rule no check enforces, and under one rulebook only a bar line is enforced. |
| 70 | A work given its own title, faithfully rendered | Kit Part 1 Accessibility | none named | ABSENT from the bar | 21 | FOLD, as row 69. |
| 71 | "Accessibility" judged by the blind judge's own lights | BC p01 prompt | BC | ABSENT | 21 | FOLD+: the judge cites bar 21 or gives nothing. |

## The outline

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 72 | The checker's own heart first; a heart differing in substance or missing a major contribution | checker | R1 | SAME | 23 | FOLD. |
| 73 | Beats tell the heart in the first minute, once, in order, the ending not early | checker; Kit Part 2 | R1 | SAME | 24 | FOLD. |
| 74 | Each beat's Explain it line, from its source | checker 1; Kit Part 2 | R1 | SAME | 24 | FOLD. |
| 75 | A story line resting only on a modern source, unless the kind kit's rule allows it | checker 1 | R1 | SAME | 3, 24 | FOLD. |
| 76 | Right confidence level and witness kind on each line | checker 1 | R1 | SAME | 1 to 7 | FOLD, through the rigor lines it protects. |
| 77 | Ranking of what came of it, what was defended, the shape, the spoken name | checker 3 | R1 | SAME (blocks only if it misleads) | 22 | FOLD+: stated as bar 22 only, so no checker reads it as a fourth gate. |
| 78 | Beats no more than the tier; each beat past the base says its loss | Kit Part 2; checker 3; `kinds/person.md` | R1 | SAME | 25 | FOLD. |
| 79 | Less its Cut first list, within its approved length; Cut first never drops a what or a why | Kit Part 2; checker 3 | R1 | SAME | 25 | FOLD. |
| 80 | Cite the sheet's row IDs; keep to the tier's outline size | Kit Part 2; checker 3 | R1 | ABSENT from the bar | none | Stays Part 2 form, not a finding: it changes nothing a listener hears; the cost guard is "Trials and guards". |
| 81 | The Connection says what passed to whom, on a passage that holds | checker 4 | R1 | SAME | 26 | FOLD. |
| 82 | Do not say covers each wonder, qualifier, number, motive or outcome easily got wrong | checker 5 | R1 | SAME | 26 | FOLD. |
| 83 | Names, Sibling and Who tells it filled; census spelling; a reused quote only if the slate lists it | checker 6; `check_tree_overlap.py` | R1 | SAME | 26 | FOLD. |
| 84 | A line about today has its source | Kit Part 2; checker 6 | R1 | SAME | 26 | FOLD. |
| 85 | The Library sweep is real; "not held" searched by name forms | checker 7 | R1 | SAME | 26 | FOLD. |
| 86 | Each quote verbatim; the checker's own rendering compared | checker 2 | R1 | SAME | 8 | FOLD. |

## The card

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 87 | Each edit or field justified by its evidence; each item sent to the card is on it | final-check card 1 | R3 | SAME | 27 | FOLD. |
| 88 | No modern opinion, date or identification on the card; a modern work only in `modernWorks`, its note on what it covers | final-check card 1; Kit Part 1 Accessibility; card role | R3 | SAME | 3, 27 | FOLD. |
| 89 | With a starting card, nothing else moved | final-check card 2 | R3 | SAME | 27 | FOLD. |
| 90 | A `briefReferences` item the brief no longer tells is removed | final-check card 3 | R3 | SAME | 27 | FOLD. |
| 91 | The census rules: keys, one `quotationOriginals` per span, sources, no audit named, American spelling | final-check card 4; card role | R3 | SAME | 27 | FOLD, pointing to `roles/card.md` where they live. |
| 92 | Claims not found, and anything clearly wrong left in | final-check card 5 | R3 | SAME | 1, 27 | FOLD. |
| 93 | A census entry's fields against their source; no `atlasId` in use | final-check card 6 | R3 | SAME | 27 | FOLD. |
| 94 | Timeline lines and headlines against their source | final-check card 7; S2 section 2 | R3 | SAME | 27 | FOLD. |

## Gates, grades and the blind comparison

| # | Rule | Lives in | Checks | Status | Draft bar | Proposal and reason |
|---|---|---|---|---|---|---|
| 95 | A text passes at grade C; a new or rebuilt text at B or with Mark's sign-off | S2 section 5; DL 2026-11-28 "New work passes at B" | GS | ABSENT from the bar (a second gate) | none | DROP as a gate (Mark, 2026-11-28); TREND. Live texts left as they stand: Edge 7. |
| 96 | The blind judge sees neither outline's Do not say nor Leave out list, so a planned gap counts as a fault | Suetonius `Blind_Packet.md`; p01 prompt | BC | STRICTER | 9, 15 | FOLD+: each text goes with its outline's two lists (`checks/blind-comparison.md`). |
| 97 | The blind pair may differ in subject (the fixed sample) | Kit step 6; Suetonius judge ("Y is on the wrong subject") | BC | SAME (the kit's design) | none | FOLD+: the prompt says so, so the judge does not weigh subject. |
| 98 | Story goes to Mark only at blind B− or better and not clearly worse; each fault fixed before release or sent to Mark | Kit step 6 | BC | ABSENT from the bar (a gate) | none | DROP as a gate; TREND. Mark may still rule on any finding by named change order. |
| 99 | The blind letter A to F "on your own judgment", as "a demanding editor" | p01 prompt | BC | ABSENT | none | FOLD+: the letter stays as a trend figure; every fault quoted with its bar number. |
| 100 | Overall grade is the lower of rigor and craft, never the average | S2 section 5; grade.py; grade_whole | GS | SAME (the bar's "two gates of equal force") | none | TREND scoring, kept. |
| 101 | Sizes (small 1, medium 3, large 6) per 700 words; letter bands; a large fault caps at D | grade_whole | GS | ABSENT (scoring) | none | TREND scoring, kept; each finding now carries its bar number. |
| 102 | Rigor A only after a full trust read; B means "no fault found by the scans"; a failed trust read is F | 11-25 READMEs; DL 2026-11-25 ruling 5 | GS | ABSENT (scoring) | none | TREND scoring only. |
| 103 | "Exactness that misses the heart weighs nothing; a large fault still fails" | S2 section 5 (DL 2026-11-28, whole text) | GS | ABSENT (scoring) | none | TREND: removed from S2 as gate wording; `grade_whole.py` keeps it in its weights. |
| 104 | Graded once, from the reads Part 3 names; no grading run after the card | Kit step 6 | GS | SAME | none | Kept in Part 3. |

## Counts

| Status | Rows |
|---|---|
| SAME | 68 |
| STRICTER | 2 |
| LOOSER | 2 |
| CONFLICTS | 7 |
| ABSENT | 25 |
| Total | 104 |

Each row counts once, by the first status it gives: row 8 as SAME (its F grade is scoring), row 65 as SAME (Part 1 already makes the limits hard). Of the 25 ABSENT, 8 are scoring or gate rules, kept only as trend measures or dropped as gates; 16 are rules a check used, or Part 1 set, that the bar did not name; and 1 is Mark's later-writer line.

## Edges for Mark

Each is one choice between two readings. The drafts marked each spot and decided none. Mark ruled on all nine on 2026-11-28 ("accept all nine recomindations"); each ruling and where it lives is in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, 2026-11-28, "One rulebook".

1. **The opening that reaches ahead (the Nero line).** Part 2 lets the hook and essence reach ahead; Part 1 says never the same event twice. (a) An event used as the opening may be told again at its place in order, adding what is new. (b) Once the opening tells an event, it is not told again; its place in order carries only what the opening did not.
2. **Explain it, or don't fill the gap (Chrestus).** A quote names a thing the old sources never explain. (a) It stands as the source gives it, with no gloss and no remark, and is not a fault. (b) It is a bar 15 fault unless the story leaves it out, even if the quote must go.
3. **Saying what the record leaves open.** The Outside witness shape says to "say plainly ... what the old sources leave open"; Part 1 bars "a sentence that only says what is missing". (a) For an outside witness, one plain sentence on what the passage does not say is allowed. (b) No such sentence in any kind; the shape's line means the card says it.
4. **A ruler named only for a date.** The date rule's own example names an emperor for the reckoning; the names rule allows only people who act or link. (a) A ruler named only to reckon a date is allowed. (b) He is given by role, or the date reckoned another way.
5. **Who, where and when in the first three sentences.** The listener counts a fault where any is missing after three sentences; Part 1 lets time and place come in a clause at a time and the name where the moment allows. (a) Drop the listener's count; the opening is judged on bar 12 alone. (b) Put "who, where and when within the opening" into bar 12.
6. **Later witness or modern scholar (settled today).** Mark's line: a later writer may be named for what he did with the text, never for his argument about what happened. Left open: where a "later writer" ends and a "modern work" begins (Ruinart, a monk of the 1600s). (a) Any writer after the record is a later writer, judged by Mark's line. (b) From a set date or kind on (print-era scholars), a writer is a modern work, never named.
7. **Live texts left as they stand.** S2 keeps a C bar for live texts not rebuilt, and says an era is complete when its texts pass; Mark ruled the grade is never a gate. (a) The C stays a gate for unrebuilt live texts and era completion. (b) The grade only orders rebuilds; an era completes on its rebuilt texts' three reviews and Mark's word.
8. **A why the sources never give.** The bare readers read blind and count every arrest or ruling without a reason; Part 1 says where the sources give only the act, tell it so. (a) The third read gets the source lines and drops such findings. (b) They stay in the trend count, since the readers read blind, and only the reviews judge them.
9. **Ending on the opening image.** Part 1 allows ending on the opening image again; the brief review's "no jump back after the essence" and the Tertullian blind judges counted the return as a fault. (a) The return to the opening image is never a jump back. (b) It is allowed only as an image, not as a retold event.
