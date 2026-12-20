---
id: syr.story.basil-legend
world_id: syriac-edessa-nisibis
record_type: story
schema_version: 2
status: ready
register: emic
voice: analytic
canon_cells: []
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: illustrative
  formation_confidence: Contested
  divergence_note: null
sources:
- source_id: syr.source.ephrem-vita-tradition
  locus: the Vita's Basil episode
  license: in-copyright-consultation
- source_id: syr.source.sozomen-historia-ecclesiastica
  locus: III.16 (Basil's admiration of Ephrem - the genuine kernel; Ephrem's works translated into Greek in his life, Basil 'a great admirer of Ephraim', no meeting told; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32040-32068)
  license: public-domain
- source_id: syr.source.basil-hexaemeron
  locus: 'Hexaemeron II.6 (Basil credits the explanation of Gen. 1:2 to an unnamed Syrian, ignorant of worldly wisdom and versed in the knowledge of the Truth; cic/texts/npnf208_basil-letters-select-works.xml, lines 16726-16737)'
  license: public-domain
- source_id: syr.source.jerome-de-viris
  locus: 'De viris illustribus 115 (Ephraim, deacon of the church at Edessa; no journey told; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41536-41552)'
  license: public-domain
- source_id: syr.source.palladius-lausiac-history
  locus: 'ch. XL (Ephraim, the deacon of the Church of Edessa; famine relief; no journey told; cic/texts/palladius_lausiac-history_clarke1918.txt, line 471)'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - a participant directly raises the Basil-Ephrem meeting or asks how Ephrem became a deacon via this
    story
  prefer_instead:
  - general questions about Ephrem's life or diaconate (the attested record answers those)
  - offering this story unprompted
relations:
- type: associated-with
  target: syr.figure.ephrem
- type: associated-with
  target: syr.source.basil-hexaemeron
- type: associated-with
  target: syr.quote.basil-credits-a-syrian
narrative_tier: 3
narrative_tier_justification: 'Tier 3 (attributed tradition) - and, unusually, positively identified by
  modern scholarship as resting on documented mistaken identity: the ''Syrian'' Basil praises in his own
  writings is now identified as a different man (Eusebius of Emesa), whom later Syriac tradition mistook
  for Ephrem. Retained rather than omitted because the repository names known-legendary material precisely;
  the formation ideal (a community binding its teacher to the Greek church''s greatest bishop) is the
  evidence.'
tellable_as: a beloved later legend, told with its correction attached - only when a participant raises
  it
text: >-
  The later Life of Ephrem tells that the poet, prompted by a vision, traveled
  to Caesarea to see the great Basil. The two holy men had no common language,
  but they recognized each other in the Spirit. And Basil himself, the story
  says, ordained Ephrem a deacon. It is a story told with love for both men.
  But Basil's own writings never name Ephrem. They praise only an unnamed
  Syrian. Jerome, Palladius and Sozomen write of Ephrem, but none of them
  tells of a meeting. What is true beneath it is this. Ephrem's fame did
  reach the Greek church in his own century. A Greek historian tells of
  Basil's admiration of him. And Jerome and Palladius both call him a
  deacon of the church at Edessa, with no journey told.
telling: "Ephrem's fame reached the Greek church in his own century. Sozomen, a Greek historian of the next century, writes that Basil greatly admired him and was astonished at his learning. Basil later became bishop of Caesarea in Cappadocia. Palladius of Galatia and Jerome both name Ephrem a deacon of the church at Edessa.\n\nIn his own writings, Basil credits an explanation of Scripture to an unnamed Syrian. He says the Syrian knew little of worldly wisdom but much of the knowledge of the Truth.\n\nBasil never names him. Jerome, Palladius and Sozomen write of Ephrem, but none of them tells of a meeting. The meeting is a story of later tellers.\n\nThe later Life of Ephrem tells the story with love for both men. A vision prompted the poet to travel to Caesarea to see the great Basil. The two holy men had no common language, yet they recognized each other in the Spirit. And Basil himself, the Life says, ordained Ephrem a deacon."
absent_detail: The vision, the journey, the wordless recognition, and the ordination-by-Basil are the
  legend's own furniture. The genuine kernel (Basil's recorded admiration; the diaconate attested by Jerome
  and Palladius) stands apart from it.
modern_contrast: 'A modern reader might take this story either as literal biographical
  fact - an actual meeting between Basil and Ephrem - or dismiss the whole tradition
  once told that Basil never names his Syrian. This world''s own record does neither: it
  keeps the legend with its correction attached, and reads the story instead
  as evidence of how the later community wanted to bind its own teacher to a great
  bishop of the wider church.'
use_note:
  means: "A later Life says Basil made Ephrem a deacon, but Jerome and Sozomen tell of no such meeting."
  not_for:
    - "a claim that Ephrem and Basil met"
    - "a claim that Basil ordained Ephrem a deacon"
    - "an unprompted telling of this legend without its correction"
  years: {from: 340, to: 373}
  status: provisional
---
