# Recheck of the round 1 fixes, ijc world, part 15 (quote records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`; round 1 state `2b2fa4e6`; base `09aa8fc1`. Date 2026-12-20.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (no `use_note` block) | ijc.quote.leo-things-secular | Not a finding (left for the project lead by the build thread) | Record unchanged since `2b2fa4e6` |
| Finding 2 (order of the judges' question) | ijc.quote.nothing-further-can-it-add | Yes | npnf214, lines 20099-20128 |
| Finding 3 ("old English") | ijc.quote.milan-edict | Yes | anf07, line 10684 |
| Finding 4 (Latin "forma" not printed) | ijc.quote.leo-tome-each-form | Yes, in other words | npnf212, lines 5362-5382 |
| Dates to restore | (none listed) | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: no year or span changed |
| Rulings that found a sentence faulty | (none; the one faulty item, milan-edict `retrieve_when`, is not spoken and went to the lead) | n/a | |

No other round 1 part names any of my eight records (`grep -n` over parts 1-14 for each id finds only part 9, line 56, which cites `ijc.quote.nicene-creed` as support and asks for no change).

## Findings

None.

## Checks of each changed sentence (no finding)

- ijc.quote.nothing-further-can-it-add, `modern_lens_note`. The judges' question now stands last: "After that, the judges asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople." The acts put it after the answer: npnf214, lines 20119-20122, "When this had been translated into Greek by Beronician ... the most reverend bishops cried out: So we all believe, so we were baptized, so we baptize", then lines 20123-20128, "The most glorious judges and the great senate said: Since we see that the Holy Gospels have been placed alongside of your holiness, let each one of the bishops here assembled declare whether the epistle of most blessed archbishop Leo is in accordance with the exposition of the 318 fathers assembled at Nice and with the decrees of the 150 fathers". "After that" is true. No other words changed. The sentence on the Gospels placed beside the bishops still stands earlier in the note; it rests on the same lines and makes no order claim. The locus clause added in round 1 already names lines 20119-20128. Read whole: the note, `means` and `not_for` agree; `not_for` "the assembled bishops spoke this recitation rather than the Roman legate Paschasinus" agrees with lines 20104-20106.
- ijc.quote.milan-edict, `modern_lens_note`. "'Commonweal' is an old word for the common good or the state." Applied as worded. The quoted span "that God, who is seated in heaven" matches anf07 line 10684 exactly; unchanged. Read whole: consistent.
- ijc.quote.leo-tome-each-form, `modern_lens_note`. New: "'Form' here means the divine or the human way of being, as the next words show: the Word and the flesh. It is not the ordinary modern sense of shape or formality." The Latin claim is gone. npnf212, lines 5373-5376: "For each form does what is proper to it with the co-operation of the other ... that is the Word performing what appertains to the Word, and the flesh carrying out what appertains to the flesh." The next words do name the Word and the flesh, so the gloss stands on the passage. "the ordinary modern sense" stays in a lens note, which the brief leaves to the project lead. `use_note.status` set to provisional; body (build notes only) emptied, kept verbatim in the notes file. Read whole: `means` and `not_for` ("divine or human mode of being") agree with the new note.

## Source scope and `sources`

No `sources` entry was added, removed or changed in my eight records in this round (`git diff 2b2fa4e6 1c1f8d56`). Loci in scope: Leo Ep. XXVIII (Tome); Chalcedon Session IV extracts (not Percival's preface); Lactantius ch. XLVIII. No duplicate entries; each entry has `source_id` and `locus`. No Confessions Book 8, no Auxentius entry. No new positive sentence rests on a passage outside scope.

## Shared shapes and other rules

None of the eight records speaks of Callinicum, Damasus, the women, the Milan vigil, Homoian creeds, Julius, Theodosius's penance, antiphonal singing or Ambrose's election. The Tome record does not call it "the one Tome"; its `retrieve_when` "settle" is not spoken (already put to the lead in round 1). No archivist wording, no scholar's name, no year after 452, no "window" or "boundary" in any changed sentence. No telling field in this set. No 8+ word quoted span added or removed.

## What was searched

- Round 1 review part 15 in full; `grep -n` of each of my eight ids over all round 1 review parts.
- `git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc` (three of my records changed: leo-tome-each-form, milan-edict, nothing-further-can-it-add); `git diff 2b2fa4e6 1c1f8d56` of those three; `git diff 09aa8fc1 1c1f8d56` of all eight for dates.
- The "Round 1 review fixes" section of the three notes files.
- Full working-tree read of the three changed records.
- npnf214 lines 20093-20135; npnf212 lines 5362-5382.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
