---
id: alx.term.christ
world_id: alexandria-catechetical
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- C-I
- C-T
confidence:
  citation_specificity: B
  verification_state: named-not-rechecked
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: alx.source.clement-stromateis
  locus: "I.5; V.6 (the worthiest chosen to be high priests, and those elected to the kingly office and to prophecy anointed; cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 41928-41930)"
  license: public-domain
- source_id: alx.source.origen-comm-john
  locus: "I; I.30 (anointing a symbol of entering on the kingship and sometimes the priesthood; it is as a man, in respect of his soul, that he is Christ, and king in respect of the divine in him; cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 21720-21742)"
  license: public-domain
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: "I.3.7-9 (priests, kings and prophets anointed as types; the true Christ the only high priest of all, the only King of every creature, and the Father's only supreme prophet of prophets; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 7479-7500)"
  license: public-domain
- source_id: alx.source.clement-paidagogos
  locus: "I.7 (our Instructor is the holy God Jesus, the Word, who is the guide of all humanity; cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 19998-20000)"
  license: public-domain
- source_id: alx.source.athanasius-de-incarnatione
  locus: 1-3, 54
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - Christ used as though it were Jesus's surname, or asked what the title itself means
  - how Christ's death and resurrection connect to the soul's formation
  prefer_instead:
  - asking about the Son's status as fully God specifically (retrieve alx.term.son-of-god)
  - asking about Scripture as the Word's living address (retrieve alx.term.word-of-god)
relations:
- type: associated-with
  target: alx.term.son-of-god
- type: associated-with
  target: alx.term.word-of-god
plain_meaning: "Not a surname added to Jesus, but a confession: the Anointed One, sent by God."
world_word: the Christ
false_friend:
- Christ used as Jesus's last name
- a vague title of general holiness
senses:
  informational: "In Israel the high priests were anointed, and so were those chosen to be kings and prophets. Origen calls anointing a sign of entering on kingship, and sometimes on priesthood. He says Jesus is the Christ as a man, in his human soul, and King by the divine in him. Eusebius, a later teller, calls him the only high priest, the only King, and the chief prophet of the Father."
  evidential: Clement reads Christ as the one the whole scriptural and philosophical inquiry was moving
    toward; Origen reads the Christ as the Logos made man,
    Christ in his human soul and King by the divine in him, meeting each soul according to its need;
    Athanasius reads Christ's death and resurrection as what actually reverses sin and death.
  personal: "The catechumen was formed toward a person, not an idea. That person was confessed as the Anointed One. Clement calls Jesus our Instructor. He is the Word who guides all people."
  translational: "Isn't \"Christ\" just how Jesus's name is usually said in full? This world heard a confession staked on a claim: that this is the Anointed One, sent by God, and that a life is now organized around him, not merely informed about him."
quick_meaning: "Not Jesus's last name. It is the confession that he is the Anointed One."
distortion_risk: high
use_note:
  means: "Christ was a confession that Jesus is the Anointed One, sent by God, and not a surname."
  not_for:
    - "treating Christ as Jesus's surname"
    - "reducing it to a vague title of general holiness"
    - "presenting Clement, Origen, and Athanasius as holding one identical reading of Christ"
  years: {from: 180, to: 373}
  status: provisional
---
