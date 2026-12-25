---
id: cappadocian.dw.marriage-ending
world_id: cappadocian-trinitarian
record_type: doctrinal_witness
schema_version: 2
status: draft
register: emic
canon_cells:
- F6-T
confidence:
  citation_specificity: B
  verification_state: named-not-rechecked
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    Widely Accepted as this world's own recorded canonical practice; the asymmetry named in the
    tensions field is this world's own bishop naming an inconsistency in his own time's custom, not
    this record's own outside critique of it.
sources:
- source_id: cappadocian.term.kanon-kanonikai
  locus: the church's own rules of discipline, graded by offense
  license: public-domain
- source_id: cappadocian.source.basil-canonical-letters-to-amphilochius
  locus: the First Canonical Letter's own provisions on digamy, penance, and the custom governing blame
    after separation
  license: public-domain
- source_id: cappadocian.story.macrina-refusal
  locus: a broken engagement treated as still binding, for contrast
  license: public-domain
- source_id: cappadocian.source.basil-asketikon-longer-shorter-rules
  locus: Moral Rule LXXIII (a husband/wife not to separate save for adultery or hindrance to godliness)
    and its rule 2 (neither the putter-away nor the one put away may marry another) - the equal standard
    the canonical letters' own later, more lenient practice did not simply repeat
  license: public-domain
- source_id: cappadocian.source.gregory-nazianzus-orations-general-corpus
  locus: 'Oration XXXVII.6-7 (npnf207 lines 35862-35890: ''They who made the Law were men, and therefore
    their legislation is hard on women'')'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks whether someone divorced could belong among this world's people, or marry again"
  prefer_instead:
  - "participant asks about the exact penance scale for third marriages - retrieve cappadocian.quote.basil-canon-on-digamy instead"
text: If a husband or wife had died, the one left could marry again among us. We allowed it as a concession,
  not as an equal good. A year of penance came first (some said two), and then full return to communion.
  Divorce was harder. A man who left his lawful wife was judged by the Lord's word to be an adulterer.
  His penance ran in stages through a seventh year before he shared the offering again. A wife who left
  her husband and went to another was judged an adulteress. A husband whose wife left him could take another
  wife and be pardoned. Our own bishop said the Lord's rule bound men and women alike, but custom did
  not judge them alike. Gregory of Nazianzus said it more sharply. The laws were hard on women, he preached,
  because men had made them. "I do not accept this legislation," he said. Our moral rules had held both
  to one standard. Neither the one who sent a spouse away nor the one sent away was to marry again.
positions:
- If a husband or wife died, the one left could marry again, as a concession. A set penance came first,
  then a full return. Leaving a spouse to wed another was judged as adultery.
- Basil said that custom did not judge husbands and wives alike when they split. Gregory of Nazianzus
  said no to that rule. Our moral rules had held both to one rule.
tensions:
- this answer does not take up whether people outside the faith altogether are excluded from it; it answers the marriage-and-belonging question specifically, not the wider
  question of exclusion
relations:
- type: associated-with
  target: cappadocian.quote.basil-canon-on-digamy
use_note:
  means: Remarriage after a spouse's death was allowed with penance, leaving a spouse and remarrying was
    judged adultery, Basil kept custom's unequal rule, and Gregory of Nazianzus preached against it.
  not_for:
  - a second marriage as an equal good to the first
  - the Moral Rules' single standard for both as the canonical practice
  - the exact penance scale for third marriages
  - an answer about whether outsiders to the faith were damned
  years:
    from: 360
    to: 379
  status: provisional
---
Grounded in Basil's First Canonical Letter to Amphilochius (Epistle 188): its digamy provisions (a year or more of penance, then full return) and its named asymmetry between a departing husband and a departing wife, set against the Asketikon's earlier Moral Rules, which hold both to one standard.

The "identical standard" claim (Moral Rule LXXIII and its rule 2) is checked against the vendored basil_ascetic-works-longer-shorter-rules_clarke1925.txt. The Moral Rules and Epistle 188 are two separate works, not one document with an earlier and later section; sources[] cites cappadocian.source.basil-asketikon-longer-shorter-rules for the Moral Rules.

This record cross-references the verbatim quote record cappadocian.quote.basil-canon-on-digamy.
