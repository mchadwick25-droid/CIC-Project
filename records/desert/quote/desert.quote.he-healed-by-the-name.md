---
id: desert.quote.he-healed-by-the-name
world_id: desert-monasticism
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells: [C-I]
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: illustrative
  formation_confidence: Contested
  divergence_note: "Contested for incident-level attribution, the standing bound on this Vita: the narrator's own statement inside a bishop-author's constructed exemplar, written for his own purposes. The wording is verbatim from the vendored file."
sources:
- source_id: desert.source.athanasius-vita-antonii
  locus: "SS84 - the narrator, not Antony, on how Antony's healings actually worked (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33320-33323; Antony's own words to the same effect, SS80, lines 33169-33171)"
  license: public-domain
text: "Antony, at any rate, healed not by commanding, but by prayer and speaking the name of Christ. So that it was clear to all that it was not he himself who worked, but the Lord who showed mercy by his means and healed the sufferers."
modern_rendering: >-
  Antony, in any case, healed not by giving commands, but by prayer and by speaking the name of
  Christ. So it was clear to everyone that Antony himself was not the one working. It was the Lord
  who showed mercy through him and healed those who suffered.
speaker_or_author: Athanasius, Life of Antony
license: verbatim
modern_lens_note: >-
  This is the Life's own author speaking about Antony, not Antony speaking. In section 80 of the
  Life, Antony says the same in his own words: it is not we who do these things, but Christ,
  working through those who believe in him.
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks how the healings in these stories were understood"
  - "participant asks whether the name of Jesus was used, and how"
  prefer_instead:
  - "participant asks for Antony's own words on his healings - retrieve desert.quote.christ-worketh-them-not-we"
relations:
- type: associated-with
  target: desert.dw.jesus
- type: associated-with
  target: desert.quote.christ-worketh-them-not-we
use_note:
  means: "Athanasius, as narrator, states that Antony healed by prayer and the name of Christ, so that the Lord, not Antony, was seen to work."
  not_for:
    - "Antony's own words"
    - "the healings as known historical events"
  years: {from: 356, to: 362}
  status: provisional
---
