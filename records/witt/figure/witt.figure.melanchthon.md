---
id: witt.figure.melanchthon
world_id: lutheran-wittenberg-and-its-congregations
record_type: figure
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: Documented as the Augsburg Confession's own drafter, directly attested by the document's
    own title page and preface as read in this library's vendored edition. This library also holds his
    own Apology of the Confession, with his greeting to the reader, and Luther's many letters to and
    about him (Currie) and Table Talk sayings that name him; it gives no full personal history.
sources:
- source_id: witt.source.melanchthon-augsburg-confession
  locus: Title page ("Melanchthon (drafter)") and Preface, addressed to the Emperor at the 1530 Diet of
    Augsburg; the signers' list at the close (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines
    1556-1567)
  license: public-domain
- source_id: witt.source.melanchthon-apology-of-the-augsburg-confession
  locus: 'Ap 97-100: "Philip Melanchthon Presents His Greeting to the Reader" - his own preface to the Apology'
  license: public-domain
- source_id: witt.source.luther-letters-currie
  locus: 'Currie 6319, 13335, 13516, 13648, 13769 (letters headed "To Philip Melanchthon")'
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - a participant asks who drafted the Augsburg Confession, or who Melanchthon was
  - a participant asks how the movement's teaching was put into a single institutional document
claim_guards:
- a participant wants a full personal biography of Melanchthon, which we must not supply - we hold the Confession he drafted, his own Apology of it, and Luther's letters to and about him, not a telling of his whole life
names:
- name: Melanchthon
  tag: in-world
- name: Philip Melanchthon, drafter of the Augsburg Confession (1530)
  tag: scholarly
dates:
  display: Documented in this library only as the Augsburg Confession's own drafter, 1530; no vendored
    source held here gives any other date for him.
narratable: true
bridge_line: >-
  The scholar who wrote the Augsburg Confession in 1530. An Elector, princes, and two city councils signed
  it before the Emperor, and it set out the movement's teaching in one text.
relations:
- type: associated-with
  target: witt.story.diet-of-augsburg-1530
- type: associated-with
  target: witt.gravity.justified-by-faith-alone
- type: associated-with
  target: witt.gravity.two-governments
---
