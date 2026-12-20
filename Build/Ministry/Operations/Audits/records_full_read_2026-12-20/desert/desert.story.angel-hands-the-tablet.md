# desert.story.angel-hands-the-tablet

Sentences read: 39 | supported+fair: 39 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

Read whole against cic/texts/pachomius_rules-ethiopic_schodde1885.txt (Part I, lines 166-180), and the Palladius and Sozomen tellings it is set against: cic/texts/palladius_lausiac-history_clarke1918.txt, ch. XXXII, line 399 ("he gave him a brass tablet on which this was inscribed"), and cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, Sozomen III.14, lines 31705-31715 ("A tablet was then given to him, which is still carefully preserved"). Nothing was changed; the body was left in place.

## Changes
None.

## Checked and left as it is
- text and telling: the superscription, Tabennesis "in the province of Thebes", the clean life, "knowledge and also vision of angels", the cave, the angel's charge ("a superfluous abidance dost thou now live in the cave"), "the less perfect young men", the tablet of iron, and the closing exchange ("Few are these prayers" ... "the weak may be able to attain and to do this ordinance without grieving themselves; but the perfect do not desire for themselves an ordinance ... for those who have no advisers") all stand on Schodde, Part I, lines 168-176. "The Thebaid" in text is a fair rendering of "the province of Thebes". "Pachomius argues back" is fair for "Pachomius answered the angel, saying: 'Few are these prayers.'"
- absent_detail: "No text of ours dates that opening against the commands, or shows whether the rule was ever passed on without it." Searched: Schodde Part I to III; Palladius ch. XXXII (line 399, angel and tablet present); Sozomen III.14 (lines 31705-31715, angel and tablet present). No vendored text with a source record in this world gives the rule without the frame or dates the frame. True as stated.
- modern_contrast: Palladius and Sozomen do both wrap the angel and tablet around the rule (lines above). The rest is fair synthesis.
- use_note and not_for: true to the passages.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged).

## Not settled
- Quoted speech in `telling`: "In the name of the holy Trinity. This is the rule which the angel of the Lord gave to Abba Pachomius as a command." and "These prayers are few." are faithful modern renderings, not Schodde's characters ("The ordinance which the angel of the Lord commanded to Abba Pachomius", line 168; "Few are these prayers", line 176). COMMON.md asks any quoted span of 3+ words to match the vendored file; the repo (engine/m1/embedded_quotations.py, `_OWNED_RENDERING_FIELDS`) treats a story's `telling` speech as an authored modern rendering. I left the renderings, which add and drop nothing. The project lead should rule which convention binds tellings.
- Dates: `use_note.years` {from: 318, to: 346} rests on the standard chronology, not on Schodde's text. Left as it is.
- Source not mapped: cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt (Jerome's Latin Regula Pachomii, PL 23) has no source record in this world. It could serve as a source for the record's line about Jerome's Latin rule if the project lead registers it.

## Round 1 review fixes

Review: desert_full_read_review_round1_part9_2026-12-20.md. The pass left this record unchanged; the body rule now applies (body cut, below).

- Finding 2 (blocking), applied in other words. Field `modern_contrast`. Old: "A modern reader is used to the origin story being told ABOUT a document by other people - a preface, a biography, a founder's myth that grew afterwards. Palladius and Sozomen can be read as wrapping the angel and the tablet around a plain rule they knew from outside. The Ethiopic text shows the frame inside the document, as its first words. The consequence is not that the vision is more likely true. It is that this federation wrote its legislation as something received rather than drafted, and a modern reader who takes the frame for later decoration will misread what kind of authority the house thought it had." New: "A modern reader is used to an origin story being told about a document by other people, as a preface or a founder's legend. Palladius tells the angel and the tablet as the start of the rule's story. The Ethiopic rule opens with the same telling, though its tablet is iron where his is brass. In both, the rule comes as something received, not drafted. The point is not that the vision is more likely true. A reader who takes the frame for later decoration will miss what kind of authority the rule was given." Why other words: the reviewer's "in nearly the same words" compares two English translations of different-language texts, and Schodde's own introduction (line 148) says the Greek list agrees "though not verbally"; I said instead what both texts show, and kept the iron/brass difference the record already keeps. Passages: cic/texts/pachomius_rules-ethiopic_schodde1885.txt, lines 168-170 ("The ordinance which the angel of the Lord commanded to Abba Pachomius" ... "as he was sitting in his cave, the angel of the Lord appeared to him"), line 182 inside Part I ("Aphthonius, who is an old friend to me [i. e., Palladius]"); cic/texts/palladius_lausiac-history_clarke1918.txt, ch. XXXII, lines 399 ("to him as he sat in his cave an angel appeared ... he gave him a brass tablet on which this was inscribed") and 405 ("the noble Aphthonius, who became my intimate friend"). The word "modern" in the first sentence is kept (field speaks to today's hearer by design). FK 8.3, FRE 63.4.
- Same finding, `sources`: added desert.source.palladius-lausiac-history (kind vendored), locus "ch. XXXII, 1-7, the angel, the cave and the brass tablet, then the rule (cic/texts/palladius_lausiac-history_clarke1918.txt, lines 397-405)", license public-domain.
- Finding 3 (non-blocking), applied in other words, per the task message (Jerome's Latin rule has no source record here, so it is not cited). Field `absent_detail`. Old: "No text of ours dates that opening against the commands, or shows whether the rule was ever passed on without it." New: "No text of ours dates that opening against the commands." The dropped clause is a limit Jerome's Latin rule could break: cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt, line 4521 heading "Qui fundavit conversationem coenobiorum a principio per mandatum Dei" with no tablet, the angel only in the preface, lines 4344-4347. The kept sentence is true of that file too (the preface gives no dating). "Jerome's Latin rule is not the text described." left as it is. FK 7.0, FRE 67.8.
- Same matter, `use_note.not_for[1]`. Old: "Dating the framing relative to the provisions, or claiming the rule ever circulated without it". New: "Dating the framing relative to the provisions, or claiming from this text that the rule ever circulated without it". Why: the old line forbade a claim Jerome's Latin form may bear out; narrowed to this text.
- `use_note.status`: reviewed to provisional (spoken fields changed).
- Left for the lead: `confidence.divergence_note` ("the angel and the tablet stand inside the legislation rather than around it") and `narrative_tier_justification` ("fixed in the received text of the legislation itself") carry the inside-versus-outside contrast finding 2 removed; divergence_note is the lead's; the justification is unspoken and left with it. The Schodde vendoring header (lines 51-59) is the review's item for the lead.
- Ruling (telling speech "These prayers are few."): fair; no change.

### Removed body (verbatim)

```
This record draws on
cic/texts/pachomius_rules-ethiopic_schodde1885.txt.

On the evidence of the Ethiopic recension, the angel-tablet frame opens
the received legislation; it does not belong only to the reports of the
rule, as a hagiographic frame attached by Palladius and Sozomen. The
correction, and the earlier description it replaces, are carried in
desert.source.pachomian-corpus.

Kept separate from desert.story.pachomius-founding rather than folded
into it. That record tells the founding as history, from Palladius, at
one remove, with the brass tablet and the population figures. This one
tells a narrower and different thing: how the document itself opens. A
participant asking "did it happen" wants the first; a participant asking
"why would anyone obey this" wants the second.

The record's own opening superscription is paraphrased above rather than
quoted directly; its verbatim wording, source locus, and modern-English
rendering are carried in full by
desert.quote.pachomian-rule-opening-superscription, already declared in
this record's own relations.
```
