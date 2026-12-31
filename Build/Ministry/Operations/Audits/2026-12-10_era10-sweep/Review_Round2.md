# Era 10 completeness sweep — independent review, round 2 (targeted recheck)

**Reviewed:** the revised `Merged_Record.md` (3109 lines; new section "Changes after review round 1") and `Merged_Record.json`, in this folder.
**Scope:** this is a targeted recheck, not a full re-review. I checked only three things: (a) whether each round 1 finding and note is fixed as stated; (b) whether the follow-up's "Recommendations on the three questions" (`Online_Followup_Summary.md`) are carried without raising any state; (c) what the revision itself introduced. That means the regenerated counts, the rewritten Q2, the new entries E-102 and E-157, and the kind moves.
**Read against:** `Review_Round1.md`, `Online_Followup_Summary.md`, `passes/WE/Online_Followup.md`, `passes/WE/candidates.json`, the eras 7-9 `Outcomes.json` and `Merged_Record.md`, and `Sweep_Brief.md`.
**Bar:** the CLAUDE.md review cap. A finding is blocking only if something is wrong, unsupported or misleading.
**No model call was made.** Read only; this file is the only write; nothing committed. No online source was fetched in this round.

## Verdict: Approved to proceed

All nine blocking findings are fixed. The fixes match the sources: the WE follow-up's wording on "como a perros", Mikhail's line ranges, and `Outcomes.json` for Q2. The three follow-up recommendations are carried as recommendations. None of them raises an evidence state. The counts are recomputed and agree everywhere: the list, the section headings, the JSON, the changes section and Q10. Five small points remain, all non-blocking (below).

## Round 1 findings: status

| # | Finding | Status | Checked |
|---|---|---|---|
| 1 | E-09 "como a perros" | Fixed | Line 407 and section 5 (line 2648) now say the Spanish reads "como a perros" and the English "hunted with dogs". The WE follow-up (row WE-04; item 4) and the summary ("renders ... wrongly") support "mistranslation". |
| 2 | E-69 Patriarch's encyclical | Fixed | Line 1598: the encyclical is at 1313-1351, objecting only to the place; lines 1262-1311 are the Gazette's leader. The follow-up line (E-69) reads "the Patriarch's objection to its place". "Against the Congress" now appears only where the record says it is superseded (line 1606). |
| 3 | E-17 overstated condition | Fixed | Line 617 and the JSON give the follow-up's wording. |
| 4 | E-22 four marks dropped | Fixed | Marks 1-3 are restored with V and their AAS/PAD lines; mark 4 (Meyer) is labelled as the earlier record's state, not this sweep's V. |
| 5 | Source-less items in group A | Fixed | E-37, E-38, E-40 to E-46 are kind 6 in both the record and the JSON. Each keeps its earlier ruling and condition and says why it moved. |
| 6 | Other kind labels | Fixed | E-24 is kind 3, with the row split out as E-157 (kind 6). E-26 is one kind (a named line in IX.47, with the reason stated). E-86 and E-79 are kind 6. |
| 7 | E-03 entry without the study half | Fixed | The recommendation is now "enter once one study's details are confirmed", matching E-07. Option (b) puts the other reading to Mark openly. |
| 8 | Q2 false premise | Fixed | Checked against `Outcomes.json`: S-02, S-11, S-13, S-14 and S-20 were ruled as rows; S-23 is a row to c. 1830; S-19, S-93 and S-97 are held; S-57 waits on S-19; S-99 is on the wants list; S-100 had no question put. All match. The options now cover only the five rows. Those rows run 1650-1906 and end in era 9 (eras 7-9 record, S-11 and S-13 spans), so "era 9 rows" is fair. |
| 9 | Stale questions | Fixed | E-62 asks "add now", Rec. (a), and the condition is met. E-30 asks whether to tell Gerardi now, after the contested_claim record. E-59's kind (3), recommendation and Rec. (b) agree, and (b) is WE-24's own pass recommendation. E-41, E-45 and E-46 now have full questions. |

Round 1 notes 1-10: all applied as the changes section states. I checked E-55, section 4, Q11 and the names table (Bonn Agreement); Q4 (D-P4 named); E-67, E-84 and E-97 in the record (no placeholders left there); E-91 (Meletios's own holdings); E-77, E-78 and E-82 (M31 reason given); E-61 (1C, with the JSON's 1A noted); D10 (line 2636); E-87 (line 2003); and E-154 (reason for staying in F stated).

## Follow-up recommendations: carried, no state raised

- **Q5 (translations and reprints).** Carried as the recommended option (c). E-21 and E-34 are met, and E-22 is met as cite-and-link. E-04 is not met, and its three wanted texts are named exactly as in the summary (Boa Semente, 16 April 1919; O Som Alegre, 1930; "Cremos", 1969). Each entry's evidence lines keep their earlier states. Q5 says plainly that the follow-up does not name E-03 or E-20.
- **Q7 (Norway).** E-102's 1941 letter is V, which matches the WE follow-up row (archive.org `norways-fighting-church`). Kirkens Grunn stays [S], "not digital", as the follow-up says. The R7 wording (Stanford shows no renewal; NYPL still to run) matches the summary's limits.
- **Q8 (borrowing).** The four items and archive.org ids match the summary. So do their mapping (NA-02 → E-07, AF-01 → E-128, AP-10 → E-32) and the optional four. E-07 and E-32 still read "not met" until the books are read.

## New in the revision: checked

- **Counts.** Recomputed from the list: 35 / 35 / 8 / 10 / 3 / 66 = 157. The section headings A-F, line 137, the changes section, Q10 and the JSON `counts_by_kind` all agree. Every id's kind is the same in the record and the JSON.
- **E-157.** The row is correctly split from E-24 and placed in group F, with the S-23 ruling as context.
- **E-102.** It moves from F to kind 3 on an opened text, which is right under Quality_Check fix 1. The question and recommendation match Q7.

## Non-blocking notes

1. **E-157's follow-up field** reads "Not reached by the follow-up", in both the record and the JSON. The follow-up did reach this ground (NA-06): it opened Bryce and Meriam and found no Native own text. The group F table (line 2441) says this correctly. Make the field say the same.
2. **Card lines counted as stories.** E-26, E-77, E-78 and E-82 are kind 2, but each says it is a line or a card line, not a story. Each entry is clear, but the headline "35 stories inside a tradition" includes these four lines. One phrase would fix it: "35, of which 4 are lines".
3. **Q7 and E-102, options (a) and (c).** These come out the same: the recommendation for (a) already adds 1942 "if Kirkens Grunn is opened", which is (c). Merge them, or make (c) say something different. E-102's title also names "the laying down of state offices in 1942", which no opened text carries yet. Shorten it, or add "(1942 named, not yet sourced)".
4. **E-59.** The recommendation says "told from the Irish inquiries' findings". Only the Murphy overview is opened: Ferns and Ryan are [S]. Benedict XVI's 2010 letter, which the WE follow-up says "also serves WE-24", is not listed under E-59. Say "from the Murphy Report's overview" and add the letter's line.
5. **JSON placeholders.** E-151 to E-155 still read region "the region" and river "see candidates.md" in `Merged_Record.json`. The record itself is clean. Fill or blank them.

## What I did not check

- Anything the revision did not touch. Round 1's sampled evidence and tree checks were not re-run.
- No online source was fetched in this round.
- The group F brief entries other than the moved ones (E-37 to E-46, E-79, E-86, E-154, E-157).
