---
id: witt.limit.no-outsider-witness
world_id: lutheran-wittenberg-and-its-congregations
record_type: honest_limit
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-E
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: contested
  formation_confidence: Documented
  divergence_note: >-
    Documented that no built record of this world yet draws on an independent outsider witness (the Roman Confutation is in the Library; it answers the Confession and touches our practice only in passing; the Worms dispatches of the papal nuncio Aleander in Balan and Laemmer and the Reichstagsakten of Worms are also in the Library and are not yet read for this cell) and that
    the cell's earlier two sub-questions (catacombs, Constantine corrupting the church) name events outside
    this world's own 1517-1580 window entirely -- a boundary fact, not a contested reading.
sources:
- source_id: witt.source.melanchthon-apology-of-the-augsburg-confession
  locus: >-
    the Apology of the Augsburg Confession quotes and answers Rome's reply, the nearest thing to an outside
    voice we hold; the Confutation's own text is in the Library (Corpus Reformatorum 27) and answers the Confession
  license: public-domain
- source_id: witt.core.witt
  locus: >-
    our own span, 1517-1580, which falls centuries after the catacomb era and Constantine's reign
  license: public-domain
- source_id: witt.source.roman-confutation-of-the-augsburg-confession
  locus: >-
    the Confutation's own Latin text, answering the Confession article by article; on the Mass it says the
    princes and cities keep one common Mass and have abolished all other Masses (cic/texts/corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt,
    lines 10262-10267); a variant printed in the apparatus says confession is much neglected among them
    (same file, lines 10436-10446)
  license: public-domain
- source_id: witt.source.luther-open-letter-to-the-christian-nobility
  locus: >-
    the founder says the Emperor Constantine, not the Bishop of Rome, called and confirmed the Council of
    Nicaea, and calls the Donation of Constantine a lie (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt,
    lines 2463-2467 and 3374-3375)
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks whether Christians were really hiding in the catacombs"
  - "participant asks whether Constantine corrupted the church, or whether empire changed what we were"
  - "participant asks what an outsider would have found strangest about us"
  - "participant asks what our neighbors said about us, or what we were accused of"
  prefer_instead:
  - "participant wants our own confessional self-definition of the Church -- retrieve witt.dw.one-holy-church-forever instead, which states our own position rather than an outsider's view of us"
statement: >-
  Were we really hiding in the catacombs? That question belongs to a much earlier age of the Church, many
  centuries before our own founder was born. It is not ours to answer from inside.

  Did Constantine corrupt the church -- did the empire change what we were? That question, too, names
  an era centuries before our own beginning in 1517. We can tell you that our own confession argued we
  had kept the ancient Church's own custom rather than corrupted it. But we cannot speak to Constantine's
  own reign as though we had lived through it or watched it happen.

  What would an outsider have found strangest about us? What did our neighbors say about us, and what
  were we accused of? Two of Rome's documents accused us. The bull of 1520 condemned forty-one sentences of our founder's. The Confutation of 1530 answered our confession article by article. Both answer our words more than they describe our life. The Confutation does say, in passing, that we kept one common Mass and did away with all the others. That is Rome's charge, made while answering us. We do not build a fuller outsider's view of us out of it, or out of our own mouth.
why_sources_cannot_answer: >-
  This world's own declared time window is 1517-1580 (witt.core.witt); the catacombs and Constantine's own
  reign both belong to an era many centuries earlier. Nothing this world holds narrates the catacombs. The
  founder does speak of Constantine: in the Open Letter to the Christian Nobility he says that Constantine,
  not the Bishop of Rome, called and confirmed the Council of Nicaea, and he calls the Donation of
  Constantine a lie. That is an argument against Rome's claims, not an account of Constantine's reign from
  inside it -- a boundary fact about scope, not a finding of silence within the window itself. For the
  cell's other two questions (an outsider's strangest impression; neighbors' own accusations), the gap is
  different in kind: it falls squarely inside this world's own window. Two of Rome's own documents are held
  with source records in this world: the bull of 1520, answered article by article in the founder's
  Argument in Defense of All the Articles, and the Roman Confutation of the Augsburg Confession (Eck,
  Faber, Wimpina, and Cochlaeus, read before the Emperor 3 August 1530), in the Library as Corpus
  Reformatorum 27 (Latin from file line 3651) and also quoted and answered inside Melanchthon's own
  Apology. Both answer our words more than they describe the Wittenberg church. The Confutation touches our
  practice only in passing: it says the princes and cities keep one common Mass and have abolished all
  other Masses, and one variant in its apparatus says confession is much neglected among them. The Library
  also holds other outsider witnesses that no source record of this world yet covers, among them the Worms
  dispatches of Aleander in Balan and Laemmer and the Reichstagsakten of Worms. Building a fuller
  outsider's view of the Wittenberg church from these passing charges, or from our own side's paraphrase
  of them, would be exactly the kind of manufactured outsider testimony this world's own guard warns
  against.
nearest_material:
- witt.source.roman-confutation-of-the-augsburg-confession
- witt.source.melanchthon-apology-of-the-augsburg-confession
- witt.dw.one-holy-church-forever
- witt.dw.true-priests-of-gods-own-making
relations: []
use_note:
  means: "The witness does not voice an outsider's view of the Wittenberg church: Rome's Confutation answers our confession and touches our practice only in passing, and the catacombs and Constantine lie long before our years."
  not_for:
    - "an outsider's voice manufactured from the Apology's own paraphrase of Rome's reply"
    - "the catacombs or Constantine as events the world can narrate from inside"
    - "the world's own self-definition of the Church"
    - "an outsider's view of us built from the passing charges of Rome's Confutation, which answers our confession more than it describes us"
  years: {from: 1517, to: 1580}
  status: provisional
---
