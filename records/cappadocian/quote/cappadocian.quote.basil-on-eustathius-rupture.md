---
id: cappadocian.quote.basil-on-eustathius-rupture
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-T
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: cappadocian.source.basil-eustathius-rupture-letters
  locus: "Letter CCXXVI (Ep. 226), 'To the ascetics under him,' sec. 3 (cic/texts/npnf208_basil-letters-select-works.xml, lines 39744-39753)"
  license: public-domain
text: >-
  They falsely accuse me of introducing novelties about the Holy Spirit.
  Ask what the novelty is. I confess what I have received, that the
  Paraclete is ranked with Father and Son, and not numbered with created
  beings. We have made profession of our faith in Father, Son, and Holy
  Ghost, and we are baptized in the name of Father, Son, and Holy Ghost.
  Wherefore we never separate the Spirit from conjunction with the
  Father and the Son.
speaker_or_author: cappadocian.figure.basil
license: verbatim
modern_lens_note: >-
  A modern reader who arrives here through the letter's earlier
  paragraphs - full of talk of calumny, slander, and wounded friendship
  - could easily mistake the whole rupture with Eustathius for a
  personality conflict, the kind of falling-out any long friendship
  might eventually survive. The specific charge Basil is answering was
  not vague, and it was not personal: "novelties about the Holy Spirit"
  was the live technical accusation that he had abandoned an older,
  deliberately unclear way of speaking about the Spirit that let a
  bishop avoid saying outright whether the Spirit shared the Father and
  Son's own uncreated rank or belonged among the things God made.
  Basil's answer refuses that vagueness on the spot: the Spirit is
  "ranked with Father and Son, and not numbered with created beings."
  That is precisely the line his own former mentor would not draw,
  which is why this ended in permanent separation rather than
  reconciliation.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks why Basil broke off communion with his old friend and mentor Eustathius"
  - "participant asks what the actual doctrinal disagreement over the Holy Spirit was about"
  prefer_instead:
  - "participant asks about the treatise argument that the Spirit is ranked with the Father - retrieve cappadocian.quote.spirit-numbered-with-father-and-son instead"
relations:
- type: associated-with
  target: cappadocian.dw.catholic-and-its-rivals
modern_rendering: >-
  They falsely accuse me of bringing in something new about the Holy Spirit.
  Ask them what the new thing is. I confess what I have received: the
  Paraclete is ranked with the Father and the Son, and not counted among
  created things. We have professed our faith in Father, Son, and Holy
  Spirit, and we are baptized in the name of Father, Son, and Holy Spirit.
  So we never separate the Spirit from union with the Father and the Son.
use_note:
  means: "Basil, writing to ascetics loyal to him after the break with Eustathius, denies teaching novelties and confesses the Spirit ranked with Father and Son."
  not_for:
    - "the treatise argument that the Spirit is ranked with the Father"
    - "the rupture with Eustathius as a merely personal falling-out"
    - "Eustathius's own account of the break, which this one-sided letter does not supply"
  years: {from: 375, to: 375}
  status: reviewed
---
Verified verbatim directly against the vendored
npnf208_basil-letters-select-works.xml (Letter CCXXVI / traditional Ep.
226, "To the ascetics under him," sec. 3; lines 39744-39753 of the
vendored file. The quoted text's own closing clause, "with the Father
and the Son," lands on line 39753, one line past an inline endnote
anchor. `grep -n -i "eustathius"` locates the letter's div block at line
39596 and its printed number "CCXXVI." at line 39599).
Normalization applied: NPNF's double space after sentence-final periods
collapsed to a single space, and inline footnote markers/anchors
stripped; no wording added, dropped, or reordered.

This letter is Basil's own defense to the ascetic communities loyal to
him after the final break with Eustathius of Sebaste, and sec. 3 is
the passage where he names the actual doctrinal line at stake rather
than the surrounding calumny and politics: whether the Holy Spirit
ranks with the uncreated Father and Son or is to be numbered among
created things. It backs cappadocian.dw.catholic-and-its-rivals'
specific claim that a figure "once close enough to us to have been our
own ascetic movement's own reformer, came to deny the Spirit's own full
standing" - here is Basil, in his own voice at the moment of rupture,
stating the standing he holds and will not blur, which is exactly the
boundary Eustathius's own faction would not cross. It closes F3-T by
showing the rival-boundary claim resting on a real, citable doctrinal
sentence rather than a generic assertion of orthodoxy.

The spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
