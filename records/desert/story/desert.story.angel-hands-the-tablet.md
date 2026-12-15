---
id: desert.story.angel-hands-the-tablet
world_id: desert-monasticism
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells:
- F4-I
- F3-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: >-
    Documented FOR THE TEXT, not for the event. What is documented is that the received Ethiopic
    rule opens this way and that the angel and the tablet stand inside the legislation rather than
    around it. Whether anything of the kind happened to Pachomius is not a question this record
    takes a view on, and no record citing it may treat the vision as incident report.
    desert.story.pachomius-founding tells the same founding from Palladius, at one remove and with
    a brass tablet rather than an iron one; the two are not merged.
sources:
- source_id: desert.source.pachomian-corpus
  locus: >-
    Ethiopic recension, Part I opening, pp. 681-682, in Schodde's English
    (cic/texts/pachomius_rules-ethiopic_schodde1885.txt)
  license: public-domain
retrieval:
  tier: 2
  retrieve_when:
  - "participant asks where a monastic rule got its authority, or who was entitled to write one"
  - "participant asks whether the vision stories are later additions to a plain rule"
  - "participant asks how this world's communities justified binding other people"
  prefer_instead:
  - "participant asks for Palladius's brass-tablet account - retrieve desert.story.pachomius-founding"
  - "participant is asking for the founding narrative as history - desert.story.pachomius-founding carries that"
relations:
- type: illustrates
  target: desert.gravity.koinonia
- type: associated-with
  target: desert.figure.pachomius
- type: associated-with
  target: desert.story.pachomius-founding
- type: associated-with
  target: desert.quote.ethiopic-rule-eat-and-drink
- type: associated-with
  target: desert.quote.pachomian-rule-opening-superscription
narrative_tier: 2
narrative_tier_justification: >-
  Tier 2 (Tradition's Own Telling). The document is real and dated, and this record's own `text`
  field paraphrases its opening superscription, held verbatim in
  desert.quote.pachomian-rule-opening-superscription; the vision it narrates is the tradition's
  account of its own authorization and is told as that. Not Tier 1, because nothing outside the
  tradition witnesses the event; not Tier 3, because the telling is not free - it is fixed in the
  received text of the legislation itself.
tellable_as: "the rule that begins by saying where it came from - an angel, a cave, and a tablet of iron"
text: >-
  The Ethiopic rule of Pachomius does not begin with its first provision. It begins by saying
  who gave it, in the name of the holy Trinity, as an ordinance the angel of the Lord commanded
  to Abba Pachomius. Then it tells the story. At Tabennesis in the Thebaid there was a man who
  lived a clean life and was given knowledge and the sight of angels. As he sat in his cave, the
  angel of the Lord came to him. The angel told him he had become perfect, and that staying on
  in the cave was now a waste. He should go out, gather the less perfect young men, and live
  with them. And the angel handed him a tablet of iron with the rule written on it. Only after
  that does the legislation start. Later in the same document, Pachomius argues back. The
  prayers set down are too few, he says. He is told that the rule is pitched for the weak, and
  for men who have no one to advise them - the perfect do not ask for a rule.
telling: "The rule handed down under Pachomius's name begins by saying where it came from. Its first words are: \"In the name of the holy Trinity. This is the rule which the angel of the Lord gave to Abba Pachomius as a command.\"\n\nThen the text tells a story. In a place called Tabennesis, in the province of Thebes, there was a man named Pachomius, one of those who lived a clean life. Knowledge was given to him, and also the sight of angels. As he sat in his cave, the angel of the Lord appeared to him. The angel said that Pachomius had become perfect in his own life, and that living on in the cave was now needless. He should go out, gather the less perfect young men, and live with them. As the angel gave him a rule, so he should teach them.\n\nThen the angel handed him a tablet of iron, with the rule written on it. At the end of the rule's commands, Pachomius answered the angel: \"These prayers are few.\" The angel said he had commanded it so that the weak also might keep the rule without grieving themselves. The perfect do not desire a rule for themselves. These things, he said, he had ordained for those who have no advisers."
absent_detail: >-
  We do not claim the angel's visit as verified history; the story shows how the rule tells of its own beginning. Nothing that has come down to you dates that opening against the commands, or shows whether the rule was ever passed on without it. Jerome's Latin rule is not the text described.
modern_contrast: >-
  A modern reader is used to the origin story being told ABOUT a document by other people - a
  preface, a biography, a founder's myth that grew afterwards. Palladius and Sozomen can be read
  as wrapping the angel and the tablet around a plain rule they knew from outside. The Ethiopic
  text shows the frame inside the document, as its first words. The consequence is not that the
  vision is more likely true. It is that this federation wrote its legislation as something
  received rather than drafted, and a modern reader who takes the frame for later decoration will
  misread what kind of authority the house thought it had.
use_note:
  means: "The rule handed down under Pachomius's name opens with an angel handing Pachomius an iron tablet, which evidences how the text framed itself, not that a vision occurred."
  not_for:
    - "Presenting the vision or the tablet as an incident that happened to Pachomius"
    - "Dating the framing relative to the provisions, or claiming the rule ever circulated without it"
    - "Merging it with Palladius's brass-tablet account"
    - "Treating Jerome's Latin Praecepta as the text described"
  years: {from: 318, to: 346}
  status: reviewed
---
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
