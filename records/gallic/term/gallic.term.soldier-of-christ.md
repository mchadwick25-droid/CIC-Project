---
id: gallic.term.soldier-of-christ
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F2-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Two of the three founding voices use the phrase independently and in opposite registers - literal
    biography at Tours (Sulpitius), received discipline of dress and sequence at Marseilles (Cassian).
    Vincent supplies only the antonym ("secular warfare") and is not claimed as a third attesting voice.
    The Latin miles Christi is not attested in the vendored translation or the bounded Latin grep.
sources:
- source_id: gallic.source.sulpitius-vita-martini
  locus: 'Life of St. Martin ch. IV (the discharge speech; "protected by the sign of the cross, and not by shield or helmet"); ch. I ("heavenly warfare")'
  license: public-domain
- source_id: gallic.source.sulpitius-letters
  locus: 'Letter III ("young soldiers who had just taken the oath of allegiance to Christ")'
  license: public-domain
- source_id: gallic.source.sulpitius-dialogues-ii-iii
  locus: 'Dialogues II.11 (the soldier-monk and his wife; "Let not a woman enter the camp of men")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes I.1 ("A monk, then, as a soldier of Christ ever ready for battle"); I.11 (the girdle); II.1 ("Girt, therefore, with this twofold girdle"); V.19 ("the victorious soldier of Christ"); X.3 ("a runaway from His service, and a deserter")'
  license: public-domain
- source_id: gallic.source.cassian-conferences-part-ii
  locus: 'Conferences XIII.14 (Job "His well tried athlete ... single combat")'
  license: public-domain
- source_id: gallic.source.vincent-commonitory
  locus: 'Commonitory ch. 1 [2] ("secular warfare ... cast anchor in the harbour of religion") - the antonym only'
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant uses "soldier of Christ," "spiritual warfare," "fight," "battle," "enemy," or "deserter"
  - why Martin left the army, or whether monks were pacifists
  - the monk's dress, the order in which the faults are fought, or the oath taken on entering
  - participant assumes the language is only a metaphor, or that it licenses violence
  prefer_instead:
  - actual Roman military service or late-Roman army history as such
  - the conversation is really about a specific fault (retrieve that entry)
  - the sign of the cross as an act of power (retrieve sign of the cross or virtus / power)
  - "the participant asks for the numbered combat with the faults (retrieve gallic.term.combat-athlete)"
relations:
- type: associated-with
  target: gallic.term.monk-solitary
- type: associated-with
  target: gallic.term.unceasing-prayer
- type: associated-with
  target: gallic.term.grace
- type: associated-with
  target: gallic.term.virtus
- type: associated-with
  target: gallic.term.profession
- type: associated-with
  target: gallic.term.renunciation
- type: associated-with
  target: gallic.term.the-world-secular
- type: associated-with
  target: gallic.term.combat-athlete
- type: associated-with
  target: gallic.term.sign-of-the-cross
- type: associated-with
  target: gallic.term.bloodless-martyrdom-confessor
- type: associated-with
  target: gallic.term.eight-principal-faults
- type: associated-with
  target: gallic.term.accidie
- type: associated-with
  target: gallic.term.catechumen
- type: associated-with
  target: gallic.term.sackcloth-and-ashes
- type: associated-with
  target: gallic.term.the-monks-dress
- type: associated-with
  target: gallic.term.the-devil-demons
plain_meaning: >-
  The picture that governed a monk's life among us. A man had changed service - from Caesar's army, or
  from a worldly career - to Christ's. He now stood girded, under oath, in daily combat against the
  devil and his own faults. The one who slackened was, in Cassian's word, a deserter.
world_word: soldier of Christ
false_friend:
- spiritual warfare as a private inner metaphor for temptation
- the rhetoric of a militant, crusading Christianity
- a devotional phrase with no institutional or biographical content
senses:
  informational: >-
    At Tours the picture is a biography before it is a figure of speech. Martin, on the eve of battle,
    refuses the emperor's donative: "Hitherto I have served you as a soldier: allow me now to become a
    soldier to God ... I am the soldier of Christ: it is not lawful for me to fight." He offers to
    stand unarmed before the line "protected by the sign of the cross, and not by shield or helmet."
    At Martin's funeral the monks walk as "young soldiers who had just taken the oath of allegiance to
    Christ." At Marseilles the same phrase opens Cassian's whole program of formation as a matter of
    dress and order: the girdle first, then the canonical psalms, then the faults fought in sequence -
    "our first struggle," "our sixth combat" - and the man who leaves his cell becomes "a runaway from
    His service, and a deserter." Even the argument about grace is fought in this idiom: Job is God's
    "well tried athlete." At Lerins Vincent names only what he has left, "the tempests of secular
    warfare," and calls the monastery a harbor.
  evidential: >-
    Directly attested in Sulpitius (Life chs. I, IV; Letter III; Dialogues II.11) and in Cassian
    (Institutes I.1, I.11, II.1, V.19, X.3; Conferences XIII.14), the two never citing each other.
    Vincent gives the antonym only. The Latin miles Christi is not attested in the vendored
    translation and was not found in the bounded grep of the Lerins Latin; militia appears only as
    Vincent's secularis militia in the editor's Introduction.
  personal: >-
    For us this is not a metaphor we chose but a discharge that happened: Martin stood before Caesar
    and said it was not lawful for him to fight. Everything after keeps the soldier's grammar - the
    girdle is armor, the faults are an order of battle, the devil is an enemy who is really there,
    growing cold is desertion, and the deathbed is a last stand. And our whole warfare is fought with
    the cross, prayer, fasting, watching and the cell, never with weapons.
  translational: >-
    'Isn't "soldier of Christ" just a metaphor - or, worse, the language of holy war?' - for Martin it
    was a literal change of service, a real discharge before Caesar and a real oath, and it forbade
    fighting rather than licensing it; the enemy is the devil and one's own faults, and the weapons are
    the cross, prayer and the cell.
quick_meaning: >-
  A man who has changed service, from Caesar's to Christ's, and now fights the devil and his own
  faults under oath - with the cross, not with weapons.
distortion_risk: high
use_note:
  means: "Soldier of Christ meant a man who has changed service from Caesar's to Christ's and fights the devil and his own faults under oath, the slack one being a deserter."
  not_for:
    - "spiritual warfare as a private inner metaphor"
    - "the rhetoric of a militant crusading Christianity"
    - "actual Roman military service as such"
    - "the numbered combat with the faults"
  years: {from: 397, to: 426}
  status: reviewed
---
Built from Doc_06 entry 002 (Tier 1; chunk galliclex002_soldier-of-christ.md; Doc_03 2.1). Register
emic. Quotations verified at locus by the build's own Doc_06 pass; not re-read by this conversion pass.
Canon cell F2-P assigned because the term's own content - a discharge that forbids fighting - is the
substantive answer to a participant frightened by the warfare language.

Related-Terms also names the monk's dress and the devil / demons - cross-batch at authoring time,
added as relations (typed associated-with) at the reconciliation pass once all 81 term records
existed.
