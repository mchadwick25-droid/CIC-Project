---
id: witt.term.household
world_id: lutheran-wittenberg-and-its-congregations
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-I
- F5-P
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Documented as prescription -- the household program exactly as our own catechisms
    set it down -- and Inferential/Thin as any actual house''s practice; Luther-only, cross-register,
    for the mechanism itself (our confession never sets down the weekly teaching in the house, though
    Augsburg Confession XVI names the family as an ordinance of God). This record carries
    Reported-Experience Status: our formation is centrally this site by our own account, while whether
    any household held it is not something our library answers.'
sources:
- source_id: witt.source.luther-large-catechism
  locus: the Large Catechism -- weekly examination and the day's three prayers
  license: public-domain
- source_id: witt.source.luther-small-catechism
  locus: the Small Catechism -- 'the simple way a father should present them to his household'
  license: public-domain
- source_id: witt.source.luther-brief-explanation-of-the-ten-commandments
  locus: A Brief Explanation of the Ten Commandments, the Creed, and the Lord's Prayer (1520), Preface -- 'The ordinary Christian, who cannot read the Scriptures' (luther_works-v2, lines 13180-13184)
  license: public-domain
- source_id: witt.source.melanchthon-augsburg-confession
  locus: Augsburg Confession, Article XVI -- the Gospel 'does not destroy the State or the family' (melanchthon_augsburg-confession, lines 423-425)
  license: public-domain
- source_id: witt.source.luther-selections-from-the-table-talk
  locus: the Table Talk -- 'we are very cold and careless in praying' (Contested as verbatim)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - household, or 'father of a family'
  - who examines whom, and how often
  - the shape of a Christian house among us
  prefer_instead:
  - the participant means the catechism's own content rather than its household setting (retrieve catechism)
  - "the participant asks about the prescribed routine as attested practice (retrieve witt.story.household-catechism-lesson-typical-practice)"
relations:
- type: associated-with
  target: witt.term.catechism
- type: associated-with
  target: witt.term.daily
- type: associated-with
  target: witt.term.neighbor
- type: associated-with
  target: witt.term.we-are-all-priests
- type: associated-with
  target: witt.term.spiritual-and-temporal-estate
- type: associated-with
  target: witt.term.calling
- type: associated-with
  target: witt.term.marriage
- type: associated-with
  target: witt.term.prayer
- type: associated-with
  target: witt.term.worthy-unworthy
- type: associated-with
  target: witt.term.pastor
- type: associated-with
  target: witt.term.obedience
- type: associated-with
  target: witt.term.the-two-governments
- type: associated-with
  target: witt.term.chastity
plain_meaning: >-
  The household is where our catechism was meant to be taught. Our books told a father to question his family and
  servants at least once a week. He was to lead them in prayer morning, evening, and at meals. That is
  how ordinary people were meant to learn the faith.
world_word: the household -- father, wife, children, servants; the catechism's own site
false_friend:
- '''household'' heard as parents and children alone, without servants'
- the father's examination and food-withholding heard as domestic abuse rather than a formation duty commanded
  of him
- the program described here heard as a fact about how any actual house lived
senses:
  informational: 'Nearly every part of our little book is headed the way a father should present it -- ''the
    simple way a father should present them to his household.'' ''It is the duty of every father of a
    family to question and examine his children and servants at least once a week and to ascertain what
    they know of it''; the parts are recited morning, table and night, ''and until they repeat them, they
    should be given neither food nor drink.'' Why the house: our big book says rude, old persons still come
    to Baptism and the Lord''s Supper knowing nothing of these things. And the three parts must be known
    by ''the ordinary Christian, who cannot read the Scriptures.'' The household''s economy, its table,
    its prince, its own coldness in prayer, are each confessed there too.'
  evidential: Only Luther sets down this weekly teaching in the house; our confession does not. Yet our
    confession says the Gospel does not destroy the family. It wants the family kept as an ordinance of
    God. Teaching the catechism in general belongs to both voices.
  personal: 'This is our own chosen site of formation: the place where the Word is recited, the Sacrament
    prepared for, the conscience examined, the prince prayed for, the devil driven off.'
  translational: 'Do not hear ''household'' as parents and children alone, and do not hear the father''s
    weekly examination as abuse. We mean a house of kin and servants under one head, who answers to God.
    Our books set it down as the place where every Christian is formed. We say it as a duty, not as what
    every house did.'
quick_meaning: >-
  Where the catechism was to be taught. The father was to question his family and servants each week.
distortion_risk: high
use_note:
  means: >-
    The household meant father, wife, children and servants as the catechism's own site, where our books
    told the father to teach, question and lead daily prayer.
  not_for:
  - '''household'' as a family of parents and children alone, without servants'
  - >-
    the father's examination and withholding of food as domestic abuse
  - "the catechism's content apart from its household setting"
  - "the prescribed routine as what households actually did, since we hold the prescription only"
  years:
    from: 1529
    to: 1546
  status: provisional
---
