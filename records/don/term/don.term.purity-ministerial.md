---
id: don.term.purity-ministerial
world_id: donatism
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-I
- F4-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Same split as traditor-traditio, from the same Doc_04 SS3.1 finding: the doctrine''s existence
    is Documented on cross-voice grounds (Petilian''s own quoted proposition, re-verified directly against the
    vendored npnf104 file at line 10280), while the specific argumentative texture survives substantially inside
    Augustine''s refutation. Doc_06 SS1 keeps this at Tier 2 deliberately: Doc_04 and Doc_05 forward Traditor/Traditio
    itself for Tier-1 depth, not this broader doctrinal restatement of the same ground, so this record carries
    the doctrine and defers the founding accusation''s own depth to that term.'
sources:
- source_id: don.source.augustine-answer-to-petilian
  locus: '''Conscientia namque dantis attenditur, quae abluat accipientis''; Book I, ch. 1 (1): the letter
    a bishop of the schism addressed to his presbyters; Book II, ch. 3 (6): Petilianus
    said the conscience of the giver is what we look to, and Augustine answers each statement of the letter in
    turn; Book III, ch. 34 (39): Augustine, the baptism of Christ is His whether an unrighteous or a righteous
    man gives it'
  license: public-domain
- source_id: don.source.cyprian-epistles
  locus: 'the third-century African purity theology this position sharpens rather than invents: Epistle 67.3,
    a people should separate from a sinful prelate; Epistle 69, how can he cleanse and sanctify the water who
    is himself unclean'
  license: public-domain
- source_id: don.source.cyprian-de-lapsis
  locus: the lapsed-clergy question that stands behind the whole dispute
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: 'the sustained refutation, which preserves the position it attacks; Book I, ch. 1 (1): the Donatists
    use the authority of the martyr Cyprian as a prop, and Augustine answers that the sacrament is not lost'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - a participant asks whether a minister's own life affects whether a sacrament works
  - a participant asks where this teaching came from before the schism
  - the conversation reaches Cyprian, or the doctrinal ground under the rebaptism practice
  prefer_instead:
  - '''purity'' is being used for personal moral holiness with no bearing on sacramental validity'
relations:
- type: presupposed-by
  target: don.term.traditor-traditio
- type: presupposed-by
  target: don.term.rebaptism
- type: tension-with
  target: don.term.reception-without-reordination
plain_meaning: We held that the water alone did not make a sacrament real. The conscience behind the hand
  mattered. 'What we look for is the conscience of the giver, to cleanse that of the recipient.' A hand
  that was not clean had nothing to give away.
world_word: conscientia dantis ("the conscience of the giver")
false_friend:
- personal moral purity in the modern devotional sense, a matter of private holiness
- ritual or bodily cleanness in the Levitical sense
- a novelty invented in 311 -- this sharpens Cyprian's own third-century African position
- a claim that a sinful minister invalidates everything, rather than one about a broken ordination line
senses:
  informational: 'Sacramental validity is held to depend on the minister''s own standing. That means freedom
    from traditio and from ordination by a traditor. Petilian of Constantina puts it in one clause: what is looked
    to is the conscience of the giver, to cleanse that of the recipient. This sharpens Cyprian''s African teaching
    of the mid-third century. It was not a new thing in 311/312, and those who held it leaned on Cyprian''s authority.'
  evidential: Petilian, bishop of Constantina, teaches it in his own words. He wrote it in a letter to his clergy,
    and Augustine answered that letter clause by clause.
  personal: An ordinary believer faced this choice when deciding whose hands to be baptized by. The doctrine
    did not belong to theologians alone. It was the reason a person walked to one font and not another.
  translational: '''Doesn''t a sacrament work regardless of the priest?'' That is the answer our opponents gave,
    Augustine among them, and it is exactly what was denied here. From inside, saying the minister does not matter
    made the surrender of the scriptures a private failing with no public consequence. That was the concession
    this communion existed to refuse.'
quick_meaning: The conscience of the giver. A hand that is not clean has nothing to give.
distortion_risk: high
use_note:
  means: "On the Donatist view a sacrament's reality depends on the conscience of the giver, so a hand that is not clean has nothing to give."
  not_for:
    - "a claim that it means personal moral purity"
    - "a claim that it means ritual or bodily cleanness in the Levitical sense"
    - "a claim that it was a novelty invented in 311, since it sharpens Cyprian's third-century African position"
    - "a claim that a sinful minister invalidates everything, rather than a broken ordination line"
  years: {from: 311, to: 439}
  status: provisional
---
