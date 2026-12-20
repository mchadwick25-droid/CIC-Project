# lpc.witness.peace-for-the-dying-penitent

Record: records/lpc/doctrinal_witness/lpc.witness.peace-for-the-dying-penitent.md. Report lead: Build/Ministry/Operations/Audits/records_stretch_reach_check_2026-12-19/.

## 1. Changes
- `use_note.means`. OLD: "...and a council ruled the sick should have peace." NEW: "...and a council gave peace to the sick in penance." Class: stretch (generalization from penitents to all the sick). Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 34210-34211, Ep. LII.2: "it was decided in the council that penitents in peril of sickness should be assisted, and have peace granted to them". Latin, cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt, lines 8585-8586, "paenitentiam agentibus in infirmitatis periculo". The fuller wording ("penitents in peril of sickness") would not pass the readability gate in a one-sentence field; "the sick in penance" keeps the limit to penitents.
- `tensions[0]`. OLD: "His letters do not tell us how the two fit together." NEW: "These two letters do not tell us how the two fit together." Class: uncheckable limit over all the letters, narrowed to the two cited (Ep. XII.1, lines 30055-30073; Ep. LII.2, lines 34200-34215), where it is true. The next sentence ("They do not tell us how many used either...") now refers to these two letters.
- `use_note.status`: reviewed to provisional.

## 2. Checked and left as it is
- `positions` and `text` on Ep. XII.1: lines 30062-30073, "before any presbyter who might be present, or if a presbyter should not be found and death begins to be imminent, before even a deacon".
- `positions[1]` on the council clause, which already says "penitents in peril of sickness"; left.
- `claim_guards` already scoped to "the passages we give"; left.

## 3. Held claims
None.

## 4. Confidence
None.

## 5. Removed body (verbatim)
```
Grounded directly in Cyprian, Epistle XII section 1 and Epistle LII section 2 -- verified against the vendored files at the lines above. Each quoted clause is the ANF English word for word, at lpc.quote.before-even-a-deacon and lpc.quote.penitents-in-peril-of-sickness-should-be-assisted. This record is for questions about what was done for a penitent in danger of death. It gives the provision the record holds; it makes no claim about how often it was used.
```

## 6. Not settled
None.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F6 (non-blocking), applied in other words. Class: limit narrower than the texts (a `not_for` holding back a passage that exists).
  - Added to `positions` (new third item) and to the end of `text`: "In another letter, sent by Cyprian and many other bishops, they wrote of what they had decided before. The lapsed were to do a long and full penance. But if sickness pressed, they were to receive peace at the point of death."
  - Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, Epistle LIII (Oxford Ep. LVII), superscription lines 34251-34258 ("Cyprian, Liberalis, Caldonius, ... Rogatus and Monulus, to Cornelius their brother"); section 1, lines 34274-34279: "We had indeed decided some time ago, dearest brother, having mutually taken counsel one with another, that they who ... had lapsed ... should undergo a long and full repentance; and if the risk of sickness should be urgent, should receive peace on the very point of death"; section 2, lines 34305-34308: "help only being afforded to the sick in their departure". Latin: cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt, lines 8632-8636 ("agerent diu paenitentiam plenam et si periculum infirmitatis urgueret, pacem sub ictu mortis acciperent") and 8681.
  - I did not use the reviewer's "A synodal letter gives the rule more fully", for two reasons: "synod" comes only from the editor's Argument heading (lines 34241-34243), and no passage says Ep. LIII's earlier decision is the same council as Ep. LII's clause. So the new sentences do not tie the two together. "He gives that decision in one clause" (positions[1]) stays, as it is true of Ep. LII.
  - New source entry: Epistle LIII, sections 1-2, lines 34274-34279 and 34305-34308, Latin 8632-8636 and 8681.
  - `use_note.not_for` OLD "a claim that the council is dated, placed or described beyond one clause" NEW "a claim that the council is dated, placed or named". (Ep. LIII gives no date or place either.)
  - `tensions[0]` OLD "These two letters do not tell us how the two fit together." NEW "These letters do not tell us how the two fit together." (Ep. LIII names no certificate; checked lines 34236-34320.)
  - Readability of the new sentences: FK 5.9, FRE 77.8; regate passes.
