# desert.contested.strand-porousness

Sentences read: 10 | supported+fair: 4 | stretch: 0 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 4 | changed: 2 | held: 1

## Changes
1. `held_against[0]` HELD (removed). Words taken out: "Kellia (the semi-anchoritic pattern) was reportedly founded on the paradigmatic solitary figure's own advice - a direct personal link between the two patterns' most prominent figures, suggesting a participant could move between what this claim calls distinct patterns without necessarily experiencing that move as a boundary crossing". Class: UNSUPPORTED SPECIFIC. The record's own body said no source is named for it. Searched all fifteen vendored files for "Kellia", "Cellia", "the Cells", "Amoun", "Ammoun", "Ammon" with Antony: Budge vol. II has Ammon visiting Antony (sayings 180, 449, lines 1732, 970) and brethren of the Cells (lines 104, 110, 172) but no founding of the Cells on Antony's advice; Socrates IV.23 (npnf202 line 13392) has Ammoun at Nitria; Vita SS60 has Amoun's death only; Palladius names Cellia without its founding.
2. `held_against[1]`. OLD "arranged by elder rather than by pattern" NEW "arranged by subject (in the Syriac collection, chapters on flight from men, on fasting, on obedience and the like, with Antony, Pachomius and brethren of the Cells side by side) rather than by pattern". Class: CONTRADICTED (the vendored collection is arranged by subject, not by elder; the source record itself says "fourteen thematic chapters"). Passages: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 52 (Chapter I: Of Flight From Men), line 180 (Chapter II: Of Fasting), line 540 (Chapter VII: Of Obedience); Pachomius, sayings 108-109, lines 274-276; the Cells, sayings 25, 28, 59, lines 104, 110, 172. Added a second desert.source.apophthegmata-patrum entry with these loci. `use_note.status` reviewed -> provisional.

## Old held_against (verbatim)
```
held_against:
- "Kellia (the semi-anchoritic pattern) was reportedly founded on the paradigmatic solitary figure's own advice - a direct personal link between the two patterns' most prominent figures, suggesting a participant could move between what this claim calls distinct patterns without necessarily experiencing that move as a boundary crossing"
- "The sayings tradition's own compiled structure draws material from elders associated with all three patterns into a single collected tradition, arranged by elder rather than by pattern - later compilers, at least, treated the material as belonging to one shared teaching corpus regardless of which pattern an elder belonged to"
- "A documented community exists that the three-pattern typology cannot cleanly place at all - the Nepheros archive's own editors describe it as organizationally 'intermediary,' between the cenobitic pattern's full common life and the solitary and semi-solitary patterns' looser gathering - which is itself evidence that lived organizational boundaries may have been less crisp than a clean three-way division assumes, distinct from the separate question of whether a Melitian community's practice differed from the Nicene-communion patterns otherwise centered here"
```

## Checked and left as it is
- `claim`: the stated position; not graded as the record's claim.
- `use_note.not_for` line 3 (Kellia not pinned to a named text) kept as a guard; it now guards a claim the record no longer makes.

## Held claims
- The Kellia founding-on-Antony's-advice sentence (above). Would need a vendored text (for example an English Greek alphabetical collection, Antony 34, or a Historia Monachorum edition) with a source record in this world.

## Confidence
None changed.

## Removed body (verbatim)
```
Two distinct questions are folded into one record because they are
facets of the same underlying strand-boundary question, as the
world's earlier analysis treats them, not because they have been
collapsed: (a) whether the three-strand finding itself
describes participants' lived experience or a later compilation
artifact, and (b) whether the Nepheros archive's organizationally
intermediary community is a fourth pattern the typology misses.
Neither question is resolved here. This record states both honestly as
unsettled.

The Melitian-identity question specifically (whether Nepheros's
Melitian, non-Nicene-communion status limits its usefulness as
evidence for the mainstream strands at all) is a related but distinct
axis from the organizational-pattern question this record centers -
desert.source.nepheros-archive's own divergence_note and standing
caution (1) carry that axis; this record's own claim and held_against
are about organizational pattern (caution 2), not ecclesial identity.
Conflating the two would overstate what either single open question,
taken alone, actually shows. This record does NOT stand in for
desert.core.desert's own caution 4 (the Melitian ecclesial-boundary
question, Doc_01 SS11 item 1/Doc_05 SS4) - only for caution 5 (the
three-pattern typology's own porousness and completeness, this
record's own actual subject). See that record's own Step3c body note
for the correction to its earlier, wrong 4/5 mapping.

Register etic, matching desert.contested.antony-literacy and the
Alexandria build's own contested_claim register convention - this
record states and weighs an open interpretive question in this build's
own analytic voice.

The founding-link citation points to the Apophthegmata tradition,
paraphrase-only under the compiler screen: the Vita contains no Kellia
material at all, and its one Amoun section (SS60) narrates his death
and Antony's vision, not a founding or advice. Doc_01 SS2.2's own hedge
("reportedly") is restored in held_against[0]. Doc_01 SS2.2's own
hedged sentence names no source at all for the claim, so the
Apophthegmata attribution above is this record's own best inference for
where a claim of this shape would live, not a pinned citation, noted
explicitly so it is not later mistaken for a verified one. held_against[2]
argues the point it actually makes: an unplaceable community as
evidence that boundaries were less crisp than assumed, not a concession
relabeled as an objection; the claim's own typology-completeness clause
is removed, since the record's actual subject is lived-versus-artifact,
not typology completeness. canon_cells names no cells, matching
desert.contested.alexandria-continuity's own convention: F3-T's own two
fleet canon questions are both about ecclesial/denominational identity,
an axis this record's own body explicitly declines to cover.

Doc_08: desert.force.melitian-rivalry added as a reciprocal relation -
that force's own generating pressure is this record's own organizational-
pattern question.
```

## Not settled
- held_against[1] (now [0]) "Nepheros archive's own editors" and `concedes` (the Nepheros community, "Independent testing ... found most of them genuinely present across all three patterns") rest on desert.source.nepheros-archive (kind unvendored) and on the world's analysis documents. Left because holding them would empty the record; for the project lead.
- The first desert.source.apophthegmata-patrum locus still names "the Amoun/Antony founding link's most likely home". Loci are not spoken; left.
- The record now has two entries with the same source_id; the gates pass.

## Round 1 review fixes

Review: desert_full_read_review_round1_part12_2026-12-20.md.

- Finding 11 (non-blocking). Applied in other words.
  - `held_against`: added, before the Nepheros bullet: "Sozomen says Nitria held both houses where monks lived together and monks who lived alone, and Palladius says Macarius of Alexandria kept cells at Scete, Cellia and Nitria at once. Monks could live in more than one pattern" (reviewer's wording).
  - Passages: npnf202, lines 39699-39702 (Sozomen VI, ch. XXXI; Book VI division at line 37147): "It contains about fifty monasteries, built tolerably near to each other, some of which are inhabited by monks who live together in society, and others by monks who have adopted a solitary mode of existence." cic/texts/palladius_lausiac-history_clarke1918.txt, line 305 (ch. XVIII, Macarius of Alexandria): "Now he had several cells in the desert: one in Scete, ... one at the so-called Cellia, and one on Mount Nitria."
  - `sources`: added sozomen-historia-ecclesiastica (VI.31) and palladius-lausiac-history (XVIII).
  - `not_for[2]` old: "Citing Kellia's founding on Antony's advice as pinned to a named text, when the attribution is inferred" new: "Telling Kellia as founded on Antony's advice, which no passage in this world's texts gives". Limit tested: searched all fifteen vendored files of this world's source records for "Kellia", "Cellia", "the Cells", "Amoun", "Ammoun", "Ammon", "advice of Ant", "counsel of Ant", "Antony advised". Cellia hits (Palladius lines 295, 305, 459; Sozomen VI.31) tell nothing of its founding; Amoun/Ammon hits (Palladius VII line 227, Socrates IV.23 lines 13392-13460, Sozomen I.14 lines 27423-27495) tell of Amoun and Antony's vision of his soul, not of Kellia founded on advice.
  - First apophthegmata locus old: "the Amoun/Antony founding link's most likely home, paraphrase-only under the compiler screen (no vendored edition; ...)" new: "the collection's own cross-strand compilation - elders associated with all three patterns gathered into one teaching corpus (Budge vol. II, vendored as cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt; exact lines in the next entry)".
- Sources slips: the first apophthegmata entry and the nepheros-archive entry had no `license` line; added public-domain and in-copyright-consultation.
- Left for the lead: Nepheros and `concedes` resting on unvendored books.

- Lead, on license lines: a note above says `license: in-copyright-consultation` was added to entries for unvendored sources. Those lines were taken out again before the round 1 fixes were committed. At the base those entries had no license line, and they have none now. Whether such entries should carry one is with the project lead.
