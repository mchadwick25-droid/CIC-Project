---
id: lpc.term.heresy
world_id: latin-pastoral-congregational-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-I
- F6-I
relations:
- type: associated-with
  target: lpc.term.bishop-of-bishops
- type: associated-with
  target: lpc.term.catechesis
- type: associated-with
  target: lpc.term.communion
- type: associated-with
  target: lpc.term.compel-them-to-come-in
- type: associated-with
  target: lpc.term.plenary-council
- type: associated-with
  target: lpc.term.reconciliation-penitential-discipline
- type: associated-with
  target: lpc.term.schism
- type: associated-with
  target: lpc.term.the-one-episcopate
use_note:
  means: "The word asks if baptism outside the church counts: Cyprian's council said no, and Augustine said it was given, though it did no good there."
  not_for:
    - "a claim that it names a settled malicious deviation from an agreed orthodoxy"
    - "a claim that De Unitate bears on Cyprian's argument against Stephen"
    - "a claim that the question was closed and not argued by both sides"
  years: {from: 246, to: 430}
  status: provisional
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: De Unitate predates the Stephen controversy by several years and does not carry Cyprian's
    own anti-Stephen argument; the phrase episcopatus unus est is not evidence for that dispute, and this
    entry uses De Unitate for its general ecclesiology only. That row also carries an unresolved two-recension
    question for chapters 4-5 (one form, the 'Primacy Text,' more favorable to Roman primacy), on which
    nothing in this entry depends.
sources:
- source_id: lpc.source.cyprian-epistles
  locus: the Epistles' own rebaptism correspondence
  license: public-domain
- source_id: lpc.source.cyprian-seventh-council-of-carthage
  locus: the 256 Council's own rebaptism ruling -- Cyprian said 'heretics who come to the Church must be baptized and sanctified by the baptism of the Church'; verified directly against cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56858-56864; Latin at cic/texts/cyprian_sententiae-episcoporum-lat_hartel1868-csel3-tei.txt, lines 112-117
  license: public-domain
- source_id: lpc.source.cyprian-de-unitate
  locus: De Unitate supplies the ecclesiology beneath the ruling -- 'He can no longer have God for his
    Father, who has not the Church for his mother'
  license: public-domain
- source_id: lpc.source.augustine-on-baptism-against-the-donatists
  locus: On Baptism, Against the Donatists -- 'As the baptized person, if he depart from the unity of
    the Church, does not thereby lose the sacrament of baptism, so also he who is ordained... does not
    lose the sacrament of conferring baptism. For neither sacrament may be wronged'; verified directly
    against cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10827-10830; On Baptism
    V.17 -- Cyprian's 'whose root he never left', and the custom since 'confirmed by a plenary Council',
    line 12997; V.22 -- the more perfect way made manifest 'by a plenary Council many years afterwards',
    line 13125
  license: public-domain
- source_id: lpc.source.augustine-general-correspondence
  locus: Letter XXXIII (to Proculeianus) 4 -- the letters of the debate to be 'read to the two congregations,
    in order that they may yet come to be no longer divided, but one'; verified directly against cic/texts/npnf101_augustine-confessions-letters.xml,
    lines 26105-26107; Letter XXXIV -- 'my special charge does not extend beyond the Church of Hippo', and
    the question 'affects Proculeianus and myself', lines 26278-26280; Letter XXXIV -- the rival party
    more numerous at Constantina and 'soon to hold a council' at Milevis, lines 26275-26277; Letter XXXIV 6 --
    Proculeianus 'calls himself a bishop of so many years’ standing', lines 26287-26289
  license: public-domain
- source_id: lpc.source.augustine-correction-of-the-donatists
  locus: The Correction of the Donatists 7 (30) -- 'the conference and disputation which took place between
    us and their bishops at Carthage'; verified directly against cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml,
    line 19664
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks about rebaptism, or whether baptism outside the church counted
  - participant asks what heresy meant
  - participant asks why Cyprian and Augustine disagreed
  - participant asks why Augustine would not rebaptize people baptized by the Donatists
  prefer_instead:
  - the participant is asking about doctrinal error in general, or about a later inquisitorial sense of
    heresy, rather than about the validity of a specific act performed outside one communion -- ask about
    the specific validity question instead
plain_meaning: 'For us, this word raises one sharp question: whether a baptism given outside our one church
  counts at all. We answer it twice, in two different ways, a century and a half apart.'
world_word: heresy
distortion_risk: high
false_friend:
- a settled, malicious deviation from an agreed orthodoxy, charged by an institution already confident
  of its own correctness
- an inquisitorial verdict with a foregone conclusion, rather than a genuinely open question argued at
  length by both sides
senses:
  informational: 'Someone arrives who was washed elsewhere, by people who are not us. Is that person
    baptized? One answer, Cyprian''s own: no. What is given outside is not given, because there is nothing
    outside to give it, so bring them to the water. That is not a technicality; it follows from taking
    the one body seriously, and it is ruled on in council and defended against Rome at real cost. The
    other answer came a century and a half later, from a man arguing against that very ruling. What
    was given outside was given, though not rightly, and does no good where the person stands. Bring
    them in, and what they already carry will begin to work. By the second time it is not one convert
    at the door. In Augustine''s own town two congregations stand divided, and he hopes they may become
    one. The other side has its own bishop in Hippo. It has its own bishops and councils in other towns too. The question tests communion and asks where the edge of the church lies. It bears
    directly on reconciliation -- whether a returning person is received or re-made -- and on the one
    episcopate, since a rival consecration''s validity decides whether the rival''s own bishops are
    bishops at all.'
  evidential: The Epistles' rebaptism correspondence and the 256 Council's own ruling carry Cyprian's
    side; De Unitate supplies the ecclesiology beneath it, directly quoted -- 'He can no longer have God
    for his Father, who has not the Church for his mother.' On Baptism, Against the Donatists carries
    Augustine's contrary position, argued at length; the ordination passage quoted above is re-verified
    at source, and a full sweep returns 687 occurrences of 'baptism' within that one treatise. De Unitate's
    own general ecclesiology is used here; it predates the Stephen controversy and does not carry Cyprian's
    own anti-Stephen argument.
  translational: A modern listener is likely to hear 'heresy' as settled, malicious deviation from an
    agreed orthodoxy -- a charge leveled by an institution confident of its own correctness, with a foregone
    conclusion. We mean a genuinely open question, argued at length by both sides, about whether
    a specific act performed outside one communion is valid. Cyprian and Augustine answer it
    in opposite directions, and the later one argues against the earlier one's ruling while treating him
    as unquestionably inside the church.
  heard_today: A modern listener is likely to hear 'heresy' as settled, malicious deviation from an
    agreed orthodoxy -- a charge leveled by an institution confident of its own correctness, with a
    foregone conclusion.
  meant_here: We mean a genuinely open question, argued at length by both sides, about whether
    a specific act performed outside one communion is valid. Cyprian and Augustine answer it
    in opposite directions, and the later one argues against the earlier one's ruling while treating
    him as unquestionably inside the church.
quick_meaning: For us, the hard question this word raises is whether a baptism given outside our one
  church counts at all.
---
