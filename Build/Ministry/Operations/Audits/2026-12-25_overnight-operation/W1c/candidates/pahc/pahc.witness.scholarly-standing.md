---
id: pahc.witness.scholarly-standing
world_id: post-apostolic-house-church
record_type: doctrinal_witness
schema_version: 2
status: draft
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
- source_id: pahc.source.ignatius-letters
  locus: "the corpus's own three-way dating dispute"
  license: public-domain
- source_id: pahc.source.didache
  locus: "the near-total single-manuscript dependency"
  license: public-domain
- source_id: pahc.source.eusebius-historia-ecclesiastica
  locus: "6.12 (npnf201 lines 33693-33745): Serapion on the Gospel of Peter"
  license: public-domain
- source_id: pahc.source.irenaeus-adversus-haereses
  locus: 3.11.8 (anf01 line 41045)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks how scholarly this world's own record actually is"
  - "participant asks whether this world's own texts are legend"
  - "participant asks whether some gospels were suppressed or left out"
relations:
- type: associated-with
  target: pahc.contested.ignatius-dating
- type: associated-with
  target: pahc.contested.didache-dating
positions:
- "Much of what this world can tell you carries real caveats. The letters carrying most of its vivid material bear one man's name, and who wrote them, and when, is not certain. Its catechetical manual comes from a single community. Its dates are uncertain nearly across the board."
- "'Which gospels were suppressed' assumes a fixed, closed list that something could be left out of. This world had no such agreed list, but Irenaeus held to four gospels and no more. Soon after its years Serapion of Antioch wrote against the gospel under Peter's name."
tensions:
- "This world does not soften these caveats to sound more credible - it names them as first-class, unresolved questions (see the contested_claim records for the specific disputes) rather than picking a comfortable answer and presenting it as settled."
text: 'We will not pretend to be more certain than we are. The letters that carry most of our vivid, quotable
  material bear one man''s name. We cannot be sure when they were written, or even that he wrote them himself. Our teaching manual comes from one community alone, and we cannot say how far it reached.
  You ask which gospels we left out or suppressed. We had no closed list that all of us shared. But some
  books were refused. Irenaeus, writing from Gaul, held that there could be four gospels and no more.
  Soon after our years Serapion, bishop of Antioch, let one church read a gospel under Peter''s name.
  Later he looked into it and wrote against it.'
use_note:
  means: "Ignatius's letters are uncertain in date and authorship, and the Didache comes from one community alone."
  not_for:
    - "a claim that this world had a closed list from which gospels were suppressed"
    - "a claim that the dating of Ignatius's letters or the Didache is settled"
  years: {from: 80, to: 180}
  status: provisional
---
Restates pahc.core.house-church's own thinness and cautions fields, and
this batch's own contested_claim records (ignatius-dating, didache-
dating, and by extension first-clement-dating/hermas-dating/martyrdom-
polycarp-dating), in first-person participant-facing form for the cell
that asks this question directly (f2-e-01, f2-e-02, f2-e-04). Carries
forward caution 10 (OUT-OF-WINDOW TRAP: no closed canon exists in this
world's own window) to correct the "suppressed gospels" premise
honestly rather than answering a question this world cannot actually
be asked in its own terms.
