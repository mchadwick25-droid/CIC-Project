---
id: don.gravity.rebaptism-boundary-marking
world_id: donatism
record_type: gravity
schema_version: 2
status: draft
register: etic
canon_cells:
- F4-I
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: The bare fact of the practice is Documented (Doc_04 SS3.2), resting on the vendored
    Optatus/Augustine corpus and Petilian's quoted words; the Gregory correspondence (Registry row 54)
    is also vendored and directly confirms rebaptism as a live Donatist practice in Numidia as late as
    592, but is not needed to establish the bare-practice claim itself, which the 4th/5th-century corpus
    already documents directly -- this document does not extend the Gregory material into a scale or character
    claim beyond the letters' own words (Doc_04 SS3.2's own Persistence-test discussion).
sources:
- source_id: don.source.augustine-donatist-correspondence
  locus: 'Letter XCIII, section 43: Tyconius on a council of 270 Donatist bishops at Carthage, which let traditors be received without baptism if they refused it, and on Donatus keeping communion with bishops who did so -- cic/texts/npnf101_augustine-confessions-letters.xml, lines 39045-39072'
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-donatists
  locus: 'On Baptism, Against the Donatists: seven books on the practice'
  license: public-domain
- source_id: don.source.augustine-answer-to-letters-of-petilian
  locus: 'Answer to the Letters of Petilian, largely given to the practice'
  license: public-domain
- source_id: don.source.petilian-of-constantina-letters-quoted
  locus: 'Petilian''s letters as Augustine quotes them in his reply'
  license: public-domain
- source_id: don.source.gregory-great-epistolae-selectae-turchi
  locus: 'Gregory''s letters of 592 and 594 on Donatist rebaptism: in Numidia in 592, in Africa in 594'
  license: public-domain
- source_id: don.source.code-of-canons-african-church-419
  locus: 'the canons of the Council of Carthage of 419 on receiving Donatist clergy'
  license: public-domain
relations:
- type: illustrated-by
  target: don.demo.baptism-threshold
- type: associated-with
  target: don.gravity.ministerial-purity
- type: associated-with
  target: don.gravity.parallel-institutional-hierarchy
- type: associated-with
  target: don.gravity.refusal-of-imperial-legitimacy
- type: associated-with
  target: don.gravity.purity-rigor-vs-institutional-reception
- type: associated-with
  target: don.force.cyprianic-rigorist-inheritance
- type: associated-with
  target: don.force.oscillating-imperial-policy
- type: associated-with
  target: don.force.sustained-purity-rebaptism-practice
- type: associated-with
  target: don.contested.maximianist-reception
name: Rebaptism as Boundary-Marking Practice [PRIMARY]
description: >-
  Rebaptism was the rite by which a person crossed into our church and was marked as a member. It was central to our life.

  Two works, On Baptism and Answer to the Letters of Petilian, deal largely with this practice. Rebaptism marks who truly belongs.

  Much depended on it. A person's membership did. So did the canons of the Council of Carthage in 419 on receiving Donatist clergy. So did the Maximianist precedent, when clergy were taken back without rebaptism. That precedent matters only because the rite was the normal rule it broke.

  A person entered, or re-entered, through this act of worship, so it formed people directly and strongly. Of all our marks of belonging, it was the most plainly enacted and the most personally felt.

  Imperial law paid it sustained attention. Rebaptizing Catholics was itself a targeted offense. It also shaped the concerns of the 411 Conference. It was the settled rule by the time of that conference. At first it was not kept everywhere. Tyconius, who was one of ours, tells of an early council at Carthage. Two hundred and seventy of our bishops sat for seventy-five days. They agreed to take traditors into communion even if they would not be baptized. He says some of our bishops did so for forty years, and Donatus stayed in communion with them.

  Petilian argues for the practice in his own words, as Augustine quotes them. We have his words only inside a hostile text. Augustine's own writing speaks of the practice directly and repeatedly.

  Its roots lie in the rebaptism theology of Cyprian of Carthage.
manifestations:
- Augustine, On Baptism, Against the Donatists -- seven books devoted substantially to this one practice
- Petilian of Constantina's own quoted rebaptism-theology argument (Registry row 12)
- Gregory the Great's letter to Columbus, bishop of Numidia (592), ordering an inquiry into a bishop said to have been bribed to let a Donatist bishop be made, and reporting that Donatist rebaptism was spreading
classification: primary
use_note:
  means: "Rebaptism is the enacted rite of entry into the communion, marking who truly belongs, a central practice we can show from the origin through 411 on which membership and the 419 canons depend."
  not_for:
    - "a claim about the doctrine that a tainted hand confers nothing, the rite's doctrinal ground"
    - "a claim that the Maximianist reception shows rebaptism was not the normal rule"
    - "a claim about the scale or character of the practice after 411"
  years: {from: 311, to: 439}
  status: provisional
---
Re-derived from the approved Doc_04 SS3.2 (G2). relations[] carries the gravity<->gravity edges (G4, G5, T2) and gravity<->force edges (1B-1, 2A-1, 2B-1) named above. The illustrated-by edge (added by direct targeted edit, per wb_don_s27.py's own docstring RECIPROCITY -- not regenerated by that script itself) closes the inverse of don.demo.baptism-threshold's own illustrates edge to this record.

Augustine says the council is known only from Tyconius, and that Parmenian did not deny it. Tyconius said men were still alive who knew it was true.
