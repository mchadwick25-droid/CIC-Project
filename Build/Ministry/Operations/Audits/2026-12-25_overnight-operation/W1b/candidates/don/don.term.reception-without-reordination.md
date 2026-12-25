---
id: don.term.reception-without-reordination
world_id: donatism
record_type: term
schema_version: 2
status: draft
register: emic-unavailable
canon_cells:
- F6-I
- F4-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: 'Doc_04 SS3.6 calls T2 ''the most rigorously and repeatedly directly-quoted internal tension
    in this world''s entire vendored corpus'' (Registry rows 3, 4, 47), verified extensively against On Baptism
    and the Answer to Petilian. The divergence is not about whether the reception happened but about whose account
    of it survives: it reaches this record because Augustine made it his single central argument against the rebaptism
    logic. The reasons Donatists gave, by Cresconius and by Clarentius, survive only in Augustine''s replies, so the practice is Documented while its own reasoning is known at second hand. register is emic-unavailable, not emic: this is a describing label,
    and no Donatist word for the practice is preserved.'
sources:
- source_id: don.source.augustine-donatist-correspondence
  locus: 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203'
  license: public-domain
- source_id: don.source.augustine-on-baptism-against-the-donatists
  locus: the Maximianist reception turned into the central argument
  license: public-domain
- source_id: don.source.augustine-answer-to-petilian
  locus: Felicianus 'not held by the Donatists themselves to have lost either sacrament'
  license: public-domain
- source_id: don.source.augustine-contra-cresconium
  locus: the Cebarsussi and Bagai sentences quoted against the Donatist case
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - a participant asks whether the purity doctrine was ever applied inconsistently
  - a participant asks about the Maximianist schism and how it ended
  - the conversation reaches the strongest objection the opposing side actually made
  prefer_instead:
  - the question is about rebaptism as a practice generally, without reaching the internal exception
relations:
- type: tension-with
  target: don.term.rebaptism
- type: tension-with
  target: don.term.purity-ministerial
- type: associated-with
  target: don.term.traditor-traditio
- type: enabled-by
  target: don.term.concilium
plain_meaning: Our council at Bagai condemned the Maximianists. Two or three years later our party took some of their clergy back. No one baptized them again or ordained them again. We hold to a hard rule against our rival, and here we did not apply it to our own. We
  do not hide the fact.
world_word: reception without reordination (a describing label; no word of our own for it survives)
false_friend:
- proof that the rebaptism doctrine was never seriously held
- a formal doctrinal exception written into the rule, rather than one bounded historical decision
- modern ecumenical recognition of another church's orders
senses:
  informational: 'The deacon Maximian broke from Primian, the primate at Carthage; a council of his supporters
    at Cebarsussi (393) elected him a rival primate; the much larger mainstream council at Bagai (394) condemned
    that election and suppressed the group. When the Maximianist clergy were later restored to office and communion,
    neither their ordination nor their baptism was repeated. Augustine quotes this repeatedly and builds his central
    case on it: if a schismatic''s orders survive here, why not the Caecilianists''?'
  evidential: Documented, and unusually so -- this is the most directly and repeatedly quoted internal tension
    in the vendored corpus. But every quotation of it is Augustine's, deployed for his own argument. Two Donatist reasons are reported there. Cresconius said the council had granted a season for return, and Clarentius said Felicianus had been condemned absent and innocent. No account from the Donatist side survives outside those replies.
  personal: Here the community drew the line differently against its own than against its rival. It was
    a lived inconsistency. The record does not settle it as 'the doctrine wasn't really absolute' or as
    'the reception was a lapse'.
  translational: '''So they didn''t really believe their own rule?'' The record shows the rule enforced
    hard against the rival and set aside once for our own. The explanations Donatists gave reach us only in Augustine''s replies. Calling
    that plain hypocrisy goes beyond the evidence. So does calling it a principled exception.'
quick_meaning: After Bagai condemned them, we took some of our own dissidents back. No one was baptized or ordained again.
distortion_risk: low
use_note:
  means: "The Donatists took Maximianist clergy back after Bagai without rebaptizing or reordaining them, an open departure from the rule held against the rival."
  not_for:
    - "a claim that it proves the rebaptism doctrine was never seriously held"
    - "a claim that it was a formal doctrinal exception written into the rule rather than one bounded historical decision"
    - "a claim that it was ecumenical recognition of another church's orders"
    - "a claim about the tension it sets against the stated rule as a pattern"
  years: {from: 393, to: 398}
  status: provisional
---
Built from Doc_06 SS1 entry 003 (Tier 2, no promotion forwarded) with content from Doc_04 SS3.6 (T2) and Doc_05 SS2/SS4. No deployment chunk was built for this term this cycle (Doc_06 SS3, disclosed deferral). register is emic-unavailable: the term is a describing label, not an attested Donatist word.

Date of the reception: Augustine, De gestis cum Emerito 9, cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt, lines 46466-46483 ("post annos duos aut tres, per Optatum Gildonianum"). No source record in this world covers that text yet.
