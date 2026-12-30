---
id: alx.story.origen-demetrius
world_id: alexandria-catechetical
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells:
- F6-I
- F3-I
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: VI.8, VI.23-26 (HIGH-risk screen applied); VI.8.4-5 (Demetrius accused him bitterly and included
    those who raised him to the presbyterate; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml,
    lines 33217-33233); VI.23.4 (ordained in Caesarea on the way through Palestine; the decisions of church
    leaders left for the Defense; same file, lines 35955-35963); VI.26 (removed to Caesarea, leaving the
    school to Heraclas; same file, lines 36327-36335)
  license: public-domain
- source_id: alx.source.jerome-de-viris
  locus: De viris illustribus 54 (ordained by Theoctistus and Alexander, he offended Demetrius, who wrote
    everywhere to injure his reputation; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines
    40533-40538)
  license: public-domain
- source_id: alx.source.origen-comm-john
  locus: Commentary on John VI.1 (the storm in Alexandria; brought out of Egypt;
    cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 24727-24734)
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - church conflict and failure, honestly told
  - teacher vs office authority
relations:
- type: associated-with
  target: alx.force.origen-demetrius-conflict
- type: illustrates
  target: alx.gravity.teacher-bishop-tension
- type: associated-with
  target: alx.story.origen-daring-deed
narrative_tier: 2
narrative_tier_justification: Tier 2 (collected traditional material) for the structural facts (the departure,
  the bitter accusation, the disruption - Widely Accepted); the particulars are Eusebius-mediated at HIGH author-gravity
  risk and are told here at structural level only, per the standing screen.
tellable_as: the remembered rupture between the city's renowned teacher and its bishop
text: >-
  For years the teacher and the bishop held together. Demetrius governed the
  church, Origen taught, and the school's fame filled the city. The break came
  into the open with an ordination. Traveling through Palestine, Origen was ordained a
  presbyter by the bishops there, and this offended Demetrius. Demetrius
  accused him bitterly, and those who had ordained him too. Origen left
  Alexandria for Caesarea, around his forty-sixth year, and left the school in
  the city to Heraclas. The church kept both memories: the office that had to
  be honored, and the teacher. Origen later wrote of a storm in Alexandria,
  and of being brought out of Egypt. Demetrius we hear only through others.
  What remains is the wound itself.
telling: "For years the teacher and the bishop held together. Demetrius governed our church and Origen taught, and the fame of the school filled the city.\n\nMost of what we know of what came next comes from Eusebius. He admired Origen, and he was hostile to the memory of Demetrius.\n\nThe break came into the open with an ordination. On a journey through Palestine, Origen was ordained a presbyter by the bishops there. This offended his own bishop. Demetrius accused him bitterly, and those who had ordained him too.\n\nAround his forty-sixth year, Origen left Alexandria for Caesarea. He left the school in the city to Heraclas.\n\nThe church kept both memories, the office that had to be honored and the teacher. Origen wrote later of a storm in Alexandria, and of being brought out of Egypt. Demetrius we hear only through others. Eusebius says church leaders gave rulings on the matter, but he wrote of them in another book."
absent_detail: We have most particulars through Eusebius's selection, and he is an interested
  narrator (an admirer of Origen, hostile to Demetrius's memory). Eusebius blames Demetrius's human weakness,
  and Jerome his rage; both take Origen's side, and this telling deliberately does not settle either man's
  motives. Eusebius wrote of the church leaders' rulings in another book, not in his History.
modern_contrast: >
  A modern reader may reach for a 'persecuted genius vs. jealous institution'
  frame, or its mirror image, 'rogue teacher rightly reined in by legitimate
  authority.' This world's own telling (see alx.gravity.teacher-bishop-tension)
  holds both authorities as real and the wound as real on both sides - not a
  hero/villain story, a held and unresolved tension the world never settled.
use_note:
  means: "After Origen was ordained in Palestine by the bishops there, Demetrius accused him bitterly and Origen left Alexandria for Caesarea, evidencing a rupture inside the household."
  not_for:
    - "casting it as persecuted genius against a jealous institution or as a rogue teacher rightly reined in"
    - "narrating either man's motives as settled fact"
    - "quoting the church leaders' rulings on Origen as if we had them"
  years: {from: 231, to: 234}
  status: provisional
reading_card:
  setting: Eusebius, Church History VI, on why Origen left Alexandria.
  source_says: Palestinian bishops ordained Origen presbyter; Demetrius attacked him. About 231 Origen
    moved to Caesarea, leaving the school to Heraclas.
  historians_conclude:
    text: "Eusebius names one charge, the boyhood deed. He links the break to Origen's ordination in Palestine. McGiffert, the editor, adds that later writers show a charge of false teaching."
    confidence: Widely Accepted
  contributes: It shows the teacher-bishop tension breaking open.
  whose_view: Eusebius admired Origen; Demetrius we hear only through others.
  open: The tellers who give motives take Origen's side, and Eusebius does not set out the rulings here.
  reads_differently_today: Not a persecuted genius against a jealous institution, nor a rogue teacher
    reined in. Both authorities were real, and the wound was real on both sides.
  complicated_by:
  - alx.quote.demetrius-accused-him-bitterly
  sources:
    setting: alx.source.eusebius-historia-ecclesiastica, HE VI.8, VI.23, VI.26
    source_says: alx.source.eusebius-historia-ecclesiastica, HE VI.8.4 and VI.26, npnf201 lines 33218-33224,
      36325-36335
    historians_conclude: "npnf201 HE VI.8.4-5 (lines 33217-33233); McGiffert, note 'Origen and Demetrius' (lines 51969-52090)"
    contributes: alx.gravity.teacher-bishop-tension; alx.gravity.learning-formation; alx.force.origen-demetrius-conflict
    whose_view: alx.story.origen-demetrius, absent_detail
    open: alx.story.origen-demetrius, absent_detail; Build/worlds/alx/Doc_05_Ecological_Reconstruction.md
      §4 construction note
    reads_differently_today: alx.story.origen-demetrius, modern_contrast
---
