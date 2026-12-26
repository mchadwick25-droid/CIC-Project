# hal full-read fix pass: independent review, round 2 (targeted recheck), part 3

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`, round 1 state
`79918c49`, base `3a71d46a`. Set: the 8 term records of `hal_H3.txt` (all changed by the first pass; the
unchanged list is empty). The fix round changed 5 of them: bibliotheca, epistula, epitaphium, grammaticus,
hebraica-veritas. It left exegesis-as-practiced-authority, matrona and monachus as they were.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

## Round 1 items

| Id | Record, field | Fixed? | Checked against |
|---|---|---|---|
| F1 | hebraica-veritas, senses.informational | Yes, as worded | 46511-46515 "to correct the faults ... in the Greek and Latin copies, by a reference to the original authority"; npnf101 35736-35742, Augustine keeps the Septuagint |
| F2 | hebraica-veritas, senses.personal | Yes; "This view" for "It" keeps the sense clear. See finding 1 on the locus | 47034-47036 (paid teacher from Lydda "amongst the Hebrews"); 25508-25520; 22017-22019; npnf203 51609-51611 ("a Jew ... my teacher", Baranina) |
| F3 | grammaticus, senses.personal | Yes; "a rendering point by point" for "each rendering", which claims less | 13312-13315 "I render sense for sense and not word for word" (scripture excepted) |
| F4 | bibliotheca, use_note.means | Yes, in other words that stay true | 6462-6465 "when I was on my way to Jerusalem ... I still could not bring myself to forego the library which I had formed for myself at Rome"; oath at 6499-6502, so "kept" rightly gone |
| F5 | epitaphium, sources[0].locus | Yes; the inexact quote is gone, "a monument more lasting than bronze" is exact | 22190-22191; the range 22188-22195 holds the quote and the tomb inscription |
| F6 | epitaphium, use_note.means | Yes, in other words; "which Jerome mainly wrote" is the fix brief's own form (matter 14) | 22190-22195; 17350 "the epitaph of Nepotian"; 25946-25953 |
| Date 1 | epistula, senses.evidential, "for decades" | Yes, restored | base text "hold the two poles together for decades"; 22237-22238 "five years at Rome and twenty years at Bethlehem"; nothing contradicts it |
| Ruling 1, 2 | bibliotheca | For the lead; rightly untouched | notes file |
| Ruling 3, 5 | epistula "After 385"; epitaphium years | Stand under the dates rule | diff from base: unchanged |
| Ruling 4 | epitaphium, "formally titled" label | Yes, as worded | 20791 and 20794, "To Eustochium." |
| Ruling 6 | exegesis, Marcella's "house" | No change needed; no field names a house | 26174-26189 |
| Ruling 7 | grammaticus, "standard accounts" | Waits on the lead; rightly untouched | OG-20 list |
| Ruling 8 | grammaticus, De Viris entry | For the lead; untouched | notes file |
| Ruling 9 | hebraica-veritas, Ep. 112 locus | Yes; now says "headnote only in this edition" | 22428-22444 hold only the editor's summary |
| Ruling 10 | monachus | Outside this set; this record already has the right shape | npnf203 55562-55564; 51987 |
| Ruling 11 | monachus, possible widening | For the lead; nothing added | notes file |

The other round 1 files raise no item on these eight term records. Part 6 names `hal.gravity.hebraica-veritas`,
which is a different record.

Dates: the diff from `3a71d46a` for all eight records drops no year and no span once "for decades" is back.

## The 15 shared matters, in spoken fields

- 1 (leaving Rome): exegesis ("left Rome for the Holy Land") and epistula ("After 385") give no cause, port or
  expulsion. Agrees.
- 4 (Marcella): exegesis names no house, says "some who questioned her were priests" (26186-26188), and does
  not call them the Roman clergy. Agrees.
- 6 (Paula): matrona and monachus say nothing against it. Neither gives years, and monachus has the men's
  house in its locus as "left to men" (21696-21697). Agrees.
- 7 (Bethlehem's people): monachus evidential and means carry the set wording. Agrees.
- 8 (Oea and Augustine): hebraica-veritas says "tumult" (npnf101 32546-32547). It says Augustine's letters
  "push back" and that he "resisted". That is true of Ep. 71 and of the reading in church (Ep. 82 sec. 35).
  It says neither that he gave way on every point nor that he owned the Seventy wrong. Agrees.
- 10 (the dream): grammaticus speaks only of "a deep inner conflict". No year, town or enemies. Agrees.
- 12 (names): no teacher is named wrongly; Baranina is not named here. Agrees.
- 14 (limits): "We do not tell its size", "we tell little of any one of them", "Jerome mainly wrote". Agrees.
- 15 (Marcella letters): epistula says his letters "answer questions on scripture" and does not say all do.
  Letter XLII (8399) bears the example out. Agrees.
- 2, 3, 5, 9, 11, 13: not told in these records. None of the nine recorded tellings is in this set.

## Findings

1. hal.term.hebraica-veritas, `sources[0].locus`. NON-BLOCKING. The new spoken sentence "It meant long, hard
   years of Hebrew" is true (25516-25520, "What labour I spent upon this task, what difficulties I went
   through"; 22017-22019, "with much toil and effort"). But no locus in this record covers it. The Daniel
   entry points only at 47205-47206, "a certain Hebrew who encouraged me". The words on the toil stand just
   before that, in the same preface: 47199-47200, "I entered on the vigorous study of this language, the
   expenditure of much time and energy". Minimal fix, locus only: "Daniel preface, 'the expenditure of much
   time and energy' on the language, and 'a certain Hebrew who encouraged me' (lines 47197-47206)". No spoken
   word needs to change and no new entry is needed.

No sentence written in this round is untrue, wider than its passage, or put on the wrong speaker. No
archivist wording, scholar's name or year after 420 was added. Each of the five changed records was read
whole and agrees with itself.

Entries: no new `sources` entry was added in this set in this round. No record holds two entries for one
source. Every entry has a `source_id`, a `locus` and `license: public-domain`, the value every other hal entry
for that source carries. The ranges added this round (47034-47036 and 47205-47206) were printed, hold the
quoted words, and sit in the registered division vii.iii.

## For the project lead

- `hal.term.grammaticus`, "standard accounts" (senses.evidential): still waiting (OG-20).
- `hal.term.grammaticus` false_friend[0], untouched by this round: "solidly attested" and "separately and
  seriously contested" are near the record-talk that OG-41 bars and the "scholars contest it" shape that
  OG-17 and OG-18 dropped. Not a finding, since it is outside the diff and no open passage contradicts it.
- Divergence notes that round 1 listed (bibliotheca, exegesis, grammaticus) stand as they were, by rule.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the eight records; each record whole;
  the "Round 1 review fixes" section of each notes file; the other round 1 files for these ids.
- npnf206 lines 6449-6512, 8395-8402, 13308-13318, 17345-17368, 20785-20800, 20866-20876, 21398-21403,
  21690-21722, 22014-22024, 22100-22108, 22186-22196, 22230-22242, 22426-22445, 25500-25528, 25945-25970,
  26160-26212, 46505-46520, 46638-46646, 46712-46718, 47030-47040, 47055-47085, 47192-47210.
- npnf101 lines 32514-32560, 33925-33935, 33960-34006, 35690-35755.
- npnf203 lines 49295-49312, 51605-51613, 51736-51745, 51985-51989, 52455-52490, 55555-55568.
- Source records for the prefaces, Ep. 108, Ep. 125 and the two Augustine sets (work and edition lines).
- A read-only script parsed the YAML of all eight records and compared entries and license values.
- The gate tools were not run; those checks are the build thread's.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
