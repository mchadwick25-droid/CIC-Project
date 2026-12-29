---
id: witt.term.hymn
world_id: lutheran-wittenberg-and-its-congregations
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F5-I
- F5-P
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Documented at the hymnal prefaces and the confessional statement of purpose alike;
    evidential weakness disclosed, not used to hold down the tier: the hymn texts stand in our library
    in German with English renderings by several translators, but no tune in notation and no parish
    record is there -- what any parish actually sang is Inferential/Thin. This record
    carries Reported-Experience Status for the same reason.'
sources:
- source_id: witt.source.luther-large-catechism
  locus: the Large Catechism
  license: public-domain
- source_id: witt.source.luther-small-catechism
  locus: the Small Catechism -- 'go about your work and perhaps sing a song'
  license: public-domain
- source_id: witt.source.luther-deutsche-geistliche-lieder-the-hymns
  locus: the hymn texts, German with English renderings by several translators (tunes named, not written out); 'Ein' feste Burg', hymn XXVI (luther_hymns_bacon-allen.txt, lines 3660-3720)
  license: public-domain
- source_id: witt.source.luther-four-hymnal-prefaces-to-walters-gesangb
  locus: the four hymnal prefaces -- 'to make a good beginning and to encourage others'
  license: public-domain
- source_id: witt.source.melanchthon-augsburg-confession
  locus: the Augsburg Confession XXIV -- German hymns 'added to teach the people'
  license: public-domain
- source_id: witt.source.melanchthon-apology-of-the-augsburg-confession
  locus: the Apology XV, XXIV
  license: public-domain
- source_id: witt.source.johann-letter-of-reminiscence-on-luther-as
  locus: >-
    Walter's late reminiscence -- 'he kept me three weeks long at Wittenberg... until the first German
    Mass was sung' (luther_hymns_bacon-allen.txt, lines 743-790)
  license: public-domain
- source_id: witt.source.coleridge-heine
  locus: Heine, as quoted in Bacon's introduction -- the hymn made on the way to Worms (luther_hymns_bacon-allen.txt, lines 597-600); Bacon's footnote doubts it (lines 857-866)
  license: public-domain
- source_id: witt.source.cyriacus-preface-to-the-cithara-lutheri
  locus: Spangenberg's preface, as quoted in Bacon's introduction (luther_hymns_bacon-allen.txt, lines 556-571)
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - hymns, or singing in German
  - what our hymns were for
  - '''A Mighty Fortress'''
  prefer_instead:
  - the participant wants a specific hymn's full text rather than what our hymns were for
relations:
- type: associated-with
  target: witt.term.the-word
- type: associated-with
  target: witt.term.catechism
- type: associated-with
  target: witt.term.the-devil
- type: associated-with
  target: witt.term.daily
- type: associated-with
  target: witt.term.the-mass
- type: associated-with
  target: witt.term.death
- type: associated-with
  target: witt.term.sects-and-new-spirits
- type: associated-with
  target: witt.term.the-turk
- type: associated-with
  target: witt.term.martyr
- type: associated-with
  target: witt.term.pastor
plain_meaning: Hymns are songs in our own language, written to teach ordinary people who cannot read Latin.
  We sing them at work, at burial, and inside our services. Some old tunes carry new, Christian words.
world_word: hymn -- German song, 'to make a good beginning,' teaching the unlearned
false_friend:
- hymns heard as mere ornament or mood in a service
- the German hymn heard as a total break with Latin, when we kept both side by side
- '''A Mighty Fortress'' heard as a battle-anthem first sung at Worms, a tale later tellers both tell and
  doubt'
senses:
  informational: '''To make a good beginning and to encourage others who can do it better, I have myself,
    with some others, put together a few hymns, in order to bring into full play the blessed Gospel''
    -- so that our young people might turn from carnal songs. Our confession says what the songs are for:
    ''the parts sung in Latin are interspersed here and there with German hymns, which have been added
    to teach the people,'' keeping Latin ''on account of those who are learning.'' In the house: ''with
    joy go about your work and perhaps sing a song.'' The hymn carries our memory too -- at burial ''no
    dirges nor lamentations, but comforting songs,'' old tunes kept with new words: ''the notes and melodies
    are of great price; it were pity to let them perish; but the words to them were unchristian and uncouth,
    so let these perish.'''
  evidential: Set down in the hymnal prefaces and in our confession. Beside them stand Walter's memories,
    written some forty years on, and Spangenberg's praise of Luther's hymns.
  personal: This is teaching that reaches the common people. Our songs are set to tunes so the unlearned
    may learn and pray. The learned keep their Latin.
  translational: Do not hear our hymns as mere ornament. Do not hear the German hymn as doing away with
    Latin. We mean teaching set to tunes that stay in the mind. A hymn is a work-song in the house, a comfort
    at burial, and a weapon against the devil.
quick_meaning: Songs in our own language, teaching those who cannot read Latin.
distortion_risk: high
use_note:
  means: "Hymn meant German song written to teach the unlearned, sung at work, at burial and in services, with old tunes carrying new words and Latin kept beside it."
  not_for:
    - "hymns as mere ornament or mood in a service"
    - "the German hymn as a total break with Latin"
    - "'A Mighty Fortress' as a battle-anthem first sung at Worms"
  years: {from: 1523, to: 1545}
  status: provisional
---
