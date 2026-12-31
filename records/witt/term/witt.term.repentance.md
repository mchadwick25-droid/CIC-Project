---
id: witt.term.repentance
world_id: lutheran-wittenberg-and-its-congregations
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-I
- F4-P
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Documented at every register we speak in, from the first Thesis to the household''s
    catechism: the confessional definition (two parts, terror and faith), the founding sentence, and the
    daily baptismal form are each attested in their own voice, not inferred from one another.'
sources:
- source_id: witt.source.luther-disputation-on-the-power-and-efficacy
  locus: >-
    the Ninety-Five Theses, Theses 1-2 (cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines
    1154-1160); the explanatory letter to Staupitz: 'poenitentiam agere' points to an action and does not
    match the Greek word for a change of heart (same file, lines 1674-1681)
  license: public-domain
- source_id: witt.source.luther-babylonian-captivity-of-the-church
  locus: >-
    Babylonian Captivity's account of penance -- contrition, confession, satisfaction (the three parts
    'they' made of penance, each taken up in turn; cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt,
    lines 8952-8960, 9157-9163)
  license: public-domain
- source_id: witt.source.luther-large-catechism
  locus: the Large Catechism
  license: public-domain
- source_id: witt.source.luther-small-catechism
  locus: the Small Catechism on baptism -- daily drowning of the old Adam
  license: public-domain
- source_id: witt.source.melanchthon-augsburg-confession
  locus: the Augsburg Confession XII, repentance's two parts
  license: public-domain
- source_id: witt.source.melanchthon-apology-of-the-augsburg-confession
  locus: >-
    the Apology XII -- contrition and faith, and 'before the writings of Luther appeared, the doctrine
    of repentance was very much confused'
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - repentance or penance
  - contrition, confession, or satisfaction as parts of penance
  - why we kept confession but refused indulgences
  - what baptism means daily
  prefer_instead:
  - the participant means contrition alone (retrieve contrition)
  - the participant means the sacrament of confession's own mechanics (retrieve confession/absolution)
relations:
- type: associated-with
  target: witt.term.indulgence
- type: associated-with
  target: witt.term.contrition
- type: associated-with
  target: witt.term.satisfaction
- type: associated-with
  target: witt.term.the-keys
- type: associated-with
  target: witt.term.faith
- type: associated-with
  target: witt.term.law-and-gospel
- type: associated-with
  target: witt.term.conscience
- type: associated-with
  target: witt.term.baptism
- type: associated-with
  target: witt.term.confession-and-absolution
- type: associated-with
  target: witt.term.assurance
plain_meaning: 'Repentance is not one ritual handled by a priest. It is a whole life turned toward God.
  It has two parts: fear under God''s Law, then trust in his promise.'
world_word: repentance -- 'the whole life of believers should be repentance'
false_friend:
- '''penance'' heard as a punishment or penalty a priest hands down'
- '''repentance'' heard as a single feeling of regret or a one-time conversion'
- the Latin left untranslated as though the meaning were self-evident -- our founder had to argue that the
  Latin words point to an outward act, and so do not match the Greek word, which means a change of heart
senses:
  informational: 'The first of our founder''s Ninety-Five Theses was a sentence about this word: ''Our Lord and Master
    Jesus Christ, when He said Poenitentiam agite, willed that the whole life of believers should be repentance''
    -- and the second said this word cannot mean ''sacramental penance,'' that is, confession and satisfaction
    administered by the priests. The teachers under the pope made three parts of penance, contrition, confession
    and satisfaction; we re-founded each one. By 1530 we held to two parts only: ''one is contrition,
    that is, terrors smiting the conscience through the knowledge of sin; the other is faith, which is
    born of the Gospel, or of absolution.'' We even say the word had been dark before us: ''before the
    writings of Luther appeared, the doctrine of repentance was very much confused.'' In the household
    it is daily -- baptism means ''the old Adam in us should be drowned by daily sorrow and
    repentance, and die with all sins and evil lusts, and, in turn, a new person daily come forth.'''
  evidential: We use the word in every way we speak. It stands in the founding Theses, in the household
    catechism, and in the confession signed before the Emperor. The Apology names our founder as the one
    who cleared the word's confusion.
  personal: This word explains, in one breath, why we kept private confession and refused the sale of
    pardons at the same time -- both answer to the same two-part shape, terror then
    comfort.
  translational: 'Do not hear ''repentance'' as an episode of feeling sorry, and do not hear ''penance''
    as a penalty a priest assigns: we hold one word, a lifelong turning with two parts, daily in baptism
    and sacramental in absolution, never a work that earns anything.'
quick_meaning: A whole-life turning, not a single ritual. First comes fear under the Law. Then comes trust
  in the promise.
distortion_risk: high
use_note:
  means: "Repentance meant a whole life turned to God in two parts, fear under the Law then trust in the promise, not one ritual handled by a priest."
  not_for:
    - "'penance' as a punishment a priest hands down"
    - "repentance as a single feeling of regret or a one-time conversion"
    - "contrition alone"
  years: {from: 1517, to: 1531}
  status: provisional
---
