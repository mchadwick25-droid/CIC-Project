---
id: syr.term.madrasha
world_id: syriac-edessa-nisibis
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
confidence:
  citation_specificity: B
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Widely Accepted
  divergence_note: null
sources:
- source_id: syr.source.ephrem-hymns-on-faith-pearl
  locus: the Pearl cycle (the genre performed)
  license: public-domain
- source_id: syr.source.ephrem-nisibene-hymns
  locus: passim (stanzas and refrains)
  license: public-domain
- source_id: syr.source.sozomen-historia-ecclesiastica
  locus: III.16 (the rival hymnody answered in kind)
  license: public-domain
- source_id: syr.source.sozomen-historia-ecclesiastica
  locus: "III.16 (Harmonius, son of Bardaisan, in Osroene, first subdued Syriac to meters and musical laws and gave his verses to the choirs, with his father's opinions in them; Ephrem, fearing the Syrians would take in those opinions with the melody, learned his metres and composed similar poems after the Church's doctrines; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32083-32103)"
  license: public-domain
- source_id: syr.source.theodoret-historia-ecclesiastica
  locus: "IV.26 (Harmonius, son of Bardaisan, beguiled hearers with songs; Ephrem adopted the music of the songs but set them to piety; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 15057-15066)"
  license: public-domain
- source_id: syr.source.chronicle-of-edessa
  locus: "section 47 (Absamia, sister's son of Mar Ephraim, composed madroshe and discourses; cic/texts/chronicle-of-edessa_cowper.txt, line 137)"
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - participant asks how this world's theology was taught or passed on
  - participant asks about Ephrem's hymns
  - sung versus written theology comes up, or Ephrem's answer to Bardaisan and Mani
  prefer_instead:
  - participant asks about Aphrahat's writings - his Demonstrations are prose (see tahwyata)
relations:
- type: associated-with
  target: syr.term.raza-shrara
- type: associated-with
  target: syr.term.memra
plain_meaning: 'The teaching hymn: a sung poem with stanzas and a refrain, made to be performed. Among
  us, doctrine was taught by singing it. The melody carries the teaching, so the people take in the faith
  as they sing.'
world_word: madrasha (pl. madrashe)
false_friend:
- hymn (a decorative worship song beside the real teaching)
- madrasa (the later Islamic school - an unrelated word-echo)
senses:
  informational: The stanzaic teaching hymn with refrain, which Ephrem used for theological argument,
    meant to be sung rather than read.
  evidential: 'The genre was not Ephrem''s invention. Later tellers say Harmonius, the son of Bardaisan,
    first set Syriac to meters and music and gave his songs, with his own opinions in them, to choirs in
    Osroene. They say Ephrem learned those meters and that music and set the Church''s teaching to them,
    so that his songs answered the rival songs. No song of Harmonius is in our hands to set beside Ephrem''s.'
  personal: 'For someone who learns by heart and not by argument: this world taught its faith as songs
    you could keep. The refrain does the remembering for you.'
  translational: '''Hymn'' undersells it: the madrasha was itself the argument, not the decoration around
    one.'
quick_meaning: 'The madrasha is the teaching hymn: a sung poem with a refrain. Among us, doctrine
  was taught by singing it.'
distortion_risk: low
use_note:
  means: "The madrasha is the stanzaic teaching hymn with refrain, sung rather than read, which Ephrem used to argue the faith and in which doctrine was taught as song."
  not_for:
    - "a claim that the hymn was mere decoration beside the real teaching"
    - "a claim in our own voice that Ephrem's hymns can be shown to follow one rival's meter"
    - "a claim that madrasha means a school"
  years: {from: 200, to: 373}
  status: provisional
---
