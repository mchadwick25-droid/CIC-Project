---
id: witt.figure.speratus
world_id: lutheran-wittenberg-and-its-congregations
record_type: figure
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: illustrative
  formation_confidence: Documented
  divergence_note: >-
    Documented only as the named author of three of the eight hymns in Wittenberg's first hymn-book (1524),
    per Bacon's own bibliographic account, directly read and verified. Inferential-Thin for everything
    else: the window anecdote itself is Tier 3, related rather than documented, and - on this record's
    own direct re-reading of the vendored text - does not actually name Speratus as the anecdote's own
    wanderer; only the hymn is his. No biographical detail about Speratus survives in this library beyond
    his authorship of the hymns themselves.
sources:
- source_id: witt.source.leonard-introduction-to-the-hymns-of-martin
  locus: Bacon's own bibliographic note naming "not less than three" of the 1524 hymn-book's four hymns
    as Speratus's own, including "Es ist das Heil uns kommen her"; the window anecdote, which names only
    "a wanderer from Prussia," not Speratus by name, as its own singer (cic/texts/luther_hymns_bacon-allen.txt,
    lines 685-692 and 105-109)
  license: public-domain
retrieval:
  tier: 3
  retrieve_when:
  - a participant asks who wrote the hymn sung under Luther's window
  - a participant asks about the authors of Wittenberg's first hymn-book beyond Luther himself
  prefer_instead:
  - claiming Speratus himself was physically present, singing under Luther's window - the vendored text
    names only an unnamed wanderer as the singer, Speratus only as the hymn's author
  - narrating any biographical detail about Speratus beyond his authorship of these hymns as our own knowledge
    - only later editors tell more of him, such as his German version of Luther's order of the Mass and
    his later office in Prussia
names:
- name: Paul Speratus, author of the hymn
  tag: in-world
- name: Paul Speratus (named author of hymns in the 1524 Wittenberg hymn-book)
  tag: scholarly
dates:
  display: Documented in this library only as one of the named authors of Wittenberg's first hymn-book,
    printed 1524; no birth or death date, and no other biographical detail, is given by any vendored source
    held here.
narratable: true
bridge_line: >-
  Later tellers name Paul Speratus as the writer of at least three of the eight hymns in the first Wittenberg
  hymn-book, in 1524. One of his hymns is said to have delighted Luther when a traveler
  from Prussia sang it beneath his window.
relations:
- type: associated-with
  target: witt.story.speratus-hymn-under-the-window
- type: associated-with
  target: witt.gravity.german-for-the-people
---
