---
id: cappadocian.term.philoptochia
world_id: cappadocian-trinitarian
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: 'The grounded parts rest on Nazianzen''s Oration 43 (Basil got grain out of those who held stores, built the new city for the sick, and cleansed leprosy in deed) and on Basil''s letter to Elias defending the guest-house and infirmary. Nazianzen''s Oration 14 on the love of the poor is not vendored: the vendored npnf207 edition only lists its title. Nyssa''s homilies on the love of the poor are not held either. The lines that the poor bear the image of God and that what is kept beyond need belongs to the hungry cannot be checked here and are rated Inferential-Thin.
    Basil''s own famine and wealth homilies are a separate case: no open-license translation of the whole
    set is vendored in this project (Source Registry row 16). The npnf208 Prolegomena quotes long English
    extracts of Homilies VI and VII (npnf208 xml:6227-6310, 6848 onward) and only summarizes Homily VIII
    on the famine (6926-6935). Wording within those extracts is checkable; any other wording attributed
    to these homilies rests on general scholarly knowledge, not a checkable primary text.'
sources:
- source_id: cappadocian.source.gregory-nazianzus-oration-43-funeral-encomium-basil
  locus: "Oration 43: Basil opened the stores of those who held them and dealt food to the hungry; 'the new city', a hospital for the sick; Basil cleansing leprosy 'not by a word, but in deed'"
  license: public-domain
- source_id: cappadocian.source.basil-letters-general-corpus
  locus: "Letter to Elias, Governor of the Province (Letter XCIV): a place of entertainment for strangers and for those who need medical treatment"
  license: public-domain
- source_id: cappadocian.source.gregory-nazianzus-oration-14-love-of-poor
  locus: On the Love of the Poor - named only, not held
- source_id: cappadocian.source.gregory-nyssa-de-pauperibus-amandis
  locus: the lepers homilies - named only, not held
- source_id: cappadocian.source.basil-moral-famine-homilies
  locus: the famine and wealth preaching (not held whole; extracts of Homilies VI and VII are quoted in the npnf208 Prolegomena)
retrieval:
  tier: 1
  retrieve_when:
  - the poorhouse, almsgiving, or care for the poor
  - whether faith and social justice are separate concerns
  - the famine preaching
  prefer_instead:
  - "participant asks about the poorhouse complex - retrieve cappadocian.term.basileias instead"
  - "participant asks about the accusation of grasping - retrieve cappadocian.term.pleonexia instead"
relations:
- type: associated-with
  target: cappadocian.term.basileias
- type: associated-with
  target: cappadocian.term.eikon
- type: associated-with
  target: cappadocian.term.eusebeia
- type: associated-with
  target: cappadocian.term.koinonia
- type: associated-with
  target: cappadocian.term.panegyris
- type: associated-with
  target: cappadocian.term.philanthropia
- type: associated-with
  target: cappadocian.term.pleonexia
plain_meaning: We preached love of the poor. In famine, that belief brought grain out of those who
  held stores. Outside one city, it became a permanent guest-house, infirmary, and leper-house.
world_word: philoptōchia
false_friend:
- philanthropy as an optional kindness reserved for the wealthy
- '''charity'' and ''justice'' treated as opposing categories'
- a social program separate from spirituality
senses:
  informational: 'The preaching titled its own orations with this word. It taught almsgiving as a virtue
    with doctrine inside it. Basil''s care for the sick was praised as the imitation of Christ, cleansing leprosy "not by a word, but in deed."'
  evidential: 'Documented in Oration 43, in Basil''s letter to Elias, and in the institution''s own real existence outside
    Caesarea (the poorhouse-guesthouse-infirmary-leprosarium complex). Basil''s famine and wealth homilies
    are not held whole. Long extracts of Homilies VI and VII are quoted in English in the Basil volume
    of the Nicene and Post-Nicene Fathers. The famine homily itself, Homily VIII, is only summarized there.'
  personal: 'The leper was this virtue''s proof-case: love that cost the healthy their own bodily comfort,
    in an era when lepers were untouchable by custom. This world made touching them the visible edge of
    its whole ethic.'
  translational: '''Isn''t charity just optional generosity, separate from justice?'' -- in the famine Basil,
    by his word and advice, opened the stores of those who held them and fed the hungry.'
quick_meaning: 'Love of the poor: almsgiving turned into an institution, the poor made our own
  test.'
distortion_risk: medium
use_note:
  means: "Philoptochia meant love of the poor, preached as almsgiving with doctrine inside it and built into a guest-house, infirmary and leper-house."
  not_for:
    - "optional kindness reserved for the wealthy"
    - "the famine homilies' sharpest lines as checked quotations"
    - "the poorhouse complex"
    - "the accusation of grasping"
  years: {from: 368, to: 394}
  status: reviewed
---
Built from Doc_06 entry 7 (Tier 1).
