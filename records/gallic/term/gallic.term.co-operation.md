---
id: gallic.term.co-operation
world_id: gallic-monastic-ascetic-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-I
- F1-T
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Single-voice (Cassian), Marseilles only - Chaeremon's and Paphnutius's reported conferences,
    received from Egypt and then made our own argument. Faustus's De gratia, which Gennadius
    summarizes as grace that "invites, precedes and helps," is unread beyond grep, so the in-window
    Lerins form of this verb cannot be stated in its own words. No Latin lemma was supplied against
    the text in what was read; Gibson's prolegomena repeat "co-operates" at editorial strength only.
    "Synergism" is a later analytic label, not our word.
sources:
- source_id: gallic.source.cassian-conferences-part-ii
  locus: 'Conferences XIII.13 ("the grace of God always co-operates with our will for its advantage"; "one who is asleep"; "working and making an effort"); XIII.17 ("Protector and Saviour ... Helper and Sponsor")'
  license: public-domain
- source_id: gallic.source.cassian-conferences-part-i
  locus: 'Conferences III.12 ("by means of the co-operation of the Lord"); III.22 ("the assistance and grace of God are necessary to it every day and hour")'
  license: public-domain
- source_id: gallic.source.cassian-institutes
  locus: 'Institutes XII.9, 14, 17 ("Not I, but the grace of God with me"; "bestowed only upon those who labour and exert themselves"; the psalter catena)'
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - how grace and effort "work together"
  - whether the monks were "synergists"
  - what God does while the monk labors, or how they prayed about it
  - participant uses "cooperate," "synergy," "synergism," "work together," "help," "God helps those who help themselves"
  - Conf. XIII.13; "Not I, but the grace of God with me"; the titles Protector, Savior, Helper, Sponsor
  prefer_instead:
  - the broader doctrine is the question (retrieve grace (of God))
  - the participant means the modern label "synergism" as a confessional position to affirm or refute
  - any attempt to source this term from Salvian
  - "the participant asks for the broader doctrine of grace (retrieve gallic.term.grace)"
  - "the participant asks for the first beginning of a good will (retrieve gallic.term.beginning-of-a-good-will)"
relations:
- type: associated-with
  target: gallic.term.beginning-of-a-good-will
- type: associated-with
  target: gallic.term.perseverance
- type: associated-with
  target: gallic.term.merit
- type: associated-with
  target: gallic.term.pelagians-as-foil
- type: associated-with
  target: gallic.term.humility
- type: associated-with
  target: gallic.term.combat-athlete
- type: associated-with
  target: gallic.term.unceasing-prayer
- type: associated-with
  target: gallic.term.purity-of-heart
- type: presupposes
  target: gallic.term.grace
- type: presupposes
  target: gallic.term.free-will
plain_meaning: >-
  Our own verb for how grace meets effort. God's grace works with our will. It assists, protects,
  and defends it. Yet it asks real effort of us, so as not to give gifts to one asleep.
world_word: co-operation
false_friend:
- '"synergism" as a confessional position - God does part, man does part - to be affirmed or condemned'
- '"God helps those who help themselves"'
- co-operation as a contract between equals
senses:
  informational: >-
    The verb is Paul's, and Chaeremon reads it as a monk reads a rule: "the grace of God always
    co-operates with our will for its advantage, and in all things assists, protects, and defends
    it, in such a way as sometimes even to require and look for some efforts of good will from it
    that it may not appear to confer its gifts on one who is asleep." The way it is felt from inside
    is a pair of names used in prayer: God is "Protector and Saviour" when He first calls us while
    we are still unwilling, and "Helper and Sponsor" when we are already striving and He brings
    help. Our formation manual gives the monk the sentence to say of every gain - "Not I, but the
    grace of God with me" - and insists that grace is bestowed "only upon those who labour and
    exert themselves."
  evidential: >-
    Directly attested in Cassian (Conf. XIII.13, XIII.17; III.12, III.22; Inst. XII.9, 14, 17) as
    Chaeremon's and Paphnutius's reported teaching. Single-voice: no other founding voice uses the
    verb in this sense, and the Lerins side (Faustus) is unread. No Augustine passage is needed
    here.
  personal: >-
    This is not a theory of shares - so much God's, so much mine. It is what a laboring monk finds:
    that grace works with his labor and helps it, and he names God twice for the two moments.
  translational: >-
    A modern hearer may reach for "synergism" or "God helps those who help themselves." Neither is
    what we mean. Our word names an experience prayed before it was argued - grace that works with
    the will, helps it, and asks effort of it - and we confess "Not I" of every virtue we gain.
quick_meaning: >-
  Our verb for grace and effort together. God's grace works with our will and helps it. It still
  asks real work of us. We name God Protector and Helper for the two moments.
distortion_risk: high
use_note:
  means: "Co-operation meant grace working with the will, assisting, protecting and defending it, while still asking real effort of the monk."
  not_for:
    - "synergism as a confessional position to affirm or condemn"
    - "a saying that God helps those who help themselves"
    - "the broader doctrine of grace"
    - "the first beginning of a good will"
  years: {from: 415, to: 426}
  status: reviewed
---
Built from Doc_06 entry 045 (`galliclex045_co-operation.md`, Tier 2, tags SC TC DR; Doc_03 5.6).
CT tag not applied per Doc_06 section 3 (the "synergism" gap is a distortion risk) - carried here as
false_friend and distortion_risk: high. Doc_03 5.6's flag that Doc_01 section 7 used "synergy"
analytically is honored: the record's own vocabulary is "co-operate," never "synergy."

Related-Terms also names grace (of God), free will, humility, combat / athlete, unceasing prayer /
the canonical system, and purity of heart - cross-batch at authoring time, added as relations (typed
associated-with except as stated here) at the reconciliation pass once all 81 term records existed.
Relation typing: `presupposes` gallic.term.grace and gallic.term.free-will - the chunk's Ecological
Function makes this term "the operative verb of the grace teaching": grace "always co-operates with
our will", so there is no co-operation without both.
