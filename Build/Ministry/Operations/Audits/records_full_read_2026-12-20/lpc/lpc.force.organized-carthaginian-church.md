# lpc.force.organized-carthaginian-church

Sentences read: 15 | supported+fair: 13 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Register etic. Fields read: `name` (not changed by rule), `description`, `manifestations`.

## Changes
1. `description`, paragraph 3. OLD: "It also made a ruled process of penance possible. A loose community could not have run one." NEW: "It could also settle penance by a ruled process. Cyprian, the confessors, the clergy and the bishops had agreed that nothing new would be done about the lapsed until all met and decided together." Class: STRETCH (an added counterfactual causal claim that no passage sets out). Decided by Epistle XXXIX (ANF numbering), sec. 3, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 32420-32431: "although it was once arranged as well by us as by the confessors and the city clergy, and moreover by all the bishops appointed either in our province or beyond the sea, that no novelty should be introduced in respect of the case of the lapsed unless we all assembled into one place, and our counsels being compared, should decide upon a moderate sentence".
2. `manifestations[0]`. OLD: "councils of dozens of bishops, including the council of 256". NEW: "councils of dozens of bishops, such as the one at Carthage that ruled on the baptism of heretics". Class: UNSUPPORTED SPECIFIC. No vendored passage with a source record in this world gives 256 for this council; the only date in the vendored ANF text is the editor's heading, which says "a.d. 258" (lines 56830-56836), and an editor's heading is never voiced. The council and its subject are in the text itself, lines 56853-56862: "When, in the kalends of September, a great many bishops from the provinces of Africa, Numidia, and Mauritania, had met together at Carthage ... about baptizing heretics".
3. `sources[].locus` for both sources replaced (they pointed to the record body, now removed) with exact loci: Seventh Council lines 56853-56880; Epistle XXXIX lines 32354-32431.

## Checked and left as it is
- "big enough to hold real factions" and the Felicissimus manifestation: Epistle XXXIX secs. 1-3, lines 32354-32410 ("the faction of Felicissimus ... the five presbyters, linked with Felicissimus").
- "councils of dozens of bishops": the Seventh Council lists the judgments of bishop after bishop (more than eighty speakers counted in lines 56885-57600).
- "bishops who disagreed could still keep communion": Seventh Council, lines 56870-56873, "judging no man, nor rejecting any one from the right of communion, if he should think differently from us". Fair synthesis.
- "carry an election against a faction that opposed it": Epistle XXXIX sec. 1, lines 32371-32373, "retaining that ancient venom against my episcopate, that is, against your suffrage and God's judgment"; also Pontius, Life ch. 5, lines 27841-27843 ("Some resisted him").
- "the councils that met and left written acts are what Augustine later read and argued with": On Baptism, Book II, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 11297-11304 and following.
- "both formulas of conciliar authority": build analysis pointing to the gravity record; fair (On Baptism II.3, lines 11301-11304, on councils yielding to plenary councils).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Taken from Doc_08 §3 Force 1B-1 (Cell 1B, Initiating/Internal). relations[] carries the gravity<->force edges (G2, G3, G5) and the force<->force edges (1B-2, 2B-4) named above.
```

## Not settled
None.

## Round 1 review fixes

Review: lpc_full_read_review_round1_part2_2026-12-20.md.

### Date restored
- `manifestations[0]`: OLD (pass) "councils of dozens of bishops, such as the one at Carthage that ruled on the baptism of heretics"; OLD (base ff184f9a) "councils of dozens of bishops, including the council of 256"; NEW "councils of dozens of bishops, such as the council of 256 at Carthage that ruled on the baptism of heretics". The year goes back and the pass's sound wording stays (Seventh Council, anf05 lines 56853-56862).
- Contradiction check: the ANF editor's heading gives "a.d. 258" (anf05 lines 56836-56840). That is an editor's heading, not a primary text, so it does not contradict 256. The 256 vs 258 question is left for the lead.
