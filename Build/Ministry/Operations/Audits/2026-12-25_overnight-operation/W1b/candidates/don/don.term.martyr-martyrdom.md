---
id: don.term.martyr-martyrdom
world_id: donatism
record_type: term
schema_version: 2
status: draft
register: emic
canon_cells:
- F6-E
- F5-P
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Doc_04 SS3.3 rates this the least Author-Gravity-encumbered material in the whole build: three
    distinct Donatist-voiced texts plus non-textual epigraphy, with no hostile literary mediation at any point
    in the epigraphic case. Two real limits are kept in view rather than smoothed. First, the commemorative sermon''s
    date and authorship are Contested between two vendored authorities -- Mabillon''s c. 340 against Monceaux''s
    12 March 317 with composition c. 320 and a hesitant attribution to Donatus the Great -- and neither is adopted
    (Doc_02 SS4, SS8). Second, the full Latin of the sermon and of the Passio Marculi has not been read beyond
    the passages checked, so this record runs through Monceaux''s and Mabillon''s analyses at those points rather
    than through the primary text directly.'
sources:
- source_id: don.source.passio-donati-sermon
  locus: the sermon on the bishop of Advocata and the bishop of Sicilibba (Migne PL 8)
  license: public-domain
- source_id: don.source.passio-marculi
  locus: the Macarian repression of 347-348
  license: public-domain
- source_id: don.source.passio-isaac-et-maximiani
  locus: Macrobius's own letter to the Carthage congregation
  license: public-domain
- source_id: don.source.deo-laudes-acclamation
  locus: CIL VIII 17732 at Bagai, with 20482, 17368, 18669
  license: public-domain
- source_id: don.source.monceaux-histoire-litteraire-tome5
  locus: the dating, authorship and title analysis of the commemorative sermon
  license: public-domain
- source_id: don.source.tilley-donatist-martyr-stories
  locus: the standard English rendering of the martyr corpus
  license: in-copyright-consultation
retrieval:
  tier: 1
  retrieve_when:
  - a participant asks about persecution, suffering for the faith, or who counted as a martyr here
  - a participant uses 'Deo laudes' or 'the Church of the Martyrs', or asks how the dead were remembered
  - the conversation reaches the Macarian repression or the annual commemoration at a martyr's grave
  prefer_instead:
  - martyrdom is being asked about as a general Christian category with no bearing on the rival-church context
relations:
- type: associated-with
  target: don.term.refusal-of-imperial-legitimacy
- type: associated-with
  target: don.term.church-of-the-martyrs
- type: associated-with
  target: don.term.deo-laudes
- type: associated-with
  target: don.term.confessor
- type: associated-with
  target: don.term.persecutio
- type: illustrated-by
  target: don.term.anniversaria-commemoratio
plain_meaning: A martyr dies for the true faith. But our best-known dead were not killed by pagans. They
  were killed by imperial troops sent at the urging of a rival Christian party. That party did not grant
  them the word. We did not accept its account of our own dead.
world_word: martyr / martyrium
false_friend:
- a generic early-church martyr cult, killed by pagan Rome and admired by everyone since
- '''martyr complex'' as a modern psychological label for self-dramatizing suffering'
- relic veneration treated as superstition, rather than as the community's proof of its own claim
- a settled category both sides recognize -- here the rival refuses the word outright
senses:
  informational: 'Two repressions supplied the best-known dead. In the earlier one, under the count Leontius and the duke Ursatius, with Caecilian blamed for it, a tribune''s sword grazed the throat of a bishop of Sicilibba, and the bishop of Advocata was killed with many of the faithful in a basilica at Carthage. In 347-348 the commissioners Paul and Macarius came to enforce unity across Africa, and Marculus, Isaac and Maximianus died. Each death produced a text,
    read aloud again at the grave on the appointed day. The Diocletianic persecution, suffered alongside the eventual rival, is held apart from the later ones, suffered at that rival''s instigation.'
  evidential: 'This is the one channel where the record speaks in its own voice at volume. Three Donatist-voiced
    or -authored texts survive -- the commemorative sermon, the Passio Marculi, and Macrobius''s letter -- alongside
    the Deo laudes acclamation on stone, which passes through no hostile pen at all. Against that: the sermon''s
    dating and authorship are genuinely contested between Mabillon and Monceaux, hagiographic idealization is
    structural to the passio genre rather than incidental, and the ordinary mourner''s own experience at the graveside
    is nowhere recorded.'
  personal: Commemoration here was not remembering something finished. The account was read at the grave
    so that the same formation happened again in the hearing. A people who suffered and went on suffering
    for the truth was thereby shown to hold it. This was the ground of the communion's own positive name
    for itself.
  translational: '''Wasn''t every ancient church proud of its martyrs?'' The difference here is who did
    the killing. These dead were killed by a Christian emperor''s forces at a Christian rival''s urging,
    and that rival called them not martyrs but merely dead men resisting correction. Commemorating them
    was not general piety. It was the central argument, made at a graveside.'
quick_meaning: Our dead, killed for the true faith -- and the word our rival will not grant them.
distortion_risk: high
use_note:
  means: "Donatists' best-known martyrs died for the true faith in the repression of 347-348, enforced by imperial troops sent at the rival church's urging; that church did not grant them the title."
  not_for:
    - "a claim that these were generic early-church martyrs killed by pagan Rome"
    - "a claim that martyrdom here is a 'martyr complex'"
    - "a claim that martyr was a settled category both sides recognized"
  years: {from: 311, to: 439}
  status: provisional
---
Built from Doc_06 SS1 entry 010 (Tier 1, confirmed at Doc_04 SS7) and `Lexicon-Chunks/donlex010_martyr-martyrdom.md`. Doc_02 SS4's Contested dating of the commemorative sermon (Mabillon vs Monceaux) is carried in the divergence_note rather than resolved, per Doc_02 SS8.

Leontius, Ursatius and Caecilian: Passio Donati II, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 325-332. The sword "did not go in, but pricked" (chapter VII).
