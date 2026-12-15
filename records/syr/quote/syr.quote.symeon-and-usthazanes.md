---
id: syr.quote.symeon-and-usthazanes
world_id: syriac-edessa-nisibis
record_type: quote
schema_version: 2
status: ready
register: emic
voice: analytic
canon_cells:
- F3-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented as Sozomen's report, written in Constantinople in the 440s about Persian events of the 340s. He is a Roman-side historian describing a persecution beyond the frontier, and the account is shaped as martyrdom narrative.
sources:
- source_id: syr.source.sozomen-historia-ecclesiastica
  locus: "Ecclesiastical History II.9, on Sapor's persecution (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 28873-28877)"
  license: public-domain
text: >-
  When, in course of time, the Christians increased in number, and began to form churches, and appointed priests and deacons, the Magi, who as a priestly tribe had from the beginning in successive generations acted as the guardians of the Persian religion, became deeply incensed against them.
modern_rendering: >-
  As time went on, the Christians grew in number. They began to form churches, and they
  appointed priests and deacons. The Magi were a priestly tribe. From the beginning,
  generation after generation, they had acted as guardians of the Persian religion. They
  became deeply angry at the Christians.
speaker_or_author: Sozomen, Ecclesiastical History
license: verbatim
modern_lens_note: >-
  The cause given is institutional visibility, not belief: what provoked the Magi was churches being built and clergy appointed. For a world living under Persian rule rather than Roman, being organized was itself the danger - which is the opposite of the imperial-church story a reader may be carrying over from the West.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks what outsiders or rulers thought of these people"
  - "participant asks whether they were persecuted and why"
  - "participant asks how they got along with the empire they lived under"
relations:
- type: associated-with
  target: syr.dw.outsiders-empire
use_note:
  means: "Sozomen, a later Greek historian writing in Constantinople, reports that the Persian magi turned against Christians once they multiplied, formed churches, and appointed priests and deacons."
  not_for:
    - "an eyewitness or Persian account rather than a Roman-side historian's martyrdom narrative"
    - "a claim that the source names Christian belief alone, rather than visible organization, as the provocation"
    - "a precise date or death toll for Shapur's persecution"
  years: {from: 340, to: 349}
  status: reviewed
---
This quote serves F3-E; syr.dw.outsiders-empire alone grounds that cell, citing this exact chapter
for "the accusation against Symeon".

The sentence quoted is the cause rather than the martyrdom that follows, because the cell asks what
outsiders said and this is the source's own account of why they said it.

The quote runs the full sentence, through its last two words ("against them"), rather than stopping
after "incensed"; the next sentence (a separate point about the Jews' own reaction) still correctly
stops where it did.
