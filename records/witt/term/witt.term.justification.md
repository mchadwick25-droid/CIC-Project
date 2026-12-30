---
id: witt.term.justification
world_id: lutheran-wittenberg-and-its-congregations
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-I
- C-I
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Documented that both wordings occur in our own texts (''imputes for righteousness''
    and ''the making of a righteous man''); Contested how the two relate, which our own texts hold together
    on purpose rather than resolve. [CT], both contest types (meaning within its historical context;
    relationship to present-day traditions) given full contested_claim treatment at B-6:
    witt.contested.justification-accounted-and-made. No secondary source is rowed in the Source Registry
    for either contest, and per Doc_06 SS2 the tag does not reach runtime vocabulary on Doc_06''s word
    alone; the contested_claim record carries that same limit forward rather than resolving it, and does
    not characterize any present-day tradition''s reading. No longer parked.'
sources:
- source_id: witt.source.luther-treatise-on-christian-liberty
  locus: Christian Liberty
  license: public-domain
- source_id: witt.source.luther-on-the-bondage-of-the-will
  locus: Bondage of the Will (OCR-degraded), the 'grand hinge' remark to Erasmus
  license: public-domain
- source_id: witt.source.melanchthon-augsburg-confession
  locus: the Augsburg Confession IV, XX -- 'this faith God imputes for righteousness in His sight'
  license: public-domain
- source_id: witt.source.melanchthon-apology-of-the-augsburg-confession
  locus: the Apology IV -- both wordings held together on purpose; 'For Scripture speaks in both ways' (melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 1079-1091); 'the merits of another, namely, of Christ' (lines 8685-8687)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - justification, or to be justified
  - the chief topic of our doctrine
  - whether justification means declared righteous or made righteous
  prefer_instead:
  - the participant means faith itself as trust (retrieve faith)
  - the participant asks for a modern denomination's own reading of justification -- we characterize none
  - "the participant asks about which wording controls, 'accounted' or 'made' righteous (retrieve witt.contested.justification-accounted-and-made)"
relations:
- type: associated-with
  target: witt.term.faith
- type: associated-with
  target: witt.term.good-works
- type: associated-with
  target: witt.term.merit
- type: associated-with
  target: witt.term.grace
- type: associated-with
  target: witt.term.promise-and-testament
- type: associated-with
  target: witt.term.conscience
- type: associated-with
  target: witt.term.free-will
- type: associated-with
  target: witt.term.sin
- type: associated-with
  target: witt.term.satisfaction
- type: associated-with
  target: witt.term.assurance
- type: associated-with
  target: witt.term.christ-alone
- type: associated-with
  target: witt.contested.justification-accounted-and-made
plain_meaning: >-
  Justification is God's act of naming a sinner righteous. God also makes that sinner righteous. Both
  happen through faith, for Christ's sake alone. This is the center of our whole teaching.
world_word: justification -- to be accounted righteous, 'for Christ's sake, through faith'
false_friend:
- justification as a legal fiction -- 'declared righteous but not changed'
- justification as a moral improvement one achieves by effort
- the word treated as a settled formula whose exact sense is obvious, when our own texts hold two wordings
  together on purpose
senses:
  informational: >-
    'This faith God imputes for righteousness in His sight' -- and 'in this controversy the chief topic
    of Christian doctrine is treated.' Our own word for the ground is 'the merits of another, namely,
    of Christ.' Remission of sins 'is something promised for Christ's sake. Therefore it cannot
    be received except by faith alone. For a promise cannot be received except by faith alone.' We say
    the word does two things at once, on purpose: 'by faith itself, we are for Christ's sake accounted
    righteous... and because "to be justified" means that out of unjust men just men are made, or born
    again, it means also that they are pronounced or accounted just. For Scripture speaks in both ways.'
    What we exclude is not works but confidence in works. The word's whole purpose, for us, is certainty:
    'sure and firm consolation against the terrors of sin.'
  evidential: >-
    Our confession says this in its Article IV, and our Apology says it all through its own Article IV.
    Our founder says it to Erasmus.
  personal: >-
    Our whole doctrine turns on this word being able to give a terrified conscience something sure --
    'how will such persons sustain themselves in death who have heard nothing of this faith?'
  translational: >-
    Do not resolve this word into a legal fiction or into a moral improvement. We hold the two descriptions
    together on purpose: accounted and made righteous, received by faith alone, for Christ's sake. Our
    Apology holds the two together. It says that to be justified means that unjust men are made just,
    and also that they are counted just, for Scripture speaks in both ways.
quick_meaning: God's act of naming us righteous, and of making us so, through faith, for Christ's sake.
distortion_risk: high
use_note:
  means: "Justification meant God accounting a sinner righteous and also making him righteous, both through faith for Christ's sake alone, the center of the teaching."
  not_for:
    - "justification as a legal fiction, declared righteous but not changed"
    - "which wording controls, 'accounted' or 'made' righteous, which is contested"
    - "faith itself as trust"
    - "any reading of justification beyond what our texts say"
  years: {from: 1520, to: 1531}
  status: provisional
---
