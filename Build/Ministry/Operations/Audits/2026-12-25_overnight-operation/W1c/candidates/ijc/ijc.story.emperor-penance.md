---
id: ijc.story.emperor-penance
world_id: imperial-juridical
record_type: story
schema_version: 2
status: draft
register: emic
canon_cells:
- F4-I
- F3-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: ijc.source.ambrose-epistles
  locus: Ep. LI (npnf210 from line 43997)
  license: public-domain
- source_id: ijc.source.theodoret-he
  locus: V.17 (npnf203 from line 16499 - the later, dramatized telling, flagged as such)
  license: public-domain
- source_id: ijc.source.sozomen-he
  locus: VII.25 (npnf202 from line 42146 - an independent corroborating account of the confrontation,
    exclusion, and penance)
  license: public-domain
- source_id: ijc.source.augustine-city-of-god
  locus: V.26 (npnf102 lines 11210-11218)
  license: public-domain
- source_id: ijc.source.rufinus-he
  locus: XI.18 (eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt lines 30524-30575), the circus and the public penance
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - Thessalonica, or Ambrose and Theodosius
  - how the church answered state violence
  - penance, forgiveness, or whether power was ever held to account
relations:
- {type: illustrates, target: ijc.gravity.episcopal-independence}
- {type: illustrated-by, target: ijc.quote.ambrose-dare-not-offer}
narrative_tier: 1
narrative_tier_justification: 'Tier 1 (documented historical narrative) for the core: Ambrose''s own
  contemporary letter survives, private, in his own hand, demanding repentance before he will offer the
  sacrifice in the emperor''s presence; and the fact of Theodosius''s public penance is independently
  corroborated by two later church historians, Sozomen (VII.25) and Theodoret (V.17), both writing
  within a single generation of the events and neither drawing solely on the other.
  Sozomen''s account (roughly contemporaneous with Theodoret''s, both mid-5th-century) independently
  gives the same confrontation at the church door; a still-earlier Latin telling by Rufinus (c. 402,
  about twelve years after the events) is in the Library in Latin (XI.18) and is the source here for the
  circus and for the emperor''s tears. The FAMOUS SCENE - the emperor
  stripped of purple, weeping in the church - is these later historians'' telling, written to edify; the
  tiers are held apart inside the telling itself, which is why this remains Tier 1 and not Tier 3: what
  is told as documented rests on the documents.'
tellable_as: a massacre and an emperor's penance. Ambrose's own letter comes first, and the famous later scene is kept apart.
text: >-
  In the year 390, a city riot killed one of the emperor's generals. In his rage, Theodosius ordered
  a reprisal. His soldiers massacred the crowd in the circus at Thessalonica - innocent and guilty
  cut down together, with no trial. It is said, the historian writes, that seven thousand died.
  Ambrose wrote him a letter in his own hand, for the emperor's eyes alone. He says he chose private
  words over public ones. In it he wrote: I have no reason to charge you with defiance, but I do
  have reason to fear. I dare not offer the sacrifice if you intend to be present. What is not
  allowed after the blood of one innocent person - is it allowed after the blood of many? The demand
  was repentance, shown, before the emperor could stand at the altar again. Rufinus, about twelve
  years later, says that Theodosius confessed his fault with tears and did penance before the whole
  church. Augustine says that the people wept to see an emperor lying prostrate. Two church
  historians tell it more fully, decades later.
  Sozomen says he put off his imperial dress while the penance lasted. Theodoret says he lay on the
  ground, weeping and praying for pardon.
telling: "In the year 390, a riot in Thessalonica killed one of the emperor's generals. Theodoret writes that in his rage Theodosius ordered a reprisal. His soldiers massacred the crowd in the circus with no trial, cutting down innocent and guilty together. It is said, Theodoret adds, that seven thousand died.\n\nAmbrose wrote to the emperor in his own hand, for his eyes alone, and says he chose private words over public ones. \"I, I say, have no reason to charge you with defiance, but I have reason to fear,\" he wrote. \"I dare not offer the sacrifice if you intend to be present.\"\n\nHe asked whether what is not allowed after one innocent person's blood is shed could be allowed after the blood of many. He wanted the emperor's repentance shown before he stood at the altar again.\n\nRufinus, about twelve years later, says that Theodosius confessed his fault with tears and did penance before the whole church. Augustine says that the people wept to see an emperor lying prostrate. Two church historians tell it more fully, decades later. Sozomen says he put off his imperial dress while the penance lasted. Theodoret says he lay on the ground, weeping and praying for pardon."
absent_detail: "What passed between the two men beyond the letter is not recorded by either; the penance's own liturgical form and duration come from Rufinus, Sozomen and Theodoret, who wrote years afterward, not from Ambrose's letter; and Theodosius's own inward state is exactly what no account we have can give. The casualty figure is Theodoret's, carried with his own hedge (\"it is said that seven thousand perished\"); the detail that Theodosius countermanded the order too late is not in the accounts we hold, and we do not tell it."
modern_contrast: >-
  A modern reader likely knows the vivid public scene - the emperor stripped of purple, weeping
  before the congregation - from later art and retelling, and may assume that is simply what
  happened, first-hand. The nearest evidence is quieter: Ambrose's private letter, which demands
  repentance, and the short notices of Rufinus and Augustine that the emperor did penance before the
  people. The fuller scenes come from historians writing decades later, and they do not agree in
  their details.
use_note:
  means: "After the 390 massacre at Thessalonica, Ambrose wrote that he dared not offer the sacrifice with the emperor present, and Rufinus and Augustine, then Sozomen and Theodoret, say Theodosius did public penance."
  not_for:
    - "a claim that the stripped-of-purple public scene was told by a first-hand witness of his own day"
    - "a claim about Theodosius's inward state"
  years: {from: 390, to: 390}
  status: provisional
---
A registry-grounded EXTENSION of the legacy Doc_09 inventory (which
carried six stories and named no story for this episode): Ep. 51 was
already a Native, licensed source (legacy Registry row 5, "Licensed
For: Strand C"), and the episode is load-bearing for two canon cells
no other story serves as directly - F4-I (discipline: how wrong was
handled and the way back), F3-P (the church confronting its own side's
power). The extension is recorded in ijc.core.imperial-juridical's
Absent Stories note. The two source layers (contemporary letter vs.
later dramatization) are held apart per this build's tier discipline.
F6-P is covered instead by
ijc.story.callinicum-synagogue (hypocrisy in the record's own hero)
and ijc.dw.women-authority-cost (a woman's authority and its
cost).

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.
