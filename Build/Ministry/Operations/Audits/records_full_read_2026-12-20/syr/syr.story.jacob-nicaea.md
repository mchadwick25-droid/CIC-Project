# syr.story.jacob-nicaea

Sentences read: 24 | supported+fair: 18 | stretch: 2 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 4 | held: 2

## Changes

1. `text`. OLD: "The lists that record the council's signers were pieced together by later hands. They carry his name among the assembled bishops." NEW: (removed). Class: rests only on unvendored modern reconstruction. Held (see below).
2. `text`. OLD: "His own city remembered him afterward as its father and guardian, and Ephrem's hymns for Nisibis sing of Jacob first among its bishops." NEW: "Ephrem's hymns for Nisibis name Jacob first of the three bishops who led the city through its sieges, and they call him its wall." Class: unsupported specific ("father", and "guardian" put in the city's mouth; "guardian" is Theodoret's later word) and ranking ambiguity ("first among"). Decided by: Nisibene Hymn XIII, "Concerning Mar Jacob and his Companions", cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 14690-14717 ("Three illustrious priests ... set them in the three dark seasons of siege"; "In the first was opened the door"); Hymn XVII, to Abraham, line 15193 ("Thou shalt be unto us a wall as Jacob").
3. `text`. OLD: "Theodoret, writing after our years, calls him a champion of the faithful there." NEW: "Theodoret, writing after our years, calls him the city's bishop, guardian, and commander in chief." Class: rests on an editor's footnote (the "champion" of the orthodox "phalanx" is quoted from Theodoret's Religious History only in a modern editor's note, npnf203 lines 11112-11114; that work is not vendored). Decided by Theodoret HE II.26 (NPNF numbering), npnf203 lines 11065-11071: "In Nisibis Jacobus whom I named just now was at once bishop, guardian, and commander in chief."
4. `modern_contrast`. OLD: "resting on later sources and reconstructed lists, not eyewitness record." NEW: "resting on later tellers, not eyewitness record." Class: same held claim as change 1.
5. `use_note.status` reviewed -> provisional. Loci added with exact lines for Theodoret I.6 and II.26 and Nisibene Hymns XIII and XVII.

## Checked and left as it is
- "the bishops of the whole world gathered at Nicaea to answer Arius" and Jacob among them: Theodoret HE I.6, "General Council of Nicæa", npnf203 lines 6226-6262 ("Three hundred and eighteen bishops were assembled"; "James, bishop of Antioch, a city of Mygdonia, which is called Nisibis"). Voiced as what the tradition remembers; fair.
- "standing with those who confessed the Son as true God": fair synthesis of his place in the Nicene council Theodoret describes.
- `telling`: all sentences; "Ephrem praised Jacob as the city's wall" stands on Hymn XVII line 15193.
- Limit "No document from the fourth century itself confirms that he was there" (`telling`, `use_note.means`, `not_for`): searched the fourth-century vendored writings with source records in this world (Ephrem's hymns and refutations in npnf213 and the Mitchell file, Aphrahat in npnf213 and Parisot, Eusebius' Life of Constantine in npnf201, Jerome in npnf203, Basil in npnf208) for Jacob or James of Nisibis with Nicaea. None names him at the council. True.

## Held claims
- "The lists that record the council's signers were pieced together by later hands. They carry his name among the assembled bishops." Searched every vendored file named in records/syr/source/*.md for Jacob or James with Nisibis and Nicaea; only modern editors' notes speak of his presence (chronicle-of-edessa_cowper.txt line 280; npnf213 line 10766), and no file carries a Nicene subscription list. Needs a vendored edition of the Nicene lists with a source record.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from syrstory003 (Tier 2; kept deliberately distinct
from the Tier 3 siege legend so a well-attested institutional fact
and a miracle account are never blended - the legacy chunk's own
standing rule, enforced in the do_not_retrieve_when). Serves F1-I
(the councils question) beside syr.dw.decides.

The text is at the approved register level: short sentences, everyday words; every claim, name, quote, and hedge is kept.

canon_cells includes C-T: "Was Jesus God?" - the tradition's memory of its own bishop standing at Nicaea with those who confessed the Son as true God grounds this world's yes.
```

## Not settled
- Dates: `text`, `telling` and `use_note.means` "In the year 325" rest on standard chronology (no vendored ancient text in this world gives the AD year). Left.
- `narrative_tier_justification` (not spoken) names "the modern reconstruction of the subscription lists", Gennadius and Peeters; none is a vendored text with a source record here.
- The first `sources` locus "the Jacobus notices" and "the bishops' cycle" were kept and given exact companion loci; the record is marked `citation_specificity: B`.

## Round 1 review fixes

- Same fault elsewhere (a), applied. Theodoret is a later historian, so Jacob at Nicaea is voiced as what later tellers say, matching syr.dw.was-jesus-god ("Later tellers say that our own bishop of Nisibis sat at Nicaea"). Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, HE I.6 "General Council of Nicaea" (heading line 6226), lines 6254-6257 ("James, bishop of Antioch, a city of Mygdonia, which is called Nisibis ... raised the dead") among the bishops of the council (lines 6268-6271, "the Council looked like an assembled army of martyrs"). Changes:
  - `text`: OLD "The tradition remembers that Jacob, bishop of Nisibis, was among them" NEW "Later tellers say that Jacob, bishop of Nisibis, was among them".
  - `telling`: OLD "Jacob, bishop of Nisibis, is remembered among the bishops at the great council of Nicaea." NEW "Later tellers place Jacob, bishop of Nisibis, among the bishops at the great council of Nicaea." OLD "Our tradition holds Jacob to be one voice from our Syriac-speaking frontier." NEW "They tell of Jacob as one voice from our Syriac-speaking frontier."
  - `tellable_as`: OLD "the tradition's memory of its own bishop standing at the great council" NEW "what later tellers say of our own bishop standing at the great council".
  - `absent_detail`: OLD "No speech of Jacob's at the council is told here - only the memory of his presence and his stand. The telling keeps 'the tradition remembers' audible rather than claiming a contemporary document." NEW "No speech of Jacob's at the council is told here, only his presence and his stand as later tellers give them. The telling keeps 'later tellers say' audible rather than claiming a document from his own time."
  - `modern_contrast`: OLD "- this is the community's own later, collected memory of its own bishop's place at Nicaea, reasonably secure but resting on later tellers, not eyewitness record." NEW ". It is what later tellers say of our own bishop's place at Nicaea, reasonably secure but not eyewitness record."
  - `use_note.means`: OLD "Our tradition places Jacob of Nisibis among the bishops at Nicaea in 325, a tradition that no document from that time backs." NEW "Later tellers place Jacob of Nisibis among the bishops at Nicaea in 325, though no document from that time backs it."
- Finding 2 (non-blocking, over-shrink), applied as worded. `text`: OLD "first of the three bishops who led the city through its sieges, and they call him its wall." NEW "first of the three bishops who led the city through its sieges. They call him the one who begat its flock, and its wall." Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Nisibene Hymn XIV, lines 14886-14894 ("The first that begat the flock,—his bosom bare her infancy"; "The first priest who begat her,—gave milk to her infancy"), with Hymn XIII lines 14690-14717 and Hymn XVII line 15193 ("a wall as Jacob") for Jacob as the first. Locus added to the Ephrem sources entry.
- Rulings items 1-3: dates left; `narrative_tier_justification` (Gennadius, Peeters, lists) for the project lead; loose loci accepted.
