# hal full-read fix pass: review round 2, part 11 (demonstration records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`; base `3a71d46a`; round 1 state `79918c49`.
Set: `hal.demo.believe`, `hal.demo.born-again`, `hal.demo.hell`, `hal.demo.jesus`,
`hal.demo.someone-like-me`, `hal.demo.suffering`, `hal.demo.woman-authority`,
`hal.demo.marriage-ending`.

VERDICT: REVISE (1 blocking, 0 non-blocking; 0 dates missing)

"J" below is `cic/texts/npnf206_jerome-principal-works.xml`. "R" is
`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), "judgment on a proud city" | hal.demo.suffering | Yes, in other words: "God's sentence on the city" | J 26266-26268: "the sentence of God passed once for all. For the words of the Lord to Jeremiah concerning Israel applied equally to Rome". Round 1 missed this passage. The fixer's words are the true ones and match matter 5. "Proud" is gone. |
| Finding 2 (non-blocking), Jerome's Apology locus | hal.demo.born-again | Yes | R 52447-52464. The charge is at 52447-52453. The answer is at 52462-52464: "it was a promise for the future, not the abolition of my memory of the past". |
| Finding 2 (non-blocking), "once his friend" locus | hal.demo.born-again | Yes | R 50495-50499: "who were my brother and my brother presbyter ... since friendship had been restored between us". The section number printed above it is 37, inside Book II. |
| Finding 3 (non-blocking), two loci on fasting | hal.demo.someone-like-me | Yes, both | J 8109-8112: "whispers such as these were audible in the crowd ... killed with fasting". |
| Ruling, double space | hal.demo.jesus | Yes | "labor to translate" now has one space. |
| Part 1, "without softening" | hal.demo.hell | Yes | The words are gone from the turn. |
| Matter 13, "would not sit in judgment" | hal.demo.hell | Partly | See finding 1. |
| Part 7, "proud" in the sack | hal.demo.suffering | Yes | As finding 1 of round 1. |
| Matter 3, "the women who reported it" | hal.demo.suffering | Yes | "told him of it"; J 28468-28473 "have deplored to me", 28490 "These ladies tell me". |
| Matter 14, "The account says", "We kept both" | hal.demo.suffering | Yes | "Jerome tells that"; "We give you both on purpose". |
| Matter 14, "The one account we have" | hal.demo.woman-authority | Yes | J 26177-26179: "after my departure from Rome, in case of a dispute arising as to the testimony of scripture on any subject, recourse was had to her to settle it". |
| Dates to restore | all eight | None were listed | `git diff 3a71d46a 78df7a85` removes no year or span in any of the eight. |

## Findings

1. BLOCKING. `hal.demo.hell`, `exchange[1].text`, sentence written this round: "It said no one may
   forbid God's mercy before the day of judgment."
   The sentence is half of the shape set for matter 13. The other half, that penance and mercy
   stay open to "sinners who believe", was left out. No other sentence in the turn supplies it.
   The one asking is an outsider: "Do you believe people like me — people outside your community —
   are going to hell?" So the mercy reads as held out to outsiders. The cited section says
   otherwise. Against the Pelagians Book I sec. 28:
   - J 43866-43867: "impiety properly belongs to those who have not the knowledge of God, or, if
     they have once had it, lose it by transgression."
   - J 43877-43878: "'The impious do not rise in the judgment,' for they are already sentenced to
     destruction".
   - J 43887-43890: "The man without law is the unbeliever who will perish for ever. Under the law
     is the sinner who believes in God, and who will be judged by the law, and will not perish."
   - J 43905-43912: "who say that the devil and his attendants, and all impious persons and
     transgressors, perish eternally, and that Christians, if they be overtaken by sin, must be
     saved after they have been punished?"

   Why it blocks: the mercy in this passage is marked off from the unbeliever's end, and the turn
   drops the mark on the very point asked. At the base the turn said "mercy for the baptized who
   had fallen", and its body note called that "exactly the distinction the participant's own
   question turns on". The pass took the limit out and nothing took its place. `hal.dw.hell`
   `positions[1]`, the answer ground, keeps it: "penance and mercy stay open to sinners who
   believe."
   Minimal fix, spoken: "It said mercy stays open to sinners who believe. No one may forbid God's
   mercy before the day of judgment."
   Minimal fix, locus: after "lines 43839-43851" add "; the sinner who believes in God will not
   perish; lines 43887-43890".

## Changed sentences and loci checked and found true

- suffering, "old answers: God's sentence on the city, reward stored up for the afflicted, the dead
  safe with Christ": agrees with `hal.dw.suffering` ("God's sentence on Rome") and
  `hal.dw.practices`. The new entry `hal.source.jerome-ep127` cites sec. 10, J 26263-26268, and the
  quoted words stand at 26267-26268. The source record registers the whole letter (div v.CXXVII,
  J 25931-26389). It is the only entry for that source in the record. Its license value is the one
  other hal entries for that source carry.
- suffering, "Jerome tells that before she died, she thanked God that the taking of the city had
  found her poor, not made her so": J 26368-26369, "She said she was thankful too that the taking
  of the city had found her poor, not made her so"; death "After a few days", 26376.
- suffering, "carried out against us": fair. Innocent speaks of "the district belonging to their
  church" (J 28470) and of what the women "have already suffered" (28492). The turn names no
  attacker but "the heretics", and no burned monastery.
- hell, the reworded locus for Book I sec. 28: close to the passage, J 43841-43843, "Who can bear
  this, and suffer you to prohibit the mercy of God, and to sit in judgment on the sentence of the
  Judge before the day of judgment". The mercy words stand at 43850-43851. Book I sec. 33 stands at
  44053-44064, with "a copy of the grace of baptism" at 44061-44062.
- woman-authority: "Our teacher Jerome tells that after he left Rome for Bethlehem" keeps the
  sense and gives the teller. No house, no "Roman clergy".

## The 15 matters, as this set touches them in spoken fields

- 1 Leaving Rome: woman-authority says only that he "left Rome for Bethlehem". Agrees.
- 2 Blaesilla: someone-like-me gives fasting as what "voices in the crowd said". Agrees. No sentence
  makes her death the cause of the departure.
- 3 The attack: suffering agrees.
- 4 Marcella: woman-authority agrees, J 26164-26188 (objections; "not as her own but as from me or
  some one else").
- 5 The sack: suffering agrees. No "Goths", no "Alaric".
- 6 Paula: born-again tells her almsgiving, her relatives' protest and the children on the shore.
  J 20944-20947 and 20966-20978. Agrees.
- 10 The dream: believe and born-again tell it as Jerome's own, with no year or town. Rufinus alone
  mocks the oath, and the charge is given as his ("He said"). Agrees.
- 13 Hell and mercy: hell departs. See finding 1.
- 14 Limits in our own words: no archivist wording in a sentence written this round.
- 7, 8, 9, 11, 12, 15: not told in a way that departs. "Once his friend" (born-again) fits 9.
- Each changed record was read whole. Apart from finding 1, no sentence works against another.
- marriage-ending is unchanged. It was read again beside Ep. 77 secs. 3-4. Nothing to raise.

## For the project lead

- Unspoken locus labels that keep older wording: `hal.demo.suffering`, `hal.quote.innocent-ravages`
  "the pope's own report of the attack"; `hal.demo.woman-authority`, `hal.story.marcella-standing`
  "the one account, framed as one man's memorial".
- `hal.demo.hell` ends, in words this round did not touch, "What we never claimed to hold was the
  map of who, in the end, finds the way." It is fair of named persons. The lead may wish the turn
  to say plainly that Jerome wrote of the unbeliever as one "who will perish for ever" (J 43888).
- Round 1's policy items stand as they were (dashes, a turn that ends on a question, sources that
  name other records).

## For the build thread

- `hal.dw.hell` `text` has the same half sentence, "He let no one forbid God's mercy before the day
  of judgment", without "sinners who believe". Its `positions[1]` has both halves. It lies outside
  this set. The same few words would settle it.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for all eight records; the "Round 1
  review fixes" section of each notes file; every round 1 review file for the eight ids.
- J: Ep. 22 sec. 30; Ep. 39 secs. 2 and 6; Ep. 77 secs. 3, 4, 6 and 10; Ep. 108 secs. 5, 6 and 14;
  Ep. 127 secs. 7, 8, 10 and 12-14; Epp. 136, 137 and 139; Against the Pelagians Book I secs. 28
  and 33. R: Rufinus's Apology Book II secs. 6, 7 and 37; Jerome's Apology Book I sec. 30.
- Source records for Ep. 127, both Apologies and Against the Pelagians. Records `hal.dw.suffering`,
  `hal.dw.hell` and the sack lines of `hal.dw.practices`.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
