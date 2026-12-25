---
id: gallic.force.contest-over-antiquity
world_id: gallic-monastic-ascetic-christianity
record_type: force
schema_version: 2
status: draft
register: emic
canon_cells: []
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented that Vincent quotes Celestine's letter and reads it as he does (Comm. ch. 32 [85],
    his own text); Documented in the letter itself (Migne text, lines 21219-21277) for the letter's
    original direction - at the bishops of southern Gaul for "the connivance of certain bishops of
    Southern Gaul with the unsound teaching of their clergy" (Heurtley's Appendix III). Contested
    whether that reading shows Vincent held the Massilian position: Heurtley reads Vincent's own
    silence on Augustine's name as evidence for the leaning, against his own earlier, stated doubt
    that "the express enunciation of it is nowhere to be found in the Commonitory." The Benedictine
    editor, Noris, Vossius, Tillemont, and Neander are editorial or editorial-quoted, Noris and
    Tillemont licensed for general reference only, not for their own text to be quoted directly.
    This force is an in-window contest over who holds the consent of the fathers, not a later
    application of the rule against the Massilian position; whether any later application exists is
    outside the vendored record and is not asserted.
sources:
- source_id: gallic.source.celestine-letter-to-the-gallic-bishops
  locus: "cic/texts/facundus-ferrandus-caesarius-dionysius-pl67-lat_migne1865.txt, lines 21219-21277: Prosper and Hilary present in Rome, complaining of presbyters in Gaul who stir up division; the blame laid on the bishops; 'let novelty cease to assail antiquity'; their running back to the apostolic see"
  license: public-domain
- source_id: gallic.source.vincent-commonitory
  locus: "ch. 32 [85] (iii.xxxiii): Celestine's 'Rebuke these people. Restrain their liberty of preaching' and 'let novelty cease to assail antiquity,' read as 'not that antiquity should cease to subvert novelty, but that novelty should cease to assail antiquity'; ch. 26 [69] the heretics who promise grace without labour"
  license: public-domain
- source_id: gallic.source.npnf-editorial-apparatus
  locus: "Heurtley's Appendix III (iii.xxxvii, editorial): the letter's direction; Vincent's handling 'very commonly thought, and with reason, to indicate a Semipelagian leaning'; 'an evident wish to shift the charge of novelty'; Appendix II (iii.xxxvi): Prosper's 'obstinationem suam vetustate defendunt'; Heurtley's Introduction (iii.i): the silence on Augustine's name, and his own stated doubt"
  license: public-domain
- source_id: gallic.source.augustine-letters-221-226-absence
  locus: "Prosper's Ep. 225.3, read in Latin: 'obstinationem suam vetustate defendunt' -- cic/texts/augustine_epistulae-maurist-order-lat_migne-pl33.txt, lines 73600-73604"
relations:
- type: enabled-by
  target: gallic.force.africa-and-rome-pressure
- type: precondition-for
  target: gallic.force.synodal-commission
- type: enabled-by
  target: gallic.force.legitimacy-by-reception
- type: associated-with
  target: gallic.gravity.received-not-invented
- type: associated-with
  target: gallic.gravity.grace-and-effort
- type: associated-with
  target: gallic.quote.vincent-celestines-letter-and-its-reading
- type: associated-with
  target: gallic.quote.heurtley-celestines-letter-addressed-to-gaul
- type: associated-with
  target: gallic.quote.heurtley-semipelagian-leaning-reading
name: "The contest over who holds antiquity - the boundary-instrument turned both ways"
kind: ending
matrix_cell: 3B
description: >-
  Vincent's handling of a letter from Rome shows a strange reversal. The same rule that guarded the
  south's position gets turned back against it.

  Vincent quotes Pope Celestine's letter to the Gallican bishops. Celestine writes that these men
  should be rebuked, and their freedom to preach restrained. If that is truly the case, he says,
  then novelty should stop attacking antiquity. Vincent reads this as a verdict for his side.
  Antiquity should not give way to novelty, he says. Novelty should stop attacking antiquity
  instead. Two of Augustine's allies, Prosper and Hilary, had gone to Rome to complain. Celestine's
  own letter says so: they stood before him and complained of certain priests in Gaul. He laid the
  blame on the bishops there, who let it happen. Vincent repeats "if the case be so" again and
  again.

  So what does this show? If the priests Celestine meant were our own, his letter first turned the
  antiquity-versus-novelty rule against the very clergy it was meant to protect. Vincent never names
  whom he counts as the novelty. If he meant Augustine's party, he turned the rule back the other
  way. Either way, it is a real contest, inside Vincent's text, over who actually holds the fathers'
  consent.

  From inside Lérins, though, there was no contest over the rule itself. There was only its correct
  use. The keeper at Lérins heard Rome say that novelty must give way to antiquity. He knew which
  side was antiquity: his own. If he meant the men who had complained to Rome, then to him they were
  the real inventors of novelty. The letter forbade their liberty to preach, not his. Vincent's text
  does not record what the other side said. Prosper charged the Massilians with defending their
  obstinacy by antiquity.
manifestations:
- "Celestine's letter as Vincent quotes it: 'Rebuke these people. Restrain their liberty of preaching'; 'let novelty cease to assail antiquity' (Comm. ch. 32 [85])"
- "Vincent's reversal - 'not that antiquity should cease to subvert novelty, but that novelty should cease to assail antiquity' - read by his editor as 'an evident wish to shift the charge of novelty'"
- "Prosper's 'they defend their obstinacy by antiquity' (Ep. 225, through Heurtley's Appendix II, Latin, editorial)"
- "The letter's direction at the bishops of southern Gaul for their clergy's 'unsound teaching' (Heurtley's Appendix III, editorial)"
- "The rule of antiquity detached from its position and quotable by every later party; the position remembered as 'the remnants of the Pelagians'"
---
Grounded in cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml (Vincent of Lérins, and
the volume's own editorial apparatus). This description paraphrases the primary and editorial
sources in its own voice; their verbatim wording, locus, and speaker attribution are each carried
in full in gallic.quote.vincent-celestines-letter-and-its-reading,
gallic.quote.heurtley-celestines-letter-addressed-to-gaul, and
gallic.quote.heurtley-semipelagian-leaning-reading. Whether Vincent himself held the position Rome
was writing against is Contested, carried in this record's own `divergence_note`, not resolved
here.

This force's own relations to this world's other gravities and forces are declared in full in its
own `relations[]` field above, reciprocal edges declared on each target. Node: S. Canon_cells left
empty, matching fleet convention for gravity/force records.
