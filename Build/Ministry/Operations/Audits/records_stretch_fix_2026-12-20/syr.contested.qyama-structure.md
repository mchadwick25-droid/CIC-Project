# Notes: syr.contested.qyama-structure

Sibling pass against the revised syr.term.qyama, syr.gravity.covenant-life and syr.dw.unsettled (records_stretch_revision_2026-12-19).

## Changes
- `concedes`. OLD: "vowed, celibate, town-resident, liturgically serving men and women". NEW: "vowed, celibate men and women, given to fasting, watching and prayer". Class: unsupported specifics (town residence; church service), held in the revised syr.term.qyama. Decided by cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 25797-25808 (Dem. VI.2): "they, like our Redeemer, conquer him by fasting ... they are wakeful and vigilant and sing psalms and pray ... they dwell alone, and not with the daughters of Eve."; cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 25835-25853 (Dem. VI.4): "Woman then ought to dwell with woman, and man to dwell with man." and "my beloved solitaries, who do not take wives, and to the virgins who do not marry". The rest of `concedes` is unchanged.
- `held_against[0]`. OLD: "only existence, vowed celibacy, and the communal-liturgical character are solidly evidenced". NEW: "only existence, vowed celibacy, and the discipline of fasting, watching and prayer are solidly evidenced". Class: unsupported specific (liturgical service), same held claim. Same passages.
- `held_against[2]`. OLD: "no rule text, enclosure practice, or hierarchy is attested in the one firmly dated in-window source (Demonstration 6)". NEW: "Demonstration 6 gives counsel and rules of conduct for the vowed, but it names no enclosure and no ranks within the order". Class: false limit ("no rule text": Dem. VI.8 is itself a list of rules of conduct) and unsupported specific ("the one firmly dated in-window source": Dem. VII is dated with the first ten by XXII.25, and the revised syr.term.qyama dropped "earliest firmly dated"). Decided by cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 25962-26007 (Dem. VI.8): "whatsoever things become solitaries, monks, virgins, saints. Before all things it beseems the man on whom the yoke is laid ... that he should be zealous in fasting and prayer" followed by a list of rules of conduct ("Let him not love the adornment of garments ... Let him not lend and take interest"); cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 26808-26811 (Dem. VIII.23) "the Demonstration concerning Solitaries", and lines 28555-28561 (Dem. XXII.25) "The first ten I wrote in the six hundred and forty-eighth year of the kingdom of Alexander". The "names no enclosure" part was tested: searched NPNF Aphrahat (lines 24546-28600) and Hallock for desert, wilderness, monaster, cloister; hits are only biblical figures and the shepherd figure, no dwelling for the vowed.
- `sources[0].locus`. OLD: "VI (what the one contemporary source actually shows)". NEW: exact loci for Dem. VI.2, VI.4 and VI.8 (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 25797-25808, 25835-25853, 25962-26007). Forced by the "one contemporary source" removal.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `claim` (the contested claim itself: a rule, an enclosure and ranks) is the record's subject, not an assertion; left as it is.
- `held_against[1]` (Malki reading fourth- to eighth-century material as one stratum) rests on the unvendored Malki; not one of the revised records' changed claims; left, with its source.
- `use_note.means` and `not_for`: consistent with the new wording; left.

## Held claims
- Town residence and church service of the covenanters (syr.term.qyama notes, Held claims 1-5 (records_stretch_revision_2026-12-19/evidence/syr.term.qyama.notes.md), items 3 and 4). Would need an in-window vendored text saying where the vowed lived and that they served the congregation. The Synod of Isaac (410), canon III (cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 17004-17009, note at 17049) counts the son of the covenant within "the ministry of the Church"; it was not voiced here because it would add content beyond this record's existing scope.

## Confidence
- None changed. citation_specificity B, verified-via-authority, Widely Accepted left as they are (none overstates after the change; lowering not needed).

## Removed body (verbatim)
```
Carried from Doc_01 SS4 (Widely Accepted existence /
Contested-Inferential-Thin structure) and the syrlex002 CT contest.
formation_confidence is set to the existence-claim level; the
structural sub-claim's Contested level is what held_against records.
```

## Not settled
- `held_against[1]` has a doubled name ("Malki Malki 2024"); a typo in a field outside this pass, left.
- The Synod of 410 canon on the son of the covenant (see Held claims) bears on this contest and may deserve a line if the lead wants it.

## Round 1 review fixes
- Finding 12 (non-blocking). `held_against[0]` OLD: "only existence, vowed celibacy, and the discipline of fasting, watching and prayer are solidly evidenced" NEW: "only existence, vowed celibacy, the warning given before baptism, and the discipline of fasting, watching and prayer are solidly evidenced". `claim` OLD: "It had a rule, an enclosure and ranks within it." NEW: "It had a written rule of an order, an enclosure and ranks within it." Passage: cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt line 57 (Dem. VII.20): "the preachers of the Church, to warn all (who are in) the covenant of God before baptism". `sources`: added syr.source.aphrahat-demonstrations-hallock with that locus, worded as in the revised syr.gravity.covenant-life. Applied as worded.
- Ruling, "Malki Malki 2024": typo fixed to "Malki 2024" in `held_against[1]`.
- Ruling on the 410 canon about the son of the covenant: for the lead. Not added.
