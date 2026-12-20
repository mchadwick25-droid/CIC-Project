---
id: don.term.concilium
world_id: donatism
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-E
- F3-I
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: 'The two councils that matter most -- Cebarsussi (393) and Bagai (394) -- are Documented, and
    their sentences are quoted directly in Augustine''s On Baptism and Answer to Petilian (Doc_04 SS3.6). That
    is also the whole of the problem: no Donatist conciliar acta survive in their own right, so this communion''s
    own conciliar life is known through an opponent''s selective quotation of two sentences he needed for an argument.
    Doc_06 SS1 records ''No change'' to the Tier-3 estimate and no chunk was built, so the term''s development
    here is modest by design.'
sources:
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: the Bagai sentence quoted for Augustine's own argument
  license: public-domain
- source_id: don.source.augustine-contra-cresconium
  locus: the Cebarsussi and Bagai proceedings
  license: public-domain
- source_id: don.source.code-of-canons-african-church-419
  locus: the rival African conciliar tradition running in parallel
  license: public-domain
- source_id: don.source.acts-council-of-carthage-under-cyprian-npnf214
  locus: the third-century African conciliar precedent both sides inherit
  license: public-domain
- source_id: don.source.augustine-correction-of-the-donatists
  locus: Letter 185, ch. 4, sec. 17 - the greater part condemned Maximianus with the twelve present at his
    ordination, gave the rest an appointed day to return, and afterwards received some back in their orders
    (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19493-19494)
  license: public-domain
- source_id: don.source.augustine-answer-to-petilian
  locus: Book I, ch. 10, sec. 11 - Felicianus of Musti and Praetextatus of Assura counted among the twelve ordainers of Maximianus, and the council's sentence quoted (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 15504-15512)
  license: public-domain
retrieval:
  tier: 3
  retrieve_when:
  - a participant asks how disputes inside this communion were settled
  - a participant asks about Cebarsussi or Bagai
  prefer_instead:
  - the question is about the ecumenical councils of the same century
relations:
- type: enabled-by
  target: don.term.episcopus
- type: associated-with
  target: don.term.primas
- type: precondition-for
  target: don.term.reception-without-reordination
plain_meaning: Our bishops governed by council, and our councils could judge and punish those of ours who
  broke away. Cebarsussi elected a rival primate in 393. Bagai condemned him the year after.
world_word: concilium
false_friend:
- an ecumenical council of the whole church, like Nicaea
- an advisory body without binding force -- these councils deposed and restored clergy
- a proceeding whose own acts we can show you, when you hear our councils through an opponent's quotation
senses:
  informational: A gathering of this communion's bishops, claiming the same binding authority that the rival's
    councils claim. Through it the Maximianist crisis was fought and closed. Cebarsussi chose Maximian as a
    rival primate in 393. The council at Bagai, speaking for the greater part of our bishops, condemned that
    choice in 394. Later we took some of his clergy back.
  evidential: Taught to you through the councils' own sentences, which Augustine quotes against us. The council
    at Bagai condemned Maximian and the twelve who ordained him, and gave the rest a day by which to come back.
    We cannot show you how often our councils met.
  personal: The councils showed that we were a real church, not just a protest against one. They are also
    where we condemned the Maximianists and then took some of them back. You hear their sentences from an
    opponent who quoted them against us.
  translational: '''Did they have real church government?'' -- yes, with binding sentences and disciplinary
    force. But you hear their sentences from an opponent.'
quick_meaning: A council of our own bishops, with power to judge and to restore.
distortion_risk: low
use_note:
  means: "Donatist bishops governed by council and judged their own dissidents: Cebarsussi elected a rival primate in 393, and Bagai condemned him in 394."
  not_for:
    - "a claim that these councils were ecumenical councils of the whole church, like Nicaea"
    - "a claim that they were advisory bodies without binding force"
    - "a claim that we have their acts on their own terms rather than through an opponent's quotation"
  years: {from: 393, to: 394}
  status: provisional
---
