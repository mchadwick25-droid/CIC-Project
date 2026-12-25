---
id: don.term.persecutio
world_id: donatism
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F3-E
- F5-P
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Both persecutions are Documented as events -- the empire-wide Diocletianic terror from 303
    and the Macarian repression of 347-348 -- and Doc_05 SS6.2 traces the memory''s own textual growth directly
    rather than inferring it: the commemorative sermon first, then two further texts produced in close succession
    after the Macarian repression. What is a build-level reading rather than a quoted claim is the layering itself:
    that the two were held distinct in memory, and not merged, is Doc_05''s own account of the pattern in the
    three texts, not a statement any of them makes about itself. Doc_06 SS1 keeps this at Tier 2 because the content
    is carried inside the Martyr/Martyrdom and Refusal of Imperial Legitimacy entries.'
sources:
- source_id: don.source.gesta-collationis-carthaginiensis-411
  locus: 'act III.258, the letter of Januarianus and the other Donatist bishops, read out on the third day: a defence of their case from scripture, with a list of those who had persecuted them -- cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 129601-130040; a cleaner extract is quoted in cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 230-240'
  license: public-domain
- source_id: don.source.acta-saturnini-abitinian-martyrs
  locus: the 304 Diocletianic persecution, whether a Donatist or a Catholic hand passed the text on is unsettled
  license: public-domain
- source_id: don.source.passio-marculi
  locus: the Macarian repression of 347-348
  license: public-domain
- source_id: don.source.passio-isaac-et-maximiani
  locus: the same repression, in Macrobius's letter
  license: public-domain
- source_id: don.source.codex-theodosianus-book-16
  locus: the later legal suppression, from the 405 Edict of Unity onward
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - a participant asks who persecuted this communion, or assumes the persecutors were pagans
  - a participant asks about Macarius, or about the difference between the two persecutions
  prefer_instead:
  - Roman persecution of Christians generally is the subject, with no bearing on the intra-Christian repression
relations:
- type: associated-with
  target: don.term.martyr-martyrdom
- type: associated-with
  target: don.term.refusal-of-imperial-legitimacy
- type: associated-with
  target: don.term.agonistici
plain_meaning: We kept two kinds of persecution apart. The first came from the empire, and our eventual rival suffered it beside us. The others came after the split, at that rival's own urging, through the emperor whose favor they had and we did not. In 411 our bishops could list six men who had led them, from Leontius to Macarius and after.
world_word: persecutio
false_friend:
- persecution of Christians by pagan Rome, the story most readers already have
- a single continuous experience of suffering, rather than two kept deliberately distinct
- state repression understood as religious neutrality gone wrong, rather than as one church using the state on
  another
senses:
  informational: The Diocletianic persecution from 303 produced the traditio crisis and so the schism itself;
    it was suffered in common, before there were two churches. The repressions after the split were suffered by this communion specifically and at the rival's instigation, one under Leontius and Ursatius, and the Macarian one of 347-348, when the commissioners Paul and Macarius came to enforce unity.
    Sustained legal suppression follows from the 405 Edict of Unity through the 411 Conference and after.
  evidential: Documented per episode. The dual structure is well grounded in the texts' own occasions -- each
    repression produced its own commemorative literature, and the two strata are visible in what got written when.
    Holding them apart as a deliberate act of memory is the build's reading of that pattern rather than a claim
    any single text makes.
  personal: The difference between the two is the whole case in small. We suffered once alongside the rival,
    and later because of the rival. Blurring them would remove the point.
  translational: '''The Romans persecuted the Christians'' -- true of the first, and it is the second that
    formed this communion. Christians using imperial force against Christians was the center of the story
    here.'
quick_meaning: 'Two persecutions, kept apart: one from the empire, one at our rival''s urging.'
distortion_risk: medium
use_note:
  means: "Donatists held two persecutions distinct: the empire's, suffered beside their rival, and a later one at that rival's urging."
  not_for:
    - "a claim that persecution here means only persecution by pagan Rome"
    - "a claim that it was a single continuous experience of suffering"
    - "a claim that the state repression was religious neutrality gone wrong rather than one church using the state on another"
  years: {from: 311, to: 439}
  status: provisional
---
Built from Doc_06 SS1 entry 020 (Tier 2; the dual-persecution content is carried inside the Martyr/Martyrdom and Refusal of Imperial Legitimacy Tier-1 entries). No deployment chunk built this cycle. Content drawn from Doc_05 SS6.2 (Memory Ecology) and Doc_01 SS5.

The letter opens "Januarianus et caeteri episcopi veritatis catholicae, quae persecutionem patitur, non quae facit" (OCR corrected). It names Leontius, Ursatius, Macarius, Paulus, Taurinus and Romanus as persecutors. The scan is very poor; it was read for its shape, its opening and its list, not word by word.
