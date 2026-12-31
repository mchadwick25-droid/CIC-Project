---
id: gallic.term.conversion
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: >-
    Cross-voice in referent: the monastic sense is Cassian's and Salvian's (two Marseilles voices), its
    Egyptian frame (Paphnutius) received; Tours uses the same English word of turning to the faith - a
    different referent, not an opposed one. The Latin conversio is attested only in the editor's
    textual footnote at Conf. XXIV.1 ("Petschenig's text reads conversione, others conversatione"), a
    section not read.
sources:
- source_id: gallic.source.cassian-conferences-part-i
  locus: 'Conferences III.5 ("the early days of their conversion were so bright"; "compulsory conversion ... turned it into a voluntary one"); III.7 ("in the fervour of the early days of my conversion")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes IV.39 ("gain a start in conversion")'
  license: public-domain
- source_id: gallic.source.salvian-on-the-government-of-god
  locus: 'V.10 ("repent of their conversion"; "this is not conversion to God but aversion from him"); III.11 ("the conversion of one man does not atone for the sins of the many")'
  license: public-domain
- source_id: gallic.source.sulpitius-vita-martini
  locus: 'Life of St. Martin ch. V ("the robber believed"); ch. XIII ("through his virtues and example that name has prevailed"); ch. XVII ("an unconverted heathen") - the other referent'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - what "conversion" meant to these monks, or whether monks were "converts"
  - participant hears "conversion" as a change of religion in a passage about entering the monastery
  - participant uses "convert," "converted," "born again," or "turned to God"
  - Abbot Moses of Calamus's "compulsory conversion," Salvian's lapsed religious, or Martin's converted robber and rustics
  prefer_instead:
  - the act of giving things up as such (retrieve renunciation)
  - the mission to the pagan countryside in itself (retrieve heathen / rustics)
  - conversion in a modern evangelical sense as if it were our monastic one - that is the confusion this record exists to separate
  - "the participant asks for the act of giving things up (retrieve gallic.term.renunciation)"
  - "the participant asks for the mission to the countryside (retrieve gallic.term.heathen-rustics)"
relations:
- type: associated-with
  target: gallic.term.monk-solitary
- type: associated-with
  target: gallic.term.junior-novice
- type: associated-with
  target: gallic.term.profession
- type: associated-with
  target: gallic.term.renunciation
- type: associated-with
  target: gallic.term.the-world-secular
- type: associated-with
  target: gallic.term.lukewarmness
- type: associated-with
  target: gallic.term.catechumen
- type: associated-with
  target: gallic.term.heathen-rustics
- type: associated-with
  target: gallic.term.the-religious
- type: associated-with
  target: gallic.term.perseverance
- type: associated-with
  target: gallic.term.government-of-god
plain_meaning: >-
  In Cassian's Marseilles, "conversion" is not a change of religion. It is the act of turning to the
  monastic life. Of some monks he writes, "the early days of their conversion were so bright." A
  murderer's "compulsory conversion" turned "into a voluntary one." At Tours, the word named what a
  robber or a rustic did when he turned to Christ.
world_word: conversion (conversio)
false_friend:
- a private inner event of coming to faith - evangelical conversion, "born again"
- a change of religion, so that a monk's "conversion" is read as his becoming a Christian
senses:
  informational: >-
    In the south the word marks the beginning of a monk. Paphnutius warns that a bright start
    guarantees nothing - "it was of no avail that the early days of their conversion were so bright" -
    and Moses of Calamus, who fled to the desert to escape death for a murder, "made such use of his
    compulsory conversion that with ready zeal he turned it into a voluntary one." Germanus confesses
    that "in the fervour of the early days of my conversion I made light of the mere worldly
    substance" while the inner man stayed entangled; the manual's ladder puts "a start in conversion"
    first. Salvian, in the same city, knows the same use and its failure: the religious who "now seek
    after new honors - do they not repent of their conversion?"; the man professing continence of body
    and running riot in spirit: "this is not conversion to God but aversion from him." At Tours the
    word is what happens to others: "the robber believed"; Martin "could not visit the house of an
    unconverted heathen." No one there calls entry to Marmoutier a conversion.
  evidential: >-
    Cassian (Conferences III.5, III.7; Institutes IV.39) and Salvian (V.10, III.11, within his
    license) for the monastic sense; Sulpitius (Life chs. V, XIII, XVII) for the other referent. The
    Latin lemma is attested only editorially, in an unread section.
  personal: >-
    A conversion here is what a man does with his feet and his goods; its test is whether he keeps it
    warm. When a southern text of ours says "conversion" it is talking about the day a man entered the
    monastery, and the bright start is the thing we most fear to see cool. Martin's own turning was a
    discharge before Caesar, and the eighty at Marmoutier are "disciples," not converts.
  translational: >-
    'So a monk's "conversion" was when he became a Christian?' - no: in the south it was the day he
    entered the monastic life, voluntary or "compulsory," judged by whether its early fervor was kept;
    at Tours the same word meant a robber or a rustic household turning to Christ under Martin's
    preaching - two referents that the modern "born again" hearing runs together.
quick_meaning: >-
  In the south, the day a man turned to the monastic life, not a change of religion. At Tours, a
  robber or a rustic turning to Christ.
distortion_risk: high
use_note:
  means: "Conversion meant, at Marseilles, the act of turning to the monastic life and not a change of religion, while at Tours it meant turning to Christ."
  not_for:
    - "an inner born-again event of coming to faith"
    - "a monk's conversion as his becoming a Christian"
    - "the act of giving things up"
    - "the mission to the countryside"
  years: {from: 397, to: 450}
  status: reviewed
---
Built from Doc_06 entry 020 (Tier 2; chunk galliclex020_conversion.md; Doc_03 1.10, carrying Doc_04
§2.2's sense-disambiguation item). Register emic. Quotations verified at locus by the build's own
Doc_06 pass; not re-read here. Salvian is cited within his Licensed For (lexicon; nothing
grace-related).

Related-Terms also names heathen / rustics, catechumen, the religious / servants of God and
perseverance - cross-batch at authoring time, added as relations (typed associated-with) at the
reconciliation pass once all 81 term records existed.
