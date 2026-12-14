---
id: lpc.term.bishop-of-bishops
world_id: latin-pastoral-congregational-christianity
record_type: term
schema_version: 2
status: ready
register: emic
canon_cells:
- F1-I
relations:
- type: associated-with
  target: lpc.term.communion
- type: associated-with
  target: lpc.term.heresy
- type: associated-with
  target: lpc.term.plenary-council
- type: associated-with
  target: lpc.term.the-flock
- type: associated-with
  target: lpc.term.the-one-episcopate
- type: associated-with
  target: lpc.witness.scripture-above-councils
use_note:
  means: >-
    The term names the rule, stated at the council of 256, that no bishop stands over another and each
    answers to Christ.
  not_for:
  - a claim that it is a manifesto against the bishop of Rome or a theory of divided powers
  - a claim that Cyprian's words name Stephen as their target
  - a claim that ordinary believers or most clergy were formed by this question
  years:
    from: 256
    to: 256
  status: reviewed
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: The vendored ANF text prints an editor's remark inside this passage -- reading it as
    a rebuke of Stephen of Rome specifically. That is the 19th-century American editor's own reading of
    Cyprian's motive, not Cyprian's own words, and no claim in this entry rests on the formula being aimed
    at Stephen. Doc_04 finds no evidence that ordinary believers, catechumens, or most clergy in either
    phase were formed by this question; the 256 preface records presbyters, deacons and a considerable
    part of the congregation present to hear it -- the formula's own existence is Documented; its
    reach into ordinary formation is not evidenced, which is why this term sits at Tier 2 despite that
    Documented status.
sources:
- source_id: lpc.source.cyprian-seventh-council-of-carthage
  locus: the 256 Council preface -- 'For neither does any of us set himself up as a bishop of bishops,
    nor by tyrannical terror does any compel his colleague to the necessity of obedience; since every
    bishop... has his own proper right of judgment'; verified directly against cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml,
    lines 56871-56884; Latin at cic/texts/cyprian_sententiae-episcoporum-lat_hartel1868-csel3-tei.txt, lines 140-147
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - participant asks whether one bishop could overrule another
  - participant asks about church government, councils, or the origins of papal authority
  - participant asks how disputes between bishops were settled
  prefer_instead:
  - the participant is asking about a bishop's own authority over his own congregation rather than about
    bishops' authority over each other -- ask about the flock instead
plain_meaning: 'For us, this is a simple rule, said at the start of a council: no bishop stands over another.
  Each bishop judges for himself. Only Christ judges him.'
world_word: bishop of bishops
distortion_risk: medium
false_friend:
- an early anti-papal manifesto
- a modern constitutional principle about the separation of powers among equal branches of government
senses:
  informational: 'Said out loud by the man presiding, before the voting begins, at the council that will
    rule on the sharpest question in the room: no one of us sets himself up as a bishop of bishops, and
    none compels a colleague by tyrannical terror, since every bishop holds his own proper right of judgment.
    It is a statement about what a council is -- not a tribunal handing down a verdict that binds the
    unwilling, but a gathering of men each of whom says what he holds and answers for it to Christ, not
    to the man in the chair. Together with plenary Council, this forms our own conciliar-authority pair,
    and the two are incompatible. It underwrites communion''s own capacity to survive disagreement: if
    no one can compel a colleague, disagreement need not mean separation.'
  evidential: The 256 Council preface is directly quoted and re-verified at source, and re-quoted across
    nine independent review rounds. The vendored text prints an editor's remark inside this passage reading
    it as a rebuke of Stephen of Rome; that is the 19th-century editor's own reading of motive, not Cyprian's
    words, and nothing here rests on it. Doc_04 finds no evidence this question formed ordinary believers,
    catechumens, or most clergy in either phase. Some heard it, since the preface records presbyters, deacons
    and a considerable part of the congregation present. The formula is real and Documented; its reach
    into ordinary formation is not evidenced.
  translational: A modern listener is likely to hear an early anti-papal manifesto, or a democratic constitutional
    principle about separated powers. We mean neither -- a working statement of how a council among equals
    proceeds, made by the man chairing it, inside a shared conviction that the episcopate is one undivided
    office rather than a hierarchy of ranks.
  heard_today: A modern listener is likely to hear an early anti-papal manifesto, or a democratic constitutional
    principle about separated powers.
  meant_here: We mean a working statement of how a council among equals proceeds, made by the man chairing
    it, inside a shared conviction that the episcopate is one undivided office rather than a hierarchy
    of ranks.
quick_meaning: For us, no bishop stands over the others. Each one judges for himself, and answers to Christ.
---
Re-derived from Doc_06 SS2.2 (lpclex012, down-tiered to Tier 2 -- no evidence that ordinary believers were formed by this question) and Lexicon-Chunks/lpclex012_bishop-of-bishops.md. AUTHORED call, not chunk-stated: evidentiary_weight set to load-bearing despite Tier 2. The chunk itself never uses the term; this script infers it because the formula is the principal textual ground of the Cyprianic pole of a real, Documented Supporting gravity (the conciliar-authority axis), which Doc_04 SS7 item 2 forbids suppressing -- Tier and evidentiary_weight are independent axes, the same rule don's own script states. Relations: five terms per this term's own Related-Terms line.
