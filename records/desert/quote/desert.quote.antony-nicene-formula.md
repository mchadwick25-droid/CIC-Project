---
id: desert.quote.antony-nicene-formula
world_id: desert-monasticism
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells: [C-T]
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Contested
  divergence_note: "Contested for incident-level attribution, matching desert.quote.antony-arians-serpents's own basis for material from the same Vita and the same episode - reported teaching within Athanasius's own narrative, written by a bishop with his own anti-Arian purposes. The words themselves are quoted verbatim from the vendored text."
sources:
- source_id: desert.source.athanasius-vita-antonii
  locus: "SS69 - Antony, summoned to Alexandria by the bishops, publicly teaching against the Arians (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32931-32936)"
  license: public-domain
text: "...the Son of God was not a created being, neither had He come into being from non-existence, but that He was the Eternal Word and Wisdom of the Essence of the Father. And therefore it was impious to say, 'there was a time when He was not,' for the Word was always co-existent with the Father."
modern_rendering: >-
  ... the Son of God was not created. He did not come into being out of nothing. He was the
  eternal Word and Wisdom, from the Father's own Essence. So it was impious to say, "There was a
  time when he did not exist." For the Word had always existed together with the Father.
speaker_or_author: Athanasius, Life of Antony, reporting Antony's teaching
license: verbatim
modern_lens_note: "No significant modern-lens risk identified: the vocabulary here (Word, Essence, co-existent) is dense fourth-century Trinitarian argument, not language that has drifted meaning for a modern reader - it reads as unfamiliar and technical, not as something that misleadingly sounds familiar."
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks whether people outside the councils had settled views about who Jesus was"
  - "participant asks whether the creed reached ordinary members or stayed with bishops"
  prefer_instead:
  - "participant asks for the scene of Antony refusing and expelling the Arians - retrieve desert.quote.antony-arians-serpents"
relations:
- type: associated-with
  target: desert.quote.antony-arians-serpents
- type: associated-with
  target: desert.dw.god
- type: associated-with
  target: desert.figure.antony
- type: associated-with
  target: desert.dw.judgment-and-resurrection
use_note:
  means: "Athanasius reports Antony teaching publicly in Alexandria, against the Arians, that the Son was uncreated and eternally co-existent with the Father."
  not_for:
    - "the formula as Antony's own verbatim words rather than teaching reported indirectly by an anti-Arian bishop"
    - "a sign that desert monks generally held articulated Trinitarian theology"
    - "the refusal and expulsion scene"
  years: {from: 356, to: 362}
  status: reviewed
---
Verified verbatim against the vendored file, S69 - immediately
following the S68 passage desert.quote.antony-arians-serpents cites (the
two quotes are adjacent, not overlapping, and not the same division).
This record supplies the positive Trinitarian formula §69 states in
these words. §69's own narrative frame (Antony "being summoned by the
bishops and all the brethren, he descended from the mountain, and
having entered Alexandria, he denounced the Arians") shows this was
public teaching at episcopal summons, not private refusal - see
desert.dw.councils for that fuller picture.

The text field's opening ellipsis marks the excerpt's start mid-clause
(the vendored wording is "...that the Son of God..." and "And
therefore"); the full sentence, including its final clause, is carried
rather than cut.
