---
id: cappadocian.quote.basil-on-work-and-prayer
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F5-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: cappadocian.source.basil-asketikon-longer-shorter-rules
  locus: "The Longer Rules (Regulae Fusius Tractatae), Rule/Question XXXVII (\"Whether We Must Neglect Work for the Sake of the Prayers and Psalmody, and What Times Are Suitable for Prayer, and First of All Whether We Should Work at All\"), p. 206 (cic/texts/basil_ascetic-works-longer-shorter-rules_clarke1925.txt, lines 17072-17096)"
  license: public-domain
text: >-
  Now since some get off work under pretext of prayers and psalmody, you
  must know that for each separate task there is a special time, as
  Ecclesiastes says: "' There is a time for everything." But for prayer and
  psalmody, as for many other things, every time is suitable; so that we
  praise God with psalms and hymns and spiritual songs while we move our
  hands in work with the tongue if it is possible, and conducive to the
  edification of the faith,—but if not, then in the heart, giving thanks
  to Him Who gave both strength of hand to work and wisdom of brain to
  know how to work, and also bestowed means by which to work both in the
  tools we use and the arts we practise, whatever the work be. We pray
  moreover that the works of our hands may be directed towards the mark
  of pleasing God.
speaker_or_author: cappadocian.figure.basil
license: verbatim
modern_lens_note: >-
  A modern reader may assume manual labor and prayer were rivals for the
  same hours - either the hands are working or the lips are praying, and
  a busy workday must have crowded devotion out. Basil's own answer here
  refuses that split: psalms are sung aloud while the hands keep working,
  when the task allows it without distracting anyone else's attention
  from the faith, and silently in the heart when it does not. The work
  itself is not a break from prayer or a lesser interval between real
  devotions - it is named alongside the tools used and the trade
  practiced as itself something to give thanks for and to aim at
  pleasing God, the same "hands busy both ways" this world's own account
  of an ordinary day already claims of it.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks what an ordinary workday actually looked like, hour by hour, among this world's ascetics"
  - "participant asks whether manual labor and prayer competed with each other or how the two actually fit together"
  prefer_instead:
  - "participant asks about the rhythm of the ascetic day - retrieve cappadocian.dw.ordinary-day instead"
relations:
- type: associated-with
  target: cappadocian.dw.ordinary-day
modern_rendering: >-
  Some get out of work on the pretext of prayers and psalmody. Because of this, you must
  know that each separate task has its own special time. As Ecclesiastes says, 'There is
  a time for everything.' But for prayer and psalmody, as for many other things, every
  time is suitable. So we praise God with psalms and hymns and spiritual songs while we
  move our hands at work. We do it with the tongue, if that is possible and helps build
  up the faith. If not, we do it in the heart. We give thanks to him who gave both
  strength of hand to work and wisdom of mind to know how to work. He also gave the
  means to work, both in the tools we use and the crafts we practice, whatever the work
  may be. We pray, moreover, that the works of our hands may be directed toward the goal
  of pleasing God.
use_note:
  means: "Basil's Longer Rules rejects using prayer as an excuse to avoid work, teaching that psalms can be sung aloud or in the heart while the hands work."
  not_for:
    - "an hour-by-hour timetable of the ascetic day, which this passage does not give and which can only be reconstructed"
    - "rhetoric about every time suiting prayer read as proof that every worker prayed unceasingly"
    - "a rule for lay households as well as ascetic communities"
  years: {from: 360, to: 379}
  status: reviewed
---
Verified verbatim directly against the vendored
basil_ascetic-works-longer-shorter-rules_clarke1925.txt, Longer Rules,
Rule/Question XXXVII ("Whether We Must Neglect Work for the Sake of the
Prayers and Psalmody..."), lines 17072-17096 (grep -n -i "get off work
under pretext" and grep -n "the mark of pleasing God" both confirm the
span; the page header "206 THE ASCETIC WORKS OF ST. BASIL" at line 17026
and the next header "THE LONGER RULES 207" at line 17118 bracket the
whole excerpt on p. 206). This is a scanned/OCR'd edition: two
superscript footnote-marker artifacts ("everything.\"®" and "other
things, »") and two stray mid-line marginal column-locators ("E" before
"the tongue" and "383A" before "how to work") were dropped as print
apparatus, not text; the line-end hyphenation "every-\nthing" was
rejoined as "everything". No wording was added, dropped, or reordered;
the source's own em dash ("faith,—but") is kept as printed.

The source's opening "“‘" before "There is a time for everything" is a
genuine nested quotation mark, not print noise - Basil is quoting
Ecclesiastes 3:1 inside his own reported speech, exactly the
construction a nested mark exists to punctuate. A nested mark is
corrected to match the source rather than normalized away: it is
restored as a straight apostrophe after the opening straight
double-quote ('"' There...'). The record still cannot verify past this
point: the source also carries the "®" footnote-marker artifact directly
between "everything.\"" and "But" (no whitespace-only gap can skip a
literal character) - the same footnote/column-apparatus gap open in
cappadocian.quote.basil-on-common-life and
cappadocian.quote.gregory-nyssa-on-becoming-god, all three from this
vendored edition's own footnote/column-letter apparatus, not a content
problem in any of the three records.

Chosen for F5-I specifically because this is Basil's own reasoning for
why manual labor and fixed prayer do not compete for the same hours in
an ordinary day - the rule's own answer is that psalmody rides alongside
the hands rather than waiting for a gap between tasks - which is exactly
the practical rhythm cappadocian.dw.ordinary-day states in its own
words ("Work followed - training for the soul as much as support for
the house, our own rule called it, hands busy both ways"). This is
deliberately about the shape of an ordinary working day, not about
communal life itself: it says nothing about goods held in common,
obedience to a leader, or hospitality at the door, which is the separate
ground cappadocian.quote.basil-on-common-life already covers (Longer
Rule VII, F4-I) from the same Asketikon, so the two records draw on the
same book without overlapping in what they actually witness to.

The spoken form is spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
