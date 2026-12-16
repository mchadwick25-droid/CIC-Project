---
id: alx.quote.athanasius-death-trampled-down
world_id: alexandria-catechetical
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-T
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented as Athanasius's own argument in the standard English of the NPNF Athanasius volume, read directly at the section cited. What the argument RESTS on - that Christians of his own day visibly stopped fearing death - is his observation, not a checkable statistic.
sources:
- source_id: alx.source.athanasius-de-incarnatione
  locus: "On the Incarnation of the Word, sec. 29 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 17442-17450)"
  license: public-domain
text: >-
  Now if by the sign of the Cross, and by faith in Christ, death is trampled down, it must be evident before the tribunal of truth that it is none other than Christ Himself that has displayed trophies and triumphs over death, and made him lose all his strength. And if, while previously death was strong, and for that reason terrible, now after the sojourn of the Saviour and the death and Resurrection of His body it is despised, it must be evident that death has been brought to nought and conquered by the very Christ that ascended the Cross.
modern_rendering: >-
  Now, if the sign of the cross and faith in Christ trample death down,
  this must be plain before the court of truth. It is Christ himself, and
  no one else, who has displayed trophies and triumphs over death. He has
  stripped death of all its strength. Death was once strong, and for that
  reason terrible. But now, after the Savior's stay among us, and after
  the death and resurrection of his body, death is despised. If so, this
  too must be plain: death has been brought to nothing. It has been
  conquered by the very Christ who went up on the cross.
speaker_or_author: Athanasius of Alexandria, On the Incarnation sec. 29
license: verbatim
modern_lens_note: >-
  The argument is EVIDENTIAL, not devotional: Athanasius points at something he thinks anyone can check - that the Christians around him no longer behave as though death were terrible - and reasons back from the observed effect to its cause. 'Trophies and triumphs' is Roman triumph-procession language, a victorious general parading a defeated enemy through the streets. And the resurrection here is not a corpse restarted; it is death itself losing its strength, with the body carried through rather than left behind.
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks what Christ's resurrection actually accomplished"
  - "participant asks why the cross and the resurrection are held together instead of treated as two events"
  - "participant asks whether resurrection means more than a body brought back to life"
  prefer_instead:
  - "participant asks for Origen's argument from the disciples' sincerity - retrieve alx.quote.a-doctrine-they-would-not-have-taught"
relations:
- type: associated-with
  target: alx.term.anastasis
use_note:
  means: "Athanasius, in On the Incarnation 29, argues that because Christians now despise death, Christ's cross and resurrection must have conquered it."
  not_for:
    - "a claim that Christians of his day measurably stopped fearing death, which is his observation rather than a checkable fact"
    - "a claim that resurrection here means only a corpse brought back to life"
    - "Origen's argument from the disciples' sincerity"
  years: {from: 296, to: 373}
  status: reviewed
reading_card:
  setting: Athanasius, in On the Incarnation of the Word. Its editor dates it in or shortly before 318
    and says the exact year is uncertain.
  source_says: Martyrs and believers now scorn death. As daylight shows the sun has risen, this shows
    Christ has conquered death.
  historians_conclude:
    text: Athanasius argues from what can be seen. Death is now scorned, so Christ has beaten it. He ties
      this victory to the Cross and to the resurrection of Christ's body.
    confidence: Documented
  contributes: It shows resurrection as death itself losing its strength.
  whose_view: Athanasius's own argument; his doctrinal voice may not show ordinary believers' formation.
  open: That Christians no longer feared death is his observation, not a checkable fact.
  reads_differently_today: 'This argues from evidence, not devotion: people no longer fear death, so something
    caused it. ''Trophies and triumphs'' is the language of a Roman victory parade.'
  sources:
    setting: alx.source.athanasius-de-incarnatione, work field; the editor's date, npnf204 lines 12082-12092
    source_says: alx.source.athanasius-de-incarnatione, On the Incarnation §§28-29, npnf204 lines 17405-17460
    historians_conclude: alx.source.athanasius-de-incarnatione, On the Incarnation §29, npnf204 lines 17442-17450
    contributes: alx.term.anastasis; alx.term.thanatos
    whose_view: Build/worlds/alx/Doc_02_Source_Ecology.md §3.3; Doc_05_Ecological_Reconstruction.md §7
      construction note
    open: alx.quote.athanasius-death-trampled-down, use_note.not_for
    reads_differently_today: alx.quote.athanasius-death-trampled-down, modern_lens_note
---
Opened for F1-T, served by alx.term.anastasis alone, which cites de Incarnatione 8-10 and
20-32 for the term and could not show it in use.

Chosen from that range because sec. 29 is where the word does work rather than gets defined: death
"brought to nought" is the term's whole content, and the sentence holds cross and resurrection in one
clause, which is what the term record says the world meant by it.
