# syr full-read fix pass: targeted recheck, round 2, part 5

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base `aeb86dcd`.
Set: the six records in `syr_RS5_changed.txt`. Round 1 review: `syr_full_read_review_round1_part5_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. All 6 round 1 findings fixed; 1 of 1 date restored; no ruling found a sentence faulty that is left unfixed.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | syr.term.raza-shrara | yes | Diff `senses.translational`: "The word ''symbol'' as people use it today is the false friend here." "Modern" gone from the field. The other "modern" uses in the record are in `retrieval` and `senses.evidential`, not spoken fields, and this round did not touch them. |
| Finding 2 (blocking) | syr.term.tahwyata | yes | `senses.evidential` now "all twenty-three can be read in Parisot's public-domain Latin". Tomus II file line 5 "Rights: Public Domain (pd-us-by-date: published 1907)", line 247 "DEMONSTRATIO XXIII", line 8137 "Explicit Demonstratio de Acino." New `sources` locus checked (see below). |
| Finding 3 (non-blocking) | syr.gravity.persecution-endurance | yes, in other words | `manifestations[2]` adds "until after Julian died"; Bar Hebraeus III lines 2577-2587 "Cum autem impius Julianus ... interiisset ... Turn epis- copi congregati Tamuzam elegerunt". Locus extended to lines 2577-2588. Fixer kept the restored span as well; true to the text. Matches syr.gravity.authority-ambiguity line 71. |
| Finding 4 (non-blocking) | syr.gravity.raza-shrara-method | yes | `manifestations[1]` as reviewer worded. Prose Refutations line 2494 "as far as these things assist Bardaisan, so far he draws them after his will"; line 2496 "if from God allegories had been placed in the names of the Months, in all the Months of the year he would have designed allegories and types in their names". |
| Finding 5 (non-blocking) | syr.term.anti-jewish-polemic | yes | New source entry for syr.source.ephrem-epiphany-hymns (record exists). npnf213 line 20335-20337 "by the former seal of circumcision; but by the seal of anointing"; lines 20452-20454 "The steel circumcised alike, the gainsayers and the sons of Hagar. If circumcision be the sign of the sheep, lo! by it the goats are signed". See finding 1 below on the line range. |
| Finding 6 (non-blocking) | syr.term.tahwyata | yes | `use_note.not_for[2]` now "public-domain English translations". Consistent with the new `senses.evidential`. |
| Date 1 | syr.gravity.persecution-endurance | yes | `git diff aeb86dcd e6f81dc3`: "the years without a head" stands again in `manifestations[2]`, word for word as at `aeb86dcd`. No vendored ancient text contradicts it: Bar Hebraeus carries the gap from Barbaschemin's death (lines 2473-2487) to after Julian's death (lines 2577-2587), which is more than one year. |
| Ruling 1 | syr.gravity.persecution-endurance | supported; no fix due | Tomus II lines 8112-8122 "trigesimus sextus Saporis, regis Per- sae, qui persecutionem excitavit". "II" and `years` left for the lead. |
| Rulings 2, 3, 5 | raza-shrara-method, raza-shrara, tahwyata | policy, for the lead | Not re-raised. |
| Ruling 4 | syr.term.tahwyata | supported; no fix due | Tomus II lines 8112-8127: "in mense Ab, anno sexcentesimo quingquagesimo sexto regni Alexandri ... capita illa priora viginti duo, singula in litterarum ordine disposita". AD years left for the lead. |
| Ruling 6 | syr.term.tahwyata | no change needed | Every kept sentence now has a vendored line. |
| (none) | syr.term.madrasha | no change this round | `git diff db7a083a e6f81dc3` empty for this file; round 1 had no finding. |

## New or changed text checked

- syr.term.tahwyata, new `sources` entry: "Demonstration XXIII (De acino) in Parisot's Latin ... its close says he wrote this letter in the month Ab, year 656 of Alexander, the thirty-sixth year of Sapor who stirred up the persecution, after the first twenty-two set in the order of the letters (... lines 247-8137; close at lines 8112-8137)". Line 247 is "DEMONSTRATIO XXIII", line 8112 begins "Epistolam hane ad te scribebam", line 8137 is "Explicit Demonstratio de Acino." Paraphrase matches lines 8112-8127. Entry has exactly `source_id`, `locus`, `license`. A second entry with the same `source_id` and a different locus is not a duplicate.
- syr.gravity.persecution-endurance, new clause "when the bishops set no head over themselves until after Julian died": lines 2485-2487 "Turn episcopi caput sibi constituere practermiserunt" and 2577-2587 (above). True. No ranking, universal or new causal link.
- syr.gravity.raza-shrara-method, new clause "bent the names of the months to his will": line 2494 "draws them after his will", with the month names as the case in point (line 2494 "he declared that the names of the Months were not given without reason, but as allegories"). Fair paraphrase. "types set by God would run through all the months": line 2496, above. True.
- syr.term.anti-jewish-polemic, new `sources` entry: paraphrase matches stanzas 4 and 25. Entry well formed.
- Each changed record read whole after the fixes. No field now contradicts another. No new "modern", scholar's name or late year in an emic spoken field or a `claim`.

## Findings

### 1. NON-BLOCKING. syr.term.anti-jewish-polemic, `sources` (new entry for syr.source.ephrem-epiphany-hymns), locus line range
Words: "lines 20335-20339 and 20451-20456".
Source: `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`. Stanza 25 opens at line 20450 ('<p id="iii.vi.iv-p27">25.  Come, ye lambs, receive your seal') and stanza 26 opens at line 20456 ('<p id="iii.vi.iv-p28">26.  But ye, <i>who are</i> the new flock'). So the second range starts one line into stanza 25 and ends on the first line of stanza 26. The cited words ("The steel circumcised alike ... by it the goats are signed") sit at lines 20452-20454, inside the range, so nothing is wrong in substance.
Fix: change "20451-20456" to "20450-20455".

## What was searched

- `git diff db7a083a e6f81dc3` for all six records; `git diff aeb86dcd e6f81dc3` for syr.gravity.persecution-endurance (date check).
- The "Round 1 review fixes" section of each of the six notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/syr/`.
- Passages opened: Bar Hebraeus vol. III lines 2470-2490 and 2570-2592; Prose Refutations lines 2488-2500; npnf213 Epiphany Hymn III lines 20310-20340 and 20445-20458, with grep for stanza paragraph ids; tomus II header lines 1-10, lines 245-249 and 8108-8140, grep for "DEMONSTRATIO XXIII", "Epistolam hane", "Explicit Demonstratio de Acino".
- `records/syr/source/` for syr.source.ephrem-epiphany-hymns (exists). syr.gravity.authority-ambiguity for its "until after Julian died" wording (line 71) and its Bar Hebraeus locus (line 31).
- The six records for "modern", "19th", "20th", "scholar".
- Not run: no engine CLI, no gates, no network.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
