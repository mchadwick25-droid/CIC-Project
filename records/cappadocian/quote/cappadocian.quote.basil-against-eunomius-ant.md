---
id: cappadocian.quote.basil-against-eunomius-ant
world_id: cappadocian-trinitarian
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- C-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Contested
  divergence_note: >-
    The vendored Basil letters print this passage as Letter XVI, under Basil's name. The same passage
    also stands in Gregory of Nyssa's Against Eunomius X (NPNF numbering),
    cic/texts/npnf205_gregory-nyssa-dogmatic-treatises.txt:19688-19712, so who wrote it is disputed.
sources:
- source_id: cappadocian.source.basil-letters-general-corpus
  locus: "Letter XVI ('Against Eunomius the heretic'), cic/texts/npnf208_basil-letters-select-works.xml, lines 24124-24151, a short letter distinct from the three-book treatise of the same general title"
  license: public-domain
text: >-
  He who maintains that it is possible to arrive at the discovery of
  things actually existing, has no doubt by some orderly method
  advanced his intelligence by means of the knowledge of actually
  existing things. It is after first training himself by the
  apprehension of small and easily comprehensible objects, that he
  brings his apprehensive faculty to bear on what is beyond all
  intelligence. He makes his boast that he has really arrived at the
  comprehension of actual existences; let him then explain to us the
  nature of the least of visible beings; let him tell us all about the
  ant. [...] The man who glories in his knowledge of the
  really-existing ought to tell us in the meanwhile about the nature
  of the ant. Next let him give us a similar physiological account of
  the power that transcends all human intelligence. But if your
  knowledge has not yet been able to apprehend the nature of the
  insignificant ant, how can you boast yourself able to form a
  conception of the power of the incomprehensible God?
speaker_or_author: cappadocian.figure.basil
license: verbatim
modern_lens_note: >-
  A modern reader may expect a rebuttal to a rival theologian's claim
  to know God's own essence to be another, competing piece of
  theology - a counter-argument on the same technical ground. Basil's
  actual move is different and sharper: he does not out-argue
  Eunumius's theology at all here, he undercuts the claim to
  comprehension itself by pointing at something absurdly small. If
  Eunomius cannot give a full physiological account of an ant, his
  claim to fully grasp the nature of God collapses on its own terms,
  before any doctrine is even discussed. This is the "harder unbelief
  is overconfidence, not honest not-knowing" argument in its original,
  polemical shape.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks why this world thought claiming to fully understand God was itself the deeper problem, worse than doubt"
  - "participant asks what Basil actually said against the rival teacher who claimed to grasp God's own essence"
  prefer_instead:
  - "participant asks about the teaching of endless growth toward God - retrieve cappadocian.dw.doubt-and-unfinished-growth instead"
relations:
- type: associated-with
  target: cappadocian.dw.want-to-believe
modern_rendering: >-
  Anyone who claims he can discover things as they really are must have
  trained his mind by some orderly method. He did so by knowing things that
  really exist. He must have practiced first on small, easy things. Only
  then could he turn his mind to what is beyond all understanding. He
  boasts that he has truly grasped real things. Then let him explain to us
  the nature of the smallest thing we can see. Let him tell us all about
  the ant. [...] Someone who prides himself on knowing what really is
  should tell us about the nature of the ant first. Next let him give us a
  similar account of nature for the power that is beyond all human
  understanding. But suppose your knowledge has not yet grasped the nature
  of the tiny ant. Then how can you boast that you can form an idea of the
  power of the God no one can grasp?
use_note:
  means: "Basil's short Letter XVI mocks Eunomius's claim to know God's essence by asking him first to explain the nature of an ant."
  not_for:
    - "the three-book treatise Against Eunomius, which we have not checked and which is not this letter"
    - "the teaching of endless growth toward God, which belongs to Gregory of Nyssa"
    - "a claim that Basil held God to be unknowable altogether rather than never fully comprehended"
    - "a fair summary of Eunomius's own position, which this hostile letter does not give"
  years: {from: 361, to: 363}
  status: reviewed
---
Verified verbatim directly against the vendored
npnf208_basil-letters-select-works.xml, Letter XVI ("Against Eunomius
the heretic," div id="ix.xvii", printed heading "Letter XVI." at line
24103), lines 24124-24132 (opening) and 24144-24151 (closing), found via
`grep -n "Against Eunomius the heretic"` then a direct read of the
surrounding div2. The "[...]" marks a genuine, disclosed omission of the
letter's own middle section (a long, itemized list of specific
anatomical questions about the ant - skeleton, sinews, gall bladder,
mode of reproduction, and so on) - kept out only for spoken length, not
because it says anything different; both halves kept are read
contiguously in the source, joined only across the omitted middle, with
no wording added, dropped, or reordered within either kept half.
Double-spacing in the source file's own typesetting normalized to single
spaces.

This Letter XVI passage is Basil's own argument aimed directly at
Eunomius's claim to grasp God's own essence completely - cited through
cappadocian.source.basil-letters-general-corpus, the vendored Letters,
since the three-book treatise Against Eunomius is held in Migne's
Greek (PG 29), which is not yet checked here (see
cappadocian.source.basil-against-eunomius). This quote backs the
dw's epistemology claim specifically; the dw's separate delayed-baptism
strand remains without its own quote in this batch - a real, honestly
named remaining gap, not filled here.

The spoken form is a modern-English translation, never the archaic original; the original stays as the record's own text field, shown at Level 3.
