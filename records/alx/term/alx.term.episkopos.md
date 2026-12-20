---
id: alx.term.episkopos
world_id: alexandria-catechetical
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
- F3-T
confidence:
  citation_specificity: B
  verification_state: named-not-rechecked
  evidentiary_weight: corroborating
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: alx.source.athanasius-festal-letters
  locus: "(annual formation calendar)"
  license: public-domain
- source_id: alx.source.athanasius-de-decretis
  locus: 19-20
  license: public-domain
- source_id: alx.source.clement-stromateis
  locus: VI.13
  license: public-domain
- source_id: alx.source.athanasius-apologia-contra-arianos
  locus: "11, the Egyptian bishops' letter (the cup of the mysteries belongs only to those who preside over the Catholic Church, to whom alone it pertains to give the Blood of Christ; Ischyras never appointed by the Church, Alexander admitting the Meletian presbyters; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 22490-22510) and 18 (corn given for widows, Athanasius getting nothing from it but the trouble of helping them; lines 22753-22757)"
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: "Letter 2, for 330, section 8 (we begin the fast of forty days; let us begin the holy Paschal week; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 65106-65116)"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - what a bishop's role is, or what grounds episcopal authority here
  - Athanasius as a formation figure, or the bishop's relationship to the Eucharist
  prefer_instead:
  - asking primarily about the teacher's formation function (retrieve alx.term.didaskalos)
  - asking about the Eucharist's own formation function rather than who presides at it
relations:
- type: associated-with
  target: alx.quote.the-grades-here-in-the-church
- type: tension-with
  target: alx.term.didaskalos
- type: associated-with
  target: alx.term.ekklesia
plain_meaning: More than a church manager. The bishop governs how the community is formed and guards what it received.
world_word: episkopos (overseer)
false_friend:
- a diocesan executive whose office is only to manage clergy and finances
- the teacher's organizational superior
senses:
  informational: "Episkopos means overseer. The bishop guards what the community received, presides at the Eucharist, and sets the community's yearly fast and feast. In Athanasius's day the bishop also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows. He was more than the keeper of those goods and offices."
  evidential: Athanasius's Festal Letters show a bishop setting the whole Egyptian church's annual
    formation rhythm; his De Decretis shows the same office guarding the Nicene confession against the
    Arian alternative; Clement treats the bishop as a human participant in the community's divine
    governance.
  personal: "Clement spoke of the perfected believer, the one who lives the Gospel fully. Such a one, he said, is in truth a presbyter of the Church, \"not as being ordained by men, nor regarded righteous because a presbyter, but enrolled in the presbyterate because righteous.\" He was not telling how the church chose its presbyters."
  translational: "Isn't a bishop just a church administrator, the head of a diocese? This world saw the office differently. The bishop guided how the community was formed. In Athanasius's day he also cared for its clergy and its poor, but he was more than the manager of an institution."
quick_meaning: More than an administrator. The bishop leads formation and guards the faith.
distortion_risk: high
use_note:
  means: "The bishop led how the people were formed and kept the faith they received, more than he ran clergy and goods."
  not_for:
    - "describing the bishop as only a diocesan executive"
    - "presenting the bishop as the teacher's organizational superior"
    - "projecting Athanasius's fourth-century episcopal role back onto Clement's time"
  years: {from: 180, to: 373}
  status: provisional
---
