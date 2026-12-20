---
id: ijc.term.communio
world_id: imperial-juridical
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
- F4-I
- F5-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: ijc.source.leo-letters
  locus: "Ep. XXVIII and CIV-CVI (communion-standing as the operative category); Ep. LXXX.2 (npnf212 lines 8047-8083), penitent bishops received back into full communion, which must neither be harshly withheld nor rashly granted"
  license: public-domain
- source_id: ijc.source.ambrose-epistles
  locus: "Ep. LI (exclusion from the offering as episcopal leverage); LI.13 (npnf210 lines 44179-44186), Ambrose dares not offer the sacrifice if the emperor means to be present"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - what "excommunicated" or "in communion" meant in this world
  - how a bishop's authority was actually enforced
  - a specific dispute's mechanics (Damasus and Ursinus, the Canon 28 refusal, the exclusion of an emperor)
  prefer_instead:
  - the question is about the Eucharist as sacramental rite rather than communion as standing with a see
relations:
- {type: associated-with, target: ijc.term.primatus}
- {type: associated-with, target: ijc.term.haeresis}
- {type: associated-with, target: ijc.term.presbeia}
- {type: associated-with, target: ijc.term.imperator-intra-ecclesiam}
- {type: associated-with, target: ijc.term.tomus}
- {type: associated-with, target: ijc.term.basilica}
plain_meaning: 'Communion as standing. To be in communion with a church is to stand where it stands - at its altar,
  and inside its recognition. To be cut off is a public fact with real force.'
world_word: communio
distortion_risk: medium
false_friend:
- communion as only the private reception of the bread and cup
- a merely social or emotional sense of fellowship
senses:
  informational: 'A working mechanism of church authority in this world: claims bind through who is
    received into fellowship and who is placed outside it. Whole sees, whole regions, and once an emperor
    himself stood inside or outside communion, and the difference carried real force.'
  evidential: "Leo teaches the word in his letters again and again. He writes that communion with Rome must not be harshly withheld or rashly granted. Ambrose's letter to Theodosius shows a bishop who would not offer the sacrifice with an emperor present, as real leverage. So we show it from both sides: given back to bishops who repent, and held back from an emperor."
  personal: "To be put outside meant losing the altar and the other churches' recognition at once. We see men writing long letters to avoid it or undo it. That shows how much it weighed. The same recognition also tied far-apart congregations together."
  translational: "\"Excommunication\" here is not a private note on a membership list. It is closer to losing your standing as a citizen. Recognition made claims real. It was still a sacramental fact."
quick_meaning: Standing with a church - to be received at its altar and counted as its own, or cut off from both.
use_note:
  means: "Communion is standing: to be in communion with a church is to stand at its altar and in its recognition; being cut off is public."
  not_for:
    - "a claim that communion meant only the private reception of the bread and cup"
    - "a claim that communion meant a merely social or emotional fellowship"
  years: {from: 312, to: 451}
  status: provisional
---
