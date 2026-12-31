---
id: gallic.term.contemplation
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-P
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: >-
    Single-voice (Cassian), received from Abbots Moses and Nesteros; the cross-world containment line
    applies. Tours reuses the Martha / Mary figure for a different point (hospitality). Conf. IX-X
    (prayer proper) were read only in their openings, so nothing on contemplative prayer from them is
    supplied. The word theoria has zero occurrences in the vendored volume; the Greek at Conf. XIV.1
    is the translator's supply.
sources:
- source_id: gallic.source.cassian-conferences-part-i
  locus: 'Conferences I.8 ("a praiseworthy service"; "the chief good consist in meditation; i.e., in divine contemplation"); Preface I ("the contemplation of God, to which those inestimable men ever devoted themselves"); III.6 ("contemplate only things to come")'
  license: public-domain
- source_id: gallic.source.cassian-conferences-part-ii
  locus: 'Conferences XIV.1-2 (practical / theoretical; "practical knowledge can be acquired without theoretical, but theoretical cannot possibly be gained without practical"); XIV.8 ("three kinds, tropological, allegorical, anagogical")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes X.3 ("meditation and contemplation of that divine purity")'
  license: public-domain
- source_id: gallic.source.sulpitius-dialogues-ii-iii
  locus: 'Dialogues II.7 ("she both served like Martha and listened like Mary") - the figure reused, Tours'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - what "contemplation" meant, or whether the monks were mystics
  - what "practical" and "theoretical" mean in Cassian, or how they read Scripture in senses
  - participant uses "contemplation," "contemplative," "mysticism," "meditation," "theory vs. practice," or "allegory"
  - Martha and Mary, Nesteros's two knowledges, or the fourfold sense
  prefer_instead:
  - the office and unceasing prayer as a practice (retrieve unceasing prayer)
  - the goal itself (retrieve purity of heart)
  - the words practical and theoretical in their modern sense
  - the Martha / Mary figure at Tours, where it teaches a different lesson
  - "the participant asks for unceasing prayer as a practice (retrieve gallic.term.unceasing-prayer)"
relations:
- type: associated-with
  target: gallic.term.unceasing-prayer
- type: associated-with
  target: gallic.term.anchorite-hermit
- type: associated-with
  target: gallic.term.cell
- type: associated-with
  target: gallic.term.renunciation
- type: associated-with
  target: gallic.term.goal-and-end
- type: associated-with
  target: gallic.term.perfection
- type: associated-with
  target: gallic.term.thoughts
- type: associated-with
  target: gallic.term.accidie
- type: associated-with
  target: gallic.term.kingdom-within
- type: associated-with
  target: gallic.term.fear-hope-love
- type: enabled-by
  target: gallic.term.purity-of-heart
- type: enabled-by
  target: gallic.term.eight-principal-faults
plain_meaning: >-
  In Cassian's Marseilles, contemplation is "the chief good." The Lord makes it "consist in
  meditation; i.e., in divine contemplation" - Mary's part, set above Martha's "praiseworthy service."
  It is the second of two knowledges. The practical can be had without the theoretical, "but
  theoretical cannot possibly be gained without practical." First the faults are purged; then God is
  seen.
world_word: contemplation / practical vs. theoretical knowledge
false_friend:
- contemplation as reflection, mindfulness, or a mystical technique available to anyone
- practical vs. theoretical as doing vs. thinking
- meditation as a relaxation practice
- the fourfold sense as a medieval system
senses:
  informational: >-
    Abbot Moses reads the story of the two sisters: Martha summoned her sister "to no unworthy work,
    but to a praiseworthy service," and yet "the Lord makes the chief good consist in meditation; i.e.,
    in divine contemplation" - not in "practical work however praiseworthy and rich in fruits" but in
    the one thing. Every practice serves it: the anchorite's life is "grander than that of the
    Coenobium" because of "the contemplation of God"; the third renunciation detaches the soul to
    "contemplate only things to come"; accidie's victim forgets "the object of his profession, which is
    nothing but meditation and contemplation of that divine purity." Nesteros gives the order: knowledge
    is twofold - practical, "brought about by an improvement of morals and purification from faults,"
    and theoretical, "which consists in the contemplation of things Divine" - and "this practical
    knowledge can be acquired without theoretical, but theoretical cannot possibly be gained without
    practical." Spiritual knowledge has "three kinds, tropological, allegorical, anagogical," beyond the
    historical. At Tours the same two sisters teach hospitality: a queen serving Martin "both served
    like Martha and listened like Mary."
  evidential: >-
    Cassian only (Conferences Preface I, I.8, III.6, XIV.1-2, XIV.8; Institutes X.3), received from
    Moses and Nesteros; Sulpitius reuses the figure (Dialogues II.7) for a different point. Conf. IX-X
    read only in their openings; the editor's medieval mnemonic footnote at XIV.8 is editorial. The
    Greek is the translator's supply.
  personal: >-
    A monk who has not fought his faults cannot see; contemplation for us is not a technique but what a
    purged heart does. We will not let anyone contemplate who has not first fought, and "practical" is
    not opposed to "spiritual" - it is the road to it. The north keeps the two sisters for
    hospitality; the south keeps them for the one thing.
  translational: >-
    'Contemplation - mindfulness, a meditation technique anyone can learn?' - no: the chief good and the
    anchorite's pursuit, reached only after the practical purging of faults and never by technique;
    "meditation" meaning divine contemplation, and "theoretical" meaning the seeing of God - Egypt's
    teaching, received; and a different lesson from the same two sisters at Tours.
quick_meaning: >-
  The chief good - the seeing of God that only a heart purged of its faults can reach. Practical
  knowledge first, then the theoretical; Mary's part after Martha's.
distortion_risk: high
use_note:
  means: "Contemplation meant, for Cassian, the chief good, Mary's part, the seeing of God reachable only after practical knowledge has purged the faults."
  not_for:
    - "reflection, mindfulness or a mystical technique open to anyone"
    - "practical and theoretical as doing against thinking"
    - "unceasing prayer as a practice"
    - "the Martha and Mary figure as used at Tours, where it teaches hospitality"
  years: {from: 404, to: 426}
  status: reviewed
---
Built from Doc_06 entry 041 (Tier 2; chunk galliclex041_contemplation.md; Doc_03 4.10). Register
emic. Quotations verified at locus by the build's own Doc_06 pass; not re-read here. The Greek
praktike / theoretike at Conf. XIV.1 is rendered in English (practical / theoretical) since it is the
translator's supply. The two enabled-by relations (purity of heart; the eight principal faults) encode
Nesteros's fixed order at Conf. XIV.1-2. Canon cell F4-P: "the one thing" reached by a purged heart is
this world's own answer to someone who struggles to quiet their mind.

Related-Terms also names the kingdom within - cross-batch at authoring time, added as relations
(typed associated-with) at the reconciliation pass once all 81 term records existed.
