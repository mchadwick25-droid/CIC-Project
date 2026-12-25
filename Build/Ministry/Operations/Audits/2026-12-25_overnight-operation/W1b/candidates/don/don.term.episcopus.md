---
id: don.term.episcopus
world_id: donatism
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F3-I
- F1-E
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'The bare institutional fact of a complete parallel hierarchy is undisputed even by the hostile
    sources reporting it (Doc_04 SS5, G4''s Cross-Voice pass). What remains hostile-mediated is everything beyond
    that bare fact -- individual bishops'' conduct and motives reach this record through Optatus''s and Augustine''s
    characterization (Doc_02 SS2). The 411 Conference seated
    279 Donatist bishops against 286 Catholic (Doc_01 SS2, Doc_04 SS3.4); the deployment chunk `donlex015_bishop-episcopus.md` still says 284 in its own World Meaning
    and Distortion Risk sections while its Key Sources note states 279, and this record follows the
    279 figure.'
sources:
- source_id: don.source.gesta-collationis-carthaginiensis-411
  locus: the 411 Conference -- 279 Donatist names against 286 Catholic bishops
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: the Cebarsussi (393) and Bagai (394) council sentences, quoted directly
  license: public-domain
- source_id: don.source.optatus-against-the-donatists
  locus: the rival consecration of Majorinus and the doubling of the see of Carthage
  license: public-domain
- source_id: don.source.numidian-basilica-archaeology
  locus: no excavation or site report is named for a doubled church order in Numidia
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - a participant asks how these churches were organized, or why one city had two bishops
  - a participant asks about a specific council, the Maximianist affair, or the 411 Conference
  - the conversation reaches who holds legitimate church office
  prefer_instead:
  - the office of bishop is being asked about generically, with no bearing on the rival-hierarchy situation
relations:
- type: presupposes
  target: don.term.ecclesia
- type: associated-with
  target: don.term.traditor-traditio
- type: associated-with
  target: don.term.primas
- type: precondition-for
  target: don.term.concilium
plain_meaning: In town after town our rival had a bishop, and so did we. Two men claimed one office over one city. It was
  a whole church order, see for see, across Roman North Africa. At the great Conference at Carthage our list held 279 names, against 286 of theirs. Our men stood, for we would not sit.
world_word: episcopus
false_friend:
- a loose protest movement or a breakaway current without real institutional structure
- '''the'' bishop of a city as a single settled fact that nobody contests'
- a rival claimant who is understood by all sides to be irregular or provisional
senses:
  informational: 'In many places there was not one office per see but two, from Carthage down to small towns. In others one side had no bishop, as the roll-call of 411 shows. The see of Carthage
    was held across the window by Donatus, Parmenian and Primian against the rival Caecilianist line; Cirta was
    Petilian''s. Government ran through councils, and it was precisely because that machinery was real that the
    sharpest internal crisis was possible: Cebarsussi (393) elected Maximian a rival primate, and the much larger
    council at Bagai (394) condemned him; some of his clergy were received back two or three years later without repeating ordination or baptism.'
  evidential: 'Documented at the institutional level and cross-voice attested: hostile sources report the parallel
    hierarchy without disputing that it existed, and the counts of 411 are on record.
    Beyond that bare fact the record thins fast -- what individual bishops were like, how they were chosen, what
    a small-town episcopate felt like from inside, survives mainly as Optatus''s and Augustine''s characterization
    of opponents.'
  personal: To hold this office was to hold a real charge that the state refused to recognize. Buildings
    were taken, clergy exiled, and unity enforced by troops. Every see was held under legal threat. That
    was the ordinary condition of the office.
  translational: '''Wasn''t this a fringe movement with a few self-appointed leaders?'' -- 279 bishops facing
    286 in one room is not a fringe. It is one whole church answering another whole church, with its own primate,
    its own councils, and its own discipline for its own dissidents. The parallel is total, which is why there
    was no neutral ground from which to ask who was right.'
quick_meaning: Two bishops for one city. A whole rival church order, see for see.
distortion_risk: high
use_note:
  means: "Donatists had a bishop wherever their rival did, see for see across North Africa; at the 411 Conference 279 of theirs faced 286."
  not_for:
    - "a claim that the Donatists were a loose protest movement without institutional structure"
    - "a claim that there was a single settled bishop of a city whom nobody contested"
    - "a claim that the rival claimant was understood by all sides to be irregular or provisional"
    - "a claim about the rival hierarchy as a whole"
  years: {from: 311, to: 439}
  status: provisional
---
Built from Doc_06 SS1 entry 015 (Tier 1, confirmed at Doc_04 SS7) and `Lexicon-Chunks/donlex015_bishop-episcopus.md`. NOTE: the chunk's World Meaning and Distortion Risk sections still carry the superseded 284 figure for Donatist bishops seated at the 411 Conference while its own Key Sources note records the correction to 279 (Doc_01 SS2, Doc_04 SS3.4, Doc_05 SS1). This record uses 279 and flags the chunk-internal inconsistency for a deployment-layer fix.

Augustine, Breviculus I.14, cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt, lines 40870-40925: "nomina Donatistarum episcoporum esse ducenta septuaginta novem, annumeratis etiam illis pro quibus absentibus alii subscripserant, computato et illo defuncto. Catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex. Viginti enim non subscripserant" (OCR corrected). One-bishop towns in the roll: cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 121350-121375 ("Non habemus"; "Catholica est omnis").
