---
id: alx.term.catechetical-school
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
  formation_confidence: Contested
  divergence_note: The institutional form behind the Alexandrian teaching tradition (a formal school
    with a continuous succession of heads, versus a looser teaching tradition later formalized by
    Eusebius) is genuinely disputed among historians; this record states the contest rather than
    resolving it, per the old system's own governed-contest treatment.
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: V-VI; V.10 (a school of sacred learning established in ancient times, "as we have been informed", and "They say" of Pantaenus; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 28561-28578)
  license: public-domain
- source_id: alx.source.clement-stromateis
  locus: "(whole)"
  license: public-domain
- source_id: alx.source.gregory-address-to-origen
  locus: "(whole)"
  license: public-domain
- source_id: alx.source.socrates-historia-ecclesiastica
  locus: IV.23 (Socrates quotes Evagrius's The Gnostic naming the great and enlightened teacher Didymus; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13636-13672); IV.25 (Didymus praised for his learning and as a bulwark of the faith, with no word of a school; lines 13797-13850)
  license: public-domain
- source_id: alx.source.palladius-lausiac-history
  locus: "IV (Didymus the blind author, who interpreted the Old and New Testament; cic/texts/palladius_lausiac-history_clarke1918.txt, line 211)"
  license: public-domain
- source_id: alx.source.jerome-de-viris
  locus: "109; also 38, 54 and 69 (Clement led the school after Pantaenus; Origen made Heraclas his assistant in the school for catechetes; Dionysius had charge of the catechetical school under Heraclas; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 40245-40252, 40538-40543, 40838-40844; 109 at lines 41448-41466 names no school)"
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - whether the Alexandrian catechetical school was a real, formal institution
  - the succession of teachers from Pantaenus through Clement, Origen, and Didymus
  prefer_instead:
  - asking what studying under a teacher was like, rather than the institutional question (retrieve
    alx.term.didaskalos)
  - the teacher's own record has already surfaced this contest in the current turn
relations:
- type: associated-with
  target: alx.term.didaskalos
plain_meaning: What our writings show well is the teachers and students. That it was a formal school
  rests almost entirely on Eusebius.
world_word: the didaskaleion
false_friend:
- a settled historical institution, like an ancient university with a founding date
- an official position with named, dated office-holders
senses:
  informational: "The community remembered a line of teachers. It ran from Pantaenus to Clement and Origen, then to Heraclas and Dionysius. The community valued that handing-on enough to keep the names. Was there a formal school, with an office and a line of heads, behind that memory? The community did not stop to settle that."
  evidential: "Eusebius wrote generations later. He is the main witness for a line of heads, and for its start he leans on what he was told. Clement and Gregory Thaumaturgus show the bond of teacher and student itself, apart from any claim about a school. Eusebius does not place Didymus in the line. Socrates, Palladius and Jerome praise Didymus for his learning. Evagrius, in words Socrates gives, calls him a great and enlightened teacher. None of the three names him head of the school."
  personal: "A student who found a teacher with visible wisdom, and read Scripture beside that teacher, was truly being taught. This held whatever the answer to the question of a formal school."
  translational: "Wasn't the \"Catechetical School\" a real university, with a founding date and a faculty? Our writings show less. They show teachers, students, and a remembered line of names. Whether a formal school stood behind them is still argued."
quick_meaning: Real teachers and real students. That it was a formal school rests almost entirely on Eusebius.
distortion_risk: high
use_note:
  means: "What we know well is a remembered line of teachers and students in Alexandria, while that a formal school stood behind it rests almost entirely on Eusebius."
  not_for:
    - "calling it an established ancient university with a founding date or a faculty"
    - "naming continuous, dated office-holders of the school"
    - "taking Eusebius's tidy succession as established, or reading Eusebius as vouching for Didymus's place in it"
  years: {from: 180, to: 398}
  status: provisional
---
