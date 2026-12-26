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
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: >-
    The count of five rests on the Festal Index, a later Alexandrian compiler's yearly headnotes to
    the letters, not Athanasius's own hand; it names only the first an exile outright; the others it tells as flights or
    withdrawals, though it counts his return in 362 among the pardon of those in exile. The emperor's
    summons of Nicaea and Arius's exile rest on Socrates (c. 439), voiced as later tellers.
sources:
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: >-
    VI.1-2 (under Severus, Leonides, Origen's father, beheaded and his property confiscated;
    cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32397-32459, 32607-32613)
  license: public-domain
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: >-
    VI.40.1-3 (Dionysius flees in the Decian persecution with many of the brethren;
    cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 37640-37678)
  license: public-domain
- source_id: alx.source.eusebius-historia-ecclesiastica
  locus: >-
    VII.11.3-5 and VII.13 (under Valerian the prefect sends Dionysius to Cephro; Gallienus
    restrains the persecution; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml,
    lines 40128-40174, 40489-40495)
  license: public-domain
- source_id: alx.source.athanasius-vita-antonii
  locus: >-
    Vita Antonii 46-47 (under Maximinus Antony serves the confessors in Alexandria until the
    persecution ceases; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32366-32398)
  license: public-domain
- source_id: alx.source.socrates-historia-ecclesiastica
  locus: >-
    I.8 and I.13 (a later account: the emperor summons the bishops to Nicaea and exiles Arius by
    edict; the synod dated 20 May in the consulate of Paulinus and Julian, which the editor gives as
    325; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml,
    lines 2682-2690, 2962-2966, 3911-3915)
  license: public-domain
- source_id: alx.source.athanasius-apologia-contra-arianos
  locus: >-
    Apologia contra Arianos 59-60 and 87 (Constantine threatens to depose Athanasius unless he
    admits all; he refuses Arius; the corn charge; sent away into Gaul;
    cic/texts/npnf204_athanasius-select-works-letters.xml, lines 24808-24858, 26114-26128)
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: >-
    Festal Index VIII, X, XI (exile to Gaul; Antony visits Alexandria; flight and Gregory's entry;
    cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64140-64187)
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: >-
    Festal Index XXVIII-XXIX, XXXV, XXXVII (flight as George enters with violence; withdrawal under
    Julian's decree; withdrawal under accusations; cic/texts/npnf204_athanasius-select-works-letters.xml,
    lines 64351-64370, 64421-64434, 64445-64452)
  license: public-domain
- source_id: alx.source.athanasius-festal-letters
  locus: >-
    Festal Index XXXVII, XXXVIII, XL (the church receives the Caesareum; it burns; Athanasius
    rebuilds it under an imperial command; cic/texts/npnf204_athanasius-select-works-letters.xml,
    lines 64448, 64467-64469, 64488-64492)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when: []
  prefer_instead:
  - "participant asks about the year no Festal Letter went out - retrieve alx.quote.no-festal-letter-was-written"
text: >-
  Constantine's empire did not simply corrupt us. Our writings show it
  bringing help and harm together. Before Constantine, danger came and
  went. Under Severus, Origen's father Leonides was beheaded. His property
  was taken for the royal treasury. When Decius moved against us, our
  bishop Dionysius fled with many of the brethren. Under Valerian, the
  prefect sent him away to Cephro, a village near the desert. Then
  Gallienus called a halt for a time. Under Maximinus, Antony came to
  Alexandria to serve the confessors in the mines and prisons. Later
  tellers say the emperor called the bishops to Nicaea in 325. They say
  his edict sent Arius into exile. Yet the emperor also turned on our own
  bishop. Constantine wrote to Athanasius to admit all who asked, or be
  removed. Athanasius would not admit Arius, whom the council had
  condemned. Later his foes said he had threatened to hold back the corn
  sent from Alexandria. Athanasius says the emperor gave him no hearing
  and sent him away into Gaul. The yearly notes kept with his Festal
  Letters tell of five times he was sent away or had to flee. They say
  Gregory came into the city as bishop four days after one flight. Later
  George came and acted with great violence. Yet under an imperial command
  Athanasius rebuilt the Caesareum, which our church had received, after
  it burned. Our story does not show purity corrupted. It shows power
  arriving. It brought both help and a heavy hand at once.
positions:
- Before 325 danger came and went. Origen's father was put to death. Our bishop Dionysius fled under Decius and was sent away under Valerian.
- After 325 our church had an emperor's help and felt an emperor's hand. Our writings tell both.
- Athanasius shows that empire and church did not simply merge. Later tellers say the emperor stood behind Nicaea, yet he still sent Athanasius away to Gaul.
tensions:
- 'Relief when the old persecutions stopped, and grief when emperors drove our bishop out. Our writings hold both.'
relations:
- type: associated-with
  target: alx.quote.no-festal-letter-was-written
use_note:
  means: "This witness says the empire after 325 brought our church help and harm at once, with Athanasius as the test case, whom the yearly notes show sent away or fleeing five times."
  not_for:
    - "a simple story of a pure church corrupted by Constantine"
    - "a claim that church and empire simply merged"
    - "a claim that each of Athanasius's exiles was for defending Nicaea"
    - "the year Athanasius was hunted and no Festal Letter went out"
  years: {from: 202, to: 373}
  status: provisional
---
