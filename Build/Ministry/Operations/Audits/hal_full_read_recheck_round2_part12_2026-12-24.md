# hal full-read fix pass: independent review, round 2 (targeted recheck), part 12

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`; round 1 state `79918c49`; base `3a71d46a`.
Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.

VERDICT: PASS (0 blocking, 0 non-blocking)

Five of the eight records changed in this round: demo.women-own-words, limit.f5-enslaved,
limit.f5-women-own-words, limit.martyrdom (one spelling) and contested.chronology. The other three
did not change and had no round 1 fix due.

## Round 1 items

| Item | Record and field | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 | hal.demo.women-own-words, exchange[1].text | yes: "told the pope of the ravages in their district" | Ep. 137, lines 28470-28472, "have deplored to me the ravages, murders, fires and outrages of all kinds, which they say that the devil has perpetrated in the district belonging to their church" |
| Finding 1 | hal.limit.f5-women-own-words, statement | yes, same words | same lines; and 28490-28494, "too great apprehension to complain of what they have already suffered" |
| Finding 2 | hal.demo.women-own-words, exchange[1].text | yes: "to learn how to answer the objections that might be raised against what he said" | Ep. 127 sec. 7, lines 26168-26170, "to learn the answers to those objections which might, as she saw, be made to my statements" |
| Finding 3 | hal.contested.chronology, held_against[4] | yes: "from priests of Alexandria, from Athanasius himself, and later from Peter" | Ep. 127 sec. 5, lines 26087-26092, "from some priests of Alexandria, and from pope Athanasius, and subsequently from Peter" |
| Finding 3 | hal.contested.chronology, hal.source.jerome-ep127 locus | yes, same words; range 26084-26097 holds them | same |
| Finding 4(a), "senatorial" | hal.limit.f5-enslaved, why_sources_cannot_answer | yes: "The noble households of this world" | Ep. 108 sec. 2, line 20866, "far from her noble family" |
| Finding 4(b), Ep. 127 sec. 3 maids | same field | yes, clause dropped | lines 26043-26044, "the levity of the maids speaks ill for the mistress", a maxim |
| Finding 4(c), Laeta | same field | yes: Laeta's household is now named as its own | Ep. 107 sec. 11 (begins 20666), lines 20670-20671, "the weddings of your slaves" |
| Ruling, "Baranina" | hal.contested.hebrew-fluency | nothing to change; no field uses the name | round 1 ruling |
| Ruling, death day (held_against[3]) | hal.contested.chronology | left for the project lead, as round 1 asked | not a finding |
| Part 13 item, "the scholarly consensus (Nautin's stylistic analysis; Cain)" | hal.contested.ep46-authorship, held_against[0] | declined, soundly: an etic field, and hal.source.jerome-ep46 `work` (line 17) carries both names | source record |
| Parts 7, 8 and 10, "Aventine" | hal.contested.chronology | left for the project lead; etic, unvoiced | not a finding |
| Dates to restore | none listed | none missing in the diff from base | `git diff 3a71d46a 78df7a85`: "360s-370s" left one `not_for` line but stands in held_against[4]; every other year stands |

On finding 4 the fixer did not use my round 1 wording, which would have kept Marcella's household
among those with enslaved people. The passage bears the fixer out. Ep. 108 secs. 2 and 6 show
Paula's servants (lines 20861-20864 and 20963). Ep. 107 sec. 11 shows Laeta's slaves. Nothing the
record cites shows Marcella's.

## Numbered findings

None.

## New and changed sentences and loci

- demo.women-own-words, hal.source.jerome-ep127 locus: 26165-26169 became 26165-26170. The words
  "be made to my statements" stand on 26170. Right.
- demo.women-own-words, hal.source.attack-letters-416 locus: new label "the ravages in the district
  of their church". Lines 28468-28473 hold it. Right.
- limit.martyrdom, why_sources_cannot_answer: "defence" became "defense" in a sentence with no
  quotation marks. The sense of Ep. 139, lines 28570-28572, is unchanged. The notes file says "No
  change in this round"; the record itself is sound.
- No source entry was added or removed. No record has two entries for one source. Every entry has
  `source_id` and `locus`, and every license reads `public-domain`.

## Shared matters, spoken fields of all eight records

- Matter 3 (attack): "our house", "told the pope", "heretics" as Jerome's word. No "wrote", "their
  letter", "report", "burned", "monasteries" or "Pelagian". Agrees with Ep. 137 and Ep. 139
  (lines 28596-28600).
- Matter 4 (Marcella): no house named. "After he left Rome, disputed questions went to her to be
  settled" stands on Ep. 127 sec. 7, lines 26177-26179. "Aventine" is in no emic field.
- Matter 5 (sack): only in martyrdom's review field; "a few days after" and "told as hearsay" agree
  with secs. 13-14 (line 26376, "After a few days she fell asleep").
- Matter 6 (Paula): the cells, buildings and guest house stand on Ep. 108 sec. 14, lines
  21406-21411; her Hebrew on sec. 27, lines 22018-22022.
- Matter 12 (names): "the younger Paula" is right for Ep. 137; no "Pelagius".
- Matter 14 (limits): "I cannot give you", "we do not have them to give", "we tell no martyr's
  death". No archivist wording in the sentences this round wrote.
- Matter 15 (Marcella letters): "Marcella wrote Jerome her questions" stands on Ep. 41 sec. 4,
  lines 8377-8380, and claims nothing of all his letters.
- Matters 1, 2, 7 to 11 and 13 are told in no spoken field of this set. Hebrew-fluency's
  "partially acquired" agrees with Ep. 108 sec. 27, lines 22017-22019.
- Each changed record was read whole. None contradicts itself, and the two women records agree.

## For the project lead

- Still open from round 1, not raised again: the dates questions, "Aventine" in chronology, "reads
  in Jerome's own style" against OG-30, and scholars named in etic fields.

## For the build thread (outside the diff, not findings)

- hal.limit.martyrdom, hal.source.attack-letters-416 locus: two ranges could each reach a little
  further. "Relations murdered and dead" runs 28481-28482 (the locus ends at 28481). "As for our
  house" stands on 28596 (the locus starts at 28598). The ranges do hold the murder and the
  destruction by the heretics, so nothing is wrong. Fuller ranges are 28480-28482 and 28596-28600.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the eight records; each record
  read whole; the "Round 1 review fixes" section of each notes file; every other round 1 part for
  these ids.
- Printed: Ep. 41 sec. 4; Ep. 107 sec. 11; Ep. 108 secs. 2, 6, 14, 27, 30, 32, 34; Ep. 127 secs. 3,
  5, 7, 13, 14; Ep. 137; Ep. 139; De viris 135 (npnf203, lines 41784-41812).
- Source records for Epp. 46, 107, 108, 127, the Marcella letters and the attack letters.
- `records/hal` searched for the old wordings ("against every answer", "what they had suffered",
  "Athanasius's priests", "report only as", "women's report"): none left.
- Registered Epp. 22, 39, 45, 77, 107, 125 and 127 searched for slave, eunuch, maid and attendant,
  against "None of them speaks, and none is named".

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
