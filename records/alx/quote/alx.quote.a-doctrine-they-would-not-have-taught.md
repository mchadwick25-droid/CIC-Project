---
id: alx.quote.a-doctrine-they-would-not-have-taught
world_id: alexandria-catechetical
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- C-E
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented as Origen's own argument, made in open reply to a named pagan critic. It is an inference from the disciples' conduct, not independent testimony to the resurrection, and Origen presents it as exactly that - a proof he 'holds' rather than a fact he witnessed.
sources:
- source_id: alx.source.origen-contra-celsum
  locus: "Contra Celsum, Book II, ch. LVI, answering the charge that Jesus only seemed to die and faked the rising (cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 41593-41600)"
  license: public-domain
text: >-
  But a clear and unmistakeable proof of the fact I hold to be the undertaking of His disciples, who devoted themselves to the teaching of a doctrine which was attended with danger to human life,—a doctrine which they would not have taught with such courage had they invented the resurrection of Jesus from the dead; and who also, at the same time, not only prepared others to despise death, but were themselves the first to manifest their disregard for its terrors.
modern_rendering: >-
  But I hold that a clear and unmistakable proof of the fact is what his
  disciples undertook. They gave themselves to teaching a doctrine that
  put human life in danger. They would not have taught it with such
  courage if they had invented the resurrection of Jesus from the dead.
  And at the same time, they did not only prepare others to despise death.
  They were themselves the first to show their disregard for its terrors.
speaker_or_author: Origen of Alexandria, Against Celsus
license: verbatim
modern_lens_note: >-
  The argument is about sincerity, not about evidence in the modern sense: nobody dies for what they know they made up. That is a real argument and it is also a limited one - it establishes that the disciples believed it, which is not the same as establishing that it happened, and Origen does not claim otherwise here.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks how anyone knows the resurrection really happened"
  - "participant asks what evidence this world had for its central claim"
  - "participant asks whether the disciples could have invented it"
  prefer_instead:
  - "participant asks for Athanasius's argument from Christians' fearlessness of death - retrieve alx.quote.athanasius-death-trampled-down"
relations:
- type: associated-with
  target: alx.dw.resurrection
use_note:
  means: "Origen, answering Celsus in Contra Celsum II.56, argues that the disciples' dangerous, courageous preaching proves they did not invent the resurrection."
  not_for:
    - "a claim that Origen offers eyewitness or independent testimony to the resurrection rather than an inference from the disciples' conduct"
    - "a claim that the argument proves the resurrection happened, rather than that the disciples sincerely believed it"
    - "Athanasius's argument from Christians' fearlessness of death"
  years: {from: 248, to: 248}
  status: reviewed
reading_card:
  setting: Origen, late in life at Caesarea, answers the pagan Celsus, who called the resurrection a conjurer's
    trick.
  source_says: Jesus died in public, so he could not slip away like legendary heroes. The disciples' dangerous
    preaching shows they did not invent the rising.
  historians_conclude:
    text: "Origen wrote Against Celsus at Ambrose's request, as a reply to Celsus's book A True Discourse. Here he answers one charge by pointing to what the disciples did."
    confidence: Documented
  contributes: It shows the resurrection defended by public reasoning against an outsider.
  whose_view: Origen's own case, made outside Alexandria. His writings dominate the record, so it is not
    automatically the community's.
  open: It infers belief from conduct; it is not eyewitness testimony.
  reads_differently_today: Nobody dies for a story they know they made up. That shows the disciples believed
    it, not that it happened, and Origen claims no more.
  sources:
    setting: alx.source.origen-contra-celsum, record body (written in Caesarea, c. 248); Contra Celsum
      II.55-56, anf04 lines 41560-41593
    source_says: alx.source.origen-contra-celsum, Contra Celsum II.56, anf04 lines 41560-41600
    historians_conclude: "anf04 Against Celsus, Preface 1 (line 35886: Ambrose wished Origen to reply to the charges of Celsus); II.1 (line 39095: 'the treatise of Celsus, entitled A True Discourse'); II.56 (lines 41593-41600)"
    contributes: alx.term.anastasis; Doc_05_Ecological_Reconstruction.md §5 (Forces)
    whose_view: 'Build/worlds/alx/Doc_02_Source_Ecology.md §3.1 (Origen: systemic author-gravity risk;
      later work in Caesarea)'
    open: alx.quote.a-doctrine-they-would-not-have-taught, use_note.not_for
    reads_differently_today: alx.quote.a-doctrine-they-would-not-have-taught, modern_lens_note
---
alx.dw.resurrection has cited this argument since it was written and could
not show it: C-E was served by that witness alone, with no quote and no story, which the Program
Spec's coverage rule forbids ("never only propositional records").

Kept unedited to its full length because the qualification is inside the sentence. Origen says "I
hold to be" - he is offering a judgment, in a debate, against a named opponent who had just
accused him of a conjuring trick. Trimming to "a doctrine which they would not have taught" would
turn an argument into an assertion.
