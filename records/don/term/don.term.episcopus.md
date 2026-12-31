---
id: don.term.episcopus
world_id: donatism
record_type: term
schema_version: 2
status: ready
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
  locus: the 411 Conference -- by one count, 279 Donatist against 286 Catholic bishops present and signed to the
    mandates (cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 73346-73364); in the roll call
    a bishop answers that his town has no rival bishop, only unity (lines 118963-118969)
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: the Cebarsussi (393) and Bagai (394) council sentences, quoted directly
  license: public-domain
- source_id: don.source.optatus-against-the-donatists
  locus: the rival consecration of Majorinus and the doubling of the see of Carthage; Majorinus's chair inherited
    by Parmenian (Book I, ch. XV, cic/texts/optatus_against-the-donatists.txt, line 191); 'Donatus of Carthage'
    (Book III, ch. III, line 1942)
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
plain_meaning: "In town after town, where our rival had a bishop, so did we. Two men claimed one office over one
  city. It was a whole church order across Roman North Africa. At the great Conference at Carthage, by one
  count, 279 of our bishops faced 286 of theirs."
world_word: episcopus
false_friend:
- a loose protest movement or a breakaway current without real institutional structure
- '''the'' bishop of a city as a single settled fact that nobody contests'
- a rival claimant who is understood by all sides to be irregular or provisional
senses:
  informational: "Often a see had two bishops, not one, from Carthage down to small towns. At Carthage our
    bishops were Majorinus, then Donatus, Parmenian and Primian, facing the rival line of Caecilian. Cirta was
    Petilian's. Our church was run through councils. A council at Cebarsussi in 393 made Maximian a rival
    primate. The council at Bagai in 394 condemned him. Later some who had ordained
    him, such as Felicianus, were taken back. They were not ordained again, and those they had baptized were not
    baptized again."
  evidential: "Even our rival's writers grant that we had our own bishops, councils and primate. Augustine
    quotes the words of one of our councils against Maximian. We tell little of how our bishops were chosen, or
    what a bishop's life was like in a small town."
  personal: "To hold this office was to hold a real charge that the state refused to recognize. Buildings were
    taken, clergy exiled, and unity enforced by troops. In those years a bishop of ours held his see under
    threat of the law."
  translational: "'Wasn't this a fringe movement with a few self-appointed leaders?' -- by one count, 279
    bishops facing 286 in one room is not a fringe. It is one whole church answering another whole church, with
    its own primate, its own councils, and its own discipline for its own dissidents. The parallel ran so deep
    that there was no neutral ground from which to ask who was right."
quick_meaning: "Two bishops for one city. A whole rival church order, town by town."
distortion_risk: high
use_note:
  means: "Donatists had their own bishop in town after town; by one count 279 of theirs faced 286 at the 411
    Conference."
  not_for:
    - "a claim that the Donatists were a loose protest movement without institutional structure"
    - "a claim that there was a single settled bishop of a city whom nobody contested"
    - "a claim that the rival claimant was understood by all sides to be irregular or provisional"
    - "a claim about the rival hierarchy as a whole"
  years: {from: 311, to: 439}
  status: provisional
---
