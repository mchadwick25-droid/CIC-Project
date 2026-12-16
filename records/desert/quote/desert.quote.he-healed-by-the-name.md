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
  divergence_note: "Contested for incident-level attribution, the same basis desert.quote.antony-nicene-formula carries for material from this Vita: reported speech inside a bishop-author's own constructed narrative, written for his own purposes. The words themselves are quoted verbatim from the vendored file."
sources:
- source_id: desert.source.athanasius-vita-antonii
  locus: "SS84 - the narrator, not Antony, on how Antony's healings actually worked (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33320-33323)"
  license: public-domain
text: "Antony, at any rate, healed not by commanding, but by prayer and speaking the name of Christ. So that it was clear to all that it was not he himself who worked, but the Lord who showed mercy by his means and healed the sufferers."
modern_rendering: >-
  Antony, in any case, healed not by giving commands, but by prayer and by speaking the name of
  Christ. So it was clear to everyone that Antony himself was not the one working. It was the Lord
  who showed mercy through him and healed those who suffered.
speaker_or_author: Athanasius, Life of Antony
license: verbatim
modern_lens_note: "This is the Vita's own author speaking about Antony, not Antony speaking - which is why its evidentiary_weight is illustrative where desert.quote.christ-worketh-them-not-we, reporting Antony's own words to the same effect, is load-bearing."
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
  status: reviewed
---
Kept as the narrator's own gloss, and marked as such. It corroborates
desert.quote.christ-worketh-them-not-we from outside Antony's own mouth, and it is the
clearest statement in the Vita that the name of Christ, spoken, is the instrument -
which is what SS41 shows in action.
