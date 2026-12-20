---
id: alx.term.didaskalos
world_id: alexandria-catechetical
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
- F3-T
confidence:
  citation_specificity: B
  verification_state: named-not-rechecked
  evidentiary_weight: corroborating
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: alx.source.gregory-address-to-origen
  locus: (whole)
  license: public-domain
- source_id: alx.source.clement-stromateis
  locus: I, VI, VII
  license: public-domain
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: "VI.3 (later tellers say of Origen that his manner of life was as his doctrine, and his doctrine as his life, and that the catechetical school was entrusted to him alone by Demetrius, who presided over the church; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32779-32786, 32796-32798)"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - what makes a teacher authoritative in this world, or how teaching here differs from delivering
    information
  - Clement or Origen as teachers, and what kind of authority they carried
  prefer_instead:
  - asking primarily about the bishop's formation function (retrieve alx.term.episkopos)
  - asking about catechesis as the process a teacher guides, rather than the teacher's own authority
relations:
- type: tension-with
  target: alx.term.episkopos
- type: associated-with
  target: alx.term.catechetical-school
plain_meaning: A teacher whose authority rests on visible wisdom, not a title.
world_word: didaskalos
false_friend:
- a credentialed expert who transmits information
- an appointed office, like a modern faculty position
senses:
  informational: The question asked of a teacher here was not only who appointed them, but what they
    had become. The community looked to see, in how they lived, whether formation had done its work in
    them. That visible wisdom was the ground of their authority.
  evidential: Gregory Thaumaturgus describes, from the student's own side, what a genuine teacher gave
    him - not opinions to memorize but a way of perceiving; Clement's account of the mature believer as
    teacher rests on the same visible-wisdom ground.
  personal: "A student who was truly taught had not just collected facts. They had begun to see, because they were there while someone else saw."
  translational: "Isn't a teacher just someone with more knowledge at the front of a classroom? This world placed a teacher's authority elsewhere: in what the community could see the teacher had become, not in credentials or a title."
quick_meaning: A teacher whose authority rests on visible wisdom, not a title.
distortion_risk: high
use_note:
  means: "A didaskalos was a teacher whose authority rested on the wisdom the community could see in them, not on appointment or title alone."
  not_for:
    - "describing a teacher's authority as resting on credentials or appointment alone"
    - "claiming the teacher outranked the bishop"
    - "asserting a chartered school behind the title"
  years: {from: 180, to: 238}
  status: provisional
---
