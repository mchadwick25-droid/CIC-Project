# lpc.force.augustine-engagement-cyprian-conciliar-acts

Sentences read: 21 | supported+fair: 12 | stretch: 5 | unsupported: 3 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 9 | held: 2

## Changes
- description, "From those years we have read no pastoral voice of our own." Removed. FALSE LIMIT. Optatus, a Catholic African bishop, writes against the Donatist bishop Parmenian in the gap between Cyprian and Augustine: "sixty years and more have passed since the storm of persecution spread abroad throughout the whole of Africa" (cic/texts/optatus_against-the-donatists.txt, Book I, line 177; address to "my brother Parmenian", lines 65-71). lpc.source.optatus-against-the-donatists is a vendored source record of this world.
- description, "No other force carries as much of our formation across the 133 years between the two bishops." Removed. STRETCH (ranking) and UNSUPPORTED SPECIFIC (133 years: no vendored passage gives a year count; it is a modern calculation from dates the texts do not state).
- description, "This is also the one force in which we ourselves read and answer Cyprian's council acts." to "In this force we ourselves read and answer Cyprian's council acts." STRETCH (uniqueness claim about the record set).
- description, "The crossing happens through texts, not through a line of living successors." to "The crossing happens through texts. Augustine reads Cyprian's letters and the judgments of his council, one bishop at a time." STRETCH (added contrast). On Baptism VI-VII examine the council's judgments one by one (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, Book VI heading line 13307: "In which is considered the Council of Carthage, held under the authority and presidency of Cyprian"; Book VII heading line 14303: "In which the remaining judgments of the Council of Carthage are examined"; e.g. "Caecilius of Bilta", line 13449).
- description, "This engagement produces the second of our two accounts of what councils can decide: Augustine's view that a council which follows can correct an earlier one." to "This engagement gives Augustine's account of what councils can decide: a council which follows can correct an earlier one." STRETCH (staged scheme "second of two"). Passage: On Baptism II.3, "even of the plenary Councils, the earlier are often corrected by those which follow them" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11303).
- description, "It tests, across the long gap, whether communion..." to "It tests, across the long gap between the two bishops, whether communion..." Wording only, to keep the gap without the removed year count.
- description, "The outside push decided only the timing." Removed (held). STRETCH (added causal limit).
- description and manifestations, "Cyprian's council of 256" to "Cyprian's council at Carthage" (two fields). UNSUPPORTED SPECIFIC. The council's own text gives only "in the kalends of September ... had met together at Carthage" (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, Seventh Council of Carthage, lines 56851-56853); the year appears only in the ANF editor's proem, which says "a.d. 258" (line 56838), not 256.
- description, "Cyprian's councils met and left written acts" to "Cyprian's council met and left written acts". Narrowed to the one council whose acts Augustine reads (On Baptism VI-VII).
- sources: both loci were "see this record's own body text"; the body is removed, so each now gives exact lines, and a third entry (lpc.source.augustine-anti-pelagian-corpus) carries the kept sentence on Cyprian cited against the Pelagians.

## Checked and left as it is
- Donatists citing Cyprian for themselves: On Baptism I.1, "the authority of the blessed martyr Cyprian, which they endeavor to use as a prop" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10818-10824). Supported.
- Augustine also cites Cyprian on grace against the Pelagians: Against Two Letters of the Pelagians IV.21, Cyprian's On Works and Alms cited on the wounds Adam introduced, healed by the Lord (cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 17983-17999). Supported.
- Communion despite disagreement: the council's opening, "judging no one, nor depriving any one of the right of communion if he differ from us", quoted by Augustine (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11292; II.1-3). Supported.
- Manifestation 1 quotation matches cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 11303 (with the record's own bracketed capital).

## Held claims
- "The outside push decided only the timing." Would need a passage stating that the Donatist appeal set only the timing of Augustine's work.
- "not through a line of living successors". Would need a passage contrasting textual with personal succession.

## Confidence
None.

## Removed body (verbatim)
```
Taken from Doc_08 §3 Force 2B-4 (Cell 2B, Ongoing/Internal). relations[] carries the gravity<->force edges (G3, G5, G6) and the force<->force edges (1B-1, 2A-3, 3B-2) named above.
```

## Not settled
- The relation target lpc.force.transmission-asymmetric-span-133-year-silence (not assigned to me) frames the years between Cyprian and Augustine as a silence; Optatus, vendored with a source record in this world, writes in that span. The project lead may want that record read against Optatus.
- The record is register etic but speaks in "we"; left as it stands (FULL.md: do not rewrite register).


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/lpc_full_read_review_round1_part1_2026-12-20.md. Base for dates: ff184f9a.

- Finding 6 (non-blocking), notes corrected. My earlier note said the year "appears only in the ANF editor's proem, which says 'a.d. 258' (line 56838), not 256." That was incomplete. The NPNF editor's endnote at On Baptism II.2, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 11253, reads: "The Council of Carthage, A.D. 256, in which eighty-seven African bishops declared in favor of rebaptizing heretics." Two editors disagree (256 and 258); no primary vendored text gives the year. So "256" falls under the dates rule, not under "unsupported".
- Dates item 1 restored. description. OLD: "made by Cyprian's council at Carthage" NEW: "made by Cyprian's council of 256".
- Dates item 2 restored. manifestations. OLD: "the rebaptism ruling of Cyprian's council at Carthage" NEW: "the rebaptism ruling of Cyprian's council of 256".
- Dates item 3 restored, span only (the ranking stays out). OLD: "It tests, across the long gap between the two bishops, whether communion can hold" NEW: "It tests, across the 133 years between the two bishops, whether communion can hold".
- Rulings 2 and 3 (relation to the 133-year-silence record; etic register in "we"): left for the project lead.
