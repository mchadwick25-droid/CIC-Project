---
id: alx.dw.empire
world_id: alexandria-catechetical
record_type: doctrinal_witness
schema_version: 2
status: draft
register: emic
canon_cells:
- F3-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    The martyrdoms, the exiles and the emperors who ordered them are well attested. Why each exile was
    ordered is known mostly from Athanasius and his allies, who write as a party to the quarrel. The
    charges of violence against him came from rivals, and he denied them.
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: VI.1, VI.2.12-13 (Leonides), VI.40 (Dionysius), IX.6.2 (Peter) (npnf201 lines 32395-32460, 32608-32614, 37640-37665, 47990-48000)
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: "Festal Index VIII, XI, XXIX, XXXV, XXXVII (npnf204 lines 64140-64162, 64175-64190, 64353-64370, 64420-64435, 64445-64460)"
  license: public-domain
- source_id: alx.source.athanasius-apologia-contra-arianos
  locus: 18 (the grain for widows), 59-60 (the emperor's threat; the charges), 87 (the grain charge and exile) (npnf204 lines 22750-22775, 24825-24860, 26115-26130)
  license: public-domain
- source_id: alx.source.athanasius-historia-arianorum
  locus: 33 (persuasion, not swords); 64 (memory of the persecution) (npnf204 lines 38846-38862, 40056-40066)
  license: public-domain
- source_id: alx.source.socrates-historia-ecclesiastica
  locus: I.8-9 (the exile of Arius; the decree against his books) (npnf202 lines 2963-2966, 3378-3386)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when: []
  prefer_instead:
  - "participant asks about the year no Festal Letter went out - retrieve alx.quote.no-festal-letter-was-written"
text: >-
  The emperor's favour brought us help and harm together. Before it, danger came and went. Under Severus,
  Origen's father was beheaded and the family lost its property. Our bishop Dionysius was hunted under
  Decius, and later our bishop Peter was seized without warning and beheaded. Athanasius heard about that
  last persecution from older men who passed the story on.

  Then the emperor became our patron. The state gave grain for poor widows, and our bishop saw that they
  received it. But the emperor who called the bishops to Nicaea also sent Arius into exile, and he ordered
  death for anyone caught hiding Arius's books.

  Soon the same power turned on us. Athanasius was driven from his church five times, under four emperors,
  and the reasons were not all the same. Constantine was told that he had threatened to hold back Constantinople's grain.
  Constantius favoured the enemies of Nicaea, and rival bishops were brought in by force. Julian
  worshipped the old gods, and Valens drove Athanasius out once more.

  While he was in hiding, Athanasius wrote that truth is preached by persuasion and not with swords. His
  rivals said that he had used violence himself, which he denied. So we do not say that a pure church was
  spoiled, or that an emperor saved us. We were glad of the peace, and we also suffered from the power
  that gave it.
positions:
- Before the peace, danger was real but not constant, and it reached teachers, families and bishops.
- The emperor's power helped the church. It struck Arius first, and then Athanasius.
- Four emperors drove Athanasius out, five times in all. Nicaea was not always the reason.
tensions:
- Athanasius's praise of persuasion vs the force used against Arius after Nicaea
- gratitude for peace vs the harm done by the power that gave it
relations:
- type: associated-with
  target: alx.quote.no-festal-letter-was-written
use_note:
  means: "Imperial favor brought Alexandria's church both help and force, used first against Arius and then against Athanasius, who was driven out five times under four emperors."
  not_for:
    - "a simple story of a pure church corrupted by Constantine"
    - "a claim that church and empire simply merged"
    - "a claim that every exile of Athanasius was a punishment for defending Nicaea"
    - "a claim that Athanasius's account of his rivals is neutral"
  years: {from: 202, to: 373}
  status: provisional
---
