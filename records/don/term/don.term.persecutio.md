---
id: don.term.persecutio
world_id: donatism
record_type: term
schema_version: 2
status: ready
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
- source_id: don.source.acta-saturnini-abitinian-martyrs
  locus: the 304 Diocletianic persecution, whether a Donatist or a Catholic hand passed the text on is unsettled
  license: public-domain
- source_id: don.source.passio-marculi
  locus: the Macarian repression of 347-348; the old martyrs sent to heaven by pagan cruelty, the new by the rage
    of the traditores (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 886-893)
  license: public-domain
- source_id: don.source.passio-isaac-et-maximiani
  locus: the same repression, in Macrobius's letter
  license: public-domain
- source_id: don.source.passio-donati-sermon
  locus: soldiers sent against the Carthage basilicas while Caecilian pressed the action, and the persecution named
    after Caecilian (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 326-328 and 532-539)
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
plain_meaning: "We remember the empire's persecution and the ones after it, and we do not let them blur into
  one. The first came from the empire, and our eventual rival suffered it beside us. The later ones came at that
  rival's own urging, through the emperors whose favor they had and we did not."
world_word: persecutio
false_friend:
- persecution of Christians by pagan Rome, the story most readers already have
- a single continuous experience of suffering, rather than the empire's and our rival's kept deliberately distinct
- state repression understood as religious neutrality gone wrong, rather than as one church using the state on
  another
senses:
  informational: "The Diocletianic persecution from 303 brought the charge of handing over the scriptures, and
    from that came the split itself. We all suffered it together, before there were two churches. Later, in
    Caecilian's time, soldiers seized our churches at Carthage. Our preacher names that persecution after
    Caecilian. Then Paul and Macarius came in 347-348 to force unity. That blow fell on us, and our rival urged
    it on. The law pressed on us again from the Edict of Unity in 405, through the Conference of 411 and after."
  evidential: "The writer of Marculus's passion sets the two kinds side by side. Pagan cruelty sent the old martyrs to heaven, and the
    rage of the traditores sent the new ones."
  personal: "The difference between the two kinds is the whole case in small. We suffered once alongside the
    rival, and later because of the rival. Blurring them would remove the point."
  translational: "'The Romans persecuted the Christians' is true of the first. What came later was Christians
    using imperial force against Christians. That is what our sermon on the Carthage dead tells, and so do
    Marculus's passion and Macrobius's letter."
quick_meaning: "Two kinds, kept apart: the old one from the empire, and later ones our rival urged on."
distortion_risk: medium
use_note:
  means: "Donatists kept apart the old blow from the empire and the later ones their rival urged on."
  not_for:
    - "a claim that persecution here means only persecution by pagan Rome"
    - "a claim that it was a single continuous experience of suffering"
    - "a claim that the state repression was religious neutrality gone wrong rather than one church using the state on another"
  years: {from: 311, to: 439}
  status: provisional
---
