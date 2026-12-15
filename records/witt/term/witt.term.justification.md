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
  locus: the Apology IV -- both wordings held together on purpose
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
    of Christ alone.' Remission of sins 'is something promised for Christ's sake. Therefore it cannot
    be received except by faith alone. For a promise cannot be received except by faith alone.' We say
    the word does two things at once, on purpose: 'by faith itself, we are for Christ's sake accounted
    righteous... and because "to be justified" means that out of unjust men just men are made, or born
    again, it means also that they are pronounced or accounted just. For Scripture speaks in both ways.'
    What we exclude is not works but confidence in works. The word's whole purpose, for us, is certainty:
    'sure and firm consolation against the terrors of sin.'
  evidential: >-
    Attested throughout the confessional voice's own Article IV, and in the founder's own words to Erasmus
    -- both voices, weighted toward the Apology's technical development.
  personal: >-
    Our whole doctrine turns on this word being able to give a terrified conscience something sure --
    'how will such persons sustain themselves in death who have heard nothing of this faith?'
  translational: >-
    Do not resolve this word into 'a legal fiction' or into 'a moral improvement.' We hold the two descriptions
    together on purpose: accounted and made righteous, received by faith alone, for Christ's sake. Our
    own texts leave open exactly how the two relate. They give no settled formula.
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
  status: reviewed
---
Built from Doc_06 §5 entry 2.2 (justification / to justify, Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][TC][DR][RT][CT]. Author Gravity: none by attestation; weighted to the Apology's technical development. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

CT status carried from Doc_06 SS2.1: two contest types -- meaning within its historical context (how 'accounted' and 'made' relate) and relationship to present-day traditions (this entry characterizes none). No secondary source is rowed in the Source Registry for either contest; Doc_06 names leads for the Registry owner (McGrath's Iustitia Dei; Mannermaa's Christ Present in Faith; the 1999 Joint Declaration) but cites none as a source.

CT PARKING CLOSED AT B-6: this term's own [CT] content now has full contested_claim treatment at witt.contested.justification-accounted-and-made, held for G1 (Justified by faith alone [PRIMARY]), with the reciprocal edge declared on this record's own relations[] above, on the pattern witt.story.letter-to-albrecht-and-theses-circulation's own body note describes for B-5's FEC/gravity linkage. The contest itself is not resolved there -- it carries the same "no rowed source, builder judgment only" limit forward -- but the parking Doc_03/Doc_06 left owed to this document's B-6 pass is now closed.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
