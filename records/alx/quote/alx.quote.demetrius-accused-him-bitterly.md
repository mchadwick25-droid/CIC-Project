---
id: alx.quote.demetrius-accused-him-bitterly
world_id: alexandria-catechetical
record_type: quote
schema_version: 2
status: ready
register: etic
canon_cells:
- F3-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented as Eusebius's narrative in the standard English of the NPNF Eusebius volume, read directly at the sections cited. Eusebius is a partisan for Origen and against Demetrius; the motive he assigns - 'overcome by human weakness' - is his reading, not a report.
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: "Church History VI.8.4-5 (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 33217-33233)"
  license: public-domain
text: >-
  But soon afterward, seeing that he was prospering, and becoming great and distinguished among all men, the same Demetrius, overcome by human weakness, wrote of his deed as most foolish to the bishops throughout the world. But the bishops of Cesarea and Jerusalem, who were especially notable and distinguished among the bishops of Palestine, considering Origen worthy in the highest degree of the honor, ordained him a presbyter. Thereupon his fame increased greatly, and his name became renowned everywhere, and he obtained no small reputation for virtue and wisdom. But Demetrius, having nothing else that he could say against him, save this deed of his boyhood, accused him bitterly, and dared to include with him in these accusations those who had raised him to the presbyterate.
modern_rendering: >-
  But soon after, this same Demetrius saw that Origen was doing well and
  growing great and honored by all. Overcome by human weakness, he wrote to
  bishops all over the world and called Origen's deed most foolish. But the
  bishops of Caesarea and Jerusalem, the most notable and respected bishops in
  Palestine, judged Origen fully worthy of the honor. They ordained him a
  presbyter. After that his fame grew greatly and his name became known
  everywhere, and he won no small name for virtue and wisdom. But Demetrius
  had nothing else he could say against him except this deed of his boyhood.
  He accused him bitterly, and he even dared to include in these charges the
  men who had made him a presbyter.
speaker_or_author: Eusebius of Caesarea, Church History VI.8
license: verbatim
modern_lens_note: >-
  The failure recorded here is INTERNAL and it is a bishop's: not persecution from outside, but the head of the Alexandrian church turning on the teacher he had promoted, and doing it by circular letter to bishops everywhere. 'This deed of his boyhood' is Origen's self-castration, which the same Demetrius had first praised - Eusebius says so four sentences earlier. And this is the church's own standard history saying it, not a hostile source: the tradition kept the record of its own rupture and kept both men in it.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks how this world handled its own leaders' failures"
  - "participant asks whether the tradition hid conflict between its teachers and its bishops"
  - "participant asks why Origen left Alexandria"
relations:
- type: associated-with
  target: alx.dw.church-failure
use_note:
  means: "Eusebius, in Church History VI.8, reports that Bishop Demetrius turned on Origen, accusing him and the Palestinian bishops who ordained him presbyter."
  not_for:
    - "Demetrius's motive of 'human weakness' as fact rather than the partisan Eusebius's reading"
    - "Alexandria's own voice, when the narrator is Eusebius of Caesarea"
    - "a claim that outside persecution, rather than his own bishop, drove Origen from Alexandria"
  years: {from: 231, to: 232}
  status: reviewed
reading_card:
  setting: Eusebius of Caesarea, writing decades later, on Bishop Demetrius and Origen.
  source_says: Demetrius first praised Origen's youthful act. When Origen grew famous, he denounced it
    to bishops everywhere and accused those who ordained him.
  historians_conclude:
    text: "Eusebius says Demetrius, 'overcome by human weakness', turned on Origen. His only charge was the boyhood deed. McGiffert thinks the blame for jealousy may be too harsh. Later writers, he says, add a charge of false teaching."
    confidence: Contested
  contributes: It shows the teacher-bishop tension as a rupture inside the church.
  whose_view: 'Eusebius admired Origen and disliked Demetrius''s memory: an outsider''s partisan account.'
  open: Demetrius's side and the synod documents are lost; 'human weakness' is Eusebius's reading.
  reads_differently_today: 'The failure is inside the church: its head turning on the teacher he promoted.
    ''This deed of his boyhood'' is Origen''s self-castration, which Demetrius first praised.'
  complicated_by:
  - alx.story.origen-demetrius
  sources:
    setting: 'alx.source.eusebius-historia-ecclesiastica; Build/worlds/alx/Doc_02_Source_Ecology.md §3.6
      (Eusebius: writes decades after Origen)'
    source_says: alx.source.eusebius-historia-ecclesiastica, HE VI.8.3-5, npnf201 lines 33210-33233
    historians_conclude: "npnf201 HE VI.8.4-5 (lines 33217-33233); McGiffert, note 'Origen and Demetrius' (lines 51969-52090)"
    contributes: alx.gravity.teacher-bishop-tension; alx.force.origen-demetrius-conflict
    whose_view: alx.story.origen-demetrius, absent_detail; Build/worlds/alx/Doc_02_Source_Ecology.md §3.6
    open: alx.story.origen-demetrius, absent_detail; alx.quote.demetrius-accused-him-bitterly, use_note.not_for
    reads_differently_today: alx.quote.demetrius-accused-him-bitterly, modern_lens_note
---
Opened for F3-P, served by alx.dw.church-failure alone, which cites "VI.8 (the rupture)"
for its opening claim - the greatest teacher driven out by his own bishop - and could not show it.

Registered ETIC, unlike alx.quote.dionysius-nepos and alx.quote.dionysius-plague, which come through
the same volume: there the speaker is Alexandria's own bishop and Eusebius is only the carrier; here
the voice narrating Alexandria's failure is Eusebius's own.
