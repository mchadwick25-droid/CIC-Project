---
id: don.contested.bishop-count-411-conference
world_id: donatism
record_type: contested_claim
schema_version: 2
status: draft
register: etic
canon_cells:
- F2-E
confidence:
  citation_specificity: A
  verification_state: verified-via-authority
  evidentiary_weight: contested
  formation_confidence: Contested
  divergence_note: null
sources:
- source_id: don.source.migne-pl11-collatio-carthaginiensis
  locus: 'the editors'' tally for the 411 Conference: 286 Catholic bishops and 279 Donatist bishops'
  license: public-domain
- source_id: don.source.gesta-collationis-carthaginiensis
  locus: the acts' own numbered interventions (e.g. acts 20, 24, 26, 50, 99, 108, 121, 253, 266, 268,
    Emeritus's own recorded interventions), the transcript this tally summarizes
  license: public-domain
relations:
- type: associated-with
  target: don.gravity.parallel-institutional-hierarchy
claim: 'The 411 Conference of Carthage''s own bishop count is a simple, settled fact, available without
  complication directly from the *Gesta*''s own text: 279 Donatist bishops present against 286 Catholic.'
held_against:
- This figure was not settled through most of this world's own construction history. An unverified '284
  Donatist' figure propagated silently since this world's earliest construction document (Step0_Movement_Scope_Confirmation.md,
  written before the Gesta Collationis Carthaginiensis itself was vendored) through Doc_01, Doc_02, Doc_04,
  Doc_05, Doc_07, Doc_08, Doc_09, Lexicon-Chunks/donlex015, and multiple Representative-phase documents,
  never checked directly against the primary source before this correction.
- The figure of 279 is a count of names, not of men in the room. Augustine gives the officials' own count from the conference. It had 279 names on the Donatist side, including absent bishops for whom others had signed and one who had died, against 286 Catholics present, of whom twenty had not signed. So 279 bishops were not all present, and 'seated' is wrong of either side, since the Donatists refused to sit.
- The Donatists disputed the comparison. They said many more of their bishops had not come and that some of their sees were vacant. The Catholics answered that 120 of theirs were absent and sixty sees vacant (Breviculus I.14).
concedes: 'The two totals, 279 and 286, are secure. Two witnesses give them: the editors'' summary of the acts and Augustine''s Breviculus, written by a man who was there. The figure of 266 Catholic subscriptions in the acts is not a rival count, because the twenty who had not yet signed make up the difference. What stays open is how many Donatist bishops were in Carthage, and how many each side had in all.'
divergence_partners:
- don.source.migne-pl11-collatio-carthaginiensis
- don.source.gesta-collationis-carthaginiensis
use_note:
  means: "The reading with the firmest backing gives 279 Donatist names and 286 Catholic bishops at the 411 Conference, and Augustine explains that the 279 includes absent bishops and one who had died."
  not_for:
    - "a claim that the earlier 284 Donatist figure is correct"
    - "a claim that 279 Donatist bishops were in the room"
  years: {from: 411, to: 411}
  status: provisional
---
Re-derived from Doc_02_Source_Ecology.md SS1's own 'Bishop-count correction at the 411 Conference' paragraph and don_Decision_Log.md's own 'World-build bishop-count correction (284 -> 279)' entry (grepped by header, not read in full at 745 lines -- the relevant paragraphs were read in full). relations[] carries the one gravity edge (G4, don.gravity.parallel-institutional-hierarchy) named in this script's own docstring under RECIPROCITY -- G4's own manifestations[] field already states this corrected figure directly. This record does not touch Cyprian, Augustine, or the rebaptism question, and does not bear on Article 29 Limb 2 in any way -- see this script's own docstring, THE TWO RESERVED QUESTIONS, item 2.

Augustine, Breviculus I.14, cic/texts/augustine_scripta-contra-donatistas-opera-omnia-t9-lat_migne-pl43.txt, lines 40870-40925: "nomina Donatistarum episcoporum esse ducenta septuaginta novem, annumeratis etiam illis pro quibus absentibus alii subscripserant, computato et illo defuncto. Catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex. Viginti enim non subscripserant" (OCR corrected).
