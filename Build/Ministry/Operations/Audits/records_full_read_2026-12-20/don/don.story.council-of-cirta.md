Sentences read: 34 | supported+fair: 28 | stretch: 1 | unsupported: 0 | contradicted: 1 | false limit: 3 | rests on unvendored/editor: 0 | changed: 6 | held: 0

# don.story.council-of-cirta

## Changes
1. `text`, paragraph 2. OLD: "the same man who would later mock Caecilian in the Carthage basilica" NEW: "the same man who would later mock Caecilian at Carthage". Class: contradicted. Passage: cic/texts/optatus_against-the-donatists.txt, Book I ch. XIX, line 213: "Not one of them went to the Basilica, where all the people of Carthage had assembled with Caecilian", then Purpurius's jibe (line 221).
2. `absent_detail`. OLD: "We can show no account of this council from our own side - no minute, no later defense, no explanation of what the phrase "reserved to the Lord" was understood to mean by the men who said it. Whether the admissions were what Optatus takes them to be, and what the assembly thought it was doing when it sat down, cannot be checked against anything." NEW: "Our opponents set out the minutes of this council to shame our founders, and we tell little of how our side answered them. Those minutes give the words that were spoken. They do not tell what the men who said "reserved to the Lord" meant by it, or what the assembly thought it was doing when it sat down." Class: false limit. The minutes of the council stand in this record's own cited source: Appendix XI, "Acta Concilii Cirtensis", lines 7228-7328 (Secundus questions Donatus of Mascula, Marinus, Donatus of Calama, Victor of Rustica, Purpurius; Secundus the Less's counsel; "They have God, to whom they must render their account"; "Sit down"; "Thanks be to God"). Optatus I.14 (line 183) says the acts were written by "Nundinarius, then a deacon". The admissions can be checked against these minutes, so "cannot be checked against anything" is false. "No later defense" softened to what we tell (see Possible widening). The quoted span "reserved to the Lord" matches Optatus I.14, line 183.
3. `modern_contrast`. OLD: "sat in a room, found the question genuinely unanswerable about themselves, and stopped." NEW: "sat in a room, faced the question about themselves, and stopped." Class: stretch (a claim about their inner finding). The minutes give fear of a split as the reason given to Secundus (line 7312, Secundus the Less: "He is ready to leave, and make a schism"), and Optatus I.14 says "fearing their temper" (line 183).
4. `use_note.not_for`, line 3. OLD: "a claim that anyone can show a Donatist account of the council" NEW: "a claim about how our own side later answered the minutes of the council". Class: false limit forced by the guard (the minutes are the council's own words).
5. `confidence.divergence_note` (build field, changed because the tracker's open item names it). OLD: "this account reaches us only through Optatus, who tells it ... and no account of this council from our own side exists to set against it." NEW: "this account reaches us through our opponents - Optatus's telling and the council minutes set out against us - and Optatus tells it ..." Open item "Cirta only through Optatus": borne out by Appendix XI (the editor gives the minutes from Augustine, Contra Cresconium III.27, line 7234).
6. `sources[0].locus` given the appendix number and contents; `use_note.status` reviewed to provisional.

## Checked and left as it is
- Secundus of Tigisis presided; several admitted betrayal; Purpurius's taunt; the room muttered; Secundus the Less's advice; the three unaccused bishops; "reserved to the Lord"; "Sit down all"; "Thanks be to God": Optatus I.14, line 183; Appendix XI, lines 7237-7328.
- "to consecrate a successor of their own": Appendix XI, line 7240 ("thus we shall be able to consecrate a Bishop").
- "One by one, several admitted that they had": fair (Marinus, Donatus of Calama and Victor of Rustica admit giving something; Optatus says they "acknowledged").
- `telling` (recorded): every sentence checked; no change.
- `tellable_as`, `use_note.means`: fair; no change.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text.

## Not settled
- Not settled: dates. `telling` "The year is disputed, 305 or 307 or later"; `use_note.years` 305 to 307. Left (world decision: the Cirta date stays disputed).
- Possible widening for the project lead: the editor's introduction to Appendix XI (line 7234) says the minutes were produced at the 411 Conference and that Augustine calls the meeting hardly a council ("Ad Donat. post coll. xiv"). Our side's answer to the minutes at 411 is in Augustine's Breviculus collationis III (Petschenig volume), which has no source record here; I did not read that passage closely and add no sentence on it.
- The same Optatus I.14 framing ("the movement's founders were self-interested traditores") in `divergence_note` is kept as his reading.

## Round 1 review fixes

Review: don_full_read_review_round1_part14_2026-12-20.md; also part 13, line 88.

- Finding 7 (non-blocking), `absent_detail`. OLD: "Those minutes give the words that were spoken. They do not tell what the men who said "reserved to the Lord" meant by it, or what the assembly thought it was doing when it sat down." NEW: "Those minutes set down what was said there. They do not tell what the three bishops meant when they left the case to God, or what the assembly thought it was doing when it sat down." Applied as worded. Passages: cic/texts/optatus_against-the-donatists.txt, Appendix XI, lines 7318-7324: Secundus asks Felix of Rotarium, Nabor of Centurio and Victor of Garba, "They have God, to whom they must render their account."; Optatus I.14, line 183: "They said that a case of this kind ought to be reserved to the Lord." The quoted span came from Optatus, not the minutes; it is removed (a four-word span; the world's count of 8-word spans does not move).
- Finding 8 (non-blocking), `sources[0].locus`. OLD: "... Purpurius turns on him, all sit down)". NEW: "... Purpurius turns on him, Secundus bids them sit)". Applied as worded. Passage: Appendix XI, lines 7324-7328: "Secundus said: 'You know and God knows. Sit down.' And they all answered: 'Thanks be to God.'" The sitting itself is in Optatus I.14, line 183 ("and sat down"), already the second entry.
- Part 13 / matter 7 ("only through Optatus"): checked. No spoken field says the story is told only through Optatus; the `telling` says "Optatus tells the story of that meeting in his books against us", which is true and not exclusive. No change.
