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
    Documented that no built record of this world yet draws on an independent outsider witness (the Roman Confutation is in the Library but answers the Confession and does not describe the church from outside; the Worms dispatches of the papal nuncio Aleander in Balan and Laemmer and the Reichstagsakten of Worms are also in the Library and are not yet read for this cell) and that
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
  centuries before our own founder was born. It is not ours to answer from inside. Nothing in our own
  record touches it.

  Did Constantine corrupt the church -- did the empire change what we were? That question, too, names
  an era centuries before our own beginning in 1517. We can tell you that our own confession argued we
  had kept the ancient Church's own custom rather than corrupted it. But we cannot speak to Constantine's
  own reign as though we had lived through it or watched it happen.

  What would an outsider have found strangest about us? What did our neighbors say about us, and what
  were we accused of? Two of Rome's documents accused us. The bull of 1520 condemned forty-one sentences of our founder's. The Confutation of 1530 answered our confession article by article. Neither describes us as an outsider saw us, and we do not build an outsider's view of us out of our own mouth.
why_sources_cannot_answer: >-
  This world's own declared time window is 1517-1580 (witt.core.witt); the catacombs and Constantine's own
  reign both belong to an era many centuries earlier, outside anything this library's vendored texts
  narrate or claim to narrate -- a boundary fact about scope, not a finding of silence within the window
  itself. For the cell's other two questions (an outsider's strangest impression; neighbors' own
  accusations), the gap is different in kind: it falls squarely inside this world's own window, and no outsider witness -- Catholic, Reformed, or otherwise -- is yet drawn on by this world's records, although the Library holds some, among them the Worms dispatches of Aleander in Balan and Laemmer and the Reichstagsakten of Worms. The one candidate that comes closest, the Roman Confutation of the Augsburg Confession (Eck,
  Faber, Wimpina, and Cochlaeus, read before the Emperor 3 August 1530), is in the Library (Corpus Reformatorum 27, Latin from file line 3651), and it is also quoted and answered inside Melanchthon's own Apology. It answers the Confession point by point. It does not describe the Wittenberg church from outside. Answering this
  cell's second half from that source would mean speaking Rome's own accusations in Rome's own voice using
  only our own side's paraphrase of them -- exactly the kind of manufactured outsider testimony this
  world's own guard warns against.
nearest_material:
- witt.source.roman-confutation-of-the-augsburg-confession
- witt.source.melanchthon-apology-of-the-augsburg-confession
- witt.dw.one-holy-church-forever
- witt.dw.true-priests-of-gods-own-making
relations: []
use_note:
  means: "The witness does not voice an outsider's view of the Wittenberg church: Rome's Confutation answers our confession and does not describe us, and the catacombs and Constantine lie long before our years."
  not_for:
    - "an outsider's voice manufactured from the Apology's own paraphrase of Rome's reply"
    - "the catacombs or Constantine as events the world can narrate from inside"
    - "the world's own self-definition of the Church"
    - "an outsider's view of us drawn from Rome's Confutation, which answers our confession and does not describe us"
  years: {from: 1517, to: 1580}
  status: reviewed
---
Closes F3-E at the Answer-the-Canon step (inserted between B-7a and B-8), matching witt.voice.craft's own
B-7 decline of this exact cell's F3-E-03/F3-E-04 sub-questions ("No outsider witness survives among this
world's built story or figure records at the time of this authoring pass. Declined rather than forced.")
-- this record is that same finding's own honest_limit treatment, independently confirmed rather than
merely carried forward on the earlier authoring pass's word alone: witt.source.roman-confutation-of-the-
augsburg-confession's own record (already existing, verified-direct) was re-read directly for this pass
and confirms its own "(context)" disposition; no other candidate source
record anywhere in records/witt/source/ was found, by a direct listing of that directory at this authoring
pass, to hold an independent outsider account.

The cell's first two sub-questions (catacombs, Constantine) are answered by a different, simpler route:
they name events outside this world's own declared 1517-1580 window entirely, stated as a boundary fact
per witt.core.witt's own time_window field, not re-argued as though this world's library might plausibly
have engaged them. This is the same declined class witt.dw.a-confession-answered-not-a-vote (F1-E) names
for its own out-of-window sub-question ("a council voted Jesus into being God"): received or inherited
history, not this world's own to narrate from inside.
