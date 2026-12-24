---
id: alx.dw.empire
world_id: alexandria-catechetical
record_type: doctrinal_witness
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-E
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    The sequence of events is Widely Accepted. The reasons for each exile are partisan ground: most of
    what we have comes from Athanasius or his own church. The temple conflict rests here on Socrates,
    who wrote about fifty years afterwards in Constantinople.
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: >-
    VI.1 and VI.2.13 (Leonides beheaded, the property seized, npnf201 lines 32433 and 32612); VI.40.2
    (Dionysius sought under Decius); VII.13 (Gallienus gives back the places of worship, line 40527);
    VII.30.19 (Aurelian petitioned, lines 42325-42330); VII.32.31 (Peter beheaded, line 43267); X.5.4
    (freedom of worship, lines 50286-50287)
  license: public-domain
- source_id: alx.source.athanasius-apologia-contra-arianos
  locus: >-
    59 (Constantine's threat to depose him if he shut out Arius's party, npnf204 lines 24832-24833); 87
    (the grain charge and the exile to Gaul, lines 26114-26130); 29 (Gregory sent with a military force)
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: >-
    Festal Index VIII (exile to Gaul, npnf204 line 64151), XI (flight, and Gregory's entry, line 64186),
    XXVIII (soldiers enter the church of Theonas, line 64359), XXXIV (return under Julian), XXXV
    (Julian's decree, line 64424), XXXVII (withdrawal and return under Valens, line 64451). The Index is
    a church chronicle, not Athanasius's own hand
  license: public-domain
- source_id: alx.source.socrates-historia-ecclesiastica
  locus: V.16 (Theophilus and the temples, npnf202 lines 15656-15668 and following)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when: []
  prefer_instead:
  - "participant asks about the year no Festal Letter went out - retrieve alx.quote.no-festal-letter-was-written"
text: >-
  Constantine did not simply ruin us, and he did not simply rescue us. We had known danger before
  him, with years of rest between. Origen's father was beheaded, and the family's goods were seized.
  In the great persecution our bishop Peter was beheaded too. Then emperors granted us freedom to
  worship. In 325 Constantine called the council at Nicaea, and Arius was sent into exile. Yet the
  same Constantine later told our bishop Athanasius to let Arius and his friends back in, or lose
  his place. Athanasius refused. Then rival bishops said he had threatened to hold back the grain
  ships, and Constantine sent him to Gaul without a hearing. Four more times he had to leave his
  church. Under Constantius, a Christian emperor, soldiers entered the church at night to seize him.
  Julian, who honored the old gods, let him come home and then drove him out again. The struggle
  over Nicaea ran through much of this, but not all of it. And power came into our own hands as
  well. Our bishop Theophilus asked for an order against the city's temples and saw it carried out,
  and people died in the fighting. So we cannot tell you a tale of pure people spoiled by a palace.
  Power brought us shelter and harm, and we learned to use it too.
positions:
- Before Constantine we faced real danger, but we also had years of peace.
- The same emperor could help the church and then use force against its bishop.
- Athanasius had to leave his church five times, under four emperors. The reasons were not always the same.
- The church was not only acted on. Its bishops also asked rulers for help and used what they were given.
tensions:
- gratitude for peace vs the force now used in the church's name, and by it
- Athanasius's own telling vs the charges of his rivals, which reach us mostly through him
relations:
- type: associated-with
  target: alx.quote.no-festal-letter-was-written
use_note:
  means: "This witness says imperial power brought the church shelter and harm together, seen in Athanasius's five removals under four emperors, and that church leaders also came to use that power."
  not_for:
    - "a simple story of a pure church corrupted by Constantine"
    - "a claim that church and empire simply merged"
    - "a claim that all five exiles were punishments for defending Nicaea"
    - "the year Athanasius was hunted and no Festal Letter went out"
  years: {from: 202, to: 391}
  status: reviewed
---
EXPERIMENTAL DRAFT (Experiment 1, Agent B). Not approved and not validated.
status and use_note.status are copied from the original because the schema
expects them. They do not record a review of this draft.

Socrates's source record limits him to facts about people. This draft uses him
for an event, so that limit would need a decision before adoption.
