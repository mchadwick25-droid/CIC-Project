---
id: cappadocian.quote.basil-canon-to-amphilochius
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: cappadocian.source.basil-canonical-letters-to-amphilochius
  locus: "Letter CXCIX (Canonica Secunda), Canon XXII (cic/texts/npnf208_basil-letters-select-works.xml, lines 36336-36343)"
  license: public-domain
text: >-
  In the case of a man having a wife by seduction, be it secret or by
  violence, he must be held guilty of fornication. The punishment of
  fornicators is fixed at four years. In the first year they must be
  expelled from prayer, and weep at the door of the church; in the
  second they may be received to sermon; in the third to penance; in
  the fourth to standing with the people, while they are withheld from
  the oblation. Finally, they may be admitted to the communion of the
  good gift.
speaker_or_author: cappadocian.figure.basil
license: verbatim
modern_lens_note: >-
  A modern reader may hear "four years" and "expelled from prayer" as
  either uniquely harsh or as a euphemism for permanent excommunication -
  neither is right. This is a fixed, staged process with a defined exit:
  each year moves the offender to a named, less-restricted standing
  (barred from the building, then present for the sermon, then for
  penance, then standing with the congregation short of receiving
  communion), ending in readmission to "the good gift," the Eucharist.
  The ruling also treats "fornication" as a specific canonical category
  covering a man taking a wife by seduction or violence, not a vague
  catch-all for any sexual sin - Basil is legislating a concrete case,
  not moralizing in the abstract.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks how this world actually disciplined someone for a real offense, in concrete terms"
  - "participant asks whether this world's church discipline meant permanent exclusion or had a real path back"
  prefer_instead:
  - "participant asks about the penance terms for second and third marriages - retrieve cappadocian.quote.basil-canon-on-digamy instead"
relations:
- type: associated-with
  target: cappadocian.dw.power-and-its-discipline
modern_rendering: >-
  If a man takes a wife by seduction, whether secretly or by force, he must be held guilty
  of fornication. The punishment for fornicators is fixed at four years. In the first
  year, they must be expelled from prayer, and weep at the door of the church. In the
  second, they may be received to hear the sermon. In the third, they may be received to
  penance. In the fourth, they may be received to standing with the people, while they
  are still withheld from the oblation. Finally, they may be admitted to the communion of
  the good gift.
use_note:
  means: "Canon XXII of Basil's Second Canonical Letter fixes four graded years of penance, then readmission, for a man who took a wife by seduction or violence."
  not_for:
    - "the penance terms for second and third marriages"
    - "four years as the penance for every sexual offense rather than for this named case"
    - "a claim that this world's discipline meant permanent excommunication"
    - "proof that discipline was always enforced as written, which a canon alone cannot show"
  years: {from: 375, to: 375}
  status: reviewed
---
Verified verbatim directly against the vendored
npnf208_basil-letters-select-works.xml (Letter CXCIX, headed in the file
itself "Canonica Secunda" / "To Amphilochius, concerning the Canons",
Canon XXII, lines 36326-36343, id="ix.cc-p21", grep -n -i "canon" and a
direct read of the surrounding div2). Quoted from "In the case of a man
having a wife by seduction" through "communion of the good gift," the
back half of the same numbered canon paragraph; the passage's own first
three sentences (on men who keep women carried off by violence) are
left out because they are a separate sub-case not needed to state the
ruling this record cites. Double-spacing in the source file's own
typesetting normalized to single spaces; no wording added, dropped, or
reordered.

Chosen for F3-P specifically because it is Basil's own canon stating, in
his own words, exactly the claim cappadocian.dw.power-and-its-discipline
makes in general terms - that this world "built real, working machinery"
for wrongdoing, one that "graded penance by the offense, set terms of
exclusion, and set the path back into communion." This canon is that
machinery in operation on one concrete case: a named offense, a fixed
term, four graded stages of exclusion, and an explicit route back to the
Eucharist. Canon XXI of the same letter (the fornication/adultery
distinction) was left for a separate future record per this source's own
citation note; this canon was chosen instead because its graded, staged
penalty is the sharper, most literal match to the dw's own three-part
claim.

The spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
