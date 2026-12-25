---
id: ijc.term.martyrium
world_id: imperial-juridical
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F5-E
confidence:
  citation_specificity: B
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: ijc.source.jerome-de-viris
  locus: "ch. 103 (Damasus \"had a fine talent for making verses\"; the notice names no martyr, shrine, grave or inscription)"
  license: public-domain
retrieval:
  tier: 3
  retrieve_when:
  - Damasus's building or inscription program
  - martyr shrines and pilgrimage in this world specifically
  prefer_instead:
  - the question is about martyr devotion broadly - a fuller devotional treatment belongs to another world's lexicon, not this one
relations:
- type: associated-with
  target: ijc.quote.a-fine-talent-for-making-verses
- {type: associated-with, target: ijc.term.primatus}
plain_meaning: "A martyr's shrine: where the dead who kept faith under persecution were honored."
world_word: martyrium
distortion_risk: low
false_friend:
- martyr-cult as it works in worlds where it is itself the devotional center (here it serves the primacy project)
senses:
  informational: Modern scholars tell of verse inscriptions that Bishop Damasus set up at the martyr shrines of Rome. None of the texts we draw on describes them.
  evidential: Jerome, who worked for Damasus, records only that he wrote verses. He names no shrine and no inscription. The program is known from the inscriptions themselves, through modern scholarship; no epigram is in the texts we draw on.
  personal: "A shrine kept the memory of the dead in a place where people could go."
  translational: "This is not a relic market and not a private cemetery. It is closer to a public memorial landscape."
quick_meaning: "A shrine that honors a martyr, one who kept faith under persecution."
use_note:
  means: "A martyrium is a shrine to a martyr, one who kept faith under persecution."
  not_for:
    - "a claim that Jerome describes inscriptions at the martyrs' graves"
    - "a claim that martyr-cult here was itself the devotional center of the world"
  years: {from: 312, to: 451}
  status: provisional
---
Rebuilt from the reviewed legacy lexicon (Doc_06 Tier 3;
Lexicon-Chunks/ijclex012_martyrium.md). The deliberately narrowed scope
(instrument of primatus, not independent devotional depth) is the
legacy build's own reviewed judgment, kept. The missing-epigrams
limitation is stated in the evidential sense and recorded at
ijc.search.damasus-epigrams-english. canon_cells: F5-E (what
archaeologists would find - inscriptions and shrines are among this
world's most durable physical remains).
