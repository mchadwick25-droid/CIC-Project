---
id: fix.core.fixture-world
world_id: fixture-synthetic
record_type: world_core
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
  - {source_id: fix.source.witness-scroll, locus: "front matter", license: public-domain}
time_window: {start: 100, end: 100}
horizon: "A single synthetic year, Testland. No real time or place - built only to exercise every gate, builder, and admission check before a real world is built."
formation_logic: "The fixture is thin on purpose. Eight questions carry real content: five are answered, and three are named as missing. Both coverage routes get tested this way. Everything else is left out on purpose, not by mistake."
thinness: "Synthetic. Thin everywhere except the eight seeded questions."
cautions: "Never treated as a real world. It goes no further than 'built'. It has no census id, and it never enters admission for real. The stage-5 live safety script and the stage-1 and stage-4 gate and admission selftests use it as their target."
---
The fixture world exists solely to prove the pipeline (M1-M5) against known-good and
known-bad data before any real world (Alexandria) is built. See fixtures/README.md
for how records/fix/** and fixtures/seeded_defects.yaml work together.
