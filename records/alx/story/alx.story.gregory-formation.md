---
id: alx.story.gregory-formation
world_id: alexandria-catechetical
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-I
- F3-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: alx.source.gregory-address-to-origen
  locus: VI-XVI (anf06 from line 2288); V for the study of law and the journey that brought him to Origen (cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 2799-2909); XVIII for the address given in his teacher's presence (lines 4201-4204)
  license: public-domain
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: VI.30 (Origen at Caesarea; Gregory and Athenodorus stayed with him five years and were made bishops in the churches of Pontus; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 36568-36571 and 36676-36684)
  license: public-domain
- source_id: alx.source.jerome-de-viris
  locus: 65 (Gregory, bishop of Neocaesarea in Pontus, taught by Origen five years at Caesarea; he wrote a panegyric of thanks and gave it on his departure with Origen present; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 40775-40787)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - how someone was actually taught/formed
  - the teacher-student relationship
relations:
- type: associated-with
  target: alx.quote.gregory-spark
- type: illustrates
  target: alx.gravity.learning-formation
narrative_tier: 1
narrative_tier_justification: 'Tier 1 (documented historical narrative) at the narrative level: first-person
  testimony by the student himself, in a dated oration (c. 238, Nautin caveat carried on the source record).
  The epideictic genre idealizes but does not fabricate events.'
tellable_as: The student Gregory's own account of how Origen taught him. He gave it at his farewell.
text: 'Gregory set out to study law, and was brought instead to Origen. Later tellers say this was at Caesarea,
  that he stayed five years, and that he later became a bishop in Pontus. He tells it himself: the teacher did not begin with doctrines. He began like a farmer testing soil - questioning,
  digging, watching what the young man''s mind did under pressure. Logic first, to make thinking honest.
  Then the natural world, geometry, the stars - until the students'' wonder was trained. Then ethics,
  not as rules recited but as habits formed, the teacher''s own life teaching as well. Only then,
  theology - reading everything the philosophers and poets had said of God, with Scripture at the center.
  And under all of it, Gregory says, something else was happening: like a spark falling on his inmost
  soul, love was kindled - for the Word, and for this man who was the Word''s friend. He gave up law.
  When he finally had to leave, he called it being driven out of paradise.'
telling: "Origen did not begin with doctrines, Gregory says. He began like a farmer testing soil. He questioned young Gregory and dug into his mind to see what it did under pressure.\n\nGregory had set out to study law, and was brought instead to Origen. Later tellers say this was at Caesarea, and that he stayed five years. He tells how he was taught in a farewell speech of praise, given as he left, with Origen there to hear.\n\nLogic came first, to make thinking honest. Next came the natural world, geometry and the stars, until the students' sense of wonder was trained. Then came ethics, formed as habits, with the teacher's own life teaching as well. Only then came theology. They read everything the philosophers and poets had said of God, with Scripture at the center.\n\nUnder all of it, Gregory says, something else was happening. Love was kindled in his inmost soul, like a spark falling there. It was love for the holy Word, and for this man who was the Word's friend. Gregory gave up the law. When at last he had to leave, he called it being driven out of paradise."
absent_detail: Gregory describes the curriculum and the relationship, not daily logistics (fees, rooms,
  other students' names are absent). This is one gifted pupil's experience at Caesarea after the Alexandrian
  rupture - not the ordinary Alexandrian catechumen's, and a telling must not relocate it to Alexandria.
modern_contrast: >
  The 'love... kindled' language may read to a modern ear as romantic or
  erotic infatuation with a charismatic teacher. The story's own text is
  explicit about its object: the love is 'to the Holy Word... and to this man,
  His friend and advocate' - love of the Word first, with the teacher loved as
  its friend and messenger, the formation-love vocabulary of paideia rather
  than a romantic attachment.
use_note:
  means: "Gregory's farewell oration recounts how Origen led him through a staged curriculum and kindled his love for the Word, evidencing learning as formation."
  not_for:
    - "relocating the account to Alexandria or treating it as the ordinary Alexandrian catechumen's experience"
    - "reading the love kindled as romantic attachment to a teacher"
    - "supplying logistics such as fees, rooms, or other students"
    - "presenting the five-year stay or the Pontus homeland as Gregory's own report"
  years: {from: 233, to: 238}
  status: provisional
reading_card:
  setting: Gregory, later a bishop in Pontus, recalls in his farewell Address his study with Origen at Caesarea.
  source_says: Origen tested him like soil, then taught logic, natural science, ethics and at last theology.
    Love kindled for the Word and for Origen.
  historians_conclude:
    text: "The editors say the Address 'abounds with faults', yet is sincere and full of thanks. Gregory himself says some of it may be 'puerile or bordering on flattery'."
    confidence: Documented
  contributes: 'It shows learning as formation: a staged path carried by a relationship.'
  whose_view: One gifted pupil at Caesarea, not the ordinary Alexandrian catechumen.
  open: Fees, rooms and the names of fellow students go unmentioned.
  reads_differently_today: '''Love kindled'' is not romance. Its object is the Holy Word first, and the
    teacher as the Word''s friend.'
  sources:
    setting: alx.source.gregory-address-to-origen; alx.source.eusebius-historia-ecclesiastica VI.30 (npnf201 lines 36568-36571, 36676-36684); alx.source.jerome-de-viris 65 (npnf203 lines 40775-40787)
    source_says: alx.source.gregory-address-to-origen, Address VI-IX, XIII, anf06 from line 2288; alx.gravity.learning-formation,
      sources
    historians_conclude: "anf06 editor's introduction (lines 763-772: 'abounds with faults'; 'evident sincerity and heartfelt gratitude'); Gregory's own words in the Address (lines 4208-4212: 'puerile or bordering on flattery')"
    contributes: alx.gravity.learning-formation; alx.term.didaskalos
    whose_view: alx.story.gregory-formation, absent_detail; Build/worlds/alx/Doc_02_Source_Ecology.md
      §3.6
    open: alx.source.gregory-address-to-origen, confidence.divergence_note; alx.story.gregory-formation,
      absent_detail
    reads_differently_today: alx.story.gregory-formation, modern_contrast
---
