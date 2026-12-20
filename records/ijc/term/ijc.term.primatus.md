---
id: ijc.term.primatus
world_id: imperial-juridical
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
- F1-E
- F3-T
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: ijc.source.athanasius-apologia-contra-arianos
  locus: "Apol. c. Ar. 21-35 (Julius's letter, 341; the custom for word to be written first to us; what we have received from the blessed Apostle Peter; npnf204 lines 23549-23587)"
  license: public-domain
- source_id: ijc.source.leo-letters
  locus: "Ep. XXVIII; Ep. CIV-CVI (Ep. CIV, the fellow-bishops who represented Leo withstood Anatolius, npnf212 lines 9123-9131)"
  license: public-domain
- source_id: ijc.source.leo-sermons
  locus: "Sermon III (his power lives and his authority prevails in his See; his dignity not abated even in so unworthy an heir; npnf212 lines 13440-13470); Sermon LXXXII"
  license: public-domain
- source_id: ijc.source.jerome-de-viris
  locus: "ch. 103 (Damasus \"had a fine talent for making verses\"; the notice names no inscription)"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - the bishop of Rome's authority, or why Rome claims special standing
  - participant says "pope," "papacy," or "papal authority" of this world
  - Damasus, Leo, or the Petrine texts
  - why one see would outrank another
  prefer_instead:
  - the question is really about Constantinople's own claim (presbeia instead)
relations:
- type: associated-with
  target: ijc.quote.a-fine-talent-for-making-verses
- {type: associated-with, target: ijc.term.communio}
- {type: associated-with, target: ijc.term.presbeia}
- {type: associated-with, target: ijc.term.tomus}
- {type: associated-with, target: ijc.term.homoousios}
- {type: associated-with, target: ijc.term.concilium}
- {type: associated-with, target: ijc.term.nea-rhome}
- {type: associated-with, target: ijc.term.martyrium}
plain_meaning: "Rome's claim to first standing among the churches. Rome held that what was given to Peter passed to each bishop who sat in his seat after him, so it guarded the claim as an inheritance and did not treat it as an honor others grant."
world_word: primatus
distortion_risk: high
false_friend:
- the developed medieval or modern papacy read back into this window
- mere seniority or honorary precedence with no binding force
senses:
  informational: 'Rome''s claim to first standing among the sees, grounded in Peter: what was given to
    Peter was given to whoever holds his seat after him. Julius asserted it in writing in 341, and Leo set
    it out at length. Leo''s Tome went to Chalcedon carrying the see''s own standing behind its words.'
  evidential: 'Julius''s letter is given by Athanasius. Leo''s letters and sermons are his own. Jerome tells
    that Damasus had a fine talent for verse. Not every church took the claim as settled. Canon 28 passed
    over the objection of Rome''s legates, so how the claim was received stayed a live contest.'
  personal: "To stand with Rome was to stand somewhere fixed while emperors and councils shifted. Felt from inside, that was the appeal of the claim: an anchor that no reigning court could move."
  translational: "Was there a pope? There was a bishop of Rome making a strong, contested claim to first authority. Whether that is already \"the papacy\" in the later sense is a question later tellers still argue over. What we tell is the ground both sides argue from."
quick_meaning: Rome's claim to lead all the churches, because Peter led first from there.
use_note:
  means: "Primatus is Rome's claim to first standing among the churches: what was given to Peter passes to each bishop who sits in his seat."
  not_for:
    - "a claim that this was already a developed office accepted by all"
    - "a claim that this was mere seniority or honorary precedence with no binding force"
  years: {from: 341, to: 451}
  status: provisional
---
