---
id: gallic.term.goal-and-end
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: >-
    Single-voice (Cassian), received from Abbot Moses in an Egyptian cell; the cross-world containment
    line applies - spoken of as what "the fathers handed down and Cassian brought." Subordinate to
    purity of heart but retrieval-distinct. The Greek scopos / telos at Conf. I.4 is the translator's
    supply; Cassian's Latin is not verified. Tours does not use the pair.
sources:
- source_id: gallic.source.cassian-conferences-part-i
  locus: 'Conferences I.2 ("some goal or mark; and end or aim of their own"; "our profession too has its own goal and end"); I.4 ("The end of our profession ... the immediate aim or goal, is purity of heart"; "as if on a definite mark"); I.5 ("small targets which have the prizes painted on them"); I.7 ("aids to perfection"); II.26 ("the end and aim of the monastic life")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes V.15 (the archer''s "very small mark")'
  license: public-domain
- source_id: gallic.source.gennadius-de-viris-illustribus
  locus: 'ch. LXII (the first Conference "On the aim of a monk and his creed")'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - what the "goal" of the monastic life was, or the difference between the goal and the end
  - why Cassian begins with an archer
  - participant uses "goal," "purpose," "aim," "end," "point of it all," or "target"
  - Abbot Moses's first Conference, the kingdom as end, or the ranking of fasts and vigils as "aids"
  prefer_instead:
  - the goal's content itself (retrieve purity of heart)
  - the "end" as eschatology or the last judgment (retrieve Antichrist, the government of God)
  - Tours, where the pair is not used
  - "the participant asks for the content of the goal (retrieve gallic.term.purity-of-heart)"
  - "the participant asks for the end as eschatology (retrieve gallic.term.antichrist)"
relations:
- type: associated-with
  target: gallic.term.unceasing-prayer
- type: associated-with
  target: gallic.term.profession
- type: associated-with
  target: gallic.term.renunciation
- type: associated-with
  target: gallic.term.discretion
- type: associated-with
  target: gallic.term.perfection
- type: associated-with
  target: gallic.term.thoughts
- type: associated-with
  target: gallic.term.mortification
- type: associated-with
  target: gallic.term.contemplation
- type: associated-with
  target: gallic.term.kingdom-within
- type: presupposed-by
  target: gallic.term.purity-of-heart
plain_meaning: >-
  In Cassian's Marseilles, the pair with which every teaching begins. Every art "has some goal or
  mark; and end or aim of their own," and so does the monk's profession. Its end is "the kingdom of
  God or the kingdom of heaven"; its immediate goal is "purity of heart, without which no one can gain
  that end," to be aimed at "as if on a definite mark," like an archer's target.
world_word: goal and end (scopos / telos)
false_friend:
- goals as personal objectives or self-improvement targets
- end as death or the end of the world
- a philosopher's distinction rather than a monk's rule of thumb
senses:
  informational: >-
    Abbot Moses will not begin a conference without it. "All the arts and sciences, said he, have some
    goal or mark; and end or aim of their own" - the farmer bears heat and frost for a harvest, the
    merchant crosses seas for gain, the soldier serves for honor, "and our profession too has its own
    goal and end, for which we undergo all sorts of toils not merely without weariness but actually
    with delight." Then the two parts: "The end of our profession indeed ... is the kingdom of God or
    the kingdom of heaven: but the immediate aim or goal, is purity of heart, without which no one can
    gain that end: fixing our gaze then steadily on this goal, as if on a definite mark, let us direct
    our course as straight towards it as possible." The picture is the archer's - without a target no
    one can tell whether his aim has improved. Everything a monk does is then placed on this line:
    fasting, vigils, reading, solitude "are not perfection, but aids to perfection," to be dropped
    the moment they hinder the goal.
  evidential: >-
    Cassian only (Conferences I.2-7, II.26; Institutes V.15), framed as Moses's teaching received;
    Gennadius corroborates the first Conference's title. The Greek is the translator's supply. Tours
    does not speak of goal and end.
  personal: >-
    This pair is the shape of all the south's thinking. It tells us why the office exists (as a
    scaffold toward unceasing prayer), why the hardest faster may be the worst monk (he has mistaken an
    aid for the goal), and why the argument about grace matters (whether the goal can be reached by
    aiming at all). At Tours no one separates the kingdom from the purity that reaches it; Martin's
    whole hour is prayer.
  translational: >-
    'Goals - like personal targets, self-improvement?' - a received Egyptian teaching that every
    practice is measured by a nearer mark (purity of heart) on the way to a farther one (the kingdom),
    so that the mark, not the effort, judges the fast - an archer's discipline, not a philosophy, and
    absent as a vocabulary at Tours.
quick_meaning: >-
  The pair Cassian begins with. The end is the kingdom; the goal is purity of heart. Every fast and
  vigil is judged by the mark it is aimed at.
distortion_risk: medium
use_note:
  means: "Goal and end named Cassian's opening pair, the end being the kingdom of God and the goal purity of heart, by which every fast and vigil is judged."
  not_for:
    - "personal objectives or self-improvement targets"
    - "the content of the goal"
    - "the end as eschatology"
    - "a Tours teaching, where the pair is not used"
  years: {from: 415, to: 426}
  status: reviewed
---
Built from Doc_06 entry 034 (Tier 2; chunk galliclex034_goal-and-end.md; Doc_03 4.2). Register emic.
Quotations verified at locus by the build's own Doc_06 pass; not re-read here. purity of heart declares
presupposes toward this record (the goal is defined inside the pair); this record carries the inverse.

Related-Terms also names the kingdom within - cross-batch at authoring time, added as relations
(typed associated-with) at the reconciliation pass once all 81 term records existed.
