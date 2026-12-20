Sentences read: 38 | supported+fair: 31 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 3 | rests on unvendored/editor: 0 | changed: 7 | held: 0

# desert.story.virgin-who-hid-athanasius

## Changes
1. `absent_detail`. OLD: "Athanasius' own writings do not mention it, nor does any other writing." NEW: "Athanasius' own writings do not mention it; Sozomen tells it later." Class: false limit. Sozomen, Church History V.6 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 35621-35666): Athanasius "had concealed himself in the house of a holy virgin in Alexandria ... she washed his feet and brought him food ... none of the inhabitants of Alexandria knew anything about it." The first half was tested: grep for virgin, concealed and hiding in Athanasius's own works (npnf204) finds no such telling; the only hit (line 6173) is the modern editor's introduction.
2. `absent_detail`. OLD: "The \"thirty years\" cannot be right, and the text is confused about which emperor's reign this was." NEW: "Our Syriac telling says thirty years, but the Greek telling of the same book says six years, as long as Constantius lived. The Syriac also names the emperor Constantine where the Greek has Constantius." Class: contradicted framing (the record treated the error as unknowable from our texts; the Greek gives the figure). Palladius, Lausiac History ch. LXIII (cic/texts/palladius_lausiac-history_clarke1918.txt, lines 589-591): "she hid that most holy man for six years, as long as Constantius lived"; "when it happened that the Arians conspired against the blessed Athanasius ... when Constantius was Emperor". Syriac (palladius_paradise-v1-syriac_budge1907.txt, line 1119): "for the whole period of thirty years, that is to say, until the death of Constantine".
3. `use_note.means`. OLD: "..., a story the tradition remembered but no other teller backs." NEW: "..., a story Sozomen also tells." Class: false limit; Sozomen V.6 as above.
4. `use_note.not_for`. OLD: "Repeating the thirty years, which cannot be right" NEW: "Repeating the thirty years, which the Greek telling gives as six". Class: guard resting on the same limit; Clarke ch. LXIII.
5. `modern_contrast`. OLD: "that a woman living alone in Alexandria could take in a fugitive bishop". NEW: "that a virgin in Alexandria could take in a fugitive bishop". Class: stretch (unsupported specific; no telling says she lived alone). Syriac line 1119, Clarke line 591, Sozomen V.6: "a holy virgin".
6. `modern_contrast`. OLD: "Athanasius' own explanation to his congregation". NEW: "Athanasius' own explanation to those who loved him". Class: stretch. Syriac line 1119, "he made an apology to those who truly loved him"; Clarke line 591, "his defence to his near friends".
7. `confidence.divergence_note` and `narrative_tier_justification` (unvoiced) carried the same false limits ("no other source knows this story"; "known from this text alone"; "nothing corroborates it"). Rewritten to say that the Greek gives six years and that Sozomen tells the story, by his editor's note after Palladius (Sozomen V.6 note: "Pallad. H. I. 136"). The project lead's decision in it ("No record may date it, count the years, or present it as an established episode") is kept. New `sources` entries, both kind vendored: desert.source.palladius-lausiac-history (ch. LXIII, lines 589-591) and desert.source.sozomen-historia-ecclesiastica (V.6, lines 35621-35666); the Syriac locus now gives line 1119. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `text` and `telling`, sentence by sentence, against the Syriac (line 1119): the seventy-year-old virgin; the clergy's witness of her beauty at twenty and her withdrawal "lest she should become the cause of stumbling unto men"; the Arians and the prefect; told no one, "neither kinsmen, nor friends, nor ecclesiastics"; midnight, his tunic; astonished; the revelation; she hid him, washed his feet, borrowed books; no man in Alexandria knew; found suddenly in the church "like unto a man who had risen from the grave"; no false oaths; "young and beautiful"; "I have gained two things, my own life and hers". The telling's quote "I have gained two things," and "my own life and hers." match.
- `tellable_as`; `absent_detail` first sentences (she is not named in the Syriac, the Greek or Sozomen; astonished and joyful); the rest of `modern_contrast` (a fair reading of his explanation; "puts hers second" matches "my own life and hers").

## Held claims
None.

## Confidence
None changed. `citation_specificity: A` / `verified-direct` holds for the Syriac passage.

## Removed body (verbatim)
```
This record draws on cic/texts/palladius_paradise-v1-syriac_budge1907.txt.

The chronology is broken, and the record says so in three places.
```

## Not settled
- Not settled: dates. `use_note.years` (388 to 420) rests on the date of Palladius's book, not on a vendored ancient text; left as it is.
- The not_for line "Dating it, counting its years, or presenting it as an established episode in Athanasius's life" is the project lead's standing decision and is kept, though the Greek telling now gives six years and Sozomen ties the hiding to Constantius's death. Whether the voice may give the Greek's six years is for the project lead.
- `modern_contrast` keeps "the assumptions are the evidence" (record-talk wording in an ungated field); not a factual fault.

## Round 1 review fixes

Review: desert_full_read_review_round1_part10_2026-12-20.md.

- Ruling (six years), left for the project lead. On the main thread's instruction the record is kept consistent with its own guard ("No record may ... count the years") in the safer form. `absent_detail` OLD: "Our Syriac telling says thirty years, but the Greek telling of the same book says six years, as long as Constantius lived." NEW: "Our Syriac telling and the Greek telling of the same book do not agree on how long she hid him." `not_for` OLD: "Repeating the thirty years, which the Greek telling gives as six". NEW: "Treating either telling's number of years as settled". Passages: Budge vol. 1 (palladius_paradise-v1-syriac_budge1907.txt, line 1119), "for the whole period of thirty years"; Clarke ch. LXIII (palladius_lausiac-history_clarke1918.txt, line 591), "she hid that most holy man for six years". The years still stand in unvoiced `narrative_tier_justification` and `divergence_note`.
- Finding 5 (non-blocking), applied as worded. OLD: "The Syriac also names the emperor Constantine where the Greek has Constantius." NEW: "The Syriac calls the emperor Constantine the Less, and later just Constantine, where the Greek has Constantius." Passage: line 1119, "in the days of the Emperor Constantine the Less (i.e., Constantius)" and "until the death of Constantine" (the "(i.e., Constantius)" is Budge's gloss); Clarke line 591, "when Constantius was Emperor".
- Finding 6 (non-blocking), applied as worded. `modern_contrast` OLD: "and the assumptions are the evidence:" NEW: "and those things tell us the most:". The field as a whole stays at FK 14.9 as before; only the phrase was in the finding. Whether the field is spoken is for the lead.
- Finding 7 (non-blocking): asks to change `divergence_note`. Not applied: left for the project lead.
- License check: all three entries carry `license: public-domain`. Sound.
- Body: already empty.
