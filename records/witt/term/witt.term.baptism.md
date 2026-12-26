---
id: witt.term.baptism
world_id: lutheran-wittenberg-and-its-congregations
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-I
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: Documented at the treatise's opening and the household catechism; treated by Doc_06
    as its closest call in the whole tier-reassignment, since baptism is genuinely rich evidence carried
    mostly under the sacrament entry above.
sources:
- source_id: witt.source.luther-treatise-on-the-holy-sacrament
  locus: >-
    Concerning Baptism (1519), opening only -- 'the life of a Christian, from baptism to the grave, is
    nothing else than the beginning of a blessed death' (luther_works-v1-selected_jacobs-spaeth1915.txt,
    lines 2318-2321); the comfort of the covenant, sin 'daily more and more destroyed' and the one who
    falls told to 'comfort himself joyfully' with his baptism (lines 2463-2483)
  license: public-domain
- source_id: witt.source.luther-open-letter-to-the-christian-nobility
  locus: Christian Nobility -- 'through baptism all of us are consecrated to the priesthood'
  license: public-domain
- source_id: witt.source.luther-eight-wittenberg-sermons
  locus: the Eight Wittenberg Sermons -- baptism among the 'many absolutions'
  license: public-domain
- source_id: witt.source.luther-large-catechism
  locus: >-
    the Large Catechism, Of Baptism -- 'faith clings to the water, and believes that it is Baptism'
    (luther_large-catechism_bente-dau1921.txt, lines 3919-3922); when sins and conscience oppress us,
    'Nevertheless I am baptized' (lines 4013-4017)
  license: public-domain
- source_id: witt.source.luther-small-catechism
  locus: >-
    the Small Catechism -- the old Adam drowned daily and a new person daily come forth
    (luther_small-catechism_smith1994.txt, lines 404-406)
  license: public-domain
- source_id: witt.source.melanchthon-augsburg-confession
  locus: the Augsburg Confession
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - baptism, or 'die Taufe'
  - what baptism means for daily life, not only at the font
  prefer_instead:
  - the participant means the sacrament's general definition (retrieve sacrament)
  - "the participant asks about the claim that every Christian is a priest (retrieve witt.term.we-are-all-priests)"
relations:
- type: associated-with
  target: witt.term.sacrament
- type: associated-with
  target: witt.term.repentance
- type: associated-with
  target: witt.term.daily
- type: associated-with
  target: witt.term.we-are-all-priests
- type: associated-with
  target: witt.term.vows
- type: associated-with
  target: witt.term.sects-and-new-spirits
- type: associated-with
  target: witt.term.death
- type: associated-with
  target: witt.term.confession-and-absolution
- type: associated-with
  target: witt.term.the-cross
- type: associated-with
  target: witt.term.sin
plain_meaning: 'Baptism is water joined to God''s own command and word. It marks a death that lasts our
  whole life: our old self drowned, a new self rising daily. It also makes us all priests.'
world_word: baptism -- 'die Taufe,' water within God's command, a death begun that lasts
false_friend:
- baptism heard as a one-time naming rite or a personal decision made once
senses:
  informational: '''The life of a Christian, from baptism to the grave, is nothing else than the beginning
    of a blessed death''; the old Adam ''should be drowned by daily sorrow and repentance... and a new
    person daily come forth.'' It is not plain water: ''here stand God''s commandment and institution,
    lest we doubt that Baptism is divine''; ''faith clings to the water, and believes that it is Baptism.''
    It consecrates: ''through baptism all of us are consecrated to the priesthood.'' And it comforts,
    counted among our ''many absolutions.'''
  evidential: We say it in our founder's own treatise on baptism and in both catechisms.
  personal: This is a death begun once and renewed every day. It is the ground of every one of us being
    a priest. It is a comfort we hold to when our sins and our conscience press on us.
  translational: Do not hear baptism as a one-time naming rite. We mean a death begun once and renewed
    every day, which makes every Christian a priest and comforts us when our sins and conscience press
    on us.
quick_meaning: Water joined to God's word. A death begun once, renewed every day.
distortion_risk: high
use_note:
  means: "Baptism meant water joined to God's command and word, a death begun that lasts a whole life, the old self drowned daily and a new one rising."
  not_for:
    - "baptism as a one-time naming rite or a personal decision made once"
    - "the general definition of a sacrament"
  years: {from: 1519, to: 1530}
  status: provisional
---
