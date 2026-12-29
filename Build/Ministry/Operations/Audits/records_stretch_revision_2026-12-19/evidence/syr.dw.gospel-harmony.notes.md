# Notes: syr.dw.gospel-harmony

## Removed body commentary
Verbatim body of the current record (to be relocated to a build log):

> Serves the evidential Center cell without overclaiming: the
> seed argument verified in Dem VIII; the pledge language in the
> Homily. The legend-vs-record split is syr.contested.edessa-origins.
>
> The spoken field is a plain modern-English translation, not a summary; every sourced claim and name is preserved.
>
> Written in short sentences, at the approved register level, with all claims and hedges kept.
>
> The harmony's own name is labeled in the what-we-had witness, at its exact territory: plain meaning first, the world's own word after it as a label.

## Held claims
- The name "Ewangeliyon da-Mhallete, the Gospel of the Mixed". Not found in any vendored text (searched all of `cic/texts/` in Latin script, and the Syriac root in the Parisot Aphrahat, Patrologia Syriaca and Ephrem Syriac-Latin files). Would need a vendored Syriac witness that uses the name, with a date inside the window. Sibling records `syr.term.ewangeliyon-da-mhallete` and `syr.contested.diatessaron-name` already treat the name as contested; this record no longer voices it.
- "This harmony was what our churches read in worship" as a plain fact. The only vendored witness is the Doctrine of Addai (line 65), inside its own story of Addai's mission, written at the world's late horizon, and the word itself is a manuscript reading (Cureton's MS "Ditornon", the St Petersburg MS "Diatessaron", per the editor's footnote 62, lines 219-221). Voiced now as "our own story of Addai tells". Theodoret's notice of copies in his diocese (Haer. Fab. I.20) is only reported in modern editors' notes (EUS 26438-26441; ANF9 1789-1793), is from 453, after the window, and is not vendored as a text. Rabbula's rule is not vendored. To voice the worship claim as plain in-window fact would need a vendored in-window witness (e.g. Ephrem's Commentary on the Diatessaron, which is in copyright, consultation-only per the diatessaron source record).
- "We did not claim living eyewitnesses" and "A century and more stood between us and the events". No passage. The first is also in tension with the Doctrine of Addai, which grounds the story in an eyewitness archivist (Hannan "wrote down everything which he saw that Christ did", line 25).
- "is our cherished legend, not how we knew Jesus". See open question 1.
- "the whole community staked itself" on the risen Lord as pledge. No passage for "the whole community"; the pledge image is kept as Ephrem's word (On Our Lord §1).
- "tested in how people lived and, on the Persian side, in how they died" and "martyrdom ... the community's own costliest testimony to what it believed". No passage links martyrdom to how the community knew; the martyrdom itself is kept from Aphrahat Dem. XXI §23 ("cloud of confession ... our honour"). "On the Persian side" is not said in Dem. XXI §23; it would rest on Sozomen II.9 (a later account) and was not needed, so it is dropped here.
- Tension "the one document-chain it did claim (the Abgar correspondence) is judged a later composition". Rests on scholarship (syr.contested.edessa-origins, verified-via-authority; Segal unvendored), not on a vendored text, and is an etic judgment inside an emic record. Not voiced. The sibling contested record carries it.

## False limits corrected
- "We did not claim living eyewitnesses" / "no living memory-chain is claimed" / "its certainty is faith's, not an archive's": not shown by any text, and our own story (Doctrine of Addai, lines 23-29) claims the king's letter, Jesus' reply, an archivist's written eyewitness record and an apostle sent by Thomas. The draft does not repeat these limits. The kept not_for "a claim that the Abgar correspondence is a written eyewitness account" is a use limit, not a statement that the story makes no such claim.

## Confidence
- citation_specificity: A -> A. Every remaining claim was located and read in this session, with line numbers.
- verification_state: verified-direct -> verified-direct. The old value was not earned (the trial reader could not resolve the Diatessaron or On Our Lord). It is earned now: every sentence of the draft was checked against ANF9, ADD, EUS and NPNF in this pass. No quoted spans of 3+ words in spoken fields.
- evidentiary_weight: load-bearing -> load-bearing (unchanged).
- formation_confidence: Widely Accepted -> Documented. The draft now says only what the texts say, with the worship-reading claim framed as what our story of Addai tells. If the project prefers to weight the Addai-framed worship sentence lower, Widely Accepted is the honest fallback; I did not choose Contested because nothing in the vendored texts disputes it.
- use_note.status: reviewed -> provisional.
- use_note.years: {from: 200, to: 373} -> {from: 200, to: 410}. The worship-reading claim now rests on the Doctrine of Addai, which its source record dates late 4th - early 5th century, at the world's late horizon.

## Sources
- Added: syr.source.eusebius-historia-ecclesiastica (HE IV.29.6, Tatian's combination of the Gospels) and syr.source.doctrine-of-addai (two loci). Both have source records in this world, are vendored, and are public-domain per their records; license set to public-domain.
- Kept: diatessaron-arabic-harmony (re-scoped to the opening and subscriptions), aphrahat-select (four precise loci, Dem. I §19, I §2 + XVII §9, VIII §1-3, XXI §23), ephrem-three-homilies (On Our Lord §1 and §13).
- Dropped: the "I (the foundation)" use of Dem. I as a separate theme (Dem. I §2 is kept only for the Prophets calling him the Stone).
- The Doctrine of Addai's source record licenses it "for the community's self-understanding and origin-story-telling only, never for historical-origin claims". Every sentence drawn from it is framed "our own story of Addai tells" / "in that story".
- The Arabic harmony is a late derivative (source record: witnesses shape and order, never Tatian's Syriac wording). The draft uses it only for the shape (opens with John 1, runs into Luke 1).

## New source record needed
None.

## Sibling records repeating a changed claim (not edited)
- `records/syr/term/syr.term.ewangeliyon-da-mhallete.md` line 41-42: "The 'Gospel of the Mixed': the one continuous Gospel story we read and heard in worship." Line 60: "The one woven Gospel story we read in worship." Line 64: "the standard Gospel text of Syriac-speaking churches throughout our years."
- `records/syr/gravity/syr.gravity.diatessaron-normative.md` line 42: "In all our years, 'the Gospel' is one continuous woven story. Tatian's harmony is the text read aloud in worship, and both our main voices know it. Aphrahat quotes it. Ephrem comments o[n it]". Line 46: "the harmony as the shared narrative spine of worship across both empires".
- `records/syr/doctrinal_witness/syr.dw.apostolic.md` line 32: "That story is our cherished legend. It was written down late, and it is not a document from the beginning." Line 46 not_for: "a claim that the Addai story is history rather than cherished legend".
- `records/syr/gravity/syr.gravity.persecution-endurance.md` line 40: "The martyred bishops and clergy become the community's model" (related to the dropped martyrdom-as-testimony link; not the same sentence).

## Open questions for the project lead
1. Emic "legend". The brief's lead and the sibling syr.contested.edessa-origins (`concedes`: "The voice tells the Abgar story as the community's own cherished story") both point the same way, but syr.dw.apostolic line 32 has the emic voice call it "our cherished legend". No vendored text has the community call its own story a legend; the Doctrine of Addai tells it as dated history. I dropped "legend" from this emic record and voiced the story as "our own story". Should syr.dw.apostolic be brought into line, or is the emic self-labeling a deliberate project choice?
2. The worship-reading claim now stands only on the Doctrine of Addai inside its own story. Is that framing enough for this C-E (evidential) cell, or should the record also carry an etic caution elsewhere that the in-window evidence for liturgical reading is this one late, legend-framed text plus a manuscript reading?
