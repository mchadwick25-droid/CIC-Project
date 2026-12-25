---
id: rzg.term.consistory
world_id: the-reformed-cities-zurich-and-geneva
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F3-I
- F4-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: rzg.source.calvin-institutes-book4
  locus: lines 10503-10504 and IV.3.8 (lines 2831-2832)
  license: public-domain
- source_id: rzg.source.ecclesiastical-ordinances-1541
  locus: the third order, of elders (cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt,
    lines 1945-1976)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks about Geneva's own church discipline
  - participant uses "Consistory" or "lay elders"
  prefer_instead:
  - participant is asking about Zurich's own church government, which ran through the city council directly
relations:
- type: associated-with
  target: rzg.term.sola-scriptura
- type: associated-with
  target: rzg.term.excommunication
- type: associated-with
  target: rzg.term.elder
- type: associated-with
  target: rzg.limit.consistory-case-narrative
- type: tension-with
  target: rzg.gravity.consistorial-church-discipline
- type: tension-with
  target: rzg.gravity.council-led-authority-vs-consistorial-independence
plain_meaning: At Geneva, the Consistory was our body of pastors and lay elders. It held everyone to account
  for how they lived each day. What we hold shows no such body at Zurich. There the council ruled church
  and city directly.
world_word: Consistory
false_friend:
- a harsh moral-surveillance body, imagined in vivid institutional detail - a court that summoned households,
  inspected private life, and enforced conformity street by street
senses:
  informational: Doctrine rightly taught still leaves open whether a professed believer's own daily conduct
    answers to what has been professed. At Geneva, someone had to ask that question directly - not the
    magistrate, whose office is for the body and its property, but a body of pastors and lay elders together,
    seniors who joined the pastors in pronouncing censures and exercising discipline. The elders were
    drawn from the city's three councils, so the Consistory was never wholly apart from the city's government.
  evidential: 'This body, established under the 1541 Ecclesiastical Ordinances, is what made our own church
    government presbyterian rather than purely clerical: laypeople, not only ordained ministers, hold
    real disciplinary standing in it. The council itself tried, at points, to claim the authority to judge
    who might come to the Lord''s own table - and we did not yield that judgment, because a discipline
    answerable to shifting civic politics is no discipline at all.'
  personal: We did not fight for this independence to gain power. We judged that a discipline that bent
    with the council's mood was no real discipline. The fight was substantially won in our favor only
    by 1555, fourteen years after Calvin's recall in 1541.
  translational: We cannot yet describe how the Consistory worked from day to day. We can tell you one
    case, Philibert Berthelier's, as Calvin told it. It reached the Council, and it does not show what
    an ordinary summons was like.
quick_meaning: Geneva's own body of pastors and lay elders. It held our whole population's daily conduct
  to account. We can state the general doctrine plainly. We cannot yet supply our own day-to-day case
  history.
distortion_risk: high
use_note:
  means: At Geneva the Consistory is a body of pastors and lay elders that holds the whole population's
    daily conduct to account, while Zurich's council governs church and city directly.
  not_for:
  - a claim that the Consistory was a harsh surveillance body that summoned households and enforced conformity
    street by street
  - a claim that Zurich had an equivalent body to Geneva's Consistory
  years:
    from: 1541
    to: 1650
  status: provisional
---
Built from Lexicon-Chunks/rzglex012_consistory.md (Approved to proceed, Doc_06
Revision 2), converting that chunk's own Quick Meaning / World Meaning / Ecological Function /
Distortion Risk / Key Sources sections onto this schema's own fields. AUTHORED, not mechanical: the
mapping of "World Meaning" prose onto senses.informational/evidential/personal is this compilation's
own judgment about which portion of the chunk's own multi-paragraph prose best fits each sense's own
purpose, not a field the chunk itself labels that way.
