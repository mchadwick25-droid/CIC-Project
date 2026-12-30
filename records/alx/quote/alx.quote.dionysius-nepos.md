---
id: alx.quote.dionysius-nepos
world_id: alexandria-catechetical
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F6-I
- F1-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: illustrative
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: "VII.24 (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41312-41318; Dionysius's own book On the Promises, quoted verbatim)"
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks how a disagreement inside the community was handled"
  - "participant asks whether a bishop could disagree with a respected teacher and stay friends"
  - "participant asks who settled a dispute about how to read a book"
  prefer_instead:
  - "participant asks about the conference in the Arsinoite villages - retrieve alx.story.arsinoite-conference"
relations:
- type: associated-with
  target: alx.story.arsinoite-conference
text: in many other respects I approve and love Nepos, for his faith and industry and diligence in the Scriptures, and for his
  extensive psalmody, with which many of the brethren are still delighted; and I hold him in the more
  reverence because he has gone to rest before us. But the truth should be loved and honored most of all.
modern_rendering: >-
  In many other respects I approve of Nepos and love him. I do so for his
  faith, his hard work and his diligence in the Scriptures, and for his
  many psalms. Many of our people still delight in them. And I hold him in
  all the more reverence because he has gone to his rest before us. But
  the truth must be loved and honored most of all.
speaker_or_author: alx.figure.dionysius
license: verbatim
modern_lens_note: >
  Mild risk: 'brethren' is this translation's period-standard rendering for
  the whole community (not literally 'brothers' to the exclusion of women) - a
  modern reader may misread it as gendered. 'Psalmody' (the singing/composing
  of psalms) is a slightly unusual word but self-explanatory in context.
use_note:
  means: "Dionysius of Alexandria, quoted by Eusebius at VII.24, says he loves the late bishop Nepos for his faith and psalmody but loves truth more."
  not_for:
    - "a neutral account of Nepos's teaching, when the speaker is the bishop refuting it"
    - "a claim that Dionysius conceded Nepos's reading, when he is refuting it"
    - "the conference in the Arsinoite villages itself"
  years: {from: 248, to: 264}
  status: provisional
reading_card:
  setting: Dionysius, bishop of Alexandria, in his book On the Promises, quoted by Eusebius.
  source_says: Nepos taught an earthly reign of Christ. Dionysius praises the dead bishop, then says unsound
    writing must be examined and corrected.
  historians_conclude:
    text: "Nepos was a bishop in Egypt. His book was aimed at Origen's way of reading Scripture, says the editor. Dionysius answered it."
    confidence: Documented
  contributes: 'It shows disagreement handled inside the household: love the man, argue the teaching.'
  whose_view: The refuting bishop speaks. Nepos's book is lost; we know it through Dionysius and Eusebius.
  open: His words are filtered twice, by himself and by Eusebius. 'I confess that' is the translator's.
  reads_differently_today: '''Brethren'' is this translation''s word for the whole community, women included.
    ''Psalmody'' means singing or writing psalms.'
  complicated_by:
  - alx.contested.allegory-from-within
  sources:
    setting: alx.source.eusebius-historia-ecclesiastica, HE VII.24.1-3, npnf201 lines 41285-41300
    source_says: alx.source.eusebius-historia-ecclesiastica, HE VII.24.1-5, npnf201 lines 41285-41330
    historians_conclude: "npnf201 HE VII.24.1-3 (lines 41283-41300) and the editor's notes there (lines 41225-41262, 41295)"
    contributes: alx.term.allegoria; alx.gravity.scripture-formative
    whose_view: alx.source.eusebius-historia-ecclesiastica, HE VII.24.1-3, npnf201 lines 41288-41304; npnf201 endnote 2334, lines 41295-41299 ('This work of Nepos has entirely perished'); alx.story.arsinoite-conference,
      absent_detail
    open: alx.source.eusebius-historia-ecclesiastica, HE VII.24.3-4, npnf201 lines 41300-41311
    reads_differently_today: alx.quote.dionysius-nepos, modern_lens_note
---
