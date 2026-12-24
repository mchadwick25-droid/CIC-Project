---
id: cappadocian.story.forty-sebaste
world_id: cappadocian-trinitarian
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: B
  verification_state: unverified
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: "Widely Accepted as an authentic early cult and liturgical tradition, per Doc_09's own confidence column; the passion details themselves (the pond, the one who broke, the guard who took his place) are traditional, not independently verified reporting. cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas is one of the three sources this build already caught as falsely-claimed-verified and corrected to verification_state: unverified - carried forward honestly here rather than repeated as settled."
sources:
- source_id: cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas
  locus: "the homily on the Forty of Sebaste; its Greek is vendored in PG 31 (cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt, file line 38427) and is not read here"
- source_id: cappadocian.source.basil-letters-general-corpus
  locus: "npnf208 Prolegomena, the editor's summary of Homily XIX: forty soldiers under Licinius, a.d. 320, 'plunged for a whole night into a frozen pond in the city' in sight of a hot bath; and the editors' report that Emmelia erected the Annesi chapel for the Forty, with their relics"
  license: public-domain
- source_id: cappadocian.source.gregory-nyssa-forty-martyrs-theodore-recruit-homilies
  locus: "Gregory of Nyssa's own homilies on the Forty"
- source_id: cappadocian.source.gregory-nyssa-in-xl-martyres-ii
  locus: "the homily the editors cite for the Annisa chapel; its Greek is vendored in PG 46 (cic/texts/gregory-nyssa_opera-omnia-pg46-grc-lat_migne1863.txt, heading at file line 56701; see cappadocian.source.gregory-nyssa-in-xl-martyres-ii) and is not checked for this story"
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks for a martyr story, or about how this world remembered the recent persecutions"
  - "participant asks about relics, feasts, or the family's own connection to a cult"
  prefer_instead:
  - "participant asks about the feast's crowd and market - retrieve cappadocian.story.panegyris-shrine instead"
  - "participant asks about the meaning of martyr and shrine - retrieve cappadocian.term.martys-martyrion instead"
relations:
- type: associated-with
  target: cappadocian.figure.forty-of-sebaste
- type: illustrates
  target: cappadocian.gravity.martyrs-land
narrative_tier: 2
narrative_tier_justification: "Tier 2 (community tradition): the earliest surviving witnesses to this cult are preached within a century of the deaths - not eyewitness testimony, but early, convergent across two independent preachers, and tied to a real, dated liturgical calendar rather than legend invented from nothing. The specific passion details are traditional rather than independently verified reporting."
tellable_as: "Forty soldiers are left to freeze on a pond for their faith, one breaks, and the guard watching them takes his place."
text: >-
  Around 320, in one of the last persecutions, forty
  soldiers of the Roman army at Sebaste in Lesser Armenia were condemned
  for being Christians. Their punishment was exposure: stripped, they were
  made to stand through a winter night on a frozen pond, with a warm bath
  left steaming on the shore as the one thing offered to whoever would deny
  the faith and step out of the cold. Tradition holds that one of the forty
  broke before the night ended and left for the warm water - and that a
  guard set to watch over them, moved by what he saw, took off his own
  clothes and joined the remaining thirty-nine on the ice, professing the
  faith the other man had just abandoned, so that the number of martyrs
  stayed forty. All died. The cult of the Forty was, for us, our
  own fresh martyr-memory - not a story from a distant, half-legendary
  past, but within living memory of the martyrs' own grandparents'
  generation. Basil and Gregory of Nyssa both preached on their feast, and
  the family into which Gregory, Basil, and Macrina were born held its own
  direct connection to the cult: their mother, Emmelia, is remembered for
  building the family's own chapel at Annisa for the Forty, where
  the relics were placed. That tied our freshest martyr memory
  directly into our own household.
telling: "It was around the year 320, in one of the last persecutions. At Sebaste in Lesser Armenia, forty soldiers were condemned for being Christians.\n\nAs our church remembers it, they were stripped and made to stand through a winter night on a frozen pond. A warm bath steamed on the shore. It was offered to any man who would deny the faith and step out of the cold.\n\nThe tradition says one of the forty broke before the night ended and went to the warm water. It says a guard set to watch them was moved by what he saw. He took off his own clothes and joined the rest on the ice. He confessed the faith the other man had just abandoned, so the martyrs still numbered forty. All of them died.\n\nBasil and Gregory of Nyssa both preached on the feast of the Forty. Their mother, Emmelia, is remembered for building the family's chapel at Annisa for the Forty, where the relics were placed."
absent_detail: "Nothing written by any of the Forty themselves, or by the guard who is remembered as joining them, is told here. The specific narrative details belong to the tradition that grew up around the cult, not to a contemporary eyewitness's telling."
modern_contrast: >-
  A modern reader might expect a martyr story this vivid to come from a
  contemporary trial record. This world's own record is closer to a homily
  preached at an annual feast, generations after the event, drawing on a
  real cult and calendar rather than a court transcript - remembered and
  retold as this world's freshest martyr memory, not chronicled as it
  happened.
use_note:
  means: "Forty soldiers were left to freeze on a pond around 320, and the cult with its feast and family relics shows how fresh our memory of martyrs was."
  not_for:
    - "the passion details as eyewitness report, since they are traditional"
    - "the soldier who broke and the guard who took his place as known fact"
    - "the feast's crowd and market"
    - "the meaning of martyr and shrine"
  years: {from: 320, to: 394}
  status: reviewed
---
Derived from Doc_09 entry #11 (Tier 2). The family-relic thread (Emmelia)
is included directly in the text per Doc_09's own explicit usage guidance
("the family relic-connection may be added with its source named") -
sourced to the npnf208 editors' report, because the Greek of
cappadocian.source.gregory-nyssa-in-xl-martyres-ii (PG 46) has not been
checked for it. See
cappadocian.figure.emmelia for the boundary-figure reasoning on why she
gets a figure record but not her own protagonist story.

SOURCING HONESTY CARRIED FORWARD: cappadocian.source.basil-martyr-
homilies-forty-gordius-julitta-mamas is unverified in this world's own
Source Registry - the same honesty already established at B-1/B-1a/B-2 is
carried into this record's own confidence block rather than repeated as
an overclaim a fourth time.

FEC / GRAVITY LINKAGE (parked for B-5; see cappadocian.story.famine-open-
barns's body note for the full statement of this project precedent):
illustrates Supporting Gravity 5 (the martyrs' land, Doc_04 §4) directly -
this IS that gravity's own anchor case, named as such at Doc_04 §4
("the freshest martyr-memory of any world in this project's current
set").

CONVERTED AT B-5: real relations[] entry added above - illustrates
cappadocian.gravity.martyrs-land, with the reciprocal back-edge declared
on that gravity record.
