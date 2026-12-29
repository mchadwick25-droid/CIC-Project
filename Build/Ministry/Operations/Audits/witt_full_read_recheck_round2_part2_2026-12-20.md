# Witt full-read fix pass: targeted recheck, round 2, part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Branch `claude/records-full-read-witt`, round 1 state `7cca0c00`, head `c577aba2`, base of the pass `538bd05a`. Set (`witt_W2`): witt.dw.one-holy-church-forever, witt.dw.scripture-judges-every-other-voice, witt.dw.the-household-we-can-describe, witt.dw.the-poor-man-at-the-door, witt.dw.true-priests-of-gods-own-making, witt.dw.truly-god-and-truly-man, witt.dw.what-we-have-never-settled. Round 1 file: `witt_full_read_review_round1_part2_2026-12-20.md`.

## Round 1 items checked

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), Brussels year | true-priests-of-gods-own-making | yes | Bacon hymns 149-151, 694-700, 1744-1745 |
| Finding 2 (blocking), "it bore fruit" in `text` and `positions[0]` | what-we-have-never-settled | yes, both fields | Apology 6896-6900; Currie 13716-13719 |
| Finding 3, "no priest" restored, Apology locus added | truly-god-and-truly-man | yes | Apology 8488 (Art. XXIV heading), 9064-9074 |
| Finding 4, "under Rome's rule" | one-holy-church-forever | yes | Apology 4264-4268; AC 631-633 |
| Finding 5, "There was to be a great banquet" | the-poor-man-at-the-door | yes | Currie 9752-9763 |
| Finding 6, Confutation on Germans who did not understand Latin | true-priests-of-gods-own-making | yes, in other words (true) | CR 27 Confutatio 9500-9514 |
| Finding 7, table talk heading | the-household-we-can-describe | yes | Table Talk 2394-2395 |
| Finding 8, `positions[1]` | true-priests-of-gods-own-making | no change asked; holds | `text` names the others |
| Ruling: "within the year" beside 1522 | true-priests-of-gods-own-making | yes, fair now that 1523 stands | Bacon 694-700 |
| Ruling: `use_note.years` 1529 | the-poor-man-at-the-door | left for lead by rule; not a finding | n/a |
| Date to restore 1: "On the first of July, 1523" | true-priests-of-gods-own-making | yes, with "as later editors date it" and the heading's 1522 | `git diff 538bd05a c577aba2`; Bacon 149-151 |
| Cross-set: Marburg "only"/"not held" limits | one-holy-church-forever | yes, in `tensions[1]`, `not_for[1]`, `prefer_instead[0]` | Currie 12739-12768; Weimar 30/3 9888, 10531 |
| Cross-set: household and "door" framing of the poor-man warning | the-poor-man-at-the-door | partly (see finding 1) | Large Catechism 1904-1910, 1946-1959 |
| Cross-set: witt.term.martyr locus | true-priests-of-gods-own-making | yes | records/witt/term/witt.term.martyr.md line 42 |
| Cross-set: door-posting | what-we-have-never-settled | nothing asked | n/a |
| Gate splits (positions) | all seven | yes, no claim changed | diffs read word by word |

## Findings

### 1. NON-BLOCKING. witt.dw.the-poor-man-at-the-door, `sources` (witt.source.luther-large-catechism locus)

Words: "the poor man at the door (lines 1946-1959)".

Source: `cic/texts/luther_large-catechism_bente-dau1921.txt`, line 1946: "But beware of this: When the poor man comes to you (of whom there are so many now) who must buy with the penny of his daily wages". Lines 1904-1906 set the passage among those "who change the open free market into a carrion-pit of extortion".

Why: The fix took "your door" and "the household" out of `text`, `positions[1]` and `use_note.means`, as the cross-set item asked. The same "door" framing still stands in this locus. The passage names no door. The locus is not spoken, so nothing is voiced wrong. The record id is a code field and is left.

Fix: "the poor man who comes to you (lines 1946-1959)".

## Notes on new and changed sentences (no finding)

- true-priests: "And it claims that Germans who did not understand Latin were once more devout at Mass than those who now hear it in German." CR 27, lines 9510-9514: "experientia docet, maiorem fuisse apud Germanos Christi fidelium latinam linguam non intelligentium sub Missa devotionem quam sit hodie eorum, qui in Teutonico Missam audiunt" (OCR normalized). True. "The song's own heading gives the year as 1522" matches Bacon 150-151, "Which took place in the year 1522." "Our one martyr-song" and "our only martyr-song" fit the world's martyr shape; the letters' others (Henry von Zutphen, Leonhardt Kaiser) stay named. The new witt.term.martyr locus quotes that record's `world_word` exactly.
- truly-god: "no saint and no priest beside him" stands on Apology 9064-9074 ("instead of Christ makes for us other mediators and propitiators out of the priests and sacrificers"; "this must be conceded only of Christ"). The new `sources` entry has exactly `source_id`, `locus`, `license`; lines and Article XXIV are right.
- one-holy-church: "We tell the meeting at Marburg from its articles and from our founder's letters" agrees with the fixed Marburg shape. It says no "only" and no "not held". The letter of 4 October 1529 (Currie 12742-12765) is quoted rightly in `text`. "A point-by-point account of the whole Marburg argument" in `not_for` is a use limit, not a claim that no report exists.
- household: "Those who gathered his table talk headed one part with the words that he taught the catechism to his own family at home." Bell 2394-2395: "BRIEF SENTENCES OF THE CATECHISM, ACCORDING AS LUTHER USED TO TEACH AND INSTRUCT HIS FAMILY AT HOME." Agrees with the locus ("the compilers' heading").
- what-we-have-never-settled: "the teaching of the young bore fruit" now matches the Apology's "instruct and hear the youth; and this ceremony produces the best fruits" and the letter's "young people ... well instructed". No field still says "it bore fruit". `positions[1]` "do not settle which one comes first" matches the record's own `text`.
- poor-man: "It is aimed at the conscience of whoever turns the poor man away" fits Large Catechism 1949-1952 ("with pride and haughtiness turn him off to whom you ought to give for nothing").
- scripture-judges: `positions[0]` is a sentence split only; "with the wider Church" keeps the `text`'s "alongside the wider Church".

Whole-record read: each of the seven reads as one voice after the fixes. No contradiction found within a record or across the set. All `sources` entries in the set have exactly the three keys, with no duplicates (checked by script). No "modern", scholar's name or year after the window in `text`, `positions` or `tensions`. "As later editors date it" is the shape the brief gives for the Brussels date.

## What was searched

- `git diff --word-diff 7cca0c00 c577aba2` for the seven records; `git diff 538bd05a c577aba2` for dates.
- Each record's notes file, section "Round 1 review fixes".
- Passages opened: Bacon hymns 147-152, 692-700, 1742-1746; CR 27 Confutatio 9500-9514; Apology 4262-4270, 6895-6901, 8486-8490, 9060-9076 (and article headings 8300-9300); Table Talk 2392-2396; Large Catechism 1900-1912, 1940-1962; Currie 9752-9765, 12739-12768; Weimar 30/3 9886-9889, 10529-10532; witt.term.martyr lines 36-59.
- Script over the seven records: `sources` key shape and duplicates; spoken fields for modern, record-talk words, late years, "door", "household".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
