---
id: rzg.limit.saints-cult-refused
world_id: the-reformed-cities-zurich-and-geneva
record_type: honest_limit
schema_version: 2
status: ready
register: emic
canon_cells:
- F2-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: rzg.source.second-helvetic-confession
  locus: 'Chap. IV, Of Idols, Images of God and of Saints; Chap. V: "we neither adore nor invoke the
    departed saints" and "we neither despise nor undervalue the saints, but honor them as the members of Christ"; Chap. XXIV: "feasts instituted by men in honor of saints we reject, though the memory of the 6aints [sic: saints] is profitable"'
  license: public-domain
relations:
- type: associated-with
  target: rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation
statement: >-
  Are you looking for a saint's life, or a cult of the saints, or a legend polished into devotion? We tell none. Our Second Helvetic Confession says we neither adore nor invoke the departed saints. It turns away their images, the worship of their relics, and feasts made in their honor. It does not tell us to forget them: it holds them up as examples of faith and virtue. Geneva did print a martyrs' book, by Jean Crespin. We do not tell its stories here. That is a limit of this account, not a refusal, and we will not build you a legend out of what isn't there.
why_sources_cannot_answer: 'What the cited source holds is a refusal of worship, not of memory. Second Helvetic Confession ch. V: "we neither adore nor invoke the departed saints"; it also says "we neither despise nor undervalue the saints, but honor them as the members of Christ and the friends of God" and "hold them up as examples of faith and virtue." Ch. IV refuses images, ch. V the worship of relics, ch. XXIV "feasts instituted by men in honor of saints", "though the memory of the 6aints [sic: saints] is profitable". Doc_09_Story_Inventory.md SS3.1 and Doc_07 SS2C read the absence of hagiography as this refusal at work. That holds for saints'' lives and for any cult of the saints. It does not hold for martyrs'' narratives: nothing cited here refuses them. Jean Crespin''s Histoire des martyrs, printed at Geneva, is in the Library (tomes 1 to 3; tomes 2 and 3 are mapped to this world at cic/corpus-map/the-reformed-cities-zurich-and-geneva.yaml), and no record of this world yet draws on it. The Library''s file of the Second Helvetic Confession is Schaff''s condensed translation, so the wording is his.'
nearest_material:
- rzg.witness.triple-refusal
- rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation
- rzg.story.first-zurich-disputation
use_note:
  means: We tell no saint's life or cult of the saints, and Crespin's martyrs' book is untold here as a limit, not a refusal.
  not_for:
  - a claim that we tell a saint's life or a martyr's legend
  - a claim that our confession refused martyrs' stories or Crespin's book
  years:
    from: 1519
    to: 1650
  status: reviewed
---
Celled to F2-E ('Isn't most of what's said about you legend, collected centuries later?') -- the closest fleet match for a participant expecting exactly the legendary/hagiographic material this world's own record deliberately does not carry. This record's own statement is careful to state the refusal itself, per Doc_09/Doc_07's own shared discipline, rather than let the absence read as an ordinary source-mediation gap -- the one honest_limit in this script whose own underlying cause is a principled choice, not a transmission failure. relations[] carries one edge, to the G2 gravity record (the doctrinal refusal Doc_07 SS2C names as this absence's own direct cause) -- reciprocal edge added directly to that file after this script runs. statement's own reasoning stays scoped to what Doc_09 SS3.1/Doc_07 SS2C actually establish -- this world's own corpus and its own documented G2 refusal -- rather than generalizing into a claim about any principled-refusal community; Doc_07 SS2C's own text (quoted in why_sources_cannot_answer above) is itself hedged ('should not be expected to produce it'), and this record does not flatten that hedge into a stronger assertion.
