---
id: desert.quote.three-years-a-servant
world_id: desert-monasticism
record_type: quote
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: >-
    Corroborated across branches: Sozomen's Latin as Valesius gives it, printed in the same
    vendored file, has the same three-year term ("Quod siquis cum ipsis vellet degere, is triennii
    spatio difficiliora exerceret opera"), and Palladius has it too. The three branches agree on
    the length and differ on what the probationer does - harder work in the Greek line, service in
    the Ethiopic.
sources:
- source_id: desert.source.pachomian-corpus
  locus: "Ethiopic recension, Part I (the angel's ordinance), p. 682, in Schodde's English (cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 174)"
  license: public-domain
text: >-
  But he that comes to dwell with them, let them not receive him into the association before he
  has completed three years, but they shall employ him only as a servant; and after his completion
  of three years, let him enter.
modern_rendering: >-
  If a man comes to live with them, they must not accept him into the community until he
  has completed three years. During that time, they shall employ him only as a servant.
  After he completes three years, let him enter.
speaker_or_author: the angel of the Lord, as the rule handed down gives it
license: verbatim
modern_lens_note: >-
  "Association" translates the Ethiopic word for the house or community, not a voluntary society -
  it is the same body elsewhere called the koinonia. A modern reader may hear a probationary
  period at a job. What is being tested is not competence but whether a man will still be there in
  three years without the standing that would make it worth his while, and the answer given to him
  in the meantime is that he serves.
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks how someone joined and how long it took to belong"
  - "participant asks whether newcomers were tested, and what they did while waiting"
relations:
- type: illustrates
  target: desert.gravity.koinonia
- type: associated-with
  target: desert.term.apotage
use_note:
  means: "The rule handed down under Pachomius's name bars a newcomer from the community for three years, during which he is employed only as a servant."
  not_for:
    - "a job probation testing skill"
    - "agreement across branches on the probationer's work, when the Greek line has harder labor instead of service"
    - "Pachomius's own original wording, when it is the rule as handed down"
  years: {from: 320, to: 346}
  status: reviewed
---
Verified verbatim against the vendored file, Part I, p. 682.

Registered because desert.gravity.koinonia's own manifestations list has
carried "a three-year probation" since the prior build on the strength of
Palladius and Sozomen alone - a summary of the rule rather than the rule.
The provision can now be quoted from a text of the legislation itself,
with the recension named.
