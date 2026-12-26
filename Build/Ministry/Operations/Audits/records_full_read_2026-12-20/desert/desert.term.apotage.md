# desert.term.apotage

Sentences read: 14 | supported+fair: 10 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 2 | held: 1

## Changes
- `senses.informational`. OLD: "The Pachomian communities made it a formal condition of membership; the solitary and semi-solitary strands practiced it as an assumed threshold without comparable paperwork." NEW: "In the common houses it was tested at the gate. Cassian tells that the monks of Tabenna and Egypt made sure no coin from a newcomer's former goods still clung to him. Among the solitaries, as with Antony, it was simply the first step of the life." Classes: the Pachomian condition rested only on unvendored scholarship (Rousseau) though a vendored passage carries it; "without comparable paperwork" an unsupported specific. Passages: Cassian, Institutes IV.1 (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 18518-18531): "adding some things from the rule of the Egyptians, some from that of the monks of Tabenna"; IV.3 (lines 18573-18591): "then they enquire with the utmost care whether he is contaminated by a single coin from his former possessions clinging to him"; Antony, Vita SS2-3 (npnf204, lines 31248-31267).
- `senses.evidential`, last sentence. OLD: "For the Pachomian rule-form, this specific condition rests on modern scholarship on the Latin Rule tradition - itself two stages removed from the Coptic, through a Greek intermediary before Jerome's Latin - not on Palladius's or Sozomen's own reports, which give the community's tablet-rule and its three-year probation but not this condition by name." NEW: "For the common houses, Cassian tells how a newcomer lay at the gate for ten days or more, and was then searched for any coin kept from his former goods. The rules told under Pachomius's name let no brother keep even a needle without his teacher knowing." Classes: archivist and modern-scholarship talk barred in this field; and in effect a FALSE LIMIT, since a vendored text (Cassian, Institutes IV.3) does report the entry check. Passages: Institutes IV.3 (lines 18573-18577): "is never received before he gives, by lying outside the doors for ten days or even longer, an evidence of his perseverance"; IV.4 (lines 18616-18618): "they do not agree to take from him money"; the Ethiopic Pachomian rules (cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 222): "And if there is any one who accumulates a possession, even to a needle, without his teacher knowing it".
- `sources`: added desert.source.cassian-institutes (IV.1, IV.3-4) and desert.source.cassian-conferences (III.6-7), both kind vendored; pachomian-corpus locus extended with the Ethiopic rule, line 222.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `plain_meaning`: supported (Vita SS2-3; Budge Questions and Answers no. 659, line 2854: "leave thy possessions, and family, and country, and depart into exile").
- `senses.evidential` first three sentences: supported by Vita SS2-3 as read (lines 31248-31258, 31263-31267).
- `senses.personal`: supported (Vita SS3).
- `senses.translational` and `use_note.means` ("the tradition counted the ongoing practice as the real renunciation"): fair on Cassian, Conference III.6-7 (npnf211, lines 28443-28451, 28496-28499): three renunciations "which every one of us ought with the utmost zeal to make complete", and "it will not be of much advantage to us that we have made our first renunciation with the utmost devotion and faith, if we do not complete the second with the same zeal and ardour." The Conference is now in `sources`.
- `quick_meaning`; `use_note.not_for` both lines.

## Held claims
- "without comparable paperwork" (no passage).

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from Doc_06 SS1.2 (Tier 1 there on the central-conceptual-
clusters criterion, not a gravity anchor - Doc_06's Tier-composition
note; retrieval tier 2 here reflects supporting rather than core
retrieval weight, recorded as a deliberate divergence from the old
lexicon tier). Strand-B codification vs A/C assumed-threshold contrast
carried.

The evidential sense gives the fuller sequence from Vita SS2-3
(verified against npnf204 lines 31248-31267): the land was given to
the villagers, not sold - only the movable goods were sold, with the
proceeds given to the poor - and Antony's reserve kept back for his
sister was itself given away on hearing "be not anxious for the
morrow," with no time interval stated between the two moments (the
Life's own text says only "again"). The fuller sequence is better
evidence for this record's own thesis: renunciation re-enacted, not
completed at the door.

The property-renunciation-as-entry-condition claim is carried by the
Latin Rule tradition (per desert.source.pachomian-corpus's own standing
rule that a Rule-content claim must name its actual channel), not by
Palladius ch. XXXII or Sozomen III.14, which give the Tabennesiot
angel-tablet rule and a three-year probation but not this condition.
desert.source.rousseau-pachomius is registered as the named modern
authority for that claim. The Rule's own transmission chain is Coptic
to Greek to Jerome's Latin - two stages, not three - so "two stages
removed from the Coptic" attaches to Jerome's Latin translation itself,
with the further stage of modern scholarly rendering carried in the
locus rather than the evidential sense.
```

## Not settled
- Source record kind: rousseau-pachomius (`kind: unvendored`) stays under the waiver; no spoken sentence now rests on it.
- `senses.translational` still says "The modern picture is one big gesture"; the gates passed it, so left.
- Dates: `use_note.years` 270-430; left.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/desert_full_read_review_round1_part3_2026-12-20.md. No dates to restore in this record. Other review parts were searched for this id.

- F4 ("modern" in `senses.translational`): left as it is per the assignment brief (the field speaks to today's hearer by design); listed for the project lead. Words: "The modern picture is one big gesture.".
- F7(a), `senses.evidential`. OLD: "the Life records him giving away" NEW: "the Life tells of him giving away". Applied as worded.
- F7(b), `senses.evidential`. OLD: "and was then searched for any coin kept from his former goods." NEW: "Then they asked with great care whether he still kept any coin from his former goods." Applied in other words (made a sentence of its own, for readability; field FK 9.2, FRE 68.5). Passage: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Institutes IV.3, lines 18584-18586: "then they enquire with the utmost care whether he is contaminated by a single coin from his former possessions clinging to him."
- Same fault in `senses.informational`. OLD: "Cassian tells that the monks of Tabenna and Egypt made sure no coin from a newcomer's former goods still clung to him." NEW: "Cassian tells that the monks of Tabenna and Egypt asked with great care whether any coin from a newcomer's former goods still clung to him." Same passage. The cassian-institutes locus OLD "then a search for any coin kept from former goods" NEW "then careful enquiry whether any coin from former goods still clings".
- World shape (Ethiopic Rules Part III may not be given to Pachomius), `senses.evidential`. OLD: "The rules told under Pachomius's name let no brother keep even a needle without his teacher knowing." NEW: "A later teaching kept with the Ethiopic rules lets no brother keep even a needle without his teacher knowing." Passage: cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 222 ("if there is any one who accumulates a possession, even to a needle, without his teacher knowing it") stands under "PART III." (line 208); the file header, lines 46-50: "PART III MAY NOT BE ATTRIBUTED TO PACHOMIUS and must be cited as the late Ethiopic homily it is." The reviewer's F7 note did not catch this. The pachomian-corpus locus now names Part III as the late homily and gives line 208.
- Sources (license check): the `desert.source.pachomian-corpus` entry had no `license` line. Added `license: public-domain` (Schodde 1885, the vendored file).
- Unvendored-kind entries (rousseau-pachomius) carry no `license` line; left as they are under the waiver (for the project lead).
