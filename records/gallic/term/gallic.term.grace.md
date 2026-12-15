---
id: gallic.term.grace
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-T
- F1-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: contested
  formation_confidence: Contested
  divergence_note: >-
    Contested-Tradition term, two contest types. Meaning: whether Cassian's "co-operates," "precedes"
    and "inspires us with a good will to begin with" amount to Augustine's prevenient grace or to the
    position Prosper's Contra Collatorem attacked - the Chadwick (redating Honoratus so that Conf. XIII
    answers Augustine) versus Casiday (rejecting the redating; little direct polemic) contest, bound to
    the contested chronology; Cassian's own text says the beginning comes from God in some places and
    can arise "from our own efforts" in others (XIII.8, XIII.12). Application: whether "semi-Pelagian,"
    a sixteenth-century coinage present in our files only in the editors' apparatus, fairly describes
    the Massilian position, and whether Vincent and Lerins held it at all (Heurtley's editorial claim,
    contested). Cross-voice: our own voice (Cassian), the provoking outsider reporting us (Augustine),
    and a later insider (Faustus, via Gennadius) do not speak in unison. Tours is silent because its
    corpus closed before the question was posed - an absence, not a disagreement. Faustus's own De
    gratia is unread beyond a bounded grep, so the in-window Lerins side cannot be stated in its own
    words.
sources:
- source_id: gallic.source.cassian-conferences-part-ii
  locus: 'Conferences XIII.1, 3, 7, 8, 9, 11, 12, 13, 16, 17, 18 (Chaeremon: "the initiative ... comes from God"; "always co-operates with our will"; "does God have compassion upon us because we have shown the beginning of a good will ..."; "cannot be fully grasped by the mind and reason of man"; "Those then who perish, perish against His will")'
  license: public-domain
- source_id: gallic.source.cassian-conferences-part-i
  locus: 'Conferences III.11-12, 19, 22 (Paphnutius: "the beginning of our good will is given to us by the inspiration of the Lord"; "no wish to do away with man''s free will")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes XII.9, 14, 16, 18, 19, 33 ("Not I, but the grace of God with me"; "not giving my own opinion, but that of the elders"; "cannot even make the effort"; the work''s closing sentence)'
  license: public-domain
- source_id: gallic.source.augustine-on-predestination
  locus: 'ch. 2-3 (what the brethren "have attained to"; "in darkness on ... predestination") - context only, the outsider''s report'
  license: public-domain
- source_id: gallic.source.vincent-commonitory
  locus: 'ch. 24 [62] (Pelagius and "antecedent strength to Free-will")'
  license: public-domain
- source_id: gallic.source.gennadius-de-viris-illustribus
  locus: 'ch. LXXXV (Cassian and Prosper "at variance"); ch. LXXXVI (Faustus, "invites, precedes and helps")'
  license: public-domain
- source_id: gallic.source.chadwick-john-cassian
  locus: 'the redating of Honoratus''s episcopate that lets Conf. XIII answer Augustine - one pole of the Meaning contest'
  license: public-domain
- source_id: gallic.source.casiday-tradition-and-theology
  locus: 'rejection of the redating; little direct anti-Augustinian polemic - the other pole'
  license: public-domain
- source_id: gallic.source.sulpitius-vita-martini
  locus: 'Life of St. Martin ch. XVI ("the gift of accomplishing cures") - the northern sense held apart'
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - what we believed about grace, or whether monks "earned" salvation
  - what the argument with Augustine was about, or what "semi-Pelagian" means
  - participant uses "grace," "works," "merit," "synergy," or "Pelagian"
  - Conference XIII, the Institutes' teaching on pride, Prosper, or Celestine's letter
  prefer_instead:
  - the participant means Martin's power to heal or the "grace" diminished by a bad communion (retrieve grace as charism or virtus / power)
  - Augustine's own doctrine in itself
  - predestination as a word (retrieve predestination)
  - any attempt to source this term from Salvian, who is not licensed for the grace question
  - "the participant asks for Martin's power to heal (retrieve gallic.term.grace-as-charism)"
  - "the participant asks for the full saying that denying God wills all to be saved is grievous blasphemy (retrieve gallic.quote.grievous-blasphemy-not-all-men-to-be-saved)"
  - "the participant asks about the label put on the brethren's teaching (retrieve gallic.contested.massilian-label)"
relations:
- type: associated-with
  target: gallic.term.soldier-of-christ
- type: associated-with
  target: gallic.term.the-fathers-elders
- type: associated-with
  target: gallic.term.purity-of-heart
- type: associated-with
  target: gallic.term.unceasing-prayer
- type: associated-with
  target: gallic.term.novelty-antiquity
- type: associated-with
  target: gallic.term.conference
- type: associated-with
  target: gallic.term.humility
- type: associated-with
  target: gallic.term.lukewarmness
- type: associated-with
  target: gallic.term.perfection
- type: associated-with
  target: gallic.term.compunction
- type: associated-with
  target: gallic.term.apostolic-see-pope
- type: associated-with
  target: gallic.term.catholic
- type: associated-with
  target: gallic.term.fear-hope-love
- type: associated-with
  target: gallic.term.grace-as-charism
- type: associated-with
  target: gallic.term.perseverance
- type: associated-with
  target: gallic.term.predestination
- type: associated-with
  target: gallic.term.pelagians-as-foil
- type: associated-with
  target: gallic.term.massilians
- type: associated-with
  target: gallic.term.trial
- type: presupposed-by
  target: gallic.term.free-will
- type: presupposed-by
  target: gallic.term.beginning-of-a-good-will
- type: presupposed-by
  target: gallic.term.co-operation
- type: tension-with
  target: gallic.term.merit
plain_meaning: >-
  In Cassian's Marseilles, the help of God without which no effort reaches its goal. Grace "always
  co-operates with our will," and "assists, protects, and defends it." Which one began the good, grace
  or the will, we left open. We held grace together with a free will on purpose - in a relation "that
  cannot be fully grasped by the mind and reason of man."
world_word: grace (of God) / gratia
false_friend:
- a binary of grace alone versus works, Augustine versus Pelagius, on one side of which we must be placed
- semi-Pelagian as a settled verdict
- grace as a feeling or a favor
- abstract theology unrelated to how anyone lived
senses:
  informational: >-
    A monk meets the word as a sentence to be said: of every virtue in which he makes progress, "Not I,
    but the grace of God with me." The teaching is stated on both sides at once, and on purpose:
    "perfection cannot possibly be gained without these [efforts], but ... by these only without the
    grace of God nobody can ever attain it"; and "we cannot even make the effort to obtain perfection
    without the mercy and inspiration of God." Abbot Chaeremon puts the hard question in his own
    words - "does God have compassion upon us because we have shown the beginning of a good will, or
    does the beginning of a good will follow because God has had compassion upon us?" - and refuses to
    drop either side. Two things are refused: the notion that grace is "dispensed in accordance with
    the desert of each man," and the thought that God wills "only some instead of all to be saved."
    The men who reported us to Africa conceded that the brethren of Marseilles "have attained to the
    confession that men's wills are anticipated by God's grace." A generation later a Lerins-formed
    bishop, Faustus, is remembered as teaching that grace "always invites, precedes and helps our
    will." At Tours the same word means something else - a saint's healing power, an "abundance" a
    monk has and a bishop has less of - and the two must not be run together.
  evidential: >-
    The argument's own text is Cassian's (Conferences XIII throughout; III.11-22; Institutes XII.9-33,
    read in full), and it is the Conference Prosper's Contra Collatorem attacked. Augustine's treatise
    is context only - what the brethren are reported to hold; the "Massilians" label there is the
    editor's. Vincent names only Pelagius; that his "profane novelties" also target Augustine is
    Heurtley's editorial and contested claim. Gennadius, post-window, reports Faustus as
    grace-prevenient; Faustus's own De gratia is unread beyond grep. The Latin gratia is supplied by
    the editor's footnotes and attested in Hilary of Arles and Eucherius. Salvian is not licensed for
    this question and is not used; Augustine beyond the three vendored treatises is excluded.
  personal: >-
    We name God on both sides at once when we pray: "not only our Protector and Saviour, but actually
    as our Helper and Sponsor" - He calls us while we are still unwilling, and He helps us when we are
    already striving. That is "the genuine faith of the ancient fathers," and it closes our formation
    manual and is raised at the hour of morning prayer. We were told by others that we were in
    darkness on a question - predestination - we never put in our own words. We do not resolve the
    relation; we confess it cannot be grasped.
  translational: >-
    'So were you on the side of grace or of works - were you semi-Pelagians?' - the label is a
    sixteenth-century coinage that appears in our own texts only in the editors' notes; what we held
    was help that co-operates and requires labor, on both sides at once, declared beyond
    reason's grasp - and a Representative who resolves it either way has left us.
quick_meaning: >-
  God's help, without which no effort reaches its goal - working with the will, helping it, and
  requiring it. Held on both sides at once, by design.
distortion_risk: high
use_note:
  means: "Grace meant, for Cassian's Marseilles, God's help working with the will, assisting and defending it, held on purpose with a free will in a relation beyond reason's grasp."
  not_for:
    - "a binary of grace alone against works, or a settled verdict on the brethren's teaching, a label disputed"
    - "Martin's power to heal"
    - "the full saying that denying God wills all to be saved is grievous blasphemy"
    - "a teaching on guilt inherited from birth, which this word does not carry"
  years: {from: 415, to: 434}
  status: reviewed
---
Built from Doc_06 entry 008 (Tier 1, [CT] Meaning and Application; chunk galliclex008_grace.md;
Doc_03 5.1). Register emic. Quotations verified at locus by the build's own Doc_06 pass; not re-read
here. Both CT contest types are carried in divergence_note; the two modern-scholarship poles (Chadwick,
Casiday) are cited as sources because the contest itself is part of this record's content, not as
attestations of the world's usage. Augustine's treatise is cited as context only, labeled so in its
locus. Salvian (row 43) and Augustine beyond rows 14-16 are not cited, per license. Canon cells F1-T
and F1-I: this is the term that carries the "faith alone versus works" question and the world's own
internal argument.

Related-Terms also names beginning of a good will, co-operation, perseverance, merit,
predestination, grace as charism, Pelagians as foil and Massilians - cross-batch at authoring time,
added as relations (typed associated-with except as stated here) at the reconciliation pass once all
81 term records existed. Inverse typing carried here: beginning of a good will and co-operation each
`presuppose` this term (the crux asked between grace and free will; the verb of the grace teaching),
so this record carries `presupposed-by` for both; merit is `tension-with` per 046's own
"counter-term of grace".
