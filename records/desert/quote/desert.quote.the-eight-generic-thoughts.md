---
id: desert.quote.the-eight-generic-thoughts
world_id: desert-monasticism
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells: [F4-P]
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Contested
  divergence_note: "Contested. The Praktikos is securely Evagrius's own work and the wording is verbatim from the vendored file, but three bounds ride with it. Evagrius is this world's most atypical participant by education - a Cappadocian-formed theologian at Kellia, not a Coptic-speaking villager - so his system is the most systematic thing this world produced and the least representative of it. His speculative works were condemned in 553, well outside this world's own window, which shaped what survives and in which language. And the English is Luke Dysinger's, held under the Guide to Evagrius Ponticus's CC BY 4.0 license, not a public-domain text - see desert.source.evagrius-praktikos."
sources:
- source_id: desert.source.evagrius-praktikos
  locus: "Praktikos ch. 6, in Luke Dysinger's English (cic/texts/evagrius_praktikos_dysinger.txt, lines 188-197)"
  address: "cic:evagrius_praktikos_dysinger.txt:6"
  license: cc-by-4.0
- source_id: desert.source.palladius-lausiac-history
  locus: "ch. XXXVIII, Evagrius ordained by Basil and Gregory and skilled in argument, in Clarke's translation (cic/texts/palladius_lausiac-history_clarke1918.txt, lines 455-457)"
  license: public-domain
- source_id: desert.source.cassian-conferences
  locus: "Conference V (Conference of Abbot Serapion), ch. II, the eight principal faults with anger fourth and dejection fifth (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 30132-30137); ch. XVIII, Serapion: everybody is agreed there are eight (line 30916)"
  license: public-domain
text: "There are eight generic [tempting-] thoughts (logismoi), that contain within themselves every [tempting-]thought: first is that of gluttony; and with it, sexual immorality; third, love of money; fourth, sadness; fifth, anger; sixth acedia; seventh, vainglory; eighth, pride. Whether these thoughts are able to disturb the soul or not is not up to us; but whether they linger or not, and whether they arouse passions or not; that is up to us."
modern_rendering: >-
  There are eight general kinds of [tempting] thought, called logismoi, and these eight hold
  within them every [tempting] thought. First is gluttony, and with it sexual immorality. Third is
  love of money; fourth, sadness; fifth, anger; sixth, acedia; seventh, vainglory; eighth,
  pride. Whether these thoughts can disturb the soul or not is not up to us. But whether they
  linger or not, and whether they stir up passions or not, is up to us.
speaker_or_author: Evagrius Ponticus, in the Praktikos
license: verbatim
modern_lens_note: "The list is not a catalog of sins. A logismos is an intruding thought, and the closing clause draws the line: whether it arrives is not up to you, whether it stays is. A modern reader who hears 'eight deadly sins' has already lost the distinction this chapter is drawing. 'acedia' is left untranslated here. See desert.quote.the-noonday-demon for what it actually looks like. The vendored file reads 'sixth acedia' without the comma the other seven have; that is the file, not a silent edit here."
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks what thoughts or temptations this world fought"
  - "participant describes unwanted thoughts they cannot stop, or thoughts they hate having"
  - "participant asks where the seven deadly sins came from"
  - "participant asks whether a bad thought is already a sin"
  prefer_instead:
  - "participant asks for Cassian's Latin list of eight faults - retrieve desert.quote.eight-principal-faults"
relations:
- type: associated-with
  target: desert.term.logismoi
- type: associated-with
  target: desert.quote.the-noonday-demon
use_note:
  means: "Evagrius's Praktikos names eight generic thoughts, from gluttony to pride, and says their arrival is not up to us but their lingering is."
  not_for:
    - "the thoughts as sins in themselves"
    - "what all desert monks taught, when this is Evagrius's own wording and order of the eight"
    - "Cassian's Latin list of eight faults"
  years: {from: 385, to: 399}
  status: provisional
---
