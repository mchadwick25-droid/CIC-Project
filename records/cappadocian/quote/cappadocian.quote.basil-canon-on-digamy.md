---
id: cappadocian.quote.basil-canon-on-digamy
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F6-T
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: cappadocian.source.basil-canonical-letters-to-amphilochius
  locus: "Letter CLXXXVIII (Ep. 188, the First Canonical Letter), Canon IV (cic/texts/npnf208_basil-letters-select-works.xml, lines 35030-35035)"
  license: public-domain
text: >-
  In the case of trigamy and polygamy they laid down the same rule, in
  proportion, as in the case of digamy; namely one year for digamy (some
  authorities say two years); for trigamy men are separated for three
  and often for four years; but this is no longer described as marriage
  at all, but as polygamy; nay rather as limited fornication.
speaker_or_author: cappadocian.figure.basil
license: verbatim
modern_lens_note: >-
  A modern reader may hear "one year for digamy" as an arbitrary
  penalty, or hear "limited fornication" (his word for a third
  marriage) as simple condemnation. Basil is doing something more
  precise: setting a graded scale, keyed to how far a practice departs
  from a first marriage kept whole - a second marriage gets the
  shortest, defined term of penance and is still called marriage; a
  third gets three or four years and is reclassified as something the
  Canon no longer dignifies with that name at all. The harshness rises
  with the departure from the norm, but even the harshest case in this
  passage still names a set term, not permanent exclusion.
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks how long the penance for a second marriage actually lasted, in this world's own terms"
  - "participant asks whether this world treated second and third marriages the same way"
  prefer_instead:
  - "participant asks about the unequal blame of husbands and wives after separation - retrieve cappadocian.dw.marriage-ending instead"
  - "participant asks about the four-stage penance for taking a wife by seduction or violence - retrieve cappadocian.quote.basil-canon-to-amphilochius instead"
relations:
- type: associated-with
  target: cappadocian.dw.marriage-ending
modern_rendering: >-
  For third marriages and more, they laid down the same rule as for a second marriage,
  in proportion. A second marriage carries one year (some authorities say two years).
  For a third marriage, men are separated for three years, and often for four. But this
  is no longer called marriage at all. It is called polygamy, meaning many marriages, or
  rather, limited fornication.
use_note:
  means: "Canon IV of Basil's First Canonical Letter sets a graded penance of one or two years for a second marriage and three or four for a third."
  not_for:
    - "the unequal blame of husbands and wives after separation, which is not in this canon"
    - "the four-stage penance for taking a wife by seduction or violence"
    - "a third marriage as permanent exclusion, when the canon still names a set term"
    - "these penance terms as uniform practice across every church of the era"
  years: {from: 374, to: 374}
  status: reviewed
---
Verified verbatim directly against the vendored
npnf208_basil-letters-select-works.xml (the div's own XML id is
"ix.clxxxix", but its printed heading at line 34733 reads "Letter
CLXXXVIII." - the div id runs one notch ahead of the letter's own
printed number, the same drift pattern seen elsewhere in this file.
Traditionally Epistle 188, the First Canonical Letter - the same letter cappadocian.dw.marriage-
ending's own sources[] already cites for "the First Canonical Letter's
own provisions on digamy, penance, and the custom governing blame after
separation." Canon IV, found via `grep -n "In the case of trigamy and
polygamy"`, hits line 35030; quoted text runs lines 35030-35035.
Double-spacing in the source file's own typesetting normalized to single
spaces; inline footnote markers stripped; no wording added, dropped, or
reordered.

Canon IV states this world's own canonical practice governing second and
third marriages during this life (penance terms, and the shift from
"marriage" to "polygamy"/"limited fornication" language at the third)
directly, in Basil's own words, matching the specific claim
cappadocian.dw.marriage-ending makes.

The spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
