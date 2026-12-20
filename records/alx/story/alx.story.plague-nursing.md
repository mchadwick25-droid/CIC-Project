---
id: alx.story.plague-nursing
world_id: alexandria-catechetical
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells:
- F5-I
- F6-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: 'VII.22 (npnf201 lines 41084-41127, reaching the bodies of the saints taken up in open hands at lines 41111-41112
    (§9) and the pagan contrast, ''deserted those who began to be sick, and fled from their dearest
    friends,'' at lines ~41120-41122 (§10)); VII.22.7-8 for serving the sick in Christ and a death that seemed to lack nothing of martyrdom (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 41084-41110)'
  license: public-domain
- source_id: alx.source.dionysius-extant-fragments
  locus: 'the plague letter; tending the sick for their healing in Christ, and a death that came in nothing beneath martyrdom
    (cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 11484-11521)'
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - sickness, death, plague, care for the dying
  - how the community treated outsiders' judgment
relations:
- type: associated-with
  target: alx.quote.dionysius-plague
narrative_tier: 1
narrative_tier_justification: 'Tier 1 (documented historical narrative): a contemporary bishop''s own
  festal letter, quoted verbatim by Eusebius (HE VII.22) - first-person community testimony from within
  the events, Eusebius''s strong mode (document quotation, not construction).'
tellable_as: A true account from Bishop Dionysius's own letter. He wrote it while the plague was still raging.
text: 'By about the Easter of 263 a great sickness had come to Alexandria, and every house had its dead. Dionysius,
  the bishop, wrote to the churches at festival time. He
  wrote that most of the brothers and sisters had not run: they visited the sick without fear, tended
  them day after day, and served them in Christ. Many caught the sickness from those they nursed and died
  of it - and he wrote that they died most joyfully, as if drawing their neighbors'' pain onto themselves.
  The pagans, he said in the same letter, thrust away their own sick at the first sign of illness and
  fled even from their dearest. The church buried its dead with open hands.'
telling: "By about the Easter of 263 a great sickness had come to Alexandria, and every house had its dead. Our bishop Dionysius wrote to the churches at festival time, while the plague still raged.\n\nMost of the brothers and sisters did not run, he wrote. They visited the sick without fear, tended them day after day and served them in Christ.\n\nMany caught the sickness from those they nursed, and they died of it. He wrote that they died most joyfully, as if drawing their neighbors' pain onto themselves. Our church buried its dead with open hands.\n\nIn the same letter, he said the pagans thrust away their own sick at the first sign of illness, and fled even from their dearest."
absent_detail: Dionysius names no one among the dead. He gives no count of the dead, and he does not name
  the disease. His letter contrasts the community's conduct with 'the heathen'. That contrast is a bishop's
  frame, written for his own churches.
modern_contrast: >
  A modern reader may hear this as an early instance of secular public-health
  volunteering or humanitarian aid. Dionysius tells the nursing
  as witness, not philanthropy. He says they served the sick in
  Christ, and died with them most joyfully. Such a death, he says, seemed to
  lack nothing of martyrdom. It was not a charitable program pursued for its
  own sake.
use_note:
  means: "Dionysius's own letter says most Alexandrian Christians nursed plague victims fearlessly, many dying of it, evidencing care given as witness rather than philanthropy."
  not_for:
    - "presenting it as secular humanitarian aid or a charitable program"
    - "sharpening Dionysius's rhetorical contrast with the heathen"
    - "giving numbers, names, or the disease's identity"
  years: {from: 262, to: 263}
  status: provisional
reading_card:
  setting: Dionysius, bishop of Alexandria, writing before Easter during a plague; Eusebius quotes him.
  source_says: Most Christians nursed the sick, and carried, washed and dressed the dead, while the heathen
    cast out their own.
  historians_conclude:
    text: "Eusebius quotes the letter in the bishop's own words. The editor dates it just before Easter of 263. He says it seems not to be a regular festal letter."
    confidence: Documented
  contributes: It shows care as witness, a death that seemed 'to lack nothing of martyrdom'.
  whose_view: A bishop praising his own flock; the pagan contrast is his frame.
  open: Dionysius names no one, gives no count of the dead, and does not name the disease.
  reads_differently_today: Not secular aid or a charity program. The letter calls it serving the sick in
    Christ.
  sources:
    setting: alx.source.eusebius-historia-ecclesiastica, HE VII.22.1, npnf201 lines 41017-41030
    source_says: alx.source.eusebius-historia-ecclesiastica, HE VII.22.4-10, npnf201 lines 41047-41110
    historians_conclude: "npnf201 HE VII.22, editor's note (lines 41020-41036); letter, sections 2-10 (lines 41040-41127)"
    contributes: alx.term.martys; alx.term.agape
    whose_view: alx.story.plague-nursing, absent_detail
    open: alx.story.plague-nursing, absent_detail
    reads_differently_today: alx.story.plague-nursing, modern_contrast
---
