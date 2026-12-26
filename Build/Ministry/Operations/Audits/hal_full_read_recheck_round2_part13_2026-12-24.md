# hal full read, recheck, round 2, part 13

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`; round 1 state `79918c49`; base of the pass `3a71d46a`. Repo read only; this file is the one write.

VERDICT: PASS (8 records; 0 blocking findings, 0 non-blocking findings; 5 of 5 round 1 findings fixed; 0 dates to restore, 0 missing).

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named. "npnf203" is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; "npnf211" is `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`.

## Round 1 findings, rulings and dates

| Id | Record and field | Fixed? | Checked against |
|---|---|---|---|
| 1 (non-blocking) | hal.contested.origenist-substance, `sources[1].locus`: "ch. 7" and "ch. 15" to "sec. 6" and "sec. 14" | Yes, both places | npnf203: "6. His followers object to" (51265) stands over 51291-51296 "the lapse of human souls, his prevarications about the resurrection ... restitution of all to a state of equality". "14. It is said that on a recent occasion" (51650) stands over 51668-51676 "due to sheer malice ... now that he is angry with me". Section 15 opens later, at 51680. |
| 2 (non-blocking) | hal.contested.origenist-substance, `sources[0].locus`: "two of the teachings charged" | Yes | npnf203 46795-46802: "there is to be a restitution of all things"; "souls have been made before their bodies". Two teachings, not three. The section is printed "10.", so "Book I ch. 10" is right. "Book II ch. 29" is also the printed number (50101), and 50142-50147 hold "nothing but malice and envy in his mind". |
| 3 (non-blocking) | hal.contested.paula-renunciation-totality, `held_against[0]`: "he assures readers that he adds and exaggerates nothing, so that carping critics may not say he draws on his imagination" | Yes | 21414-21420: "I add nothing. I exaggerate nothing. ... My carping critics must not insinuate that I am drawing on my imagination". The sentence no longer reports a charge as already made. |
| 4 (non-blocking, optional) | hal.contested.paula-renunciation-totality, new `held_against[2]`: "the same letter also says that before she sailed she gave her children all that she had" | Yes | 20992-20994: "ever loved her children so dearly. Before setting out she gave them all that she had, disinheriting herself upon earth". Sec. 6 runs from 20949 to 20994. |
| 5 (non-blocking, optional; also part 6, line 108) | hal.contested.marcella-agency, `held_against[1]`: "(many scriptural questions answered by Jerome)" | Yes, the only place | 14179, "An answer to five questions put to Jerome by Marcella", is the editor's summary; the full Ep. 42 opens "The question you send is short" (8399). Jerome also says "she never came to see me that she did not ask me some question concerning them" (26166-26167). "Many", not all, agrees with matter 15. |
| Rulings | No sentence in the eight records was ruled faulty beyond the findings above. "Twenty years" (paula-jerome-relationship) was ruled right. | Stands | 22237-22238: "five years at Rome and twenty years at Bethlehem". |
| Dates to restore | None listed in round 1. | Not applicable | `git diff 3a71d46a 78df7a85` for the six changed records removes no year. The one changed span is "nineteen" to "twenty" years, which sec. 35 requires. |

No finding was declined or reworded by the fixer. Other round 1 parts name three of these records in passing (part 2 on `relations` to a-man-truly-catholic; part 6 on the Marcella count; part 16 on Palladius as "a witness hostile to Jerome"). Only the part 6 item asked for a change, and it was made.

## New locus clauses in this round

hal.contested.paula-renunciation-totality, `sources[0].locus`, two clauses inside the existing Ep. 108 entry (whole letter registered, div v.CVIII):

- "sec. 5 ... lines 20944-20947": printed, holds "So lavish was her charity that she robbed her children; ... she was leaving to them a better inheritance in the mercy of Christ". Right.
- "sec. 6 ... lines 20993-20994": printed, holds "setting out she gave them all that she had, disinheriting herself upon earth". Right.

No `sources` entry was added or removed. All eight records load as valid front matter. Each source has one entry, with `public-domain`, the value every other hal entry for it carries.

## The 15 matters, in all eight records

| Matter | Where it is touched | Result |
|---|---|---|
| 4, Marcella | marcella-agency `claim`, `held_against[0]` | Agrees. No house is named; "at times priests" (26187, "including sometimes priests"); answers "as from him or someone else" (26183). The locus 26177-26189 holds the whole passage; 26188 is its last printed line and 26189 is blank, so nothing is miscited. |
| 5, the sack | none in a spoken field | Not told. |
| 6, Paula | paula-jerome-relationship `concedes`; paula-renunciation-totality `claim`, `held_against` | Agrees. "Twenty years at Bethlehem"; "two decades"; died in debt (21481, "a mass of debt"); sec. 6 now stands beside sec. 5. |
| 7, Bethlehem's people | always-at-his-books, a-man-truly-catholic | Jerome alone is described, by a named visitor. No limit is voiced on the others. |
| 9, Rufinus and Origen | origenist-substance `claim`, `held_against[0]` | Agrees. "Broke the friendship"; no "oldest", no "student days". The risen body is given as "what the risen body is like", with no teaching of Rufinus charged to Origen. Each man's charge is given as that man's word. |
| 10, the dream | a-follower-of-cicero-and-not-of-christ `means`, `not_for`, lens note | Agrees. It is Jerome's own telling, with no town and no plural "enemies". The oath charge is "accused of breaking it and defended himself" (npnf203 52447-52464). |
| 14, limits in our own words | all | No spoken sentence written in this round uses archivist wording. |
| 15, the Marcella letters | marcella-agency `held_against[1]` | Agrees ("many"). |
| 1, 2, 3, 8, 11, 12, 13 | none of the eight | Not touched. |

None of the nine recorded tellings is in this part.

## Findings

None.

## Self-consistency after the fixes

- marcella-agency, origenist-substance and paula-renunciation-totality were each read whole. The claim, the points against it, what is conceded and the reading note agree with one another.
- In paula-renunciation-totality the claim ("left her children's expected inheritance to God's poor") and the new point against it differ on purpose. Both stand in the letter, and the record is a contest about that very totality.
- The other three pass-changed records (paula-jerome-relationship, a-follower-of-cicero, a-man-truly-catholic) were not touched in this round and still stand on their passages. The two unchanged quotes match their lines word for word (npnf211 2960-2962; npnf206 20402-20404).

## For the project lead

Nothing new. These round 1 items are still open, by rule:

- a-follower-of-cicero locus label names "Antioch" and "374" (the editor's); Jerome says "on my way to Jerusalem" (6463).
- a-man-truly-catholic: `speaker_or_author` names Sulpitius while the speaker is Postumianus; Dialogue I.7 is outside the source record's scope (I.8-9).
- OG-24 on "nineteen" or "twenty" years: the record follows Ep. 108 sec. 35.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the six pass-changed records; all eight records read whole; the "Round 1 review fixes" section of all eight notes files; every round 1 part file for the six pass-changed ids.
- npnf206: Ep. 22 sec. 30 (6455-6512); Epp. 25, 28, 34, 40, 42 and 59, their openings; the list of letters to Marcella; Ep. 107 secs. 2 and 4; Ep. 108 secs. 1, 5, 6, 15, 20, 34, 35; Ep. 127 secs. 1, 5, 7-10; "boxwood" across the file.
- npnf203: Rufinus's Apology Book I secs. 9-10, Book II secs. 6 (opening) and 29; Jerome's Apology Book I secs. 6, 14, 15, 30, 31 and Book II sec. 5.
- npnf211: Dialogue I.7-I.9 (2854-2964). Palladius (Clarke): lines 435 and 475.
- Source records: jerome-ep108, jerome-ep127, rufinus-apology, jerome-apology-rufinus, sulpitius-dialogues, palladius-lausiac.
- License values of every hal `sources` entry for the eight sources these records cite.
- Not checked: readability scores and the gate tools (the build thread runs them).

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
