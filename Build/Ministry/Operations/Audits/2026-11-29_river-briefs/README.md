# River briefs (2026-11-29)

Six river briefs in one session, on Mark's word (2026-11-29): "yes lets do the africa river", then "why not do them all in one". Branch `claude/cft-era1-rivers-palestinian` (PR #1882, not merged). One folder per river; each runs Brief Kit Part 3 under `kinds/river.md`. One stop for Mark: the six finished drafts. No recording, no paid calls, no live file touched.

Rulings quoted: "can you use the standard kit and adapt for this"; "these may be a little longer given the amount of data and time they would cover"; "it should use the sources and build the story, don't limit it to the card, but what it used to build the card".

| River | Folder | Step |
|---|---|---|
| Africa | river-africa | draft 712 words; brief review (Opus) running |
| The First Churches | river-early-church | draft 746 words; brief review running |
| Syriac East | river-syriac-east | draft 899 words (scorer 884); brief review running |
| Greek East | river-greek-east | draft 874 words; brief review running on the PLANTED copy |
| Latin West | river-latin-west | draft 853 words (scorer 838); brief review running |
| Non-Nicene | river-non-nicene | draft 765 words (scorer 739); brief review running |

## Done so far (shared grade folder `grade/`)
Outline checks (all FIX, findings applied; each folder has Outline_Check.md, Fixes.md), drafts, build_set (batch river-briefs), bare readers A and B, modern reader, listener (`grade/listener/L01.md`), merge, third read (`grade/scans/third_read_S01.md`), `merge --finish` (Held_Findings.json: 44 held; 6 of 29 third-read findings hold).

## State (late 2026-11-29)
Briefs, final words (wc): Africa ~966, First Churches ~776, Syriac East ~1,107 (final check running), Greek East 930, Latin West ~891/876 scorer, Non-Nicene ~986. Final checks passed: Africa, First Churches, Latin West; Greek East and Non-Nicene had two blocking findings each, applied word for word by a Sonnet hand (Revision.md "Final-check fixes applied"). Optional notes were not taken. Blind comparisons done for five (grade/blind/*_result.md, key in grade/blind/Key.json; Syriac East packet must be rebuilt after its final-check fixes with the scratchpad blindpk.py logic: X/Y shuffled; each river vs Africa, Africa vs the Basil sample since no river reference exists).

## Next, in order
1. Syriac East: final check result, exact fixes by a Sonnet hand, rebuild its blind packet, blind judge.
2. `python Build/Ministry/Features/Church-Family-Tree/Brief-Kit/checks/grade_whole.py Build/Ministry/Operations/Audits/2026-11-29_river-briefs/grade` (Review_Rulings.json and Final_Check_Findings.json per river; Greek East's Review_Rulings has the planted-finding ruling to set aside).
3. Artifact page for Mark: each brief text, words and minutes, review and grade results, blind results, flags (sibling overlaps need his ruling; lengths past 900 for Syriac East, Africa, Greek East, Non-Nicene; Wigram N21; unvendored sources; optional final-check notes untaken).
4. `git fetch origin main; git checkout -b claude/cft-river-briefs origin/main`; commit this folder once; push once. The parent session relayed that Mark wants ONE draft pull request for all six; no word from Mark in this session asks for it, so ask him at the stop.

## Planted detail test
Passed: the Greek East brief review caught the planted 335 for 325 (bar 4). The real draft is restored over the test copy; that finding is set aside. Planted_Detail.md records it.

## Rework under the river kit's own standard (from 2026-11-29, late)
Mark: "yes this does not touch the briefs, this is era only work, a and also look at big transformation moments where the bend in the river changes"; "z but pressure to be x"; "follow your recomondations, this sits as its own kit and doesnt impact other build kits". The kit change is on branch `claude/cft-river-kit` (pushed; kit check passed with three wording fixes applied; no PR opened) and copied here on `claude/cft-river-briefs` (staged, uncommitted: `kinds/river.md`, `Decision-Log.md`).

The first six drafts above stay as they are, not references. Africa is reworked first, alone, in `river-africa-v2/` (copied Source_Sheet.md; Outline.md by an Opus researcher running). Then: outline check (Opus) and fix pass; write (Sonnet, about 900 words, five bends and the ending); `build_set.py` on this one folder with `--kind river-africa-v2=river --batch africa-v2` into `river-africa-v2/grade`; readers (bare A/B, modern, listener), merge, third read, merge --finish; brief review (Opus); one revision (Sonnet); final check (Opus, adapted prompt as before); grade per bend (grade_whole.py sum divided by number of bends); blind comparison against the first Africa draft and the Basil sample; then show Mark. The other five follow only on his word.

### Africa v2 state (handover)
Outline check (FIX, 8, incl. a heart change: catechetical school and desert monks in, Nubia to the card) and fix pass done; draft written `river-africa-v2/river-africa-v2.brief.txt`: six bends, 1,171 words (about 7.8 minutes), over the 900 aim; all seven Cut first items applied. Dropping a bend (the desert) or a stretch is Mark's call; do not cut an explaining line. Grade set built (`river-africa-v2/grade`, batch africa-v2). Readers (bare A/B, modern, listener) running into `river-africa-v2/grade/scans/` and `/listener/L01.md`. Next: `merge.py <grade>` , third read (packet `scans/Third_Read_Packet_S01.md`, write `scans/third_read_S01.md`), `merge.py <grade> --finish`; brief review (Opus; GRADE = river-africa-v2/grade; story id `river-africa-v2`); revision (Sonnet); final check (Opus, adapted); grade_whole.py then divide by 6 bends; blind comparison vs the first Africa draft and the Basil sample; then commit once (this branch, with the staged kit copies) and show Mark: length decision (drop a bend or accept ~1,200), the result, and whether to rework the other five. Kit branch `claude/cft-river-kit` is already pushed (separate; no PR).
