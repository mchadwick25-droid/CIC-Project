# Notes: syr.dw.apostolic

Sibling pass against the revised records of 2026-12-19 (assignment type B).

## 1. Changes
- `text`. OLD "That story is our cherished legend. It was written down late, and it is not a document from the beginning." NEW "That is our own story. In it, the king's scribe wrote these things down and laid them among the records." Class: false limit. The emic voice denied what its own story says: the Doctrine of Addai claims a written record made at the time. "Legend" was dropped in the revised syr.dw.gospel-harmony because no vendored text has the community call its story a legend. Passage: cic/texts/addai_doctrine-of-addai.txt, line 91 ("so also Labubna, the son of Sennac, the son of Abshadar, the king's scribe, wrote these things of Addai the Apostle, from the beginning to the end ... and placed it among the records of the writings of the kings"). "Written down late" stands only in the file header ("Anonymous (Syriac, c. 4th-5th c.)") and the source record's author field, not in a passage.
- `text`. OLD "What our writings show ... When our writings begin, the practices are already there: assembly on the first day, fasting, the covenant already established enough to need correcting, the one Gospel already the standard." NEW "What our other writings show ... When they begin, the practices are already there: assembly on the first day, fasting, and the covenant already established enough to need correcting. Our story of Addai tells of the people coming daily to the service to hear the Diatessaron read." Class: unsupported timing ("the one Gospel already the standard" when our writings begin; the revised syr.dw.gospel-harmony held the worship-reading claim as plain fact and voiced it only as our story of Addai tells). Passage: cic/texts/addai_doctrine-of-addai.txt, line 65 ("a large multitude of people assembled day by day and came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron").
- `positions[0]`. OLD "the apostolic-origin claim is carried by the Addai legend - told as the community's own story". NEW "our claim to come from the apostles is carried by our own story of Addai". Same finding ("legend").
- `positions[2]`. OLD "we cannot trace any practice in writing back to the apostles, and we do not claim to". NEW "beyond our story of Addai, our writings show our practices from the point where they begin". Class: false limit ("we do not claim to": our story claims a written chain, cic/texts/addai_doctrine-of-addai.txt lines 75, 79, 91).
- `use_note.means`. OLD "...rests on the Addai legend, written down late, while practices ... are known only from where our writings begin." NEW "...is carried by our own story of Addai, while practices such as first-day assembly and fasting are shown in our other writings from where they begin."
- `use_note.not_for[1]`. OLD "a claim that the Addai story is history rather than cherished legend". NEW "a claim, as settled history, that Addai founded our church at Edessa". Keeps the source record's license limit (story-telling only, never historical-origin claims) without the emic "legend".
- `sources[0].locus`. OLD "the community's own apostolic claim (as legend)". NEW gives the lines used (65, 75, 91).
- `use_note.status`: reviewed -> provisional.

## 2. Checked and left as it is
- "Addai the apostle came to Edessa, healed the king, and set the church's life in order": addai lines 25-29 (Jesus promises a disciple to cure Abgar), 75 (Addai builds churches, appoints deacons and elders, teaches the orders of the ministry). Left.
- First-day assembly and fasting: Bardaisan, Book of the Laws of Countries (cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, lines 68966-68972: "On one day, the first of the week, we assemble ourselves together, and on the days of the readings we abstain from taking sustenance"). Left.
- "the covenant already established enough to need correcting": Aphrahat Demonstration VI. Left.

## 3. Held claims
- "the one Gospel already the standard" when our writings begin: no passage dates the harmony's standing to the start of our writings. Needs an in-window witness (see syr.dw.gospel-harmony notes).
- "It was written down late": a dating judgment with no vendored passage behind it (only the file header and the source record's metadata). Not voiced in the emic record.

## 4. Confidence
None. (B / verified-via-authority left; not raised.)

## 5. Removed body (verbatim)
```
Holds the legend (doctrine-of-addai source record) and the earliest-attestation facts together without smoothing.
```

## 6. Not settled
- The revised syr.dw.gospel-harmony notes put "legend" to the lead as an open question. I followed the revised record (no emic "legend"). If the lead rules that the emic voice may call the story a legend, `text`, `positions[0]` and `not_for[1]` here could go back.

## Round 1 review fixes
Review file: syr_stretch_fix_review_round1_part2_2026-12-20.md. 
- N3, applied as worded. text. OLD: "In it, the king's scribe wrote these things down and laid them among the records." NEW: "In it, the king's scribe wrote these things down, and the keeper of the king's writings laid them up." Class: two men folded into one; also clears "records". Passage: cic/texts/addai_doctrine-of-addai.txt, line 91 ("Labubna ... the king's scribe, wrote these things of Addai the Apostle ... Hannan also, the Tabularius, the king's Sharrir, set the hand of witness, and placed it among the records of the writings of the kings").
- Lead item 5 ("legend"): left.
