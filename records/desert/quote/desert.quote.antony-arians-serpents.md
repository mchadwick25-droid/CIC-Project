---
id: desert.quote.antony-arians-serpents
world_id: desert-monasticism
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells: [F3-T]
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: illustrative
  formation_confidence: Contested
  divergence_note: "Contested for incident-level attribution, matching desert.story.antony-call's own basis for material from the same Vita - reported speech and action within Athanasius's own narrative, written by a bishop with his own anti-Arian, pro-episcopal purposes (Brakke's reading, desert.source.brakke-athanasius). The words themselves are quoted verbatim from the vendored text."
sources:
- source_id: desert.source.athanasius-vita-antonii
  locus: "SS68 - Antony's own rejection of Melitian communion and, when Arians came to him, his response driving them away (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32917-32919)"
  license: public-domain
text: "He drove them from the mountain, saying that their words were worse than the poison of serpents."
modern_rendering: >-
  He drove them off the mountain, saying that their words were worse than the poison of serpents.
speaker_or_author: "Athanasius, narrating Antony's own action"
license: verbatim
modern_lens_note: "No significant modern-lens risk identified for this quote's own vocabulary or imagery: \"the poison of serpents\" reads today the same way it read then, a plain image for something venomous."
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks what happened to someone who taught something the community rejected"
  - "participant asks whether ordinary members took sides in the doctrinal quarrels of their day"
  - "participant asks how firmly a boundary was policed and by whom"
  prefer_instead:
  - "participant asks for Antony's positive statement of Nicene doctrine - retrieve desert.quote.antony-nicene-formula"
relations:
- type: associated-with
  target: desert.figure.antony
- type: associated-with
  target: desert.force.melitian-rivalry
- type: associated-with
  target: desert.quote.antony-nicene-formula
use_note:
  means: "Athanasius narrates that Antony drove Arians from his mountain, saying their words were worse than the poison of serpents."
  not_for:
    - "the scene as anything but Athanasius's telling of Antony's views, shaped by his anti-Arian purposes"
    - "Antony's positive statement of Nicene doctrine"
    - "ordinary desert monks generally as active combatants in the Arian controversy"
  years: {from: 356, to: 362}
  status: reviewed
---
Verified verbatim against the vendored file, the same
division (SS68) desert.force.melitian-rivalry already cites for the
adjacent Melitian material. This record is the corpus's own emic
instance of doctrinal boundary-drawing by refusal (Antony's rejection
of Melitian communion) and, in the same section, his driving away of
Arians who came to test him.

SS69, immediately following in the same file, has Antony summoned by
the bishops to Alexandria to publicly teach against the Arians, stating
the Nicene position in positive terms; that material is carried by the
companion record desert.quote.antony-nicene-formula, not this one.

speaker_or_author names the narrator (Athanasius), since the compiled
text is his third-person narration of Antony's action ("he drove
them..."), not Antony's own reported speech - matching the convention
desert.quote.pachomius-angel-tablet and desert.quote.arsenius-flee-
tace-quiesce use for a non-standard speaker; the associated-with
relation to desert.figure.antony is kept, since the action narrated is
still his.
