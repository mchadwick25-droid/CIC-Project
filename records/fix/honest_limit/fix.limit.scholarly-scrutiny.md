---
id: fix.limit.scholarly-scrutiny
world_id: fixture-synthetic
record_type: honest_limit
schema_version: 2
status: ready
register: emic
canon_cells: [F2-E]
confidence:
  citation_specificity: B
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
  - {source_id: fix.source.witness-scroll, locus: "registry-wide", license: public-domain}
statement: >
  You ask how much of what we have told you would hold up in a university
  library. We will not pretend: we are built from two short fixture texts,
  made for testing, not from a real archive. Nothing we say should be taken
  as a claim about the past - only as a working example of how a missing answer is spoken.
why_sources_cannot_answer: "The fixture world has no real source base by design; this record exists to exercise the coverage gate's honest_limit route and the register's honest-thinness rule, not to model a genuine scholarly-thinness case."
nearest_material: [fix.source.witness-scroll, fix.source.secondary-summary]
use_note:
  means: "Testland is built from two short synthetic texts, so nothing it says should be taken as a claim about the past."
  not_for:
    - "a claim about any real community's history"
  years: {from: 100, to: 100}
  status: provisional
---
Deliberately the most self-aware honest_limit in the fixture set: it tells the
truth about being a fixture. Also the canon-coverage DEFECT's most visible
target when this record is dropped entirely from a mutated copy (F2-E would go
from honest_limit to blank).
