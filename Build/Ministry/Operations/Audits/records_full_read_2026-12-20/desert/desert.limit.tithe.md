# desert.limit.tithe

Sentences read: 9 | supported+fair: 4 | stretch: 0 | unsupported: 0 | contradicted: 1 | false limit: 4 | rests on unvendored/editor: 0 | changed: 5 | held: 0

## Changes
1. `statement`. OLD: "How did we decide what to give as a tithe? We spoke of giving away everything, not a measured portion. Nothing we kept names a tithe, or any fixed share, at all." NEW: "How did we decide what to give as a tithe? Our way was to give away everything, not a measured portion. Yet we did speak of the tithe. Lay people brought their tithes and firstfruits to Abbot John, who was chosen to keep the alms for the needy. He accepted the gifts with thanks and told the givers that they had fulfilled the righteousness of the old law. Then he called them higher, to sell all they had and give to the poor. Abbot Theonas taught the same thing. He said that sin still has a hold on the one who is satisfied with paying his tithes, but it has no rule over the one who gives everything to the poor." Class: FALSE LIMIT ("Nothing we kept names a tithe, or any fixed share, at all"). Passages: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Conference XXI (First Conference of Abbot Theonas), ch. I, lines 44521-44563: Abbot John "chosen to preside over the administration of the alms"; Theonas came "bringing gifts of piety among other owners who were eager to offer tithes and first-fruits of their substance". Ch. II, lines 44565-44591: "you are offering your firstfruits and tithes for the good and use of the needy"; "you have fulfilled the righteousness of the old law". Ch. III, lines 44592-44615: "the fiftieth part of fruits or animals should be given" (a fixed share named). Ch. VII, lines 44757-44788: not "Thou shalt offer to the Lord thy God thy tithes and firstfruits;" but: "Go and sell all that thou hast and give to the poor". Ch. XXXIII (Theonas speaking), lines 45841-45903: "as sin is alive in one who loves marriage, so is it also in one who is satisfied with merely paying his tithes and firstfruits"; over "those who ... disposing of all their property to the poor ... sin can have no dominion". The sentence "We spoke of giving away everything, not a measured portion" was supported and kept in substance ("Our way was to give away everything, not a measured portion"; Conference XXI.5, lines 44662-44690).
2. `why_sources_cannot_answer`. OLD: "No source in this corpus discusses proportional giving (tithing) as distinct from total renunciation, checked directly: zero occurrences of 'tithe' in either the Vita or Palladius, the corpus's two narrative sources. This world's own logic of total renunciation (desert.story.antony-call) structurally excludes the proportional-giving question the 'tithe' framing assumes." NEW: "The Vita and Palladius do not use the word tithe. Cassian's Conference XXI does treat tithing at length: lay people bring tithes and firstfruits to Abbot John, he accepts them for the needy, and he and Abbot Theonas teach that the gospel calls beyond the tithe to giving everything away. The teaching for monks is total renunciation, with the tithe as the old law's lesser measure." Class: CONTRADICTED (first sentence). Same passages.
3. `use_note.means`. OLD: "We have giving away everything but no tithe or fixed share, so we cannot say how proportional giving was decided." NEW: "We taught giving away everything, and we spoke of tithes as the old law's measure that the gospel calls us to go past." Class: FALSE LIMIT. Same passages (XXI.2-7).
4. `use_note.not_for`. OLD line "Narrating a rule or practice of tithing" (forced a false statement: the practice of lay tithing to Abbot John is told). NEW: "A rule that our monks paid a fixed tithe"; ADDED line "A claim that we never spoke of tithes". Class: FALSE LIMIT (guard). Passage: XXI.1-2 as above.
5. `sources`: added desert.source.cassian-conferences (kind vendored) with the exact loci above. `use_note.status` reviewed -> provisional.

## Checked and left as it is
- "How did we decide what to give as a tithe?" (question frame).
- `not_for` "Presenting almsgiving as a fixed proportion": kept; no passage makes monks' almsgiving a fixed proportion (Conference XXI.29-30, lines 45704-45776, treats the tithe as the legal measure that the perfect go beyond).
- Sources locus for the Vita and Palladius (zero "tithe"): re-checked; true.
Searched: all fifteen vendored files of this world's source records for "tithe", "tenth", "firstfruits", "first-fruits", "first fruits". Hits outside Cassian were off-topic (Jerome Letter LII, a priest; Socrates, a church). Also Conference XIV.7 (lines 38826-38856): a married countryman who never used his crops "without having first offered to God their first fruits and tithes" (consistent with the new text, not added).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Named rather than filled: this world's own logic of total renunciation
(desert.story.antony-call) structurally excludes the proportional-
giving question the "tithe" framing assumes, which this record states
plainly rather than forcing an answer the corpus's own logic does not
support.

This record's claim is narrowed to what a full-text search of both
vendored files actually confirms is absent (tithing specifically), and
states the search performed, matching the model
desert.limit.f1-t-original-sin-eucharist-faith sets for this record
set; "born again" does occur, once, in vendored Palladius ch. XLV (see
desert.dw.born-again, built from that material). The compiled
statement opens "We do not have a clear answer," matching the fleet's
own we-voice for the tradition's perspective (fleet-voice/EXEMPLAR-TRANSCRIPT.md v4,
restated in desert.voice.craft's own flavor_notes).
```

## Not settled
- Conference XXI.30 (lines 45743-45776) also says the priests constrained worldly people by "the necessity of paying the legal tithes". The record does not voice it; a later editor may wish to add it.

## Round 1 review fixes

Review: desert_full_read_review_round1_part12_2026-12-20.md.

- Finding 3 (blocking): asks to change `confidence.divergence_note` ("Documented that this content gap exists ..."). Declined here by rule (divergence_note is left for the project lead); listed in the return message. The note now disagrees with the statement.
- Finding 7 (non-blocking, could be stronger). Applied in other words (slightly longer than the reviewer's sentence).
  - `statement` added at the end: "Abbot Theonas also taught that we owe God a tithe of our days, not only of our goods. He counted the fast of Lent as that tithe of the year."
  - `why_sources_cannot_answer` added: "Theonas also counts the fast of Lent as a tithe of the days of the year (Conference XXI.25)."
  - `not_for` old: "A rule that our monks paid a fixed tithe" new: "A rule that our monks paid a fixed tithe of goods".
  - `sources`: added a cassian-conferences entry for XXI.25.
  - Passage: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 45521-45548 (Conference XXI, ch. XXV, Theonas): "while we are commanded to offer tithes of our substance and all our fruits, it is much more needful for us to offer tithes of our life and ordinary employments and actions, which certainly is clearly arranged for in the calculation of Lent. For the tithe of the number of all the days included in the revolving circle of the year is thirty-six days and a half."
