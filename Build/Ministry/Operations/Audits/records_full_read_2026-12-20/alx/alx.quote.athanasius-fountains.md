# alx.quote.athanasius-fountains

Sentences read: 19 | supported+fair: 17 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 2 | held: 0

## Changes
- reading_card.setting. OLD: "Athanasius, bishop of Alexandria, in his Easter letter of 367 to Egypt's churches." NEW: "Athanasius, our bishop, in his Easter letter of 367 to his brethren." Class: rests on editor. The letter itself addresses "my brethren" (Letter XXXIX §7, cic/texts/npnf204_athanasius-select-works-letters.xml, line 68823: "But the former, my brethren, are included in the Canon"). That the Easter letters went to Egypt's churches comes only from the editor's introduction to the Festal Letters (lines 62002-62011, "its own suffragan sees"). Locus in reading_card.sources.setting corrected to lines 68714-68721 and line 68823.
- reading_card.whose_view. OLD: "A bishop drawing the line for all Egypt. It is no evidence for Clement's or Origen's day." NEW: "A bishop drawing the line for his brethren. It does not speak for Clement's or Origen's day." Class: rests on editor ("all Egypt"), plus the record-talk word "evidence". Passage: Letter XXXIX §3, lines 68765-68772 ("to set before you the books included in the Canon"), and §7, line 68823. Locus in reading_card.sources.whose_view now names these lines.
- use_note.status reviewed to provisional (spoken field changed).

## Checked and left as it is
- text matches Letter XXXIX §6, npnf204 lines 68808-68811, word for word.
- modern_rendering renders §6 faithfully.
- use_note.means "canonical books ... nothing may be added or removed": §6 and §7 ("included in the Canon"), lines 68808-68823.
- source_says (list of Old and New Testament books ending with Revelation): §§4-5, lines 68778-68806 ("And besides, the Revelation of John").
- historians_conclude: heading "(For 367.)" at line 68714; 'fountains of salvation' line 68808; books "appointed by the Fathers to be read by those who newly join us", lines 68816-68818.
- open ("books read to newcomers"): §7, lines 68816-68823. Fair.
- contributes ("Scripture as the deep text by which this world formed people"): fair synthesis of §6 with §7's books for "those who newly join us, and who wish for instruction".
- modern_lens_note and reads_differently_today: interpretive notes, no factual claim beyond the image itself.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
The body held no sentence that only cites the passage, so it was emptied whole. The quote checker resolves the file from the source record's edition field.

```
The canon list's own summation - the bishop telling all Egypt which
books the church receives. Serves F2-I ('which writings did your people
treat as scripture - was your Bible the same as ours?'; the letter's
list itself is the fuller answer and is in the same vendored locus).
Post-325 location noted; the letter is 367. Verified verbatim.
```

## Not settled
- Dates: use_note.means "Festal Letter 39 of 367", reading_card.setting "Easter letter of 367", use_note.years 367: rest on the edition's heading "(For 367.)" (npnf204 line 68714). Left as is per the addendum.
- reading_card.setting now reads "our bishop" in a card that otherwise speaks of Athanasius in the third person; the project lead may prefer "bishop of Alexandria". The readability gate does not grade reading_card lines; this one scores FRE 57.

## Round 1 review fixes

Review: alx_full_read_review_round1_part12_2026-12-20.md.

- Finding 1 (blocking), applied in other words. reading_card.setting OLD "Athanasius, our bishop, in his Easter letter of 367 to his brethren." NEW "Athanasius led the church of Alexandria. He sent this Easter letter in 367 to the churches of Egypt." The reviewer's wording ("Athanasius, bishop of Alexandria, in his Easter letter of 367 to the churches of Egypt.") fails the readability gate (FK 10.9, FRE 41.6), and every variant keeping "bishop of Alexandria" stayed under FRE 60; "led the church of Alexandria" keeps the claim and whose_view still says "A bishop". reading_card.whose_view OLD "A bishop drawing the line for his brethren. It does not speak for Clement's or Origen's day." NEW "A bishop drawing the line for Egypt's churches, not for Clement's or Origen's day." (shortened from the reviewer's wording to keep the card under 120 words). Passages: cic/texts/npnf204_athanasius-select-works-letters.xml, line 68719, Letter XXXIX heading: "of Holy Athanasius, Bishop of Alexandria, on the Paschal festival;"; Letter XII to Serapion, lines 67502-67505: "for I have written this to each one ... lest, while all the world is fasting, we who are in Egypt should be derided"; Letter XIX, lines 68395-68399: "that ye may know to whom to write ... In Syene, therefore, Nilammon ... In Latopolis, Masis ... In Coptos, Psenosiris". Loci added to reading_card.sources.setting and .whose_view.
- Finding 2 (non-blocking), applied by finding 1's change: setting is now in the third person.
- Finding 3 (non-blocking), applied in other words. reading_card.sources.historians_conclude OLD "(lines 68711-68718)" NEW "(lines 68714-68721)". The heading runs from the div4 at line 68714 to "accepted by the Church.</i></p>" at line 68721, not 68720.
- Card length: to keep the card at or under 120 words, reading_card.reads_differently_today OLD "The fountain and living-water image still reads plainly; it stays familiar from the Bible." NEW "The fountain and living-water image is still familiar from the Bible." Same claim, fewer words.
- Rulings: "our bishop" fair but replaced (done above). Dates (367) left as they are; no date changed.
